import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="CityPulse AI - Satellite Monitoring",
    page_icon="🛰️",
    layout="wide"
)

st.title("🛰️ CityPulse AI")
st.subheader("Hyderabad Satellite Monitoring")

image_path = Path("datasets/hyderabad_satellite.png")

if image_path.exists():
    st.success("Satellite imagery loaded successfully!")

    st.image(
        str(image_path),
        caption="Hyderabad - Sentinel-2 Satellite Imagery",
        use_container_width=True
    )
else:
    st.error("Satellite image not found.")

st.info(
    "Satellite imagery can support urban monitoring, "
    "environmental analysis and flood-risk assessment."
)