import streamlit as st
from PIL import Image
import numpy as np
import json
import os

# Car names and base prices
class_names = ["Ford Mustang 2020", "Chevy Camaro 2019", "Toyota Corolla 2021"]
car_prices = {"Ford Mustang 2020": 27000, "Chevy Camaro 2019": 25000, "Toyota Corolla 2021": 20000}

# Dummy prediction function (replace with real model later)
def predict_car(img):
    return np.random.randint(0, len(class_names))

st.title("Car Identifier & Base Price App")

uploaded_file = st.file_uploader("Upload a car image", type=["jpg", "png"])
if uploaded_file:
    image = Image.open(uploaded_file).resize((224,224))
    st.image(image, caption='Uploaded Image', use_column_width=True)
    
    # Predict car
    predicted_class = predict_car(np.array(image))
    car_name = class_names[predicted_class]
    st.write(f"**Identified Car:** {car_name}")
    
    # Show base price
    st.write(f"**Base Price:** ${car_prices[car_name]}")
    
    # Save to collection
    if st.button("Save to My Collection"):
        file = "collection.json"
        collection = []
        if os.path.exists(file):
            with open(file, "r") as f:
                collection = json.load(f)
        collection.append({"car": car_name, "base_price": car_prices[car_name]})
        with open(file, "w") as f:
            json.dump(collection, f)
        st.success("Car saved to your collection!")

# View collection
if st.button("View My Collection"):
    file = "collection.json"
    if os.path.exists(file):
        with open(file, "r") as f:
            collection = json.load(f)
            for car in collection:
                st.write(f"{car['car']} - ${car['base_price']}")
    else:
        st.write("No cars in your collection yet.")