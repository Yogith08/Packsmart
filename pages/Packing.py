import streamlit as st
from Gemini_Client import generate_content_gemini

st.title("🎒 Smart Packing List")

destination = st.text_input("Destination (any city/country/region)", "Paris")
days = st.number_input("Trip length (days)", min_value=1, max_value=365, value=7)
activities = st.multiselect(
    "Activities",
    ["Sightseeing", "Museum", "Nightlife", "Hiking", "Shopping", "Food tour"],
    default=["Sightseeing"],
)

generate_button = st.button("Generate Packing List")

if generate_button:
    prompt = (
        f"List only the packable items for a {days}-day trip to {destination} "
        f"based on activities: {', '.join(activities)}. "
        "No explanations, headings, or extra text. Just the items, one per line."
    )
    with st.spinner("Generating packing list..."):
        response = generate_content_gemini(prompt)
        content = response.strip()
        items = [line.strip("-•* ").strip() for line in content.split("\n") if line.strip()]
        
        st.write("Check off items as you pack:")
        
        for i, item in enumerate(items):
            checked = st.checkbox(item, key=f"packing_item_{i}")

        if st.button("Download Checked Items"):
            checked_items = [item for i, item in enumerate(items) if st.session_state.get(f"packing_item_{i}")]
            if checked_items:
                st.download_button(
                    "Download Selected Items",
                    "\n".join(checked_items),
                    file_name=f"{destination}_packed_items.txt",
                    mime="text/plain",
                )
            else:
                st.info("No items checked yet.")
else:
    st.info("Fill in trip details and click 'Generate Packing List'.")

