import pandas as pd
from pymongo import MongoClient
import cv2
import os
import numpy as np

# ============================================================
# PATHS
# ============================================================
BASE_PATH = "C:\\Users\\areeb\\Documents\\Data Mining Project\\data\\Kvasir-SEG"
IMG_PATH  = os.path.join(BASE_PATH, "images")
MASK_PATH = os.path.join(BASE_PATH, "masks")

os.makedirs("../outputs", exist_ok=True)
os.makedirs("../outputs/graphs", exist_ok=True)
os.makedirs("../outputs/models", exist_ok=True)

# ============================================================
# STEP 1: MongoDB se data load karo
# ============================================================
print("="*55)
print("STEP 1: Loading image paths from MongoDB...")
print("="*55)

client = MongoClient("mongodb://localhost:27017/")
db = client["polyp_images_db"]
collection = db["images"]

docs = list(collection.find())
print("Total documents in MongoDB: " + str(len(docs)))

# ============================================================
# STEP 2: Images preprocess karo
# ============================================================
print("\nSTEP 2: Preprocessing images...")
print("="*55)

results = []
skipped = 0

for i, doc in enumerate(docs):
    img_path  = doc["image_path"]
    mask_path = doc["mask_path"]

    if not os.path.exists(img_path):
        skipped += 1
        continue
    if not os.path.exists(mask_path):
        skipped += 1
        continue

    img = cv2.imread(img_path)
    if img is None:
        skipped += 1
        continue

    mask = cv2.imread(mask_path, cv2.IMREAD_GRAYSCALE)
    if mask is None:
        skipped += 1
        continue

    mask_blur = cv2.GaussianBlur(mask, (5, 5), 0)

    _, thresh = cv2.threshold(
        mask_blur, 127, 255, cv2.THRESH_BINARY
    )

    white_pixels = cv2.countNonZero(thresh)
    total_pixels = thresh.shape[0] * thresh.shape[1]

    if total_pixels == 0:
        skipped += 1
        continue

    polyp_ratio = white_pixels / total_pixels

    contours, _ = cv2.findContours(
        thresh,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    perimeter    = 0
    contour_area = 0
    if contours:
        largest      = max(contours, key=cv2.contourArea)
        perimeter    = cv2.arcLength(largest, True)
        contour_area = cv2.contourArea(largest)

    results.append({
        "image_name"   : doc["image_name"],
        "split"        : doc["split"],
        "white_pixels" : white_pixels,
        "total_pixels" : total_pixels,
        "polyp_ratio"  : round(polyp_ratio, 4),
        "perimeter"    : round(perimeter, 2),
        "contour_area" : round(contour_area, 2),
        "img_height"   : thresh.shape[0],
        "img_width"    : thresh.shape[1]
    })

    if (i + 1) % 100 == 0:
        print("Processed " + str(i+1) + "/" + str(len(docs)) + " images...")

print("\nTotal processed : " + str(len(results)))
print("Skipped         : " + str(skipped))

# ============================================================
# STEP 3: Save features
# ============================================================
print("\nSTEP 3: Saving features...")
print("="*55)

df = pd.DataFrame(results)
df.to_csv('../data/polyp_features.csv', index=False)

print("Features saved: ../data/polyp_features.csv")
print("\nFeature Summary:")
print(df.describe())

print("\nPreprocessing complete!")
print("NEXT: Run 3_pixel_measurement.py")

client.close()