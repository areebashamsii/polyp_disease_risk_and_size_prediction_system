import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import os

# ============================================================
PASSWORD  = "12345678"
BASE_PATH = "C:\\Users\\areeb\\Documents\\Data Mining Project"
# ============================================================

# New Color Palette Integration
BG_MAIN     = "#A6D0E6"  # Cielo (Light Blue Canvas)
BG_CARD     = "#FFFFFF"  # Pure White Cards
BG_INPUT    = "#E2CFBC"  # Maple Pecan (Soft neutral field fill)
ACCENT      = "#2D84A1"  # Prominent Blue (Primary Brand Color)
ACCENT_SUB  = "#75ADC6"  # Moonstone Blue (Secondary Brand Structural)
DARK_NAV    = "#2D84A1"  # Dark Charcoal (Deep Contrast Headers)
DANGER      = "#B0453D"  # Glitzy Red (Alert / High Risk Status)
SUCCESS     = "#2D84A1"  # Using Prominent Blue for positive clean balance

TEXT_DARK   = "#222935"  # Charcoal text
TEXT_MID    = "#3A4750"  # Mid slate text
TEXT_LIGHT  = "#5A6E7F"  # Subdued details
TEXT_WHITE  = "#FFF2F2"  # Crisp white text

FONT_TITLE  = ("Georgia", 16, "bold")
FONT_HEAD   = ("Segoe UI", 12, "bold")
FONT_LABEL  = ("Segoe UI", 9, "bold")
FONT_INPUT  = ("Segoe UI", 10)
FONT_RESULT = ("Segoe UI", 13, "bold")
FONT_SMALL  = ("Segoe UI", 8)

