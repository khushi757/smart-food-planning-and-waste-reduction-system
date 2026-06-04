#Smart Food Planning & Waste Reduction System
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score
import streamlit as st

# 📂 Load dataset
data = pd.read_csv(r"C:\Users\91740\Desktop\Book1 (1).csv")

# 🧹 Clean column names
data.columns = data.columns.str.strip()

# 🧹 Remove extra empty columns
data = data.drop(columns=['Unnamed: 12', 'Unnamed: 13'], errors='ignore')

# 🧹 Handle missing values (IMPORTANT FIX)
data = data.fillna(0)

data = data[data['Quantity_Wasted'] <= data['Quantity_Prepared']]
data = data[data['Quantity_Wasted'] <= data['Quantity_Prepared'] * 0.5]

# 🔍 Check data
print("Dataset shape:", data.shape)
print(data.head())

# 🔄 Encode categorical data
from sklearn.preprocessing import LabelEncoder

le_day = LabelEncoder()
le_meal = LabelEncoder()
le_menu = LabelEncoder()
le_food = LabelEncoder()
le_weather = LabelEncoder()

data['Day_of_week'] = le_day.fit_transform(data['Day_of_week'])
data['Meal_Type'] = le_meal.fit_transform(data['Meal_Type'])
data['Menu_Item'] = le_menu.fit_transform(data['Menu_Item'])
data['Food_Category'] = le_food.fit_transform(data['Food_Category'])
data['Weather'] = le_weather.fit_transform(data['Weather'])
# 🎯 Features & target
X = data[['Day_of_week', 'Meal_Type', 'Menu_Item', 'Food_Category',
          'Quantity_Prepared', 'Number_of_Students',
          'Special_Events', 'Taste_Rating', 'Weather']]

y = data['Quantity_Wasted']

# ✂️ Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42)

# 🌳 Train model
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 📊 Predictions
y_pred = model.predict(X_test)

import joblib
joblib.dump(model, "food_waste_model.pkl")
print("Model saved successfully")

# 📈 Accuracy
score = r2_score(y_test, y_pred)

print("\n Model trained successfully")
print(" Accuracy (R2 Score):", score)
print("Sample Predictions:")
print(y_pred[:10])
