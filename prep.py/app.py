import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder

# PAGE CONFIG

st.set_page_config(page_title="Food Waste Predictor", page_icon="🍽️")
st.title("🍽️ AI-Based Mess Management System")


# GOOGLE SHEET (AUTO REFRESH)

# sheet_url = sheet_url = "https://docs.google.com/spreadsheets/d/e/2PACX-1vSNWMHdkF6G2E-t3-hDnsESbvwbMZFo68-N1EaW8ZIXhUlE6yJni8iap5FnvXtFtY7yHUtI7Md6Po6h/pub?output=csv"

# @st.cache_data(ttl=120)   # 🔁 refresh every 2 minutes
# def load_data():
#     return pd.read_csv(sheet_url)

# form_data = load_data()
sheet_url = "https://docs.google.com/spreadsheets/d/1ofAMwIcXGWFfVCjHmRQaj8Ta0LjtAZnN2332QK7ZhwY/export?format=csv&gid=1399710242"
@st.cache_data(ttl=120)
def load_data():
    try:
        import requests
        from io import StringIO
        headers = {"User-Agent": "Mozilla/5.0"}
        response = requests.get(sheet_url, headers=headers)
        response.raise_for_status()
        df = pd.read_csv(sheet_url)
        st.success("✅ Google Sheet Loaded Successfully")
        return df
    except Exception as e:
        st.error(f"❌ Error loading Google Sheet: {str(e)}")
        return pd.DataFrame()

form_data = load_data()

if form_data.empty:
    st.stop()
# Clean column names
form_data.columns = form_data.columns.str.strip().str.lower()

# Detect columns automatically
try:
    breakfast_col = [c for c in form_data.columns if "breakfast" in c][0]
    lunch_col = [c for c in form_data.columns if "lunch" in c][0]
    dinner_col = [c for c in form_data.columns if "dinner" in c][0]
except:
    st.error("❌ Column names not found! Check your Google Form")
    st.write(form_data.columns)
    st.stop()

# Count YES responses
breakfast_count = form_data[breakfast_col].astype(str).str.strip().str.lower().eq("yes").sum()
lunch_count = form_data[lunch_col].astype(str).str.strip().str.lower().eq("yes").sum()
dinner_count = form_data[dinner_col].astype(str).str.strip().str.lower().eq("yes").sum()

# UI - LIVE COUNT
st.subheader("📊 Live Student Count")
st.write(f"🍳 Breakfast: {breakfast_count}")
st.write(f"🍛 Lunch: {lunch_count}")
st.write(f"🌙 Dinner: {dinner_count}")

data = pd.read_csv(r"C:\Users\91740\Desktop\Book1 (1).csv")
data.columns = data.columns.str.strip()
data = data.fillna(0)

le_dict = {}
for col in ['Day_of_week', 'Meal_Type', 'Menu_Item', 'Food_Category', 'Weather']:
    le = LabelEncoder()
    data[col] = le.fit_transform(data[col])
    le_dict[col] = le

X = data[['Day_of_week', 'Meal_Type', 'Menu_Item', 'Food_Category',
          'Quantity_Prepared', 'Number_of_Students',
          'Special_Events', 'Taste_Rating', 'Weather']]

y = data['Quantity_Wasted']

model = RandomForestRegressor()
model.fit(X, y)

# ADMIN DASHBOARD

st.subheader("👨‍🍳 Mess Dashboard")

col1, col2 = st.columns(2)

with col1:
    day = st.selectbox("📅 Day", le_dict['Day_of_week'].classes_)
    menu = st.selectbox("🍽️ Menu", le_dict['Menu_Item'].classes_)
    category = st.selectbox("🥗 Category", le_dict['Food_Category'].classes_)

with col2:
    weather = st.selectbox("🌦️ Weather", le_dict['Weather'].classes_)
    event = st.selectbox("🎉 Event", [0, 1])

rating = st.slider("⭐ Rating", 1, 5)

# PREDICTION FOR ALL MEALS

if st.button("📊 Predict All Meals"):

    meals = {
        "Breakfast": (breakfast_count, 0.3),
        "Lunch": (lunch_count, 0.5),
        "Dinner": (dinner_count, 0.4)
    }

    for meal_name, (students, per_student) in meals.items():

        st.subheader(f"🍽️ {meal_name}")

        if students == 0:
            st.warning("No students selected")
            continue

        estimated = students * per_student

        if weather == "Rainy":
            estimated *= 0.8

        # Prepare input
        input_data = pd.DataFrame([[
            le_dict['Day_of_week'].transform([day])[0],
            le_dict['Meal_Type'].transform([meal_name])[0],
            le_dict['Menu_Item'].transform([menu])[0],
            le_dict['Food_Category'].transform([category])[0],
            estimated,
            students,
            event,
            rating,
            le_dict['Weather'].transform([weather])[0]
        ]], columns=X.columns)

    
        waste = model.predict(input_data)[0]

# safer waste control
        if waste < 0:
            waste = 0

        if waste > estimated * 0.4:
          waste = estimated * 0.4
        
        

        recommended = estimated - waste
        percent = (waste / estimated) * 100

      
        st.write(f"👨‍🎓 Students: {students}")
        st.write(f"🍲 Estimated Food: {estimated:.2f} kg")
        st.write(f"🍽️ Waste: {waste:.2f} kg")
        st.write(f"📉 Recommended Food: {recommended:.2f} kg")
        st.write(f"📊 Waste %: {percent:.2f}%")

        fig, ax = plt.subplots()
        ax.bar(['Estimated Food', 'Waste', 'Recommended Food'],
               [estimated, waste, recommended],
               color=['green', 'red', 'blue'])
        st.pyplot(fig)

    
        if waste > 30:
            st.markdown("[💬 Contact NGO on WhatsApp](https://wa.me/919999999999?text=Hello%20We%20have%20extra%20food%20available%20for%20donation)")