class PolypApp:
    def __init__(self, root):
        self.root = root
        self.root.title("COLERECTAL POLYP RISK AND SIZE ANALYSIS")
        self.root.geometry("1200x720")
        self.root.configure(bg=BG_MAIN)
        self.root.resizable(True, True)
        self.build_ui()

    # ============================================================
    # MAIN UI FRAMEWORK (HORIZONTAL PLATFORM OVERHAUL)
    # ============================================================
    def build_ui(self):
        # Premium Deep Header
        header = tk.Frame(self.root, bg=DARK_NAV, pady=20)
        header.pack(fill="x")
        
        # Sleek Minimalist Icon Indicators
        tk.Label(header, text="  ", font=("Segoe UI", 14), bg=DARK_NAV, fg=BG_MAIN).pack(side="left", padx=(24, 0))
        tk.Label(header,
                 text="COLERECTAL POLYP RISK AND SIZE ANALYSIS",
                 font=FONT_TITLE, bg=DARK_NAV, fg=BG_CARD).pack(side="left")
        
        tk.Label(header,
                 text="",
                 font=FONT_SMALL, bg=DARK_NAV, fg=BG_MAIN).pack(side="right", padx=24)

        # Contrast Border Split Line
        tk.Frame(self.root, bg=ACCENT, height=3).pack(fill="x")

        # Custom Styled Minimal Notebook System
        self.style = ttk.Style()
        self.style.theme_use("default")
        self.style.configure("TNotebook", background=BG_MAIN, borderwidth=0)
        self.style.configure("TNotebook.Tab",
                        background=ACCENT, foreground=TEXT_WHITE,
                        font=("Segoe UI", 10, "bold"),
                        padding=[30, 8], borderwidth=0)
        self.style.map("TNotebook.Tab",
                  background=[("selected", BG_CARD)],
                  foreground=[("selected", ACCENT)])

        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill="both", expand=True, padx=24, pady=16)

        self.tab1 = tk.Frame(self.notebook, bg=BG_MAIN)
        self.notebook.add(self.tab1, text=" Polyp Risk Prediction ")

        self.tab2 = tk.Frame(self.notebook, bg=BG_MAIN)
        self.notebook.add(self.tab2, text="   Polyp Size C  ")

        self.build_structured_tab()
        self.build_unstructured_tab()

        # Operational Footer Status System
        self.status_var = tk.StringVar(value="System Infrastructure Live")
        bar = tk.Frame(self.root, bg=DARK_NAV, pady=8)
        bar.pack(fill="x", side="bottom")
        tk.Label(bar, textvariable=self.status_var,
                 font=FONT_SMALL, bg=DARK_NAV, fg=BG_MAIN).pack(side="left", padx=20)
        tk.Label(bar, text="",
                 font=FONT_SMALL, bg=DARK_NAV, fg=BG_MAIN).pack(side="right", padx=20)

    # ============================================================
    # TAB 1 — STRUCTURED (HORIZONTAL COMPACT DASHBOARD)
    # ============================================================
    def build_structured_tab(self):
        main = tk.Frame(self.tab1, bg=BG_MAIN)
        main.pack(fill="both", expand=True, padx=10, pady=10)

        main.grid_columnconfigure(0, weight=1, uniform="group1")
        main.grid_columnconfigure(1, weight=1, uniform="group1")
        main.grid_rowconfigure(0, weight=1)

        # LEFT DISPLAY - Analytics Engine Status Panel
        left_wrap = tk.Frame(main, bg=BG_MAIN)
        left_wrap.grid(row=0, column=0, sticky="nsew", padx=(0, 12))

        tk.Label(left_wrap, text="",
                 font=FONT_HEAD, bg=BG_MAIN, fg=DARK_NAV).pack(anchor="w", pady=(0, 8))

        left_card = tk.Frame(left_wrap, bg=BG_CARD, highlightthickness=0, relief="flat")
        left_card.pack(fill="both", expand=True)

        res = tk.Frame(left_card, bg=BG_CARD)
        res.pack(fill="both", expand=True, padx=24, pady=20)

        self.risk_label = tk.Label(res, text="---",
                                   font=("Segoe UI", 36, "bold"),
                                   bg=BG_CARD, fg=TEXT_LIGHT)
        self.risk_label.pack(pady=(10, 2))

        self.prob_label = tk.Label(res,
                                   text="Awaiting configuration data strings.",
                                   font=FONT_RESULT, bg=BG_CARD, fg=TEXT_LIGHT, justify="center")
        self.prob_label.pack(pady=4)

        self.rec_label = tk.Label(res, text="",
                                  font=FONT_LABEL, bg=BG_CARD, fg=TEXT_MID,
                                  wraplength=450, justify="center")
        self.rec_label.pack(pady=6)

        tk.Frame(res, bg=BG_MAIN, height=2).pack(fill="x", pady=12)
        tk.Label(res, text="STATISTICS",
                 font=("Segoe UI", 9, "bold"),
                 bg=BG_CARD, fg=ACCENT).pack(anchor="w", pady=(0, 6))

        stats_f = tk.Frame(res, bg=BG_CARD)
        stats_f.pack(fill="x", pady=4)
        for i, (k, v) in enumerate([
            ("Model Accuracy", "85.25%"),
            ("Cross Val Core", "86.09%"),
            ("ML Logic Class", "Decision Tree"),
            ("Registry Scope", "1599 records")
        ]):
            cell = tk.Frame(stats_f, bg=BG_MAIN, highlightthickness=0)
            cell.grid(row=i//2, column=i%2, padx=6, pady=5, sticky="ew")
            stats_f.grid_columnconfigure(i%2, weight=1)
            tk.Label(cell, text=k, font=FONT_SMALL,
                     bg=BG_MAIN, fg=TEXT_MID).pack(pady=(6, 2))
            tk.Label(cell, text=v, font=("Segoe UI", 10, "bold"),
                     bg=BG_MAIN, fg=DARK_NAV).pack(pady=(0, 6))

        # RIGHT DISPLAY - Inputs Registration Grid
        right_wrap = tk.Frame(main, bg=BG_MAIN)
        right_wrap.grid(row=0, column=1, sticky="nsew", padx=(12, 0))

        tk.Label(right_wrap, text="Patient Data Entry ",
                 font=FONT_HEAD, bg=BG_MAIN, fg=DARK_NAV).pack(anchor="w", pady=(0, 8))

        right_card = tk.Frame(right_wrap, bg=BG_CARD, highlightthickness=0, relief="flat")
        right_card.pack(fill="both", expand=True)

        form_canvas = tk.Canvas(right_card, bg=BG_CARD, bd=0, highlightthickness=0)
        scrollbar = ttk.Scrollbar(right_card, orient="vertical", command=form_canvas.yview)
        form = tk.Frame(form_canvas, bg=BG_CARD)

        form.bind("<Configure>", lambda e: form_canvas.configure(scrollregion=form_canvas.bbox("all")))
        form_canvas.create_window((0, 0), window=form, anchor="nw", width=500)
        form_canvas.configure(yscrollcommand=scrollbar.set)

        scrollbar.pack(side="right", fill="y")
        form_canvas.pack(side="left", fill="both", expand=True, padx=20, pady=16)

        fields = [
            ("Age",               "e.g. 55"),
            ("BMI",               "e.g. 28.5"),
            ("Gender",            ["Male", "Female"]),
            ("Lifestyle",         ["Sedentary", "Smoker", "Active", "Moderate Exercise"]),
            ("Family History",    ["Yes", "No"]),
            ("Pre-existing",      ["None", "Diabetes", "Obesity", "Hypotension"]),
            ("Carbohydrates (g)", "e.g. 250"),
            ("Proteins (g)",      "e.g. 80"),
            ("Fats (g)",          "e.g. 60"),
            ("Vitamin A (IU)",    "e.g. 5000"),
            ("Vitamin C (mg)",    "e.g. 75"),
            ("Iron (mg)",         "e.g. 12"),
        ]

        self.entries = {}
        self.style.configure("Modern.TCombobox", fieldbackground=BG_INPUT, background=BG_CARD, bordercolor=ACCENT_SUB)

        for label, item in fields:
            row = tk.Frame(form, bg=BG_CARD)
            row.pack(fill="x", pady=5)
            tk.Label(row, text=label, font=FONT_LABEL,
                     bg=BG_CARD, fg=TEXT_MID,
                     width=18, anchor="w").pack(side="left")
            
            if isinstance(item, list):
                entry = ttk.Combobox(row, values=item, font=FONT_INPUT, state="readonly", style="Modern.TCombobox")
                entry.set(item[0])
                entry.pack(side="left", fill="x", expand=True)
            else:
                entry = tk.Entry(row, font=FONT_INPUT,
                                 bg=BG_INPUT, fg=TEXT_DARK,
                                 insertbackground=ACCENT,
                                 relief="flat", bd=0,
                                 highlightthickness=1,
                                 highlightbackground=ACCENT_SUB,
                                 highlightcolor=ACCENT)
                entry.insert(0, item)
                entry.bind("<FocusIn>", lambda e, en=entry, h=item: self.clear_hint(e, en, h))
                entry.bind("<FocusOut>", lambda e, en=entry, h=item: self.restore_hint(e, en, h))
                entry.pack(side="left", fill="x", expand=True, ipady=5, padx=1)
                
            self.entries[label] = entry

        tk.Button(right_wrap,
                  text="Analyze Patient Risk",
                  font=("Segoe UI", 11, "bold"),
                  bg=ACCENT, fg=TEXT_WHITE,
                  relief="flat", bd=0,
                  cursor="hand2",
                  activebackground=DARK_NAV,
                  activeforeground=BG_CARD,
                  command=self.predict_patient,
                  pady=14).pack(fill="x", pady=(12, 0))

    # ============================================================
    # TAB 2 — UNSTRUCTURED (HORIZONTAL PARALLEL IMAGE MATRIX)
    # ============================================================
    def build_unstructured_tab(self):
        main = tk.Frame(self.tab2, bg=BG_MAIN)
        main.pack(fill="both", expand=True, padx=10, pady=10)

        main.grid_columnconfigure(0, weight=1, uniform="group2")
        main.grid_columnconfigure(1, weight=1, uniform="group2")
        main.grid_rowconfigure(0, weight=1)

        # LEFT DISPLAY - Spatial Segmentation Data Readouts
        left_wrap = tk.Frame(main, bg=BG_MAIN)
        left_wrap.grid(row=0, column=0, sticky="nsew", padx=(0, 12))

        tk.Label(left_wrap, text="Analytics ",
                 font=FONT_HEAD, bg=BG_MAIN, fg=DARK_NAV).pack(anchor="w", pady=(0, 8))

        left_card = tk.Frame(left_wrap, bg=BG_CARD, highlightthickness=0, relief="flat")
        left_card.pack(fill="both", expand=True)

        res = tk.Frame(left_card, bg=BG_CARD)
        res.pack(fill="both", expand=True, padx=24, pady=16)

        self.size_label = tk.Label(res, text="---",
                                   font=("Segoe UI", 40, "bold"),
                                   bg=BG_CARD, fg=TEXT_LIGHT)
        self.size_label.pack(pady=(10, 2))

        self.conf_label = tk.Label(res,
                                   text="Add paths to initialize mapping configurations",
                                   font=FONT_RESULT, bg=BG_CARD, fg=TEXT_LIGHT, justify="center")
        self.conf_label.pack(pady=4)

        tk.Frame(res, bg=BG_MAIN, height=2).pack(fill="x", pady=10)
        tk.Label(res, text="METRICS",
                 font=("Segoe UI", 9, "bold"),
                 bg=BG_CARD, fg=ACCENT).pack(anchor="w", pady=(0, 6))

        mf = tk.Frame(res, bg=BG_CARD)
        mf.pack(fill="x", pady=2)
        self.metric_vars = {}
        for i, (label, key) in enumerate([
            ("Target Pixels",   "white_px"),
            ("Matrix Array",    "total_px"),
            ("Relative Spatial","coverage"),
            ("Perimeter Spec",  "perimeter"),
            ("Contour Mapping", "contour"),
            ("Confidence Ratio","conf")
        ]):
            cell = tk.Frame(mf, bg=BG_MAIN, highlightthickness=0)
            cell.grid(row=i//2, column=i%2, padx=4, pady=4, sticky="ew")
            mf.grid_columnconfigure(i%2, weight=1)
            tk.Label(cell, text=label, font=FONT_SMALL,
                     bg=BG_MAIN, fg=TEXT_MID).pack(pady=(6, 2))
            var = tk.StringVar(value="---")
            self.metric_vars[key] = var
            tk.Label(cell, textvariable=var,
                     font=("Segoe UI", 9, "bold"),
                     bg=BG_MAIN, fg=DARK_NAV).pack(pady=(0, 6))

        tk.Frame(res, bg=ACCENT_SUB, height=1).pack(fill="x", pady=10)
        sf = tk.Frame(res, bg=BG_CARD)
        sf.pack(fill="x")
        for i, (k, v) in enumerate([
            ("Core Framework", "97.73%"),
            ("Cross Testing",  "96.82%"),
            ("Pipeline Node",  "K-Means K=3"),
            ("Scale Output",   "S / M / L")
        ]):
            cell = tk.Frame(sf, bg=BG_MAIN, highlightthickness=0)
            cell.grid(row=i//2, column=i%2, padx=4, pady=4, sticky="ew")
            sf.grid_columnconfigure(i%2, weight=1)
            tk.Label(cell, text=k, font=FONT_SMALL,
                     bg=BG_MAIN, fg=TEXT_MID).pack(pady=(6, 2))
            tk.Label(cell, text=v, font=("Segoe UI", 9, "bold"),
                     bg=BG_MAIN, fg=DARK_NAV).pack(pady=(0, 6))

        # RIGHT DISPLAY - Vision Targeting Core Settings
        right_wrap = tk.Frame(main, bg=BG_MAIN)
        right_wrap.grid(row=0, column=1, sticky="nsew", padx=(12, 0))

        tk.Label(right_wrap, text="Source ",
                 font=FONT_HEAD, bg=BG_MAIN, fg=DARK_NAV).pack(anchor="w", pady=(0, 8))

        right_card = tk.Frame(right_wrap, bg=BG_CARD, highlightthickness=0, relief="flat")
        right_card.pack(fill="both", expand=True)

        inp = tk.Frame(right_card, bg=BG_CARD)
        inp.pack(fill="both", expand=True, padx=24, pady=20)

        # Original View Selector Row
        tk.Label(inp, text="Original Image Path",
                 font=FONT_LABEL, bg=BG_CARD, fg=TEXT_DARK).pack(anchor="w", pady=(8, 4))

        orig_row = tk.Frame(inp, bg=BG_CARD)
        orig_row.pack(fill="x", pady=(0, 2))
        self.image_path_var = tk.StringVar()
        tk.Entry(orig_row, textvariable=self.image_path_var,
                 font=FONT_INPUT, bg=BG_INPUT, fg=TEXT_DARK,
                 insertbackground=ACCENT, relief="flat", bd=0,
                 highlightthickness=1,
                 highlightbackground=ACCENT_SUB,
                 highlightcolor=ACCENT).pack(
                     side="left", fill="x", expand=True, ipady=6)
        tk.Button(orig_row, text="Browse System",
                  font=FONT_SMALL, bg=ACCENT, fg=TEXT_WHITE,
                  relief="flat", bd=0, cursor="hand2",
                  activebackground=DARK_NAV, activeforeground=BG_CARD,
                  command=self.browse_image,
                  padx=14).pack(side="right", padx=(10, 0), ipady=5)

        tk.Label(inp, text="Required structure target: ...\\Kvasir-SEG\\images\\filename.jpg",
                 font=FONT_SMALL, bg=BG_CARD,
                 fg=TEXT_LIGHT).pack(anchor="w", pady=(4, 16))

        # Mask Mapping Selector Row
        tk.Label(inp, text="Mask Image Path",
                 font=FONT_LABEL, bg=BG_CARD, fg=TEXT_DARK).pack(anchor="w", pady=(8, 4))

        mask_row = tk.Frame(inp, bg=BG_CARD)
        mask_row.pack(fill="x", pady=(0, 2))
        self.mask_path_var = tk.StringVar()
        tk.Entry(mask_row, textvariable=self.mask_path_var,
                 font=FONT_INPUT, bg=BG_INPUT, fg=TEXT_DARK,
                 insertbackground=ACCENT, relief="flat", bd=0,
                 highlightthickness=1,
                 highlightbackground=ACCENT_SUB,
                 highlightcolor=ACCENT).pack(
                     side="left", fill="x", expand=True, ipady=6)
        tk.Button(mask_row, text="Browse System",
                  font=FONT_SMALL, bg=ACCENT, fg=TEXT_WHITE,
                  relief="flat", bd=0, cursor="hand2",
                  activebackground=DARK_NAV, activeforeground=BG_CARD,
                  command=self.browse_mask,
                  padx=14).pack(side="right", padx=(10, 0), ipady=5)

        tk.Label(inp, text="Required structure target: ...\\Kvasir-SEG\\masks\\filename.jpg",
                 font=FONT_SMALL, bg=BG_CARD,
                 fg=TEXT_LIGHT).pack(anchor="w", pady=(4, 8))

        tk.Button(right_wrap,
                  text="ANALYZE POLYP SIZE",
                  font=("Segoe UI", 11, "bold"),
                  bg=ACCENT, fg=TEXT_WHITE,
                  relief="flat", bd=0,
                  cursor="hand2",
                  activebackground=DARK_NAV,
                  activeforeground=BG_CARD,
                  command=self.predict_image,
                  pady=12).pack(fill="x", pady=(12, 0))

    # ============================================================
    # COMPATIBILITY LOGIC HELPERS
    # ============================================================
    def clear_hint(self, event, entry, hint):
        if entry.get() == hint:
            entry.delete(0, tk.END)
            entry.config(fg=TEXT_DARK)

    def restore_hint(self, event, entry, hint):
        if entry.get() == "":
            entry.insert(0, hint)
            entry.config(fg=TEXT_LIGHT)

    def browse_mask(self):
        path = filedialog.askopenfilename(
            title="Select Mask Image",
            filetypes=[("Image files", "*.jpg *.jpeg *.png")]
        )
        if path:
            self.mask_path_var.set(path)

    def browse_image(self):
        path = filedialog.askopenfilename(
            title="Select Original Image",
            filetypes=[("Image files", "*.jpg *.jpeg *.png")]
        )
        if path:
            self.image_path_var.set(path)

    def set_status(self, msg):
        self.status_var.set(msg)
        self.root.update()

    # ============================================================
    # ALGORITHM PROCESSING PIPELINE - MODEL 1
    # ============================================================
    def predict_patient(self):
        self.set_status("Processing patient data...")
        try:
            hints = {
                "Age"              : "e.g. 55",
                "BMI"              : "e.g. 28.5",
                "Carbohydrates (g)": "e.g. 250",
                "Proteins (g)"     : "e.g. 80",
                "Fats (g)"         : "e.g. 60",
                "Vitamin A (IU)"   : "e.g. 5000",
                "Vitamin C (mg)"   : "e.g. 75",
                "Iron (mg)"        : "e.g. 12",
            }
            vals = {}
            for k, entry in self.entries.items():
                v = entry.get().strip()
                if k in hints and (v == hints.get(k, "") or v == ""):
                    messagebox.showerror("Error", k + " is required!")
                    return
                vals[k] = v

            age       = int(vals["Age"])
            bmi       = float(vals["BMI"])
            gender    = vals["Gender"]
            lifestyle = vals["Lifestyle"]
            family_h  = vals["Family History"]
            pre_exist = vals["Pre-existing"]
            carbs     = float(vals["Carbohydrates (g)"])
            proteins  = float(vals["Proteins (g)"])
            fats      = float(vals["Fats (g)"])
            vit_a     = float(vals["Vitamin A (IU)"])
            vit_c     = float(vals["Vitamin C (mg)"])
            iron      = float(vals["Iron (mg)"])

            import pickle
            import numpy as np

            model_path = os.path.join(
                BASE_PATH, "outputs", "models", "decision_tree_model.pkl"
            )
            if not os.path.exists(model_path):
                messagebox.showerror(
                    "Model Not Found",
                    "decision_tree_model.pkl not found!\n" +
                    "Run 3_decision_tree.py first!\n\n" +
                    "Path: " + model_path
                )
                return

            with open(model_path, 'rb') as f:
                model = pickle.load(f)

            gender_enc    = 1 if gender.lower() == 'male' else 0
            family_enc    = 1 if family_h.lower() == 'yes' else 0
            lifestyle_map = {
                'Sedentary':0,'Smoker':1,
                'Active':2,'Moderate Exercise':3
            }
            preexist_map  = {
                'Diabetes':0,'Hypertension':1,
                'None':2,'Obesity':3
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

            if prediction == 1:
                risk_pct   = round(probability[1] * 100, 1)
                risk_label = "HIGH RISK"
                self.risk_label.config(text="HIGH RISK", fg=DANGER)
                self.prob_label.config(
                    text="Probability Vector: " + str(risk_pct) + "%", fg=DANGER)
                self.rec_label.config(
                    text="Immediate clinical colonoscopy advised.\nRefer to gastrointestinal specialist tracking.",
                    fg=DANGER)
            else:
                risk_pct   = round(probability[0] * 100, 1)
                risk_label = "LOW RISK"
                self.risk_label.config(text="LOW RISK", fg=SUCCESS)
                self.prob_label.config(
                    text="Confidence Engine: " + str(risk_pct) + "%", fg=SUCCESS)
                self.rec_label.config(
                    text="Regular longitudinal screening tracking.\nMaintain base healthcare routine.",
                    fg=SUCCESS)

            self.set_status("Prediction complete! Result: " + risk_label)

            # PostgreSQL Synced Engine
            try:
                import pandas as pd
                from sqlalchemy import create_engine
                engine = create_engine(
                    'postgresql://postgres:' + PASSWORD +
                    '@localhost:5432/colorectal_db'
                )
                pd.DataFrame([{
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
                }]).to_sql('new_predictions', engine,
                           if_exists='append', index=False)
                self.set_status(
                    "Telemetry saved safely to PostgreSQL database registry."
                )
            except Exception as db_err:
                self.set_status(
                    "Prediction compiled. External database pipeline down: " + str(db_err)
                )

        except ValueError as ve:
            messagebox.showerror("Input Error",
                "Please enter valid numbers!\n" + str(ve))
            self.set_status("Input parsing error configuration!")
        except Exception as e:
            messagebox.showerror("Error", str(e))
            self.set_status("Error context execution: " + str(e))

    # ============================================================
    # SEGMENTATION PROCESSING PIPELINE - MODEL 2
    # ============================================================
    def predict_image(self):
        mask_path  = self.mask_path_var.get().strip()
        image_path = self.image_path_var.get().strip()

        if not mask_path:
            messagebox.showerror("Error", "Please select mask image!")
            return
        if not os.path.exists(mask_path):
            messagebox.showerror("Error",
                "Mask image registry not located!\n" + mask_path)
            return

        self.set_status("Analyzing computer vision arrays...")
        try:
            import cv2
            import numpy as np
            import pickle

            mask      = cv2.imread(mask_path, cv2.IMREAD_GRAYSCALE)
            mask_blur = cv2.GaussianBlur(mask, (5, 5), 0)
            _, thresh = cv2.threshold(
                mask_blur, 127, 255, cv2.THRESH_BINARY
            )

            white_pixels = cv2.countNonZero(thresh)
            total_pixels = thresh.shape[0] * thresh.shape[1]
            polyp_ratio  = white_pixels / total_pixels

            contours, _ = cv2.findContours(
                thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
            )
            perimeter = contour_area = 0
            if contours:
                largest      = max(contours, key=cv2.contourArea)
                perimeter    = cv2.arcLength(largest, True)
                contour_area = cv2.contourArea(largest)

            features = np.array([[
                white_pixels, polyp_ratio,
                perimeter, contour_area
            ]])

            model_path = os.path.join(
                BASE_PATH, "outputs", "models", "image_classifier.pkl"
            )
            if not os.path.exists(model_path):
                messagebox.showerror(
                    "Model Not Found",
                    "image_classifier.pkl logic missing!\nRun pipeline 5_classification.py first!"
                )
                return

            with open(model_path, 'rb') as f:
                model = pickle.load(f)

            prediction  = model.predict(features)[0]
            probability = model.predict_proba(features)[0]

            size_names  = {0: 'SMALL', 1: 'MEDIUM', 2: 'LARGE'}
            size_colors = {0: ACCENT_SUB, 1: ACCENT, 2: DANGER}
            predicted_size = size_names[prediction]
            confidence     = round(max(probability) * 100, 1)

            self.size_label.config(
                text=predicted_size, fg=size_colors[prediction])
            self.conf_label.config(
                text="Confidence Rating: " + str(confidence) + "%",
                fg=size_colors[prediction])

            self.metric_vars["white_px"].set(str(white_pixels) + " px")
            self.metric_vars["total_px"].set(str(total_pixels) + " px")
            self.metric_vars["coverage"].set(
                str(round(polyp_ratio*100, 2)) + "%")
            self.metric_vars["perimeter"].set(
                str(round(perimeter, 1)) + " px")
            self.metric_vars["contour"].set(
                str(round(contour_area, 1)) + " px²")
            self.metric_vars["conf"].set(str(confidence) + "%")

            self.set_status("Vision processing complete! Matrix output: " + predicted_size)

            # Matplotlib Styled Display Update
            import matplotlib.pyplot as plt

            if image_path and os.path.exists(image_path):
                img_path = image_path
            else:
                img_path = mask_path.replace("\\masks\\", "\\images\\")

            if os.path.exists(img_path):
                img      = cv2.imread(img_path)
                original = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

                fig, axes = plt.subplots(1, 3, figsize=(14, 5))
                fig.patch.set_facecolor(BG_MAIN)
                for ax in axes:
                    ax.set_facecolor(BG_INPUT)

                axes[0].imshow(original)
                axes[0].set_title("Biomedical Scan View",
                                   color=DARK_NAV, fontsize=11, fontweight='bold')
                axes[0].axis('off')

                axes[1].imshow(mask, cmap='gray')
                axes[1].set_title("Ground Truth Mask",
                                   color=DARK_NAV, fontsize=11, fontweight='bold')
                axes[1].axis('off')

                axes[2].imshow(thresh, cmap='gray')
                axes[2].set_title(
                    "Segment Target: " + predicted_size,
                    color=ACCENT, fontsize=11, fontweight='bold')
                axes[2].axis('off')

                plt.suptitle(
                    "Classification Scale: " + predicted_size +
                    "  |  Relative Coverage: " +
                    str(round(polyp_ratio*100, 2)) +
                    "%  |  System Confidence: " + str(confidence) + "%",
                    color=DARK_NAV, fontsize=13, fontweight='bold')
                plt.tight_layout()
                out = os.path.join(
                    BASE_PATH, "outputs", "graphs", "ui_prediction.png"
                )
                plt.savefig(out, dpi=150, facecolor=BG_MAIN)
                plt.show()

        except Exception as e:
            messagebox.showerror("Error", str(e))
            self.set_status("Vision thread broken: " + str(e))

# ============================================================
# INITIALIZE & RUN
# ============================================================
if __name__ == "__main__":
    root = tk.Tk()
    app  = PolypApp(root)
    root.mainloop()