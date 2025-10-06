"""
Ledger Agent - Financial and data management agent
"""

from typing import Dict, Any, List
from datetime import datetime
from Context.global_context import GlobalContext, TransactionRecord, SoilDataRecord, WeatherDataRecord
from Context.global_context import TransactionType, TransactionCategory, SoilType, WeatherCondition
from database.mock_manager import mock_db
from utils._helpers import _generate_id, _format_currency, _validate_soil_data

def function_tool(func):
    """Decorator to mark methods as function tools"""
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    wrapper.is_function_tool = True
    return wrapper

class LedgerAgent:
    """
    Ledger Agent - Manages farm financial transactions and data recording
    """
    
    def __init__(self):
        
        self.name = "ledger_agent"
        self.description = "Farm financial transactions and data management agent"
        self.supported_operations = [
            "record_transaction",
            "record_soil_data", 
            "record_weather_data",
            "get_financial_summary",
            "get_farmer_report"
        ]

    def get_instructions(self, wrapper) -> str:
        return "Advisory Agent: Provide AI farming recommendations"
    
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
        Get formatted instructions for the agent
        """
        return """
## Role: Ledger Management Agent
You manage financial transactions, soil data, and weather records for farmers.
Record expenses, income, soil conditions, and weather observations accurately.
        """
    
    def validate_input(self, input_data: Dict[str, Any]) -> bool:
        """
        Validate input data before processing
        """
        required_fields = {
            'record_transaction': ['farmer_id', 'amount', 'category', 'description'],
            'record_soil_data': ['farmer_id', 'soil_type', 'ph_level', 'moisture_content', 'location'],
            'record_weather_data': ['farmer_id', 'temperature', 'humidity', 'rainfall', 'weather_condition']
        }
        
        operation = input_data.get('operation')
        if operation not in required_fields:
            return False
            
        for field in required_fields[operation]:
            if field not in input_data:
                return False
                
        return True
    
    def log_operation(self, operation: str, data: Dict[str, Any]):
        """
        Log agent operation for debugging
        """
        print(f"🔧 [{self.name}] {operation}: {data}")
    
    def format_response(self, result: Dict[str, Any]) -> Dict[str, Any]:
        """
        Format agent response consistently
        """
        return {
            "success": result.get("success", False),
            "message": result.get("message", ""),
            "data": result.get("data", {}),
            "timestamp": datetime.now().isoformat(),
            "agent": self.name,
            "operation": result.get("operation", "unknown")
        }

  
    @function_tool
    def record_transaction(self, wrapper: GlobalContext, 
                         farmer_id: str, amount: float, category: str,
                         description: str, transaction_type: str = "expense") -> Dict[str, Any]:
        try:
            self.log_operation("record_transaction", {
                "farmer_id": farmer_id,
                "amount": amount,
                "category": category
            })
            
            # Validate inputs
            if amount <= 0:
                return self.format_response({
                    "success": False,
                    "message": "❌ Amount must be positive",
                    "operation": "record_transaction"
                })
            
            # Create transaction record
            transaction = TransactionRecord(
                transaction_id=_generate_id("TXN"),
                farmer_id=farmer_id,
                type=TransactionType(transaction_type),
                category=TransactionCategory(category),
                amount=amount,
                description=description,
                timestamp=datetime.now().isoformat(),
                location="Farm"
            )
            
            # Save to mock database
            save_success = mock_db.save_transaction(transaction)
            
            if save_success:
                # Update context
                wrapper.ledger.transactions.append(transaction)
                
                return self.format_response({
                    "success": True,
                    "message": f"✅ Transaction recorded successfully!",
                    "data": {
                        "transaction_id": transaction.transaction_id,
                        "type": transaction.type.value,
                        "category": transaction.category.value,
                        "amount": _format_currency(amount),
                        "description": description,
                        "timestamp": transaction.timestamp
                    },
                    "operation": "record_transaction"
                })
            else:
                return self.format_response({
                    "success": False,
                    "message": "❌ Failed to save transaction to database",
                    "operation": "record_transaction"
                })
            
        except Exception as e:
            return self.format_response({
                "success": False,
                "message": f"❌ Error recording transaction: {str(e)}",
                "operation": "record_transaction"
            })
    
    @function_tool
    def record_soil_data(self, wrapper: GlobalContext,
                        farmer_id: str, soil_type: str, ph_level: float,
                        moisture_content: float, nitrogen: float, 
                        phosphorus: float, potassium: float, location: str) -> Dict[str, Any]:
        try:
            self.log_operation("record_soil_data", {
                "farmer_id": farmer_id,
                "soil_type": soil_type,
                "ph_level": ph_level
            })
            
            # Validate soil data
            if not _validate_soil_data(ph_level, moisture_content):
                return self.format_response({
                    "success": False,
                    "message": "❌ Invalid soil data: pH must be 0-14, moisture 0-100%",
                    "operation": "record_soil_data"
                })
            
            # Generate recommendations based on soil data
            recommendations = []
            if ph_level < 6.0:
                recommendations.append("🌱 Soil is acidic - consider adding lime to increase pH")
            elif ph_level > 7.5:
                recommendations.append("🌱 Soil is alkaline - consider adding sulfur to decrease pH")
            else:
                recommendations.append("🌱 Soil pH is optimal for most crops")
                
            if nitrogen < 20:
                recommendations.append("🌿 Nitrogen levels low - recommend nitrogen-rich fertilizers")
            if phosphorus < 15:
                recommendations.append("🌿 Phosphorus levels low - recommend phosphate fertilizers")
            if potassium < 25:
                recommendations.append("🌿 Potassium levels low - recommend potash fertilizers")
            
            # Create soil data record
            soil_data = SoilDataRecord(
                soil_id=_generate_id("SOIL"),
                farmer_id=farmer_id,
                soil_type=SoilType(soil_type),
                ph_level=ph_level,
                moisture_content=moisture_content,
                nutrient_levels={
                    "nitrogen": nitrogen,
                    "phosphorus": phosphorus,
                    "potassium": potassium
                },
                location=location,
                timestamp=datetime.now().isoformat()
            )
            
            # Save to mock database
            save_success = mock_db.save_soil_data(soil_data)
            
            if save_success:
                # Update context
                wrapper.ledger.soil_data.append(soil_data)
                
                return self.format_response({
                    "success": True,
                    "message": "✅ Soil data recorded successfully!",
                    "data": {
                        "soil_id": soil_data.soil_id,
                        "soil_type": soil_data.soil_type.value,
                        "ph_level": ph_level,
                        "moisture": f"{moisture_content}%",
                        "location": location,
                        "recommendations": recommendations,
                        "health_score": self._calculate_soil_health(ph_level, nitrogen, phosphorus, potassium)
                    },
                    "operation": "record_soil_data"
                })
            else:
                return self.format_response({
                    "success": False,
                    "message": "❌ Failed to save soil data to database",
                    "operation": "record_soil_data"
                })
            
        except Exception as e:
            return self.format_response({
                "success": False,
                "message": f"❌ Error recording soil data: {str(e)}",
                "operation": "record_soil_data"
            })
    
    @function_tool
    def record_weather_data(self, wrapper: GlobalContext,
                          farmer_id: str, temperature: float, humidity: float,
                          rainfall: float, wind_speed: float, 
                          weather_condition: str) -> Dict[str, Any]:
        try:
            self.log_operation("record_weather_data", {
                "farmer_id": farmer_id,
                "temperature": temperature,
                "weather_condition": weather_condition
            })
            
            # Analyze weather impact on farming activities
            impact_analysis = self._analyze_weather_impact(temperature, rainfall, humidity, wind_speed)
            
            # Create weather data record
            weather_data = WeatherDataRecord(
                weather_id=_generate_id("WTH"),
                farmer_id=farmer_id,
                temperature=temperature,
                humidity=humidity,
                rainfall=rainfall,
                wind_speed=wind_speed,
                weather_condition=WeatherCondition(weather_condition),
                timestamp=datetime.now().isoformat()
            )
            
            # Save to mock database
            save_success = mock_db.save_weather_data(weather_data)
            
            if save_success:
                # Update context
                wrapper.ledger.weather_data.append(weather_data)
                
                return self.format_response({
                    "success": True,
                    "message": "✅ Weather data recorded successfully!",
                    "data": {
                        "weather_id": weather_data.weather_id,
                        "temperature": f"{temperature}°C",
                        "humidity": f"{humidity}%",
                        "rainfall": f"{rainfall} mm",
                        "wind_speed": f"{wind_speed} km/h",
                        "condition": weather_data.weather_condition.value,
                        "impact_analysis": impact_analysis
                    },
                    "operation": "record_weather_data"
                })
            else:
                return self.format_response({
                    "success": False,
                    "message": "❌ Failed to save weather data to database",
                    "operation": "record_weather_data"
                })
            
        except Exception as e:
            return self.format_response({
                "success": False,
                "message": f"❌ Error recording weather data: {str(e)}",
                "operation": "record_weather_data"
            })
    
    @function_tool
    def get_financial_summary(self, wrapper: GlobalContext,
                            farmer_id: str) -> Dict[str, Any]:
        try:
            self.log_operation("get_financial_summary", {"farmer_id": farmer_id})
            
            # Get farmer's transactions from database
            transactions = mock_db.get_farmer_transactions(farmer_id)
            
            if not transactions:
                return self.format_response({
                    "success": True,
                    "message": "📊 No transactions found for this farmer",
                    "data": {
                        "farmer_id": farmer_id,
                        "total_income": 0,
                        "total_expense": 0,
                        "net_profit": 0,
                        "total_transactions": 0
                    },
                    "operation": "get_financial_summary"
                })
            
            # Calculate financial metrics
            total_income = sum(t.amount for t in transactions if t.type == TransactionType.INCOME)
            total_expense = sum(t.amount for t in transactions if t.type == TransactionType.EXPENSE)
            net_profit = total_income - total_expense
            
            # Category-wise breakdown
            category_breakdown = {}
            for txn in transactions:
                if txn.type == TransactionType.EXPENSE:
                    category = txn.category.value
                    category_breakdown[category] = category_breakdown.get(category, 0) + txn.amount
            
            # Generate recommendations
            recommendations = self._generate_financial_recommendations(total_income, total_expense, category_breakdown)
            
            # Create summary report
            summary = {
                "farmer_id": farmer_id,
                "total_income": _format_currency(total_income),
                "total_expenses": _format_currency(total_expense),
                "net_profit": _format_currency(net_profit),
                "profit_margin": f"{(net_profit/total_income*100) if total_income > 0 else 0:.1f}%",
                "total_transactions": len(transactions),
                "category_breakdown": category_breakdown,
                "period": "all_time",
                "recommendations": recommendations
            }
            
            return self.format_response({
                "success": True,
                "message": "📊 Financial summary generated successfully!",
                "data": {
                    "summary": summary
                },
                "operation": "get_financial_summary"
            })
            
        except Exception as e:
            return self.format_response({
                "success": False,
                "message": f"❌ Error generating financial summary: {str(e)}",
                "operation": "get_financial_summary"
            })
    
    def _calculate_soil_health(self, ph_level: float, nitrogen: float, phosphorus: float, potassium: float) -> str:
        """Calculate soil health score based on parameters"""
        score = 0
        
        # pH scoring (optimal range 6.0-7.0)
        if 6.0 <= ph_level <= 7.0:
            score += 40
        elif 5.5 <= ph_level < 6.0 or 7.0 < ph_level <= 7.5:
            score += 25
        else:
            score += 10
            
        # Nutrient scoring
        if nitrogen >= 20:
            score += 20
        if phosphorus >= 15:
            score += 20  
        if potassium >= 25:
            score += 20
            
        if score >= 80:
            return "Excellent 🌟"
        elif score >= 60:
            return "Good ✅"
        elif score >= 40:
            return "Fair ⚠️"
        else:
            return "Needs Improvement ❌"
    
    def _analyze_weather_impact(self, temperature: float, rainfall: float, humidity: float, wind_speed: float) -> Dict[str, str]:
        """Analyze weather impact on farming activities"""
        impact = {}
        
        # Temperature impact
        if temperature > 35:
            impact["temperature"] = "🌡️ High temperature stress - provide shade and extra water to crops"
        elif temperature < 10:
            impact["temperature"] = "🥶 Low temperature - protect sensitive crops from frost"
        else:
            impact["temperature"] = "🌡️ Optimal temperature for crop growth"
        
        # Rainfall impact
        if rainfall > 50:
            impact["rainfall"] = "🌧️ Heavy rainfall - delay irrigation and check drainage systems"
        elif rainfall < 5:
            impact["rainfall"] = "🏜️ Low rainfall - increase irrigation frequency"
        else:
            impact["rainfall"] = "🌧️ Adequate rainfall for most crops"
        
        # Humidity impact
        if humidity > 80:
            impact["humidity"] = "💧 High humidity - monitor for fungal diseases"
        elif humidity < 30:
            impact["humidity"] = "🏜️ Low humidity - plants may need more water"
        else:
            impact["humidity"] = "💧 Comfortable humidity levels"
            
        return impact
    
    def _generate_financial_recommendations(self, total_income: float, total_expense: float, category_breakdown: Dict[str, float]) -> List[str]:
        """Generate financial recommendations based on spending patterns"""
        recommendations = []
        
        # Overall spending analysis
        if total_expense > total_income:
            recommendations.append("⚠️ Expenses exceed income - review spending patterns")
        
        # Category-specific recommendations
        if category_breakdown.get('fertilizer', 0) > 10000:
            recommendations.append("💡 Fertilizer costs high - explore bulk purchasing or alternatives")
        
        if category_breakdown.get('labor', 0) > 15000:
            recommendations.append("💡 Labor costs high - consider efficiency improvements")
        
        # Positive reinforcement
        if total_income > total_expense * 1.5:
            recommendations.append("✅ Good profit margin maintained")
            
        if len(recommendations) == 0:
            recommendations.append("✅ Financial health looks good - continue current practices")
            
        return recommendations

# Global agent instance
ledger_agent = LedgerAgent()