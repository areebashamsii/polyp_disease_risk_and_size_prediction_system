import pandas as pd
import numpy as np
import pickle
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import os
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.metrics import (confusion_matrix, classification_report,
                              accuracy_score, ConfusionMatrixDisplay)
import seaborn as sns

os.makedirs("../outputs/graphs", exist_ok=True)
os.makedirs("../outputs/models", exist_ok=True)

print("="*55)
print("STEP: Image Classification Model")
print("="*55)

# ---- Load features ----
df = pd.read_csv('../data/polyp_features.csv')
print("Total images loaded: " + str(len(df)))

# ---- Features & Target ----
FEATURES = ['white_pixels', 'polyp_ratio', 'perimeter', 'contour_area']
X = df[FEATURES]
y = df['cluster_label']

print("\nClass Distribution:")
print(df['cluster_name'].value_counts())

# ---- Train/Test Split 80/20 ----
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
print("\nTrain size : " + str(len(X_train)) + " records (80%)")
print("Test size  : " + str(len(X_test)) + " records  (20%)")

# ---- Train Decision Tree ----
model = DecisionTreeClassifier(
    max_depth=5,
    min_samples_split=10,
    min_samples_leaf=5,
    random_state=42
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
      target_names=['Small', 'Medium', 'Large']))

# ---- Confusion Matrix ----
cm = confusion_matrix(y_test, y_pred)
print("Confusion Matrix:")
print(cm)

disp = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=['Small', 'Medium', 'Large']
)
fig, ax = plt.subplots(figsize=(6, 5))
disp.plot(ax=ax, cmap='Oranges')
plt.title('Confusion Matrix - Image Classification')
plt.tight_layout()
plt.savefig('../outputs/graphs/confusion_matrix_image.png', dpi=150)
plt.close()
print("Confusion matrix saved!")

# ---- Decision Tree Plot ----
fig2, ax2 = plt.subplots(figsize=(20, 10))
plot_tree(
    model,
    feature_names=FEATURES,
    class_names=['Small', 'Medium', 'Large'],
    filled=True,
    ax=ax2,
    fontsize=8
)
plt.title('Decision Tree - Polyp Size Classification')
plt.tight_layout()
plt.savefig('../outputs/graphs/image_decision_tree.png',
            dpi=150, bbox_inches='tight')
plt.close()
print("Decision tree plot saved!")

# ---- Feature Importance ----
importances = pd.Series(
    model.feature_importances_,
    index=FEATURES
).sort_values(ascending=False)

plt.figure(figsize=(8, 5))
plt.bar(importances.index, importances.values, color='#D85A30')
plt.title('Feature Importance - Image Model')
plt.xlabel('Features')
plt.ylabel('Importance Score')
plt.tight_layout()
plt.savefig('../outputs/graphs/image_feature_importance.png', dpi=150)
plt.close()
print("Feature importance saved!")

# ---- Save Model ----
with open('../outputs/models/image_classifier.pkl', 'wb') as f:
    pickle.dump(model, f)
print("\nModel saved: outputs/models/image_classifier.pkl")

print("\n" + "="*55)
print("CLASSIFICATION COMPLETE!")
print("="*55)
print("NEXT: Run 6_evaluate_visualize.py")