from pymongo import MongoClient
import os

# ---- Connect to MongoDB ----
client = MongoClient("mongodb://localhost:27017/")
db = client["polyp_images_db"]
collection = db["images"]

# ---- Apna Kvasir-SEG path yahan daalo ----
BASE_PATH = r"C:\Users\areeb\Documents\Data Mining Project\data\Kvasir-SEG"

IMG_PATH  = os.path.join(BASE_PATH, "images")
MASK_PATH = os.path.join(BASE_PATH, "masks")
TRAIN_TXT = os.path.join(BASE_PATH, "train.txt")
VAL_TXT   = os.path.join(BASE_PATH, "val.txt")

# ---- Collection clear karo pehle ----
collection.drop()
print("Collection cleared!")

# ---- Train images insert karo ----
documents = []

with open(TRAIN_TXT, 'r') as f:
    train_files = f.read().splitlines()

for fname in train_files:
    fname = fname.strip()
    if fname:
        doc = {
            "image_name" : fname,
            "image_path" : os.path.join(IMG_PATH, fname + ".jpg"),
            "mask_path"  : os.path.join(MASK_PATH, fname + ".jpg"),
            "split"      : "train",
            "label"      : "polyp"
        }
        documents.append(doc)

# ---- Val images insert karo ----
with open(VAL_TXT, 'r') as f:
    val_files = f.read().splitlines()

for fname in val_files:
    fname = fname.strip()
    if fname:
        doc = {
            "image_name" : fname,
            "image_path" : os.path.join(IMG_PATH, fname),
            "mask_path"  : os.path.join(MASK_PATH, fname),
            "split"      : "val",
            "label"      : "polyp"
        }
        documents.append(doc)

# ---- Insert all ----
result = collection.insert_many(documents)
print(f"Total inserted: {len(result.inserted_ids)} documents")

# ---- Verify ----
print(f"Train images: {collection.count_documents({'split':'train'})}")
print(f"Val images  : {collection.count_documents({'split':'val'})}")
print(f"\nSample document:")
print(collection.find_one())

client.close()
print("\nMongoDB setup complete!")