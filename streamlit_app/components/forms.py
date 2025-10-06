"""
Form components for Streamlit app
"""

import streamlit as st
import asyncio
from typing import Dict, Any

def render_transaction_form(farm_system):
    """Render transaction entry form"""
    with st.form("transaction_form", clear_on_submit=True):
        st.subheader("💸 Record Transaction")
        
        col1, col2 = st.columns(2)
        
        with col1:
            transaction_type = st.selectbox(
                "Transaction Type",
                ["expense", "income", "investment"],
                key="txn_type"
            )
            amount = st.number_input(
                "Amount (₹)", 
                min_value=0.0, 
                value=1000.0,
                step=100.0,
                key="txn_amount"
            )
        
        with col2:
            category = st.selectbox(
                "Category",
                ["seeds", "fertilizer", "pesticides", "labor", "irrigation", "equipment", "crop_sales"],
                key="txn_category"
            )
            location = st.text_input(
                "Location", 
                "Farm",
                key="txn_location"
            )
        
        description = st.text_area(
            "Description", 
            "Transaction details...",
            key="txn_description"
        )
        
        submitted = st.form_submit_button("💾 Record Transaction")
        
        if submitted:
            transaction_data = {
                "transaction": {
                    "amount": amount,
                    "category": category,
                    "description": description,
                    "type": transaction_type
                }
            }
            
            with st.spinner("Recording transaction..."):
                result = asyncio.run(farm_system.process_farm_cycle(transaction_data))
                if result['success']:
                    st.success("✅ Transaction recorded successfully!")
                    if 'ledger' in result['results'] and 'transaction' in result['results']['ledger']:
                        txn_data = result['results']['ledger']['transaction']['data']
                        with st.expander("View Transaction Details"):
                            st.json(txn_data)
                else:
                    st.error("❌ Failed to record transaction")

def render_soil_form(farm_system):
    """Render soil data entry form"""
    with st.form("soil_form", clear_on_submit=True):
        st.subheader("🌱 Soil Data Entry")
        
        col1, col2 = st.columns(2)
        
        with col1:
            soil_type = st.selectbox(
                "Soil Type", 
                ["clay", "sandy", "loamy", "silty"],
                key="soil_type"
            )
            ph_level = st.slider(
                "pH Level", 
                0.0, 14.0, 6.5, 0.1,
                key="soil_ph"
            )
            moisture = st.slider(
                "Moisture Content (%)", 
                0.0, 100.0, 45.0, 1.0,
                key="soil_moisture"
            )
        
        with col2:
            nitrogen = st.number_input(
                "Nitrogen Level", 
                min_value=0.0, 
                value=25.0, 
                step=1.0,
                key="soil_nitrogen"
            )
            phosphorus = st.number_input(
                "Phosphorus Level", 
                min_value=0.0, 
                value=18.0, 
                step=1.0,
                key="soil_phosphorus"
            )
            potassium = st.number_input(
                "Potassium Level", 
                min_value=0.0, 
                value=30.0, 
                step=1.0,
                key="soil_potassium"
            )
        
        location = st.text_input(
            "Field Location", 
            "Field A",
            key="soil_location"
        )
        
        submitted = st.form_submit_button("💾 Record Soil Data")
        
        if submitted:
            soil_data = {
                "soil_data": {
                    "soil_type": soil_type,
                    "ph_level": ph_level,
                    "moisture_content": moisture,
                    "nitrogen": nitrogen,
                    "phosphorus": phosphorus,
                    "potassium": potassium,
                    "location": location
                }
            }
            
            with st.spinner("Recording soil data..."):
                result = asyncio.run(farm_system.process_farm_cycle(soil_data))
                if result['success']:
                    st.success("✅ Soil data recorded successfully!")
                    if 'ledger' in result['results'] and 'soil' in result['results']['ledger']:
                        soil_result = result['results']['ledger']['soil']['data']
                        with st.expander("View Soil Analysis"):
                            st.json(soil_result)
                else:
                    st.error("❌ Failed to record soil data")

def render_weather_form(farm_system):
    """Render weather data form"""
    st.subheader("🌤️ Weather Data")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        location = st.text_input(
            "Location for weather data",
            farm_system.current_farmer.location if farm_system.current_farmer else "Punjab",
            key="weather_location"
        )
    
    with col2:
        st.write("")  # Spacer
        st.write("")  # Spacer
        if st.button("🌍 Get Live Weather Data", use_container_width=True):
            with st.spinner("Fetching live weather data..."):
                weather_data = {"location": location}
                result = asyncio.run(farm_system.process_farm_cycle(weather_data))
                if result['success'] and 'sensor' in result['results']:
                    weather_info = result['results']['sensor']['data']
                    st.success("✅ Live weather data fetched!")
                    
                    # Display weather metrics
                    col1, col2, col3, col4 = st.columns(4)
                    with col1:
                        st.metric(
                            "Temperature", 
                            f"{weather_info.get('temperature', 'N/A')}°C"
                        )
                    with col2:
                        st.metric(
                            "Humidity", 
                            f"{weather_info.get('humidity', 'N/A')}%"
                        )
                    with col3:
                        st.metric(
                            "Rainfall", 
                            f"{weather_info.get('rainfall', 'N/A')} mm"
                        )
                    with col4:
                        st.metric(
                            "Condition", 
                            f"{weather_info.get('weather_condition', 'N/A')}"
                        )
                    
                    # Show forecast if available
                    if 'forecast' in weather_info:
                        with st.expander("View Weather Forecast"):
                            st.write(weather_info['forecast'])
                else:
                    st.error("❌ Failed to fetch weather data")

def render_manual_weather_form(farm_system):
    """Render manual weather data entry form"""
    with st.form("manual_weather_form", clear_on_submit=True):
        st.subheader("📝 Manual Weather Entry")
        
        col1, col2 = st.columns(2)
        
        with col1:
            temperature = st.number_input(
                "Temperature (°C)", 
                min_value=-50.0, 
                max_value=60.0, 
                value=25.0,
                key="weather_temp"
            )
            humidity = st.slider(
                "Humidity (%)", 
                0, 100, 65,
                key="weather_humidity"
            )
        
        with col2:
            rainfall = st.number_input(
                "Rainfall (mm)", 
                min_value=0.0, 
                value=0.0,
                step=0.1,
                key="weather_rainfall"
            )
            weather_condition = st.selectbox(
                "Weather Condition",
                ["sunny", "cloudy", "rainy", "windy", "partly_cloudy"],
                key="weather_condition"
            )
        
        submitted = st.form_submit_button("💾 Record Weather Data")
        
        if submitted:
            # This would call ledger_agent.record_weather_data in a real scenario
            st.info("📝 Manual weather recording would be implemented with Ledger Agent")