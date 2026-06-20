import os
import sys

def print_banner():
    print("\n" + "="*60)
    print("   COLORECTAL POLYP DATA MINING SYSTEM")
    print("   Structured + Unstructured Data Mining")
    print("   Database Mining Course Project")
    print("="*60)

def structured_menu():
    print("\n" + "-"*60)
    print("  MODEL 1: CRC Risk Prediction (Structured Data)")
    print("-"*60)
    print("  1. Train Decision Tree Model")
    print("  2. Show Graphs (Confusion Matrix, Decision Tree)")
    print("  3. Predict Risk for New Patient")
    print("  4. Back to Main Menu")
    print("-"*60)

def unstructured_menu():
    print("\n" + "-"*60)
    print("  MODEL 2: Polyp Image Analysis (Unstructured Data)")
    print("-"*60)
    print("  1. Process Images + Extract Features")
    print("  2. Run Clustering (Small/Medium/Large)")
    print("  3. Run Classification Model")
    print("  4. Show All Graphs")
    print("  5. Predict Single Image Size")
    print("  6. Back to Main Menu")
    print("-"*60)

def predict_new_patient():
    print("\n" + "-"*60)
    print("  PATIENT DATA INPUT")
    print("-"*60)

    try:
        age       = int(input("  Age (e.g. 55)                        : "))
        gender    = input("  Gender (Male/Female)                  : ").strip()
        bmi       = float(input("  BMI (e.g. 28.5)                      : "))
        lifestyle = input("  Lifestyle (Sedentary/Smoker/Active\n"
                          "            /Moderate Exercise)         : ").strip()
        family_h  = input("  Family History CRC (Yes/No)           : ").strip()
        pre_exist = input("  Pre-existing Condition\n"
                          "  (None/Diabetes/Obesity/Hypertension)  : ").strip()
        carbs     = float(input("  Carbohydrates g (e.g. 250)           : "))
        proteins  = float(input("  Proteins g (e.g. 80)                 : "))
        fats      = float(input("  Fats g (e.g. 60)                     : "))
        vit_a     = float(input("  Vitamin A IU (e.g. 5000)             : "))
        vit_c     = float(input("  Vitamin C mg (e.g. 75)               : "))
        iron      = float(input("  Iron mg (e.g. 12)                    : "))

    except ValueError:
        print("\n  ERROR: Invalid input!")
        return

    try:
        import pickle
        import numpy as np
        from sqlalchemy import create_engine
        import pandas as pd

        model_path = "outputs/models/decision_tree_model.pkl"
        if not os.path.exists(model_path):
            print("\n  Model not found! Run Train first.")
            return

        with open(model_path, 'rb') as f:
            model = pickle.load(f)

        gender_enc    = 1 if gender.lower() == 'male' else 0
        family_enc    = 1 if family_h.lower() == 'yes' else 0
        lifestyle_map = {
            'Sedentary':0, 'Smoker':1,
            'Active':2, 'Moderate Exercise':3
        }
        preexist_map  = {
            'Diabetes':0, 'Hypertension':1,
            'None':2, 'Obesity':3
        }
        lifestyle_enc = lifestyle_map.get(lifestyle, 0)
        preexist_enc  = preexist_map.get(pre_exist, 2)

        input_data = np.array([[
            age, bmi, gender_enc, lifestyle_enc,
            family_enc, preexist_enc,
            carbs, proteins, fats,
            vit_a, vit_c, iron
        ]])

        prediction  = model.predict(input_data)[0]
        probability = model.predict_proba(input_data)[0]

        print("\n" + "-"*60)
        print("  PREDICTION RESULT")
        print("-"*60)
        print("  Age            : " + str(age))
        print("  BMI            : " + str(bmi))
        print("  Lifestyle      : " + lifestyle)
        print("  Family History : " + family_h)
        print("-"*60)

        if prediction == 1:
            risk_pct   = round(probability[1] * 100, 1)
            risk_label = "HIGH RISK"
            print("  CRC Risk       : *** HIGH RISK ***")
            print("  Probability    : " + str(risk_pct) + "%")
            print("  Recommendation : Immediate colonoscopy advised")
        else:
            risk_pct   = round(probability[0] * 100, 1)
            risk_label = "LOW RISK"
            print("  CRC Risk       : LOW RISK")
            print("  Confidence     : " + str(risk_pct) + "%")
            print("  Recommendation : Regular screening recommended")
        print("-"*60)

        # ---- Save to PostgreSQL ----
        PASSWORD = "12345678"
        engine = create_engine(
            'postgresql://postgres:' + PASSWORD + '@localhost:5432/colorectal_db'
        )

        new_record = pd.DataFrame([{
            'Age'                    : age,
            'Gender'                 : gender,
            'BMI'                    : bmi,
            'Lifestyle'              : lifestyle,
            'Family_History_CRC'     : family_h,
            'Pre_existing_Conditions': pre_exist,
            'Carbohydrates'          : carbs,
            'Proteins'               : proteins,
            'Fats'                   : fats,
            'Vitamin_A'              : vit_a,
            'Vitamin_C'              : vit_c,
            'Iron'                   : iron,
            'CRC_Risk'               : int(prediction),
            'Risk_Label'             : risk_label,
            'Confidence_Pct'         : risk_pct
        }])

        new_record.to_sql(
            'new_predictions',
            engine,
            if_exists='append',
            index=False
        )
        print("  Data saved to PostgreSQL!")
        print("  Table: new_predictions")
        print("-"*60)

    except Exception as e:
        print("  Error: " + str(e))

