import pandas as pd
from sqlalchemy import create_engine
from sklearn.preprocessing import LabelEncoder
import os

# ============================================================
# APNA PASSWORD YAHAN CHANGE KARO
# ============================================================
PASSWORD = "12345678"
# ============================================================

engine = create_engine(
    'postgresql://postgres:' + PASSWORD + '@localhost:5432/colorectal_db'
)

os.makedirs("../outputs", exist_ok=True)
os.makedirs("../outputs/graphs", exist_ok=True)
os.makedirs("../outputs/models", exist_ok=True)

print("="*55)
print("STEP 1: Loading data from PostgreSQL...")
print("="*55)

df = pd.read_sql('SELECT * FROM lifestyle_risk', engine)
print("Rows loaded    : " + str(len(df)))
print("Columns        : " + str(df.columns.tolist()))

# ---- Step 2: Missing values ----
print("\nSTEP 2: Checking missing values...")
print(df.isnull().sum())
df['Age'].fillna(df['Age'].median(), inplace=True)
df['BMI'].fillna(df['BMI'].median(), inplace=True)
df['Gender'].fillna('Unknown', inplace=True)
df['Lifestyle'].fillna('Unknown', inplace=True)
df['Family_History_CRC'].fillna('No', inplace=True)
df['Pre_existing_Conditions'].fillna('None', inplace=True)
print("Missing values handled!")

# ---- Step 3: Encode ----
print("\nSTEP 3: Encoding categorical columns...")
le = LabelEncoder()

df['Gender_enc']        = df['Gender'].map(
                          {'Female':0,'Male':1}).fillna(2).astype(int)
df['FamilyHistory_enc'] = df['Family_History_CRC'].map(
                          {'No':0,'Yes':1}).fillna(0).astype(int)
df['Lifestyle_enc']     = le.fit_transform(df['Lifestyle'])
df['PreExisting_enc']   = le.fit_transform(df['Pre_existing_Conditions'])

print("Lifestyle categories   : " + str(df['Lifestyle'].unique().tolist()))
print("Pre-existing categories: " + str(df['Pre_existing_Conditions'].unique().tolist()))

# ---- Step 4: Features ----
FEATURES = [
    'Age', 'BMI',
    'Gender_enc', 'Lifestyle_enc',
    'FamilyHistory_enc', 'PreExisting_enc',
    'Carbohydrates', 'Proteins', 'Fats',
    'Vitamin_A', 'Vitamin_C', 'Iron'
]

X = df[FEATURES]
y = df['CRC_Risk']

print("\nSTEP 4: Feature Summary")
print("Features : " + str(len(FEATURES)))
print("Samples  : " + str(len(X)))
print("\nTarget distribution:")
print(y.value_counts())
print("\nClass balance:")
print(y.value_counts(normalize=True).mul(100).round(1))

# ---- Save ----
df.to_csv('../data/preprocessed_lifestyle.csv', index=False)
print("\nPreprocessed data saved!")
print("NEXT: Run 3_decision_tree.py")