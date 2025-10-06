"""
Utility functions for the Farm AI System
Common helper functions used across the application
"""

import random
import string
from datetime import datetime, timedelta
from typing import Dict, Any, List  # ✅ List import add karo

def _generate_id(prefix: str = "ID") -> str:
    """
    Generate unique ID with prefix
    
    Args:
        prefix: ID prefix (e.g., TXN, SOIL, WTH)
        
    Returns:
        Unique ID string
    """
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    random_str = ''.join(random.choices(string.ascii_uppercase + string.digits, k=4))
    return f"{prefix}{timestamp}{random_str}"

def _format_currency(amount: float) -> str:
    """
    Format amount as Indian currency
    
    Args:
        amount: Amount to format
        
    Returns:
        Formatted currency string
    """
    return f"₹{amount:,.2f}"

def _validate_soil_data(ph_level: float, moisture_content: float) -> bool:
    """
    Validate soil data parameters
    
    Args:
        ph_level: Soil pH level (0-14)
        moisture_content: Soil moisture percentage (0-100)
        
    Returns:
        Validation result
    """
    return 0 <= ph_level <= 14 and 0 <= moisture_content <= 100

def _get_current_season() -> str:
    """
    Get current agricultural season in India
    
    Returns:
        Current season name
    """
    month = datetime.now().month
    
    if month in [6, 7, 8, 9]:
        return "Kharif (Monsoon)"
    elif month in [10, 11, 12, 1]:
        return "Rabi (Winter)" 
    else:
        return "Zaid (Summer)"

def _get_current_time() -> str:
    """
    Get formatted current time
    
    Returns:
        Formatted time string
    """
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def _calculate_profitability(crop_type: str, farm_size: float, experience: int) -> Dict[str, Any]:
    """
    Calculate crop profitability estimate
    
    Args:
        crop_type: Type of crop
        farm_size: Farm size in acres
        experience: Farmer experience in years
        
    Returns:
        Profitability analysis
    """
    # Base profit per acre for different crops
    base_profits = {
        "wheat": 25000,
        "rice": 30000,
        "cotton": 45000,
        "sugarcane": 60000,
        "corn": 22000,
        "soybean": 28000,
        "pulses": 32000
    }
    
    base_profit = base_profits.get(crop_type.lower(), 25000)
    
    # Adjust based on experience
    experience_factor = 1 + (experience * 0.015)  # 1.5% per year
    
    # Adjust based on farm size (economies of scale)
    size_factor = 1 + (min(farm_size / 50, 0.25))  # Up to 25% increase
    
    estimated_profit = base_profit * experience_factor * size_factor
    total_profit = estimated_profit * farm_size
    
    return {
        "crop_type": crop_type,
        "estimated_profit_per_acre": round(estimated_profit, 2),
        "total_estimated_profit": round(total_profit, 2),
        "confidence": "high" if experience > 5 else "medium",
        "factors_considered": [
            f"Base market rates for {crop_type}",
            f"Farmer experience: {experience} years",
            f"Farm size: {farm_size} acres"
        ]
    }

def _generate_mock_weather_forecast(location: str, days: int = 7) -> Dict[str, Any]:
    """
    Generate mock weather forecast
    
    Args:
        location: Location for forecast
        days: Number of days to forecast
        
    Returns:
        Weather forecast data
    """
    forecasts = []
    
    for day in range(days):
        date = (datetime.now() + timedelta(days=day)).strftime("%Y-%m-%d")
        
        # Location-based variations
        if "Punjab" in location:
            base_temp = random.randint(18, 32)
        elif "Maharashtra" in location:
            base_temp = random.randint(22, 36)
        else:
            base_temp = random.randint(20, 34)
        
        forecast = {
            "date": date,
            "temperature": base_temp + random.randint(-3, 3),
            "humidity": random.randint(45, 85),
            "rain_probability": random.randint(0, 80),
            "wind_speed": random.randint(5, 25),
            "condition": random.choice(["sunny", "partly_cloudy", "cloudy", "rainy"])
        }
        forecasts.append(forecast)
    
    return {
        "location": location,
        "forecast_days": days,
        "generated_at": _get_current_time(),
        "forecasts": forecasts
    }