def predict_single_image():
    print("\n" + "-"*60)
    print("  SINGLE IMAGE PREDICTION")
    print("-"*60)
    print("  Example:")
    print("  C:\\Users\\areeb\\Documents\\Data Mining Project\\data\\Kvasir-SEG\\images\\abc.jpg")
    print("-"*60)

    image_path = input("  Enter Original Image Path : ").strip()
    mask_path  = input("  Enter Mask Image Path     : ").strip()

    try:
        import cv2
        import numpy as np
        import pickle
        import matplotlib.pyplot as plt

        # ---- Check files ----
        if not os.path.exists(image_path):
            print("\n  ERROR: Image not found!")
            return
        if not os.path.exists(mask_path):
            print("\n  ERROR: Mask not found!")
            return

        print("\n  Processing...")

        # ---- Load ----
        img  = cv2.imread(image_path)
        mask = cv2.imread(mask_path, cv2.IMREAD_GRAYSCALE)

        # ---- Blur ----
        mask_blur = cv2.GaussianBlur(mask, (5, 5), 0)

        # ---- Threshold ----
        _, thresh = cv2.threshold(
            mask_blur, 127, 255, cv2.THRESH_BINARY
        )

        # ---- Pixel Count ----
        white_pixels = cv2.countNonZero(thresh)
        total_pixels = thresh.shape[0] * thresh.shape[1]
        polyp_ratio  = white_pixels / total_pixels

        # ---- Contour ----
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

        # ---- Predict ----
        features = np.array([[
            white_pixels,
            polyp_ratio,
            perimeter,
            contour_area
        ]])

        model_path = "outputs/models/image_classifier.pkl"
        if not os.path.exists(model_path):
            print("\n  Model not found! Run Classification first.")
            return

        with open(model_path, 'rb') as f:
            model = pickle.load(f)

        prediction  = model.predict(features)[0]
        probability = model.predict_proba(features)[0]

        size_names = {0: 'SMALL', 1: 'MEDIUM', 2: 'LARGE'}
        predicted_size = size_names[prediction]
        confidence     = round(max(probability) * 100, 1)

        # ---- Show Result ----
        print("\n" + "="*60)
        print("  POLYP ANALYSIS RESULT")
        print("="*60)
        print("  Image          : " + os.path.basename(image_path))
        print("  White Pixels   : " + str(white_pixels) + " px")
        print("  Total Pixels   : " + str(total_pixels) + " px")
        print("  Polyp Coverage : " + str(round(polyp_ratio*100, 2)) + "%")
        print("  Perimeter      : " + str(round(perimeter, 1)) + " px")
        print("  Contour Area   : " + str(round(contour_area, 1)) + " px2")
        print("-"*60)
        print("  Polyp Size     : *** " + predicted_size + " ***")
        print("  Confidence     : " + str(confidence) + "%")
        print("="*60)

        # ---- Show Graph ----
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
            "Polyp Area — " + predicted_size +
            "\n" + str(white_pixels) + " pixels"
        )
        axes[2].axis('off')

        plt.suptitle(
            "Polyp Size: " + predicted_size +
            "  |  Confidence: " + str(confidence) + "%",
            fontsize=14,
            fontweight='bold'
        )
        plt.tight_layout()
        plt.savefig("outputs/graphs/single_prediction.png", dpi=150)
        plt.show()
        print("  Graph saved: outputs/graphs/single_prediction.png")

    except Exception as e:
        print("  Error: " + str(e))

def main():
    print_banner()

    while True:
        print("\n  MAIN MENU")
        print("-"*60)
        print("  1.  Structured Model   - CRC Risk Prediction")
        print("  2.  Unstructured Model - Polyp Image Analysis")
        print("  3.  Exit")
        print("-"*60)
        choice = input("  Select option (1/2/3): ").strip()

        if choice == '1':
            while True:
                structured_menu()
                sub = input("  Select option (1-4): ").strip()
                if sub == '1':
                    os.chdir("structured_model")
                    os.system("python 2_preprocess.py")
                    os.system("python 3_decision_tree.py")
                    os.chdir("..")
                elif sub == '2':
                    os.chdir("structured_model")
                    os.system("python 4_graph.py")
                    os.chdir("..")
                elif sub == '3':
                    predict_new_patient()
                elif sub == '4':
                    break
                else:
                    print("  Invalid choice!")

        elif choice == '2':
            while True:
                unstructured_menu()
                sub = input("  Select option (1-6): ").strip()
                if sub == '1':
                    os.chdir("unstructured_model")
                    os.system("python 2_image_preprocessing.py")
                    os.system("python 3_pixel_measurement.py")
                    os.chdir("..")
                elif sub == '2':
                    os.chdir("unstructured_model")
                    os.system("python 4_clustering.py")
                    os.chdir("..")
                elif sub == '3':
                    os.chdir("unstructured_model")
                    os.system("python 5_classification.py")
                    os.chdir("..")
                elif sub == '4':
                    os.chdir("unstructured_model")
                    os.system("python 6_evaluate_visualize.py")
                    os.chdir("..")
                elif sub == '5':
                    predict_single_image()
                elif sub == '6':
                    break
                else:
                    print("  Invalid choice!")

        elif choice == '3':
            print("\n  Exiting... Goodbye!")
            print("="*60)
            sys.exit()
        else:
            print("\n  Invalid choice. Enter 1, 2, or 3.")

if __name__ == "__main__":
    main()