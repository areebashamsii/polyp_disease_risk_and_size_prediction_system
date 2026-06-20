import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import os

os.makedirs("../outputs/graphs", exist_ok=True)

print("="*55)
print("STEP: Polyp Size Measurement & Analysis")
print("="*55)

# ---- Load features ----
df = pd.read_csv('../data/polyp_features.csv')
print("Total images loaded: " + str(len(df)))

# ---- Size Categories based on polyp_ratio ----
def categorize(ratio):
    if ratio < 0.05:
        return 'Small'
    elif ratio < 0.20:
        return 'Medium'
    else:
        return 'Large'

df['size_category'] = df['polyp_ratio'].apply(categorize)

print("\nPolyp Size Distribution:")
print(df['size_category'].value_counts())
print("\nPolyp Size Percentage:")
print(df['size_category'].value_counts(normalize=True).mul(100).round(1))

# ---- Stats per category ----
print("\nStats per Category:")
print(df.groupby('size_category')['white_pixels'].describe())

# ---- Plot 1: Size Category Bar Chart ----
counts = df['size_category'].value_counts()
colors = ['#1D9E75', '#378ADD', '#D85A30']

plt.figure(figsize=(8, 5))
plt.bar(counts.index, counts.values, color=colors)
plt.title('Polyp Size Category Distribution')
plt.xlabel('Category')
plt.ylabel('Number of Images')
for i, v in enumerate(counts.values):
    plt.text(i, v + 5, str(v), ha='center', fontweight='bold')
plt.tight_layout()
plt.savefig('../outputs/graphs/size_distribution.png', dpi=150)
plt.close()
print("\nSize distribution chart saved!")

# ---- Plot 2: Polyp Ratio Histogram ----
plt.figure(figsize=(8, 5))
plt.hist(df['polyp_ratio'], bins=30, color='#378ADD', edgecolor='white')
plt.title('Polyp Coverage Ratio Distribution')
plt.xlabel('Polyp Ratio (White Pixels / Total Pixels)')
plt.ylabel('Frequency')
plt.tight_layout()
plt.savefig('../outputs/graphs/polyp_ratio_histogram.png', dpi=150)
plt.close()
print("Polyp ratio histogram saved!")

# ---- Plot 3: White Pixels Boxplot ----
small  = df[df['size_category']=='Small']['white_pixels']
medium = df[df['size_category']=='Medium']['white_pixels']
large  = df[df['size_category']=='Large']['white_pixels']

plt.figure(figsize=(8, 5))
plt.boxplot([small, medium, large],
            labels=['Small', 'Medium', 'Large'],
            patch_artist=True,
            boxprops=dict(facecolor='#378ADD', color='navy'))
plt.title('Polyp Size Distribution by Category')
plt.xlabel('Category')
plt.ylabel('White Pixels Count')
plt.tight_layout()
plt.savefig('../outputs/graphs/polyp_boxplot.png', dpi=150)
plt.close()
print("Boxplot saved!")

# ---- Save updated CSV ----
df.to_csv('../data/polyp_features.csv', index=False)
print("\nUpdated features saved with size categories!")

print("\n" + "="*55)
print("PIXEL MEASUREMENT COMPLETE!")
print("="*55)
print("NEXT: Run 4_clustering.py")