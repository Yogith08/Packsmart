import streamlit as st
from Gemini_Client import generate_content_gemini

st.title("🍽 Meal & Cuisine Suggestions")

destination = st.text_input("Destination", "Tokyo")
diet = st.selectbox("Dietary preference", ["None", "Vegetarian", "Vegan", "Gluten-Free", "Halal"])

if st.button("Generate Meal Plan"):
    prompt = (
        f"Suggest a 3-day meal plan for {destination} "
        f"for someone with dietary preference '{diet}'. Include local dishes and restaurants."
    )
    with st.spinner("Generating meal plan..."):
        response = generate_content_gemini(prompt)
        st.markdown(response)
