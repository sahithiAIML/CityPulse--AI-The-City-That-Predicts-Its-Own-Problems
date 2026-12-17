import streamlit as st
import pandas as pd
import folium
from pathlib import Path
from streamlit_folium import st_folium

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="CityPulse AI | Smart City",
    page_icon="🌆",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# FUTURISTIC DESIGN
# ==========================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background:
        radial-gradient(circle at 15% 10%, #142747 0%, transparent 30%),
        radial-gradient(circle at 90% 20%, #241344 0%, transparent 30%),
        #080D19;
    color: #EAF4FF;
}

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #101B32, #111126);
    border-right: 1px solid #263B60;
}

section[data-testid="stSidebar"] * {
    color: #EAF4FF !important;
}

h1 {
    color: #FFFFFF !important;
    font-weight: 800 !important;
}

h2, h3 {
    color: #69E5FF !important;
}

p, label {
    color: #B8C7DB;
}

div[data-testid="stMetric"] {
    background: linear-gradient(135deg, #14243D, #171832);
    border: 1px solid #29466C;
    border-radius: 16px;
    padding: 20px;
    box-shadow: 0 5px 25px rgba(0, 210, 255, 0.06);
}

div[data-testid="stMetricValue"] {
    color: #5CE1FF;
    font-weight: 800;
}

.stButton > button {
    background: linear-gradient(90deg, #087EBD, #7545D6);
    color: white;
    border: 1px solid #5CE1FF;
    border-radius: 10px;
    font-weight: 700;
}

.stButton > button:hover {
    background: linear-gradient(90deg, #7545D6, #087EBD);
    color: white;
}

.city-card {
    background: linear-gradient(135deg, #14243D, #171832);
    border: 1px solid #29466C;
    border-radius: 16px;
    padding: 22px;
    min-height: 145px;
    margin-bottom: 12px;
}

.city-card h3 {
    color: #66E5FF;
}

.city-card p {
    color: #B8C7DB;
}

.hero {
    background: linear-gradient(110deg, #102B4A, #241849);
    border: 1px solid #42618C;
    border-radius: 22px;
    padding: 30px;
    margin-bottom: 25px;
}

.hero h1 {
    font-size: 34px;
}

.hero p {
    color: #B9DDF2;
}

.badge {
    display: inline-block;
    background: #103A50;
    color: #61E6FF;
    border: 1px solid #1A91B7;
    border-radius: 20px;
    padding: 6px 14px;
    font-size: 12px;
    font-weight: 700;
}

.risk-box {
    background: #151D35;
    border-radius: 14px;
    padding: 18px;
    border: 1px solid #344B72;
    margin-bottom: 12px;
}

.footer {
    text-align: center;
    color: #71849F;
    padding: 20px;
    font-size: 12px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

st.sidebar.markdown("# 🌆 CityPulse AI")
st.sidebar.caption("INTELLIGENT CITY COMMAND CENTRE")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "COMMAND NAVIGATION",
    [
        "Overview",
        "Road Intelligence",
        "Water Intelligence",
        "Flood Intelligence",
        "City Digital Map",
        "Risk Analytics",
        "Maintenance Centre",
        "Satellite Intelligence"
    ]
)

st.sidebar.markdown("---")
st.sidebar.success("Dashboard Online")
st.sidebar.info("Hyderabad Monitoring Area")
st.sidebar.caption("CITYPULSE AI | SMART CITY PLATFORM")


# ==========================================
# OVERVIEW
# ==========================================

if page == "Overview":

    st.markdown("""
    <div class="hero">
        <span class="badge">AI-POWERED URBAN INTELLIGENCE</span>
        <h1>THE CITY THAT PREDICTS ITS OWN PROBLEMS.</h1>
        <p>
        Monitor infrastructure. Analyse urban risks.
        Support smarter city decisions.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("City Performance Overview")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Road Issues", "12", "Sample records")
    c2.metric("Water Alerts", "05", "Sample records")
    c3.metric("Flood Risk", "Medium", "Sample status")
    c4.metric("Priority Zones", "08", "Sample records")

    st.markdown("---")
    st.subheader("Intelligence Modules")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="city-card">
            <h3>🛣️ Road Intelligence</h3>
            <p>Road-condition analysis and damage monitoring.</p>
            <span class="badge">ROAD AI</span>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="city-card">
            <h3>💧 Water Intelligence</h3>
            <p>Water-flow monitoring and leakage anomaly analysis.</p>
            <span class="badge">WATER AI</span>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="city-card">
            <h3>🌧️ Flood Intelligence</h3>
            <p>Rainfall and water-level based flood-risk assessment.</p>
            <span class="badge">FLOOD AI</span>
        </div>
        """, unsafe_allow_html=True)

    col4, col5, col6 = st.columns(3)

    with col4:
        st.markdown("""
        <div class="city-card">
            <h3>🗺️ Digital City</h3>
            <p>Geographical monitoring of urban infrastructure.</p>
            <span class="badge">CITY MAP</span>
        </div>
        """, unsafe_allow_html=True)

    with col5:
        st.markdown("""
        <div class="city-card">
            <h3>📊 Risk Analytics</h3>
            <p>Understand infrastructure risk indicators.</p>
            <span class="badge">ANALYTICS</span>
        </div>
        """, unsafe_allow_html=True)

    with col6:
        st.markdown("""
        <div class="city-card">
            <h3>🛰️ Satellite Intelligence</h3>
            <p>Satellite imagery for urban monitoring.</p>
            <span class="badge">SATELLITE</span>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")
    st.subheader("Infrastructure Risk Distribution")

    chart_data = pd.DataFrame({
        "Category": ["Road", "Water", "Flood", "Drainage"],
        "Risk Score": [65, 42, 78, 55]
    })

    st.bar_chart(
        chart_data.set_index("Category"),
        color="#35C9F5"
    )

    st.caption("Illustrative sample values, not live measurements.")


# ==========================================
# ROAD INTELLIGENCE
# ==========================================

elif page == "Road Intelligence":

    st.title("🛣️ Road Intelligence Centre")

    st.write(
        "Monitor road-condition information and identify "
        "locations requiring physical inspection."
    )

    c1, c2, c3 = st.columns(3)

    c1.metric("Road Issues", "12", "Sample")
    c2.metric("High Priority", "04", "Sample")
    c3.metric("Inspection Zones", "08", "Sample")

    road_data = pd.DataFrame({
        "Location": [
            "Hyderabad Zone A",
            "Hyderabad Zone B",
            "Hyderabad Zone C",
            "Hyderabad Zone D"
        ],
        "Road Condition": [
            "Requires Inspection",
            "Under Review",
            "Requires Inspection",
            "No Verified Report"
        ],
        "Priority": [
            "High",
            "Medium",
            "High",
            "Unknown"
        ]
    })

    st.subheader("Road Monitoring Records")
    st.dataframe(road_data, use_container_width=True)

    st.warning(
        "These are demonstration records, not verified pothole detections. "
        "Automatic detection requires a trained model or verified road reports."
    )


# ==========================================
# WATER INTELLIGENCE
# ==========================================

elif page == "Water Intelligence":

    st.title("💧 Water Intelligence Centre")

    st.write("Enter water-system readings for demonstration analysis.")

    col1, col2 = st.columns(2)

    with col1:
        flow = st.number_input(
            "Water Flow (L/min)",
            min_value=0.0,
            value=50.0
        )

    with col2:
        pressure = st.number_input(
            "Water Pressure (bar)",
            min_value=0.0,
            value=3.0
        )

    if st.button("Analyse Water Readings"):

        st.subheader("Analysis Results")

        st.metric("Flow", f"{flow} L/min")
        st.metric("Pressure", f"{pressure} bar")

        st.info(
            "Readings received. Real sensor data and a trained "
            "anomaly-detection model are needed to confirm leakage."
        )


# ==========================================
# FLOOD INTELLIGENCE
# ==========================================

elif page == "Flood Intelligence":

    st.title("🌧️ Flood Intelligence Centre")

    st.write("Demonstration flood-risk assessment.")

    col1, col2 = st.columns(2)

    with col1:
        rainfall = st.number_input(
            "Rainfall (mm)",
            min_value=0.0,
            value=40.0
        )

    with col2:
        water_level = st.number_input(
            "Water Level (meters)",
            min_value=0.0,
            value=1.0
        )

    if st.button("Calculate Demonstration Risk"):

        if rainfall >= 100 or water_level >= 3:
            st.error("DEMONSTRATION RESULT: HIGH RISK")

        elif rainfall >= 50 or water_level >= 2:
            st.warning("DEMONSTRATION RESULT: MEDIUM RISK")

        else:
            st.success("DEMONSTRATION RESULT: LOW RISK")

        st.caption(
            "Simple example thresholds only, not a trained AI prediction "
            "or an official flood warning."
        )


# ==========================================
# INTERACTIVE HYDERABAD DIGITAL MAP
# ==========================================

elif page == "City Digital Map":

    st.title("🗺️ Hyderabad Digital City")

    st.write(
        "Explore illustrative infrastructure monitoring locations."
    )

    city_map = folium.Map(
        location=[17.3850, 78.4867],
        zoom_start=12,
        tiles="CartoDB dark_matter"
    )

    locations = [
        {
            "name": "Road Monitoring Zone",
            "lat": 17.3850,
            "lon": 78.4867,
            "category": "Road",
            "status": "Requires inspection",
            "color": "red"
        },
        {
            "name": "Water Monitoring Zone",
            "lat": 17.4000,
            "lon": 78.4700,
            "category": "Water",
            "status": "Under review",
            "color": "blue"
        },
        {
            "name": "Flood Monitoring Zone",
            "lat": 17.3600,
            "lon": 78.4900,
            "category": "Flood",
            "status": "Requires assessment",
            "color": "orange"
        },
        {
            "name": "Urban Monitoring Zone",
            "lat": 17.4200,
            "lon": 78.4500,
            "category": "Urban",
            "status": "General monitoring",
            "color": "green"
        }
    ]

    for item in locations:

        folium.Marker(
            location=[item["lat"], item["lon"]],
            popup=(
                f"<b>{item['name']}</b><br>"
                f"Category: {item['category']}<br>"
                f"Status: {item['status']}"
            ),
            tooltip=item["name"],
            icon=folium.Icon(
                color=item["color"],
                icon="info-sign"
            )
        ).add_to(city_map)

    st_folium(
        city_map,
        height=570,
        use_container_width=True
    )

    st.markdown("---")
    st.subheader("Map Legend")

    a, b, c, d = st.columns(4)

    a.markdown("🔴 Road")
    b.markdown("🔵 Water")
    c.markdown("🟠 Flood")
    d.markdown("🟢 Urban")

    st.caption(
        "Markers are illustrative demonstration locations, "
        "not verified real-world incidents."
    )


# ==========================================
# RISK ANALYTICS
# ==========================================

elif page == "Risk Analytics":

    st.title("📊 Urban Risk Analytics")

    st.write("Illustrative infrastructure risk indicators.")

    risk_data = pd.DataFrame({
        "Infrastructure": ["Road", "Water", "Flood", "Drainage"],
        "Risk Score": [65, 42, 78, 55]
    })

    st.bar_chart(
        risk_data.set_index("Infrastructure"),
        color="#A78BFA"
    )

    st.subheader("Risk Indicator Details")

    for name, score in zip(
        risk_data["Infrastructure"],
        risk_data["Risk Score"]
    ):

        st.markdown(f"""
        <div class="risk-box">
            <h3>{name} Risk Indicator</h3>
            <h2>{score}/100</h2>
        </div>
        """, unsafe_allow_html=True)

    st.caption("These scores are illustrative placeholders.")


# ==========================================
# MAINTENANCE CENTRE
# ==========================================

elif page == "Maintenance Centre":

    st.title("🔧 Maintenance Command Centre")

    maintenance_data = pd.DataFrame({
        "Location": ["Zone A", "Zone B", "Zone C", "Zone D"],
        "Issue": [
            "Road Inspection",
            "Water System Review",
            "Drainage Inspection",
            "Road Inspection"
        ],
        "Priority": ["High", "Medium", "High", "Low"],
        "Status": [
            "Pending",
            "Under Review",
            "Pending",
            "Completed"
        ]
    })

    st.dataframe(
        maintenance_data,
        use_container_width=True
    )

    st.caption("These are example maintenance records.")


# ==========================================
# SATELLITE INTELLIGENCE
# ==========================================

elif page == "Satellite Intelligence":

    st.title("🛰️ Satellite Intelligence Centre")

    st.subheader("Hyderabad Satellite View")

    image_path = Path("datasets/hyderabad_satellite.png")

    if image_path.exists():

        st.success("Satellite image loaded successfully.")

        st.image(
            str(image_path),
            caption="Hyderabad Sentinel-2 Satellite Imagery",
            use_container_width=True
        )

    else:

        st.warning("Satellite image not found.")

        st.write(
            "Expected image location: "
            "datasets/hyderabad_satellite.png"
        )

    st.info(
        "Satellite imagery supports urban and environmental analysis. "
        "It is not a live video feed and does not directly detect small potholes."
    )


# ==========================================
# FOOTER
# ==========================================

st.markdown("---")

st.markdown("""
<div class="footer">
CITYPULSE AI | INTELLIGENT PREDICTIVE DIGITAL TWIN<br>
SMARTER CITIES • BETTER INFRASTRUCTURE • PREDICTIVE DECISIONS
</div>
""", unsafe_allow_html=True)
