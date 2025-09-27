import streamlit as st
from Gemini_Client import generate_content_gemini

st.title("🎁 Souvenirs & Gift Recommendations")

destination = st.text_input("Destination", "Istanbul")

if st.button("Generate Gift Suggestions"):
    prompt = (
        f"Suggest popular souvenirs and gift items to buy in {destination}. "
        "Include unique crafts and best shopping districts."
    )
    with st.spinner("Generating gift suggestions..."):
        response = generate_content_gemini(prompt)
        st.markdown(response)
