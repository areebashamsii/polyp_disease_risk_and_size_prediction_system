import pandas as pd
import numpy as np
import pickle
import os
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.metrics import (confusion_matrix, classification_report,
                              accuracy_score, ConfusionMatrixDisplay)
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns

os.makedirs("../outputs/graphs", exist_ok=True)
os.makedirs("../outputs/models", exist_ok=True)

print("="*55)
print("DECISION TREE MODEL — CRC Risk Prediction")
print("="*55)

# ---- Load preprocessed data ----
df = pd.read_csv('../data/preprocessed_lifestyle.csv')
print("Data loaded: " + str(len(df)) + " records")

FEATURES = [
    'Age', 'BMI',
    'Gender_enc', 'Lifestyle_enc',
    'FamilyHistory_enc', 'PreExisting_enc',
    'Carbohydrates', 'Proteins', 'Fats',
    'Vitamin_A', 'Vitamin_C', 'Iron'
]

X = df[FEATURES]
y = df['CRC_Risk']

# ---- Train/Test Split 80/20 ----
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
print("\nTrain size : " + str(len(X_train)) + " records (80%)")
print("Test size  : " + str(len(X_test)) + " records  (20%)")

# ---- Train Model ----
model = DecisionTreeClassifier(
    max_depth=6,
    min_samples_split=10,
    min_samples_leaf=3,
    random_state=42,
    class_weight={0: 1, 1: 6}
)
model.fit(X_train, y_train)
print("\nDecision Tree trained!")

# ---- Cross Validation ----
cv_scores = cross_val_score(model, X, y, cv=5, scoring='accuracy')
print("\n5-Fold Cross Validation:")
print("Scores : " + str([round(s,4) for s in cv_scores]))
print("Mean   : " + str(round(cv_scores.mean(), 4)))
print("Std    : " + str(round(cv_scores.std(), 4)))

# ---- Predict ----
y_pred = model.predict(X_test)
acc = accuracy_score(y_test, y_pred)
print("\nTest Accuracy : " + str(round(acc*100, 2)) + "%")

# ---- Classification Report ----
print("\nClassification Report:")
print(classification_report(y_test, y_pred,
      target_names=['No CRC Risk', 'CRC Risk']))

# ---- Confusion Matrix ----
cm = confusion_matrix(y_test, y_pred)
print("Confusion Matrix:")
print(cm)

disp = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=['No CRC', 'CRC Risk']
)
fig, ax = plt.subplots(figsize=(6, 5))
disp.plot(ax=ax, cmap='Blues')
plt.title('Confusion Matrix - Decision Tree')
plt.tight_layout()
plt.savefig('../outputs/graphs/confusion_matrix_structured.png', dpi=150)
plt.close()
print("Confusion matrix saved!")

# ---- Decision Tree Plot ----
fig2, ax2 = plt.subplots(figsize=(20, 10))
plot_tree(
    model,
    feature_names=FEATURES,
    class_names=['No CRC', 'CRC Risk'],
    filled=True,
    ax=ax2,
    fontsize=8
)
plt.title('Decision Tree Visualization')
plt.tight_layout()
plt.savefig('../outputs/graphs/decision_tree_plot.png',
            dpi=150, bbox_inches='tight')
plt.close()
print("Decision tree plot saved!")

# ---- Feature Importance ----
importances = pd.Series(
    model.feature_importances_,
    index=FEATURES
).sort_values(ascending=False)

plt.figure(figsize=(10, 6))
sns.barplot(x=importances.values, y=importances.index, palette='Blues_r')
plt.title('Feature Importance - Which factors matter most?')
plt.xlabel('Importance Score')
plt.tight_layout()
plt.savefig('../outputs/graphs/feature_importance.png', dpi=150)
plt.close()
print("Feature importance plot saved!")

# ---- Save Model ----
with open('../outputs/models/decision_tree_model.pkl', 'wb') as f:
    pickle.dump(model, f)
print("\nModel saved: outputs/models/decision_tree_model.pkl")

print("\n" + "="*55)
print("STRUCTURED MODEL COMPLETE!")
print("Graphs saved in: outputs/graphs/")
print("="*55)
print("NEXT: Run 4_graph.py to view all graphs")