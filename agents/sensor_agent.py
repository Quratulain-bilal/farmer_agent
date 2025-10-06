"""
Sensor Agent - Collects weather and soil data with mock APIs
"""

from typing import Dict, Any
from datetime import datetime
import random
from Context.global_context import GlobalContext
from database.mock_manager import mock_db
from utils._helpers import _generate_id

def function_tool(func):
    """Decorator to mark methods as function tools"""
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    wrapper.is_function_tool = True
    return wrapper

class SensorAgent:  
    def __init__(self):
    
        
    
        self.name = "sensor_agent"
        self.description = "Environmental data collection agent"
        self.supported_operations = [
            "get_live_weather",
            "get_soil_data"
        ]

    def get_instructions(self, wrapper) -> str:
        return "Sensor Agent: Collect weather and soil data"
    
    def log_operation(self, operation: str, data: Dict[str, Any]):
        print(f"🔧 [{self.name}] {operation}: {data}")
    
    def format_response(self, result: Dict[str, Any]) -> Dict[str, Any]:
        return {
            "success": result.get("success", False),
            "message": result.get("message", ""),
            "data": result.get("data", {}),
            "timestamp": datetime.now().isoformat(),
            "agent": self.name,
            "operation": result.get("operation", "unknown")
        }
    


    def get_instructions(self, wrapper) -> str:
        """
        Get formatted instructions for sensor agent
        """
        return """
## Role: Sensor Data Agent
You collect weather and soil data using mock APIs.
Provide farmers with environmental insights for better decision making.
        """
    
    @function_tool
    async def get_live_weather(self, wrapper: GlobalContext, location: str) -> Dict[str, Any]:
        """
        Get mock live weather data
        """
        try:
            self.log_operation("get_live_weather", {"location": location})
            
            # Generate mock weather data
            weather_data = self._generate_mock_weather_data(location)
            
            return self.format_response({
                "success": True,
                "message": "🌤️ Live weather data fetched successfully!",
                "data": weather_data,
                "operation": "get_live_weather"
            })
            
        except Exception as e:
            return self.format_response({
                "success": False,
                "message": f"❌ Error fetching weather: {str(e)}",
                "operation": "get_live_weather"
            })
    
    @function_tool 
    async def get_soil_data(self, wrapper: GlobalContext, farmer_id: str, location: str) -> Dict[str, Any]:
        """
        Get mock soil data
        """
        try:
            self.log_operation("get_soil_data", {"farmer_id": farmer_id, "location": location})
            
            # Generate mock soil data
            soil_data = self._generate_mock_soil_data(location)
            
            return self.format_response({
                "success": True,
                "message": "🌱 Soil data fetched successfully!",
                "data": soil_data,
                "operation": "get_soil_data"
            })
            
        except Exception as e:
            return self.format_response({
                "success": False,
                "message": f"❌ Error fetching soil data: {str(e)}",
                "operation": "get_soil_data"
            })
    
    def _generate_mock_weather_data(self, location: str) -> Dict[str, Any]:
        """Generate realistic mock weather data"""
        # Base values with some randomness
        base_temp = {
            "Punjab": 28, "Maharashtra": 32, "Karnataka": 26, "Uttar Pradesh": 30
        }
        
        temp = base_temp.get(location, 25) + random.uniform(-5, 5)
        humidity = random.randint(40, 85)
        rainfall = random.uniform(0, 20)
        wind_speed = random.uniform(5, 25)
        
        conditions = ["sunny", "cloudy", "partly_cloudy", "rainy"]
        condition = random.choice(conditions)
        
        return {
            "location": location,
            "temperature": round(temp, 1),
            "humidity": humidity,
            "rainfall": round(rainfall, 1),
            "wind_speed": round(wind_speed, 1),
            "weather_condition": condition,
            "api_source": "Mock Weather API",
            "timestamp": datetime.now().isoformat(),
            "forecast": {
                "tomorrow": {
                    "temp": round(temp + random.uniform(-2, 2), 1),
                    "condition": random.choice(conditions)
                },
                "next_3_days": "Generally favorable for farming"
            }
        }
    
    def _generate_mock_soil_data(self, location: str) -> Dict[str, Any]:
        """Generate realistic mock soil data"""
        soil_types = ["clay", "sandy", "loamy", "silty"]
        
        return {
            "location": location,
            "soil_type": random.choice(soil_types),
            "ph_level": round(random.uniform(5.5, 7.5), 1),
            "moisture_content": round(random.uniform(30, 70), 1),
            "organic_carbon": round(random.uniform(0.5, 2.5), 2),
            "nitrogen": round(random.uniform(15, 35), 1),
            "phosphorus": round(random.uniform(10, 25), 1),
            "potassium": round(random.uniform(20, 40), 1),
            "api_source": "Mock Soil API",
            "timestamp": datetime.now().isoformat(),
            "health_score": random.choice(["Excellent", "Good", "Fair"])
        }

# Global agent instance
sensor_agent = SensorAgent()