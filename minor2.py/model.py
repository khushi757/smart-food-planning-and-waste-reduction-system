# ======================= IMPORTS ==========================
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# ==========================================================
# =================== HEART DISEASE MODEL ==================
# ==========================================================

# Load Dataset
heart_df = pd.read_csv(r"C:\Users\91740\Downloads\archive (2).zip")

# Clean Missing Values (Drop or Fill)
heart_df = heart_df.dropna()
# OR: heart_df = heart_df.fillna(heart_df.mean())

# Split data into features & labels
X_heart = heart_df.drop("target", axis=1)
y_heart = heart_df["target"]

# Train-Test Split
Xh_train, Xh_test, yh_train, yh_test = train_test_split(
    X_heart, y_heart, test_size=0.2, random_state=42
)

# Scaling Data
heart_scaler = StandardScaler()
Xh_train = heart_scaler.fit_transform(Xh_train)
Xh_test = heart_scaler.transform(Xh_test)

# Build Random Forest Model
heart_model = RandomForestClassifier(
    n_estimators=300,
    max_depth=12,
    random_state=42
)
heart_model.fit(Xh_train, yh_train)

# Train & Test Prediction
heart_train_pred = heart_model.predict(Xh_train)
heart_test_pred = heart_model.predict(Xh_test)

# ACCURACY VALUES
heart_train_accuracy = accuracy_score(yh_train, heart_train_pred)
heart_test_accuracy = accuracy_score(yh_test, heart_test_pred)

print("\nHeart Model Training Accuracy:", round(heart_train_accuracy * 100, 2), "%")
print("Heart Model Testing Accuracy:", round(heart_test_accuracy * 100, 2), "%")

# Prediction Function
def predict_heart(data):
    data = heart_scaler.transform([data])
    return heart_model.predict(data)[0]


# ==========================================================
# ====================== DIABETES MODEL ====================
# ==========================================================

# Load dataset
diabetes_df = pd.read_csv(r"C:\Users\91740\Downloads\archive (1).zip")

# Replace Zero values in selected columns (Treat as missing)
cols = ["Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI"]
for c in cols:
    diabetes_df[c] = diabetes_df[c].replace(0, diabetes_df[c].median())

# Split Data
X_diab = diabetes_df.drop("Outcome", axis=1)
y_diab = diabetes_df["Outcome"]

Xd_train, Xd_test, yd_train, yd_test = train_test_split(
    X_diab, y_diab, test_size=0.2, random_state=42
)

# Scaling
diab_scaler = StandardScaler()
Xd_train = diab_scaler.fit_transform(Xd_train)
Xd_test = diab_scaler.transform(Xd_test)

# Build Random Forest Model
diab_model = RandomForestClassifier(
    n_estimators=300,
    max_depth=15,
    random_state=42
)
diab_model.fit(Xd_train, yd_train)

# Train & Test Prediction
diab_train_pred = diab_model.predict(Xd_train)
diab_test_pred = diab_model.predict(Xd_test)

# ACCURACY VALUES
diab_train_accuracy = accuracy_score(yd_train, diab_train_pred)
diab_test_accuracy = accuracy_score(yd_test, diab_test_pred)

print("\nDiabetes Model Training Accuracy:", round(diab_train_accuracy * 100, 2), "%")
print("Diabetes Model Testing Accuracy:", round(diab_test_accuracy * 100, 2), "%")

# Prediction Function
def predict_diabetes(data):
    data = diab_scaler.transform([data])
    return diab_model.predict(data)[0]
