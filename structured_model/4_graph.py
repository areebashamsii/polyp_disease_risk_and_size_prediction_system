import matplotlib.pyplot as plt
import matplotlib.image as mpimg
import os

graphs = [
    ('../outputs/graphs/confusion_matrix_structured.png', 
     'Confusion Matrix'),
    ('../outputs/graphs/decision_tree_plot.png',          
     'Decision Tree'),
    ('../outputs/graphs/feature_importance.png',          
     'Feature Importance'),
]

for path, title in graphs:
    if os.path.exists(path):
        img = mpimg.imread(path)
        plt.figure(figsize=(12, 7))
        plt.imshow(img)
        plt.title(title, fontsize=14)
        plt.axis('off')
        plt.tight_layout()
        plt.show()
        print(title + " shown!")
    else:
        print("Not found: " + path)