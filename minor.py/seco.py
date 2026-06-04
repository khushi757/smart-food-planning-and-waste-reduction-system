

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import matplotlib.pyplot as plt
import numpy as np

# -----------------------------
# 1. LOAD DATA
# -----------------------------
df = pd.read_csv(r"C:\Users\91740\Downloads\student-mat.csv")


# -----------------------------
# 2. ENCODE CATEGORICAL COLUMNS
# -----------------------------
label = LabelEncoder()
categorical_cols = ['school','sex','address','famsize','Pstatus']

for col in categorical_cols:
    df[col] = label.fit_transform(df[col])

# -----------------------------
# 3. SELECT FEATURES & TARGET
# -----------------------------
X = df.drop('G3', axis=1)   # all columns except G3
y = df['G3']                # target column

# -----------------------------
# 4. TRAIN-TEST SPLIT
# -----------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42)

# -----------------------------
# 5. TRAIN RANDOM FOREST MODEL
# -----------------------------
model = RandomForestRegressor(
    n_estimators=300,
    random_state=42
)

model.fit(X_train, y_train)

# -----------------------------
# 6. PREDICT ON TEST DATA
# -----------------------------
y_pred = model.predict(X_test)

# -----------------------------
# 7. EVALUATION METRICS
# -----------------------------
mae = mean_absolute_error(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))
r2 = r2_score(y_test, y_pred)

print("Mean Absolute Error:", mae)
print("Root Mean Squared Error:", rmse)
print("R² Score:", r2)

# -----------------------------
# 8. FEATURE IMPORTANCE GRAPH
# -----------------------------
plt.figure(figsize=(10, 6))
importances = model.feature_importances_
indices = np.argsort(importances)

plt.barh(X.columns[indices], importances[indices])
plt.xlabel("Importance Score")
plt.title("Feature Importance - Random Forest Model")
plt.show()

# -----------------------------
# 9. MAKE A SAMPLE PREDICTION
# -----------------------------
sample = X.iloc[0:1]  # first student in dataset
sample_prediction = model.predict(sample)
print("\nPredicted G3 for first student:", sample_prediction[0])
