import streamlit as st
from Gemini_Client import generate_content_gemini

st.title("🗺️ Personalized Sightseeing Itinerary")

destination = st.text_input("Destination", "Rome")
interests = st.multiselect(
    "Interests",
    ["Nature", "Museums", "Nightlife", "History", "Shopping", "Food"],
)

days = st.number_input("Number of days", min_value=1, max_value=30, value=3)

if st.button("Generate Itinerary"):
    prompt = (
        f"Create a detailed {days}-day sightseeing itinerary for {destination} "
        f"based on interests: {', '.join(interests)}. Include timings and hidden gems."
    )
    with st.spinner("Generating itinerary..."):
        response = generate_content_gemini(prompt)
        st.markdown(response)