def _analyze_risk_level(crop_type: str, location: str, season: str) -> Dict[str, Any]:
    """
    Analyze risk level for crop cultivation
    
    Args:
        crop_type: Type of crop
        location: Farming location
        season: Current season
        
    Returns:
        Risk analysis
    """
    # Base risk levels for different crops
    base_risks = {
        "wheat": "low",
        "rice": "medium", 
        "cotton": "high",
        "sugarcane": "medium",
        "corn": "low",
        "soybean": "medium"
    }
    
    base_risk = base_risks.get(crop_type.lower(), "medium")
    
    # Adjust based on location
    location_risks = {
        "Punjab": "low",
        "Maharashtra": "medium",
        "Uttar Pradesh": "medium",
        "Karnataka": "low"
    }
    
    location_risk = location_risks.get(location, "medium")
    
    # Adjust based on season
    if "Kharif" in season and crop_type in ["rice", "cotton"]:
        season_risk = "low"
    elif "Rabi" in season and crop_type in ["wheat", "barley"]:
        season_risk = "low"
    else:
        season_risk = "medium"
    
    # Calculate overall risk
    risk_scores = {
        "low": 1,
        "medium": 2, 
        "high": 3
    }
    
    overall_score = (risk_scores[base_risk] + risk_scores[location_risk] + risk_scores[season_risk]) / 3
    
    if overall_score < 1.5:
        overall_risk = "low"
    elif overall_score < 2.5:
        overall_risk = "medium"
    else:
        overall_risk = "high"
    
    return {
        "crop_type": crop_type,
        "location": location,
        "season": season,
        "overall_risk": overall_risk,
        "risk_factors": [
            f"Base crop risk: {base_risk}",
            f"Location risk: {location_risk}",
            f"Seasonal risk: {season_risk}"
        ],
        "recommendations": _get_risk_mitigation_recommendations(overall_risk)
    }

def _get_risk_mitigation_recommendations(risk_level: str) -> List[str]:
    """
    Get risk mitigation recommendations based on risk level
    
    Args:
        risk_level: Risk level (low/medium/high)
        
    Returns:
        List of recommendations
    """
    if risk_level == "low":
        return [
            "Continue current practices",
            "Maintain crop insurance",
            "Monitor weather regularly"
        ]
    elif risk_level == "medium":
        return [
            "Diversify crop portfolio",
            "Implement integrated pest management",
            "Maintain emergency fund",
            "Explore contract farming"
        ]
    else:  # high
        return [
            "Strongly consider crop insurance",
            "Implement comprehensive risk management",
            "Diversify income sources",
            "Build relationships with multiple buyers",
            "Maintain larger emergency fund"
        ]

def _format_date(timestamp: str) -> str:
    """
    Format timestamp to readable date
    
    Args:
        timestamp: ISO format timestamp
        
    Returns:
        Formatted date string
    """
    try:
        dt = datetime.fromisoformat(timestamp)
        return dt.strftime("%d %b %Y, %I:%M %p")
    except:
        return timestamp

def _calculate_water_requirement(crop_type: str, soil_type: str, season: str) -> Dict[str, Any]:
    """
    Calculate water requirements for crops
    
    Args:
        crop_type: Type of crop
        soil_type: Type of soil
        season: Current season
        
    Returns:
        Water requirement analysis
    """
    # Base water requirements in mm per season
    base_water = {
        "wheat": 450,
        "rice": 900,
        "cotton": 600,
        "sugarcane": 1500,
        "corn": 500,
        "soybean": 450
    }
    
    water_needed = base_water.get(crop_type.lower(), 500)
    
    # Adjust based on soil type
    soil_factors = {
        "sandy": 1.2,  # Sandy soil needs more water
        "clay": 0.8,   # Clay soil retains more water
        "loamy": 1.0,  # Loamy soil is ideal
        "silty": 0.9   # Silty soil retains water well
    }
    
    water_needed *= soil_factors.get(soil_type.lower(), 1.0)
    
    # Adjust based on season
    if "Kharif" in season:
        # Monsoon season - less irrigation needed
        water_needed *= 0.7
    elif "Rabi" in season:
        # Winter season - moderate irrigation
        water_needed *= 1.0
    else:
        # Summer season - more irrigation needed
        water_needed *= 1.3
    
    return {
        "crop_type": crop_type,
        "soil_type": soil_type,
        "season": season,
        "total_water_required_mm": round(water_needed, 1),
        "daily_water_mm": round(water_needed / 120, 2),  # Assuming 120-day season
        "irrigation_frequency": _get_irrigation_frequency(water_needed),
        "water_source_recommendations": _get_water_source_recommendations()
    }

def _get_irrigation_frequency(water_requirement: float) -> str:
    """
    Get irrigation frequency recommendation
    
    Args:
        water_requirement: Total water requirement in mm
        
    Returns:
        Irrigation frequency
    """
    if water_requirement > 1000:
        return "Daily irrigation recommended"
    elif water_requirement > 600:
        return "Alternate day irrigation"
    else:
        return "Twice weekly irrigation"

def _get_water_source_recommendations() -> List[str]:
    """
    Get water source recommendations
    
    Returns:
        List of recommendations
    """
    return [
        "Use drip irrigation for water efficiency",
        "Consider rainwater harvesting",
        "Monitor groundwater levels regularly",
        "Implement water recycling where possible"
    ]