import matplotlib.pyplot as plt
import matplotlib.image as mpimg
import os

print("="*55)
print("STEP: Showing All Graphs")
print("="*55)

graphs = [
    ('../outputs/graphs/size_distribution.png',
     'Polyp Size Distribution'),
    ('../outputs/graphs/polyp_ratio_histogram.png',
     'Polyp Ratio Histogram'),
    ('../outputs/graphs/polyp_boxplot.png',
     'Polyp Size Boxplot'),
    ('../outputs/graphs/elbow_curve.png',
     'Elbow Curve - Optimal K'),
    ('../outputs/graphs/kmeans_clusters.png',
     'K-Means Clusters'),
    ('../outputs/graphs/cluster_distribution.png',
     'Cluster Distribution'),
    ('../outputs/graphs/confusion_matrix_image.png',
     'Confusion Matrix - Image Model'),
    ('../outputs/graphs/image_decision_tree.png',
     'Decision Tree - Image Model'),
    ('../outputs/graphs/image_feature_importance.png',
     'Feature Importance - Image Model'),
]

for path, title in graphs:
    if os.path.exists(path):
        print("Showing: " + title)
        img = mpimg.imread(path)
        plt.figure(figsize=(12, 7))
        plt.imshow(img)
        plt.title(title, fontsize=14)
        plt.axis('off')
        plt.tight_layout()
        plt.show()
    else:
        print("Not found: " + path)

print("\nAll graphs displayed!")
print("UNSTRUCTURED MODEL COMPLETE!")