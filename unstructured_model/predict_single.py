import cv2
import numpy as np
import pickle
import os

def predict_polyp_size(image_path, mask_path):

    print("="*55)
    print("POLYP SIZE PREDICTION")
    print("="*55)

    # ---- Check files ----
    if not os.path.exists(image_path):
        print("ERROR: Image not found: " + image_path)
        return
    if not os.path.exists(mask_path):
        print("ERROR: Mask not found: " + mask_path)
        return

    # ---- Step 1: Load images ----
    print("Step 1: Loading images...")
    img  = cv2.imread(image_path)
    mask = cv2.imread(mask_path, cv2.IMREAD_GRAYSCALE)
    print("Images loaded!")

    # ---- Step 2: Noise removal ----
    print("Step 2: Removing noise...")
    mask_blur = cv2.GaussianBlur(mask, (5, 5), 0)

    # ---- Step 3: Threshold ----
    print("Step 3: Thresholding...")
    _, thresh = cv2.threshold(
        mask_blur, 127, 255, cv2.THRESH_BINARY
    )

    # ---- Step 4: White pixels count ----
    print("Step 4: Counting white pixels...")
    white_pixels = cv2.countNonZero(thresh)
    total_pixels = thresh.shape[0] * thresh.shape[1]
    polyp_ratio  = white_pixels / total_pixels

    # ---- Step 5: Contour ----
    print("Step 5: Finding contour...")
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

    # ---- Step 6: Predict ----
    print("Step 6: Predicting size...")
    features = np.array([[
        white_pixels,
        polyp_ratio,
        perimeter,
        contour_area
    ]])

    model_path = "../outputs/models/image_classifier.pkl"
    if not os.path.exists(model_path):
        print("ERROR: Model not found! Run 5_classification.py first.")
        return

    with open(model_path, 'rb') as f:
        model = pickle.load(f)

    prediction = model.predict(features)[0]
    probability = model.predict_proba(features)[0]

    size_names = {0: 'SMALL', 1: 'MEDIUM', 2: 'LARGE'}
    predicted_size = size_names[prediction]
    confidence = round(max(probability) * 100, 1)

    # ---- Step 7: Show Result ----
    print("\n" + "="*55)
    print("RESULT")
    print("="*55)
    print("Image          : " + os.path.basename(image_path))
    print("White Pixels   : " + str(white_pixels) + " px")
    print("Total Pixels   : " + str(total_pixels) + " px")
    print("Polyp Coverage : " + str(round(polyp_ratio*100, 2)) + "%")
    print("Perimeter      : " + str(round(perimeter, 1)) + " px")
    print("Contour Area   : " + str(round(contour_area, 1)) + " px2")
    print("-"*55)
    print("Polyp Size     : *** " + predicted_size + " ***")
    print("Confidence     : " + str(confidence) + "%")
    print("="*55)

    # ---- Step 8: Show Image ----
    import matplotlib.pyplot as plt

    original = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    fig, axes = plt.subplots(1, 3, figsize=(15, 5))

    axes[0].imshow(original)
    axes[0].set_title("Original Image")
    axes[0].axis('off')

    axes[1].imshow(mask, cmap='gray')
    axes[1].set_title("Mask Image")
    axes[1].axis('off')

    axes[2].imshow(thresh, cmap='gray')
    axes[2].set_title(
        "Polyp Area\n" + predicted_size +
        " — " + str(white_pixels) + " px"
    )
    axes[2].axis('off')

    plt.suptitle(
        "Polyp Analysis: " + predicted_size +
        " (" + str(confidence) + "% confidence)",
        fontsize=14,
        fontweight='bold'
    )
    plt.tight_layout()
    plt.savefig("../outputs/graphs/single_prediction.png", dpi=150)
    plt.show()
    print("Graph saved: outputs/graphs/single_prediction.png")

# ============================================================
# APNA PATH YAHAN DAALO
# ============================================================
mask_path  = input("  Enter Mask Image Path : ").strip()
image_path = mask_path.replace("\\masks\\", "\\images\\")
print("  Original Image auto-detected: " + os.path.basename(image_path))
# ============================================================

predict_polyp_size(IMAGE_PATH, MASK_PATH)