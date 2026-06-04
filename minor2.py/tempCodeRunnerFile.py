import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier       # ← NEW
from sklearn.metrics import accuracy_score

print("\n==============================")
print("     DISEASE PREDICTION SYSTEM")
print("==============================\n")

# ------------------------------------------------------
# PART 1: HEART DISEASE PREDICTION MODEL
# ------------------------------------------------------

print("Loading Heart Disease Dataset...")
heart_df = pd.read_csv(r"C:\Users\91740\Downloads\archive (2).zip")
print("Heart Dataset Loaded Successfully!\n")

# Features & Target
X_heart = heart_df.drop("target", axis=1)
y_heart = heart_df["target"]

# Split
Xh_train, Xh_test, yh_train, yh_test = train_test_split(
    X_heart, y_heart, test_size=0.2, random_state=42
)

# Scaling
heart_scaler = StandardScaler()
Xh_train = heart_scaler.fit_transform(Xh_train)
Xh_test = heart_scaler.transform(Xh_test)

# Model (Random Forest)
heart_model = RandomForestClassifier()        # ← CHANGED
heart_model.fit(Xh_train, yh_train)

# Accuracy
heart_pred = heart_model.predict(Xh_test)
print(f"Heart Disease Model Accuracy: {accuracy_score(yh_test, heart_pred)*100:.2f}%\n")


# ------------------------------------------------------
# PART 2: DIABETES PREDICTION MODEL
# ------------------------------------------------------

print("Loading Diabetes Dataset...")
diabetes_df = pd.read_csv(r"C:\Users\91740\Downloads\archive (1).zip")
print("Diabetes Dataset Loaded Successfully!\n")

# Features & Target
X_diab = diabetes_df.drop("Outcome", axis=1)
y_diab = diabetes_df["Outcome"]

# Split
Xd_train, Xd_test, yd_train, yd_test = train_test_split(
    X_diab, y_diab, test_size=0.2, random_state=42
)

# Scaling
diab_scaler = StandardScaler()
Xd_train = diab_scaler.fit_transform(Xd_train)
Xd_test = diab_scaler.transform(Xd_test)

# Model (Random Forest)
diab_model = RandomForestClassifier()        # ← CHANGED
diab_model.fit(Xd_train, yd_train)

# Accuracy
diab_pred = diab_model.predict(Xd_test)
print(f"Diabetes Model Accuracy: {accuracy_score(yd_test, diab_pred)*100:.2f}%\n")


# ------------------------------------------------------
# USER INPUT SECTION
# ------------------------------------------------------

print("\n===================================")
print("    USER INPUT BASED PREDICTIONS")
print("===================================\n")

# HEART USER INPUT
print("\nEnter values for HEART disease prediction:")
age = int(input("Age: "))
sex = int(input("Sex (1=Male, 0=Female): "))
cp = int(input("Chest Pain Type (0-3): "))
trestbps = int(input("Resting Blood Pressure: "))
chol = int(input("Cholesterol Level: "))
fbs = int(input("Fasting Blood Sugar > 120 mg/dl (1/0): "))
restecg = int(input("Resting ECG Results (0-2): "))
thalach = int(input("Maximum Heart Rate: "))
exang = int(input("Exercise Induced Angina (1=yes, 0=no): "))
oldpeak = float(input("Oldpeak: "))
slope = int(input("Slope (0-2): "))
ca = int(input("Major Vessels (0-3): "))
thal = int(input("Thal (1-3): "))

heart_input = [[age, sex, cp, trestbps, chol, fbs, restecg, thalach,
                exang, oldpeak, slope, ca, thal]]

heart_input = heart_scaler.transform(heart_input)
heart_result = heart_model.predict(heart_input)[0]


# DIABETES USER INPUT
print("\nEnter values for DIABETES prediction:")
preg = int(input("Pregnancies: "))
glu = int(input("Glucose: "))
bp = int(input("Blood Pressure: "))
skin = int(input("Skin Thickness: "))
insulin = int(input("Insulin: "))
bmi = float(input("BMI: "))
dpf = float(input("Diabetes Pedigree Function: "))
age_d = int(input("Age: "))

diab_input = [[preg, glu, bp, skin, insulin, bmi, dpf, age_d]]
diab_input = diab_scaler.transform(diab_input)
diab_result = diab_model.predict(diab_input)[0]


# ------------------------------------------------------
# SHOW RESULTS
# ------------------------------------------------------

print("\n===================================")
print("             PREDICTION RESULTS")
print("===================================\n")

print("❤️ Heart Disease Prediction:", "HIGH RISK" if heart_result == 1 else "LOW RISK")
print("🩸 Diabetes Prediction:", "POSITIVE" if diab_result == 1 else "NEGATIVE")

print("\n===================================\n")


# ------------------------------------------------------
# HEATMAPS
# ------------------------------------------------------

plt.figure(figsize=(12, 8))
sns.heatmap(heart_df.corr(), cmap="coolwarm", annot=False)
plt.title("Heart Disease Correlation Heatmap")
plt.show()

plt.figure(figsize=(12, 8))
sns.heatmap(diabetes_df.corr(), cmap="coolwarm", annot=False)
plt.title("Diabetes Correlation Heatmap")
plt.show()
































