"""
Farm AI Dashboard - Fixed Version
"""

import streamlit as st
import pandas as pd
import random
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="Farm AI System",
    page_icon="🌾",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #2E8B57;
        text-align: center;
        margin-bottom: 2rem;
    }
    .card {
        background: #f8f9fa;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 5px solid #2E8B57;
        margin: 1rem 0;
    }
    .farmer-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 10px;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

class FarmSystem:
    """Dynamic farm system that stores farmer data"""
    def __init__(self):
        self.current_farmer = None
        self.farmer_data = {}
        self.transactions = []
        self.soil_data = []
        self.weather_data = []
    
    def register_farmer(self, farmer_info):
        """Register new farmer with their data"""
        farmer_id = f"FARMER{random.randint(1000, 9999)}"
        self.current_farmer = {
            "farmer_id": farmer_id,
            **farmer_info
        }
        self.farmer_data[farmer_id] = self.current_farmer
        return farmer_id
    
    def add_transaction(self, transaction_data):
        """Add transaction for current farmer"""
        if self.current_farmer:
            transaction_data["farmer_id"] = self.current_farmer["farmer_id"]
            transaction_data["timestamp"] = datetime.now().isoformat()
            transaction_data["transaction_id"] = f"TXN{random.randint(10000, 99999)}"
            self.transactions.append(transaction_data)
    
    def add_soil_data(self, soil_data):
        """Add soil data for current farmer"""
        if self.current_farmer:
            soil_data["farmer_id"] = self.current_farmer["farmer_id"]
            soil_data["timestamp"] = datetime.now().isoformat()
            soil_data["soil_id"] = f"SOIL{random.randint(1000, 9999)}"
            self.soil_data.append(soil_data)
    
    def get_farmer_transactions(self):
        """Get transactions for current farmer"""
        if self.current_farmer:
            return [t for t in self.transactions if t["farmer_id"] == self.current_farmer["farmer_id"]]
        return []
    
    def get_farmer_soil_data(self):
        """Get soil data for current farmer"""
        if self.current_farmer:
            return [s for s in self.soil_data if s["farmer_id"] == self.current_farmer["farmer_id"]]
        return []

