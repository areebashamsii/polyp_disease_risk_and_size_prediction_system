import pandas as pd
from sqlalchemy import create_engine

# ============================================================
# APNA PASSWORD AUR PATH YAHAN CHANGE KARO
# ============================================================
PASSWORD  = "12345678"   # PostgreSQL password
CSV_PATH1 = r"C:\Users\areeb\Documents\Data Mining Project\data\lifestyle_risk.csv"
CSV_PATH2 = r"C:\Users\areeb\Documents\Data Mining Project\data\survival_data.csv"
# ============================================================

engine = create_engine(
    f'postgresql://postgres:{PASSWORD}@localhost:5432/colorectal_db'
)

# ---- Dataset 1 ----
print("Importing lifestyle_risk...")
df1 = pd.read_csv(CSV_PATH1)
df1.columns = df1.columns.str.strip()
df1 = df1.rename(columns={
    'Pre-existing Conditions' : 'Pre_existing_Conditions',
    'Carbohydrates (g)'       : 'Carbohydrates',
    'Proteins (g)'            : 'Proteins',
    'Fats (g)'                : 'Fats',
    'Vitamin A (IU)'          : 'Vitamin_A',
    'Vitamin C (mg)'          : 'Vitamin_C',
    'Iron (mg)'               : 'Iron'
})
df1.to_sql('lifestyle_risk', engine, 
           if_exists='replace', index=False)
print(f"Done! {len(df1)} rows imported")

# ---- Dataset 2 ----
print("\nImporting survival_data...")
df2 = pd.read_csv(CSV_PATH2)
df2.columns = df2.columns.str.strip()
df2.to_sql('survival_data', engine, 
           if_exists='replace', index=False)
print(f"Done! {len(df2)} rows imported")

print("\nBoth datasets imported successfully!")