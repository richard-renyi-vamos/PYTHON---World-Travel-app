import streamlit as st
import pandas as pd
import plotly.express as px
from geopy.geocoders import Nominatim

# App Configuration
st.set_page_config(page_title="Global Wanderer", layout="wide")

## --- APP HEADER ---
st.title("🌍 Eco-Travel & Business Nomad Planner")
st.markdown("Plan your next nature-focused, vegan-friendly adventure.")

## --- SIDEBAR / LOGIC ---
st.sidebar.header("Trip Settings")
destination = st.sidebar.text_input("Enter Destination (e.g., Bali, Costa Rica)", "Kyoto")
travel_type = st.sidebar.selectbox("Travel Style", ["Nature/Wellness", "Business/Networking", "Family Vacation"])

# Simple Vegan/Nature Database (Mock Data)
destinations_db = {
    "Kyoto": {"lat": 35.0116, "lon": 135.7681, "vegan_score": 9, "nature_spots": ["Arashiyama Bamboo Grove"]},
    "Costa Rica": {"lat": 9.7489, "lon": -83.7534, "vegan_score": 8, "nature_spots": ["Monteverde Cloud Forest"]},
    "Lisbon": {"lat": 38.7223, "lon": -9.1393, "vegan_score": 10, "nature_spots": ["Sintra-Cascais Park"]}
}

## --- MAIN CONTENT ---
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader(f"Exploring: {destination}")
    # Map Visualization
    if destination in destinations_db:
        data = destinations_db[destination]
        df = pd.DataFrame([data])
        fig = px.scatter_geo(df, lat='lat', lon='lon', projection="natural earth",
                             title=f"Location: {destination}", size_max=15)
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Add coordinates to see the map for this location.")

with col2:
    st.subheader("Trip Checklist")
    st.checkbox("Research vegan-friendly restaurants")
    st.checkbox("Check local coworking spaces (Business)")
    st.checkbox("Locate nearest National Park")
    
    if st.button("Save Itinerary"):
        st.success(f"Trip to {destination} saved for your family!")

## --- ECO-TIPS SECTION ---
st.divider()
st.subheader("🌱 Nature & Vegan Travel Tips")
st.info("""
- **Pack Light:** Better for the environment and easier for business travel.
- **Local Apps:** Download 'HappyCow' to find vegan spots in your destination.
- **Carbon Offset:** Consider offsetting your flight to protect the nature spots you love.
""")
