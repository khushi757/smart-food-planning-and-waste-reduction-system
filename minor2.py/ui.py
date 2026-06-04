
import customtkinter as ctk
from tkinter import messagebox

# Initialize CustomTkinter
ctk.set_appearance_mode("Light")  # Modes: "System", "Light", "Dark"
ctk.set_default_color_theme("blue")  # Themes: "blue", "green", "dark-blue"

# Dummy prediction functions (replace with your ML models)
def predict_heart(age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal):
    # Replace with your trained model prediction
    return "Heart Disease Detected!" if int(age) > 50 else "No Heart Disease"

def predict_diabetes(preg, glu, bp, skin, ins, bmi, dpf, age):
    # Replace with your trained model prediction
    return "Diabetes Detected!" if int(glu) > 120 else "No Diabetes"

# Create main window
app = ctk.CTk()
app.title("Disease Prediction System")
app.geometry("700x600")

# Create tabs
tabview = ctk.CTkTabview(app)
tabview.pack(expand=True, fill="both", padx=20, pady=20)
tabview.add("Heart Disease")
tabview.add("Diabetes")

# ---------------- Heart Disease Tab ----------------
heart_tab = tabview.tab("Heart Disease")

heart_entries = {}

heart_labels = [
    "Age", "Sex (1=Male, 0=Female)", "Chest Pain Type", "Resting BP",
    "Cholesterol", "Fasting BS", "Rest ECG", "Max Heart Rate",
    "Exercise Angina", "Oldpeak", "Slope", "Ca", "Thal"
]

for idx, label in enumerate(heart_labels):
    ctk.CTkLabel(heart_tab, text=label).grid(row=idx, column=0, pady=5, padx=5, sticky="w")
    entry = ctk.CTkEntry(heart_tab, width=150)
    entry.grid(row=idx, column=1, pady=5, padx=5)
    heart_entries[label] = entry

def heart_predict_action():
    try:
        values = [e.get() for e in heart_entries.values()]
        result = predict_heart(*values)
        messagebox.showinfo("Heart Prediction Result", result)
    except Exception as e:
        messagebox.showerror("Error", f"Invalid input! {str(e)}")

ctk.CTkButton(heart_tab, text="Predict", command=heart_predict_action, width=120, corner_radius=10).grid(row=len(heart_labels), column=0, columnspan=2, pady=20)

# ---------------- Diabetes Tab ----------------
diabetes_tab = tabview.tab("Diabetes")

diabetes_entries = {}

diabetes_labels = [
    "Pregnancies", "Glucose", "Blood Pressure", "Skin Thickness",
    "Insulin", "BMI", "Diabetes Pedigree Function", "Age"
]

for idx, label in enumerate(diabetes_labels):
    ctk.CTkLabel(diabetes_tab, text=label).grid(row=idx, column=0, pady=5, padx=5, sticky="w")
    entry = ctk.CTkEntry(diabetes_tab, width=150)
    entry.grid(row=idx, column=1, pady=5, padx=5)
    diabetes_entries[label] = entry

def diabetes_predict_action():
    try:
        values = [e.get() for e in diabetes_entries.values()]
        result = predict_diabetes(*values)
        messagebox.showinfo("Diabetes Prediction Result", result)
    except Exception as e:
        messagebox.showerror("Error", f"Invalid input! {str(e)}")

ctk.CTkButton(diabetes_tab, text="Predict", command=diabetes_predict_action, width=120, corner_radius=10).grid(row=len(diabetes_labels), column=0, columnspan=2, pady=20)

# Run the app
app.mainloop()