class FarmDashboard:
    def __init__(self):
        self.farm_system = FarmSystem()
        self.initialize_session_state()
    
    def initialize_session_state(self):
        """Initialize session state variables"""
        if 'farmer_registered' not in st.session_state:
            st.session_state.farmer_registered = False
        if 'current_page' not in st.session_state:
            st.session_state.current_page = "Farmer Registration"
        if 'farmer_data' not in st.session_state:
            st.session_state.farmer_data = None
    
    def render_farmer_registration(self):
        """Render farmer registration form"""
        st.markdown('<div class="main-header">👨‍🌾 Farmer Registration</div>', unsafe_allow_html=True)
        st.info("📝 Please register your farm details to get personalized AI recommendations")
        
        with st.form("farmer_registration"):
            st.subheader("Farm Information")
            
            col1, col2 = st.columns(2)
            
            with col1:
                name = st.text_input("Full Name", "Rajesh Kumar")
                phone = st.text_input("Phone Number", "+91 9876543210")
                location = st.selectbox("Location", 
                    ["Punjab", "Maharashtra", "Uttar Pradesh", "Karnataka", "Other"])
            
            with col2:
                farm_size = st.number_input("Farm Size (acres)", min_value=0.1, value=25.5, step=0.1)
                experience = st.number_input("Farming Experience (years)", min_value=0, value=15)
                main_crops = st.multiselect("Main Crops", 
                    ["wheat", "rice", "cotton", "sugarcane", "corn", "soybean", "pulses"],
                    default=["wheat", "rice", "cotton"])
            
            # Additional farm details
            st.subheader("Additional Details")
            col1, col2 = st.columns(2)
            with col1:
                soil_type = st.selectbox("Main Soil Type", ["clay", "sandy", "loamy", "silty"])
                irrigation = st.selectbox("Irrigation Type", 
                    ["canal", "well", "tube well", "rainfed", "drip"])
            
            with col2:
                financial_tier = st.selectbox("Financial Capacity", 
                    ["small", "medium", "large"])
                farming_type = st.selectbox("Farming Type", 
                    ["traditional", "organic", "commercial", "mixed"])
            
            if st.form_submit_button("🚀 Register & Start Analysis", type="primary"):
                if not main_crops:
                    st.error("❌ Please select at least one main crop")
                    return
                
                farmer_info = {
                    "name": name,
                    "phone": phone,
                    "location": location,
                    "farm_size": farm_size,
                    "experience": experience,
                    "main_crops": main_crops,
                    "soil_type": soil_type,
                    "irrigation": irrigation,
                    "financial_tier": financial_tier,
                    "farming_type": farming_type,
                    "registration_date": datetime.now().strftime("%Y-%m-%d")
                }
                
                # Register farmer
                farmer_id = self.farm_system.register_farmer(farmer_info)
                
                # Store in session state
                st.session_state.farmer_registered = True
                st.session_state.current_page = "Dashboard"
                st.session_state.farmer_data = farmer_info
                st.session_state.farmer_id = farmer_id
                
                st.success(f"✅ Farmer Registered Successfully! ID: {farmer_id}")
                st.rerun()
    
    def render_sidebar(self):
        """Render sidebar with farmer info"""
        with st.sidebar:
            st.title("🌾 Farm AI")
            
            if st.session_state.farmer_registered and st.session_state.farmer_data:
                farmer = st.session_state.farmer_data
                
                st.markdown(f"""
                <div class="farmer-card">
                    <h3>👨‍🌾 {farmer['name']}</h3>
                    <p>📍 {farmer['location']}</p>
                    <p>🏡 {farmer['farm_size']} acres</p>
                    <p>🌱 {', '.join(farmer['main_crops'])}</p>
                </div>
                """, unsafe_allow_html=True)
            
            st.divider()
            
            # Navigation
            pages = ["Dashboard", "Data Entry", "Predictions", "Advisory", "Reports"]
            selected_page = st.radio("Navigate to:", pages, 
                                   index=pages.index(st.session_state.current_page))
            
            if selected_page != st.session_state.current_page:
                st.session_state.current_page = selected_page
                st.rerun()
            
            st.divider()
            
            if st.button("🔄 Switch Farmer"):
                st.session_state.farmer_registered = False
                st.session_state.current_page = "Farmer Registration"
                st.session_state.farmer_data = None
                st.rerun()
    
    def render_dashboard(self):
        """Render main dashboard"""
        st.markdown('<div class="main-header">🌾 Farm AI Management System</div>', unsafe_allow_html=True)
        
        if not st.session_state.farmer_registered or not st.session_state.farmer_data:
            st.warning("⚠️ Please complete farmer registration first")
            return
        
        farmer = st.session_state.farmer_data
        
        # Dynamic metrics based on farmer data
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Farm Size", f"{farmer['farm_size']} acres")
        with col2:
            st.metric("Experience", f"{farmer['experience']} years")
        with col3:
            st.metric("Main Crops", f"{len(farmer['main_crops'])}")
        with col4:
            # Dynamic season based on location and current month
            season = self.get_current_season(farmer['location'])
            st.metric("Current Season", season)
        
        st.divider()
        
        # Recent Activity based on actual data
        st.subheader("📊 Recent Activity")
        
        # Show recent transactions
        recent_txns = self.farm_system.get_farmer_transactions()[-3:]
        if recent_txns:
            for txn in reversed(recent_txns):
                st.write(f"💸 **{txn['category']}**: ₹{txn['amount']} - {txn.get('description', '')}")
        else:
            st.info("💡 No transactions recorded yet. Go to Data Entry to add your first transaction.")
        
        # Show recent soil data
        recent_soil = self.farm_system.get_farmer_soil_data()
        if recent_soil:
            latest_soil = recent_soil[-1]
            st.write(f"🌱 **Soil Data**: {latest_soil['soil_type']} soil, pH {latest_soil['ph_level']}")
        else:
            st.info("💡 No soil data recorded yet. Go to Data Entry to add soil information.")
        
        st.divider()
        
        # AI Agents Status
        st.subheader("🤖 AI Agents Status")
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.markdown("""
            <div class="card">
                <h4>📊 Ledger Agent</h4>
                <p>Ready to track finances</p>
                <span style='color: green;'>● Active</span>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown("""
            <div class="card">
                <h4>🔍 Sensor Agent</h4>
                <p>Monitoring {location}</p>
                <span style='color: green;'>● Active</span>
            </div>
            """.format(location=farmer['location']), unsafe_allow_html=True)
        
        with col3:
            st.markdown("""
            <div class="card">
                <h4>📈 Prediction Agent</h4>
                <p>Analyzing {crops}</p>
                <span style='color: green;'>● Active</span>
            </div>
            """.format(crops=', '.join(farmer['main_crops'])), unsafe_allow_html=True)
        
        with col4:
            st.markdown("""
            <div class="card">
                <h4>🤖 Advisory Agent</h4>
                <p>Personalized advice ready</p>
                <span style='color: green;'>● Active</span>
            </div>
            """, unsafe_allow_html=True)
    
    def render_data_entry(self):
        """Render data entry forms"""
        st.header("📝 Data Entry")
        
        if not st.session_state.farmer_registered or not st.session_state.farmer_data:
            st.warning("⚠️ Please complete farmer registration first")
            return
        
        tab1, tab2, tab3 = st.tabs(["💸 Transactions", "🌱 Soil Data", "🌤️ Weather"])
        
        with tab1:
            with st.form("transaction_form"):
                st.subheader("Record Transaction")
                
                col1, col2 = st.columns(2)
                with col1:
                    amount = st.number_input("Amount (₹)", min_value=0.0, value=5000.0, step=100.0)
                    category = st.selectbox("Category", 
                        ["seeds", "fertilizer", "pesticides", "labor", "irrigation", "equipment"])
                with col2:
                    transaction_type = st.selectbox("Type", ["expense", "income", "investment"])
                    location = st.text_input("Location", "Farm")
                
                description = st.text_area("Description", "Transaction details...")
                
                if st.form_submit_button("💾 Save Transaction"):
                    transaction_data = {
                        "amount": amount,
                        "category": category,
                        "type": transaction_type,
                        "location": location,
                        "description": description
                    }
                    self.farm_system.add_transaction(transaction_data)
                    st.success(f"✅ {transaction_type.title()} of ₹{amount} recorded for {category}")
        
        with tab2:
            with st.form("soil_form"):
                st.subheader("Soil Data Entry")
                
                col1, col2 = st.columns(2)
                with col1:
                    soil_type = st.selectbox("Soil Type", ["clay", "sandy", "loamy", "silty"])
                    ph_level = st.slider("pH Level", 0.0, 14.0, 6.5, 0.1)
                    moisture = st.slider("Moisture %", 0.0, 100.0, 45.0, 1.0)
                with col2:
                    nitrogen = st.number_input("Nitrogen", min_value=0.0, value=25.0, step=1.0)
                    phosphorus = st.number_input("Phosphorus", min_value=0.0, value=18.0, step=1.0)
                    potassium = st.number_input("Potassium", min_value=0.0, value=30.0, step=1.0)
                
                field_location = st.text_input("Field Location", "Field A")
                
                if st.form_submit_button("💾 Save Soil Data"):
                    soil_data = {
                        "soil_type": soil_type,
                        "ph_level": ph_level,
                        "moisture_content": moisture,
                        "nitrogen": nitrogen,
                        "phosphorus": phosphorus,
                        "potassium": potassium,
                        "location": field_location
                    }
                    self.farm_system.add_soil_data(soil_data)
                    st.success(f"✅ Soil data recorded for {field_location}")
        
        with tab3:
            st.subheader("Weather Information")
            farmer = st.session_state.farmer_data
            
            if st.button("🌤️ Get Current Weather"):
                # Generate dynamic weather based on farmer's location
                weather = self.generate_weather_data(farmer['location'])
                
                col1, col2, col3, col4 = st.columns(4)
                with col1:
                    st.metric("Temperature", f"{weather['temperature']}°C")
                with col2:
                    st.metric("Humidity", f"{weather['humidity']}%")
                with col3:
                    st.metric("Rainfall", f"{weather['rainfall']} mm")
                with col4:
                    st.metric("Condition", weather['condition'])
                
                # Weather impact analysis
                st.info(f"🌱 **Impact on {', '.join(farmer['main_crops'])}**: {weather['impact']}")
    
    def render_predictions(self):
        """Render predictions based on farmer data"""
        st.header("📈 AI Predictions")
        
        if not st.session_state.farmer_registered or not st.session_state.farmer_data:
            st.warning("⚠️ Please complete farmer registration first")
            return
        
        farmer = st.session_state.farmer_data
        
        if st.button("🎯 Generate Personalized Predictions", type="primary"):
            with st.spinner(f"Analyzing {farmer['name']}'s farm data..."):
                # Generate dynamic predictions based on farmer data
                predictions = self.generate_predictions(farmer)
                
                st.success("✅ Personalized Predictions Generated!")
                
                for crop in farmer['main_crops']:
                    with st.expander(f"🌾 {crop.title()} Analysis"):
                        pred = predictions[crop]
                        
                        col1, col2 = st.columns(2)
                        with col1:
                            st.metric("Expected Yield", pred['yield'])
                            st.metric("Profit Potential", pred['profit'])
                        with col2:
                            risk_color = "🟢" if pred['risk'] == "Low" else "🟡" if pred['risk'] == "Medium" else "🔴"
                            st.metric("Pest Risk", f"{risk_color} {pred['risk']}")
                            st.metric("Water Needs", pred['water'])
                        
                        st.write(f"**Recommendations:** {pred['recommendations']}")
    
    def render_advisory(self):
        """Render personalized AI advisory"""
        st.header("🤖 AI Farming Advisor")
        
        if not st.session_state.farmer_registered or not st.session_state.farmer_data:
            st.warning("⚠️ Please complete farmer registration first")
            return
        
        farmer = st.session_state.farmer_data
        
        st.subheader(f"Personalized Advice for {farmer['name']}")
        
        # Dynamic advice based on farmer data
        advice = self.generate_personalized_advice(farmer)
        
        st.markdown(advice)
        
        st.divider()
        
        # Question answering
        st.subheader("💬 Ask Specific Question")
        question = st.text_input("Your farming question:", 
                               f"How can I improve my {farmer['main_crops'][0]} yield in {farmer['location']}?")
        
        if st.button("🎯 Get AI Advice"):
            with st.spinner("Analyzing your specific situation..."):
                answer = self.answer_farmer_question(question, farmer)
                st.success("✅ AI Advice:")
                st.markdown(answer)
    
    def get_current_season(self, location):
        """Get current season based on location and month"""
        month = datetime.now().month
        if location in ["Punjab", "Uttar Pradesh"]:
            return "Rabi (Winter)" if month in [10, 11, 12, 1] else "Kharif (Monsoon)"
        else:
            return "Kharif (Monsoon)" if month in [6, 7, 8, 9] else "Rabi (Winter)"
    
    def generate_weather_data(self, location):
        """Generate dynamic weather data based on location"""
        base_temps = {
            "Punjab": 25, "Maharashtra": 32, "Uttar Pradesh": 28, "Karnataka": 26
        }
        base_temp = base_temps.get(location, 28)
        
        return {
            "temperature": base_temp + random.randint(-5, 5),
            "humidity": random.randint(40, 85),
            "rainfall": round(random.uniform(0, 20), 1),
            "condition": random.choice(["sunny", "partly cloudy", "cloudy", "rainy"]),
            "impact": random.choice([
                "Good growing conditions", "Monitor water levels", 
                "Ideal for current crops", "Watch for temperature stress"
            ])
        }
    
    def generate_predictions(self, farmer):
        """Generate dynamic predictions based on farmer data"""
        predictions = {}
        
        for crop in farmer['main_crops']:
            # Yield based on experience and farm size
            base_yield = {"wheat": 2500, "rice": 3000, "cotton": 800, "sugarcane": 45000}
            yield_kg = base_yield.get(crop, 2000) * (1 + farmer['experience'] * 0.01)
            
            # Profit based on financial tier
            profit_multiplier = {"small": 1.0, "medium": 1.2, "large": 1.5}
            profit = f"₹{int(yield_kg * 2 * profit_multiplier[farmer['financial_tier']]):,}"
            
            predictions[crop] = {
                "yield": f"{int(yield_kg):,} kg/acre",
                "profit": profit,
                "risk": random.choice(["Low", "Medium", "High"]),
                "water": f"{random.randint(400, 800)} mm/season",
                "recommendations": f"Optimize {crop} cultivation with {farmer['irrigation']} irrigation"
            }
        
        return predictions
    
    def generate_personalized_advice(self, farmer):
        """Generate personalized advice based on farmer data"""
        return f"""
### 🌱 Personalized Farming Advice for {farmer['name']}

**Farm Profile**: {farmer['farm_size']} acres in {farmer['location']}, {farmer['experience']} years experience

**🌾 Crop-Specific Recommendations:**

{self.get_crop_recommendations(farmer)}

**💧 Water Management:**
- Your {farmer['irrigation']} irrigation system: {self.get_irrigation_advice(farmer['irrigation'])}
- Monitor soil moisture weekly
- Consider water conservation techniques

**💰 Financial Planning:**
- As a {farmer['financial_tier']} scale farmer: {self.get_financial_advice(farmer['financial_tier'])}
- Track all expenses in the Data Entry section

**🌿 Soil Health:**
- Your {farmer['soil_type']} soil: {self.get_soil_advice(farmer['soil_type'])}
- Regular soil testing recommended
"""
    
    def get_crop_recommendations(self, farmer):
        """Get crop-specific recommendations"""
        recommendations = []
        for crop in farmer['main_crops']:
            if crop == "wheat":
                rec = "Optimal sowing time: Nov-Dec, Harvest: Mar-Apr"
            elif crop == "rice":
                rec = "Requires good water management, watch for pests"
            elif crop == "cotton":
                rec = "Monitor for bollworm, good for commercial farming"
            else:
                rec = "Good market demand, maintain soil nutrients"
            recommendations.append(f"- **{crop.title()}**: {rec}")
        return "\n".join(recommendations)
    
    def get_irrigation_advice(self, irrigation):
        """Get irrigation-specific advice"""
        advice = {
            "canal": "Coordinate with local water schedule",
            "well": "Monitor groundwater levels",
            "drip": "Most efficient - maintain system regularly", 
            "rainfed": "Plan crops according to monsoon"
        }
        return advice.get(irrigation, "Regular maintenance recommended")
    
    def get_soil_advice(self, soil_type):
        """Get soil-specific advice"""
        advice = {
            "clay": "Good water retention, needs organic matter",
            "sandy": "Drains quickly, needs frequent irrigation",
            "loamy": "Ideal soil type - maintain current practices",
            "silty": "Good fertility, watch for compaction"
        }
        return advice.get(soil_type, "Regular testing recommended")
    
    def get_financial_advice(self, financial_tier):
        """Get financial advice based on tier"""
        advice = {
            "small": "Focus on low-cost inputs and government schemes",
            "medium": "Consider investing in equipment for efficiency", 
            "large": "Explore contract farming and export opportunities"
        }
        return advice.get(financial_tier, "Plan for sustainable growth")
    
    def answer_farmer_question(self, question, farmer):
        """Answer specific farmer questions"""
        return f"""
**Based on your farm in {farmer['location']} with {farmer['farm_size']} acres:**

{question}

**🤖 AI Recommendation:**
- Consider crop rotation with your {', '.join(farmer['main_crops'])}
- Optimize your {farmer['irrigation']} irrigation system
- Monitor market prices for better timing
- Use the Prediction section for yield forecasts

**Expected Impact**: 15-25% improvement possible with these practices.
"""
    
    def run(self):
        """Main method to run the dashboard"""
        if not st.session_state.farmer_registered:
            self.render_farmer_registration()
        else:
            self.render_sidebar()
            
            if st.session_state.current_page == "Dashboard":
                self.render_dashboard()
            elif st.session_state.current_page == "Data Entry":
                self.render_data_entry()
            elif st.session_state.current_page == "Predictions":
                self.render_predictions()
            elif st.session_state.current_page == "Advisory":
                self.render_advisory()
            elif st.session_state.current_page == "Reports":
                st.header("📊 Reports")
                st.info("Financial and analytical reports will be shown here")

# Run the app
if __name__ == "__main__":
    app = FarmDashboard()
    app.run()