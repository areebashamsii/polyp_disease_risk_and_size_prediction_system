import pandas as pd
import numpy as np
import pickle
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import os
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

os.makedirs("../outputs/graphs", exist_ok=True)
os.makedirs("../outputs/models", exist_ok=True)

print("="*55)
print("STEP: K-Means Clustering")
print("="*55)

# ---- Load features ----
df = pd.read_csv('../data/polyp_features.csv')
print("Total images loaded: " + str(len(df)))

# ---- Features for clustering ----
FEATURES = ['white_pixels', 'polyp_ratio', 'perimeter', 'contour_area']
X = df[FEATURES].copy()

# ---- Normalize ----
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
print("Features normalized!")

# ---- Elbow Method ----
print("\nCalculating Elbow curve...")
inertias = []
K_range = range(2, 8)
for k in K_range:
    km = KMeans(n_clusters=k, random_state=42, n_init=10)
    km.fit(X_scaled)
    inertias.append(km.inertia_)

plt.figure(figsize=(8, 5))
plt.plot(list(K_range), inertias, 'bo-', linewidth=2, markersize=8)
plt.title('Elbow Method - Optimal K')
plt.xlabel('Number of Clusters (K)')
plt.ylabel('Inertia')
plt.xticks(list(K_range))
plt.tight_layout()
plt.savefig('../outputs/graphs/elbow_curve.png', dpi=150)
plt.close()
print("Elbow curve saved!")

# ---- K-Means with K=3 ----
print("\nRunning K-Means with K=3...")
kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
df['cluster'] = kmeans.fit_predict(X_scaled)

# ---- Label clusters by white_pixels mean ----
cluster_means = df.groupby('cluster')['white_pixels'].mean().sort_values()
label_map = {
    cluster_means.index[0]: 0,
    cluster_means.index[1]: 1,
    cluster_means.index[2]: 2
}
size_names = {0: 'Small', 1: 'Medium', 2: 'Large'}
df['cluster_label'] = df['cluster'].map(label_map)
df['cluster_name']  = df['cluster_label'].map(size_names)

print("\nCluster Distribution:")
print(df['cluster_name'].value_counts())

# ---- Cluster Scatter Plot ----
colors = ['#1D9E75', '#378ADD', '#D85A30']
plt.figure(figsize=(10, 6))
for cls in [0, 1, 2]:
    subset = df[df['cluster_label'] == cls]
    plt.scatter(
        subset['white_pixels'],
        subset['polyp_ratio'],
        c=colors[cls],
        label=size_names[cls],
        alpha=0.6,
        s=20
    )
plt.xlabel('White Pixels (Polyp Area)')
plt.ylabel('Polyp Ratio')
plt.title('K-Means Clustering - Polyp Size Categories')
plt.legend()
plt.tight_layout()
plt.savefig('../outputs/graphs/kmeans_clusters.png', dpi=150)
plt.close()
print("Cluster scatter plot saved!")

# ---- Cluster Bar Chart ----
counts = df['cluster_name'].value_counts()
plt.figure(figsize=(8, 5))
plt.bar(counts.index, counts.values, color=colors)
plt.title('K-Means Cluster Distribution')
plt.xlabel('Cluster')
plt.ylabel('Count')
for i, v in enumerate(counts.values):
    plt.text(i, v + 3, str(v), ha='center', fontweight='bold')
plt.tight_layout()
plt.savefig('../outputs/graphs/cluster_distribution.png', dpi=150)
plt.close()
print("Cluster distribution chart saved!")

# ---- Save models ----
with open('../outputs/models/kmeans_model.pkl', 'wb') as f:
    pickle.dump(kmeans, f)
with open('../outputs/models/scaler.pkl', 'wb') as f:
    pickle.dump(scaler, f)

# ---- Save updated CSV ----
df.to_csv('../data/polyp_features.csv', index=False)
print("\nModels saved!")
print("Updated CSV saved!")

print("\n" + "="*55)
print("CLUSTERING COMPLETE!")
print("="*55)
print("NEXT: Run 5_classification.py")