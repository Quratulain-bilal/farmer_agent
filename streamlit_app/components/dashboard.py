"""
Dashboard components for Streamlit app
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

def render_sidebar(farm_system):
    """Render sidebar with farmer info and navigation"""
    with st.sidebar:
        st.image("🌾", width=80)
        st.title("Farm AI Dashboard")
        
        if farm_system.current_farmer:
            farmer = farm_system.current_farmer
            st.subheader("👨‍🌾 Farmer Profile")
            st.write(f"**Name:** {farmer.name}")
            st.write(f"**Location:** {farmer.location}")
            st.write(f"**Farm Size:** {farmer.farm_size} acres")
            st.write(f"**Experience:** {farmer.experience} years")
            st.write(f"**Main Crops:** {', '.join(farmer.main_crops)}")
        
        st.divider()
        
        # Navigation
        st.subheader("Navigation")
        page = st.radio(
            "Go to:",
            ["Dashboard", "Data Entry", "Predictions", "Advisory", "Reports"],
            label_visibility="collapsed"
        )
        
        return page

def render_metrics(farm_system):
    """Render key metrics cards"""
    if not farm_system.current_farmer:
        return
    
    farmer = farm_system.current_farmer
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            "Farm Size", 
            f"{farmer.farm_size} acres",
            delta="25.5 acres"
        )
    
    with col2:
        st.metric(
            "Experience", 
            f"{farmer.experience} years",
            delta="15 years"
        )
    
    with col3:
        st.metric(
            "Main Crops", 
            len(farmer.main_crops),
            delta="3 crops"
        )
    
    with col4:
        st.metric(
            "Season", 
            farm_system.context.current_season,
            delta="Current"
        )

def render_dashboard(farm_system):
    """Render main dashboard"""
    st.markdown('<div class="main-header">🌾 Farm AI Management System</div>', unsafe_allow_html=True)
    
    # Key Metrics
    render_metrics(farm_system)
    
    st.divider()
    
    # Agent Status
    st.subheader("🤖 AI Agents Status")
    agents_col1, agents_col2, agents_col3, agents_col4 = st.columns(4)
    
    with agents_col1:
        st.markdown("""
        <div class="agent-card">
            <h4>📊 Ledger Agent</h4>
            <p>Financial & Data Management</p>
            <span style='color: green;'>● Active</span>
        </div>
        """, unsafe_allow_html=True)
    
    with agents_col2:
        st.markdown("""
        <div class="agent-card">
            <h4>🔍 Sensor Agent</h4>
            <p>Weather & Soil Data</p>
            <span style='color: green;'>● Active</span>
        </div>
        """, unsafe_allow_html=True)
    
    with agents_col3:
        st.markdown("""
        <div class="agent-card">
            <h4>📈 Prediction Agent</h4>
            <p>Yield & Market Forecasts</p>
            <span style='color: green;'>● Active</span>
        </div>
        """, unsafe_allow_html=True)
    
    with agents_col4:
        st.markdown("""
        <div class="agent-card">
            <h4>🤖 Advisory Agent</h4>
            <p>AI Recommendations</p>
            <span style='color: green;'>● Active</span>
        </div>
        """, unsafe_allow_html=True)
    
    # Quick Actions
    st.divider()
    st.subheader("🚀 Quick Actions")
    
    action_col1, action_col2, action_col3, action_col4 = st.columns(4)
    
    with action_col1:
        if st.button("📊 Financial Report", use_container_width=True, key="quick_finance"):
            st.session_state.show_financial_report = True
    
    with action_col2:
        if st.button("🌾 Crop Analysis", use_container_width=True, key="quick_crop"):
            st.session_state.show_predictions = True
    
    with action_col3:
        if st.button("🤖 Get Advice", use_container_width=True, key="quick_advice"):
            st.session_state.show_advisory = True
    
    with action_col4:
        if st.button("🌤️ Weather", use_container_width=True, key="quick_weather"):
            st.session_state.show_weather = True

def render_agent_status(farm_system):
    """Render agent health status"""
    st.subheader("🔍 System Health")
    
    try:
        status = farm_system.get_agent_status()
        for agent_name, agent_status in status.items():
            col1, col2 = st.columns([1, 3])
            with col1:
                status_color = "🟢" if agent_status.get('status') == 'healthy' else "🟡" if agent_status.get('status') == 'idle' else "🔴"
                st.write(f"{status_color} **{agent_name}**")
            with col2:
                st.write(f"Status: {agent_status.get('status', 'unknown')}")
    except:
        st.info("🔧 Agent status monitoring available in enhanced mode")

def render_recent_activity(farm_system):
    """Render recent activity"""
    st.subheader("📈 Recent Activity")
    
    # Mock recent activity
    activities = [
        {"time": "2 mins ago", "action": "Soil data recorded", "agent": "Ledger Agent"},
        {"time": "5 mins ago", "action": "Weather data fetched", "agent": "Sensor Agent"},
        {"time": "10 mins ago", "action": "Yield prediction generated", "agent": "Prediction Agent"},
        {"time": "15 mins ago", "action": "Financial report created", "agent": "Ledger Agent"}
    ]
    
    for activity in activities:
        col1, col2, col3 = st.columns([2, 3, 2])
        with col1:
            st.write(f"`{activity['time']}`")
        with col2:
            st.write(activity['action'])
        with col3:
            st.write(f"_{activity['agent']}_")