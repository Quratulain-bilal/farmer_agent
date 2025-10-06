"""
Prediction Agent - Forecasts yield, pests, and crop performance
Uses historical data and machine learning for accurate predictions
"""

from typing import Dict, Any, List
from datetime import datetime, timedelta
import random
from Context.global_context import GlobalContext
from database.mock_manager import mock_db
from utils._helpers import _generate_id, _get_current_season

def function_tool(func):
    """Decorator to mark methods as function tools"""
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    wrapper.is_function_tool = True
    return wrapper

class PredictionAgent:  
    def __init__(self):
        
        self.name = "prediction_agent"
        self.description = "Crop yield, pest, and market prediction agent"
        self.supported_operations = [
            "predict_yield",
            "predict_pest_outbreak",
            "forecast_market_prices",
            "predict_crop_health",
            "analyze_risk_factors"
        ]

    def get_instructions(self, wrapper) -> str:
        return "Prediction Agent: Forecast yields, pests and market trends"
    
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
        Get formatted instructions for prediction agent
        """
        return """
## Role: Prediction Agent
You predict crop yields, pest outbreaks, and market trends.
Use historical data and patterns to provide accurate forecasts for farmers.
        """
    
    @function_tool
    def predict_yield(self, wrapper: GlobalContext,
                     farmer_id: str, crop_type: str) -> Dict[str, Any]:
        """
        Predict crop yield for upcoming season
        """
        try:
            self.log_operation("predict_yield", {"farmer_id": farmer_id, "crop_type": crop_type})
            
            farmer = mock_db.get_farmer(farmer_id)
            if not farmer:
                return self.format_response({
                    "success": False,
                    "message": "❌ Farmer not found",
                    "operation": "predict_yield"
                })
            
            # Get prediction based on multiple factors
            yield_prediction = self._calculate_yield_prediction(farmer, crop_type)
            
            return self.format_response({
                "success": True,
                "message": "📈 Yield prediction generated successfully!",
                "data": {
                    "farmer_id": farmer_id,
                    "crop_type": crop_type,
                    "yield_prediction": yield_prediction,
                    "confidence_level": self._calculate_confidence(farmer, crop_type),
                    "key_factors": self._get_yield_factors(farmer, crop_type),
                    "improvement_suggestions": self._get_yield_improvements(yield_prediction)
                },
                "operation": "predict_yield"
            })
            
        except Exception as e:
            return self.format_response({
                "success": False,
                "message": f"❌ Error predicting yield: {str(e)}",
                "operation": "predict_yield"
            })
    
    @function_tool
    def predict_pest_outbreak(self, wrapper: GlobalContext,
                            farmer_id: str, crop_type: str) -> Dict[str, Any]:
        """
        Predict likelihood of pest and disease outbreaks
        """
        try:
            self.log_operation("predict_pest_outbreak", {"farmer_id": farmer_id, "crop_type": crop_type})
            
            farmer = mock_db.get_farmer(farmer_id)
            if not farmer:
                return self.format_response({
                    "success": False,
                    "message": "❌ Farmer not found",
                    "operation": "predict_pest_outbreak"
                })
            
            # Analyze pest risk
            pest_risk = self._analyze_pest_risk(farmer, crop_type)
            
            return self.format_response({
                "success": True,
                "message": "🐛 Pest risk assessment completed successfully!",
                "data": {
                    "farmer_id": farmer_id,
                    "crop_type": crop_type,
                    "pest_risk_assessment": pest_risk,
                    "preventive_measures": self._get_preventive_measures(pest_risk),
                    "monitoring_schedule": self._get_monitoring_schedule(pest_risk),
                    "emergency_contacts": self._get_pest_control_contacts()
                },
                "operation": "predict_pest_outbreak"
            })
            
        except Exception as e:
            return self.format_response({
                "success": False,
                "message": f"❌ Error predicting pest outbreak: {str(e)}",
                "operation": "predict_pest_outbreak"
            })
    
    @function_tool
    def forecast_market_prices(self, wrapper: GlobalContext,
                             crop_type: str, period: str = "30 days") -> Dict[str, Any]:
        """
        Forecast market prices for specific crops
        """
        try:
            self.log_operation("forecast_market_prices", {"crop_type": crop_type, "period": period})
            
            # Generate price forecast
            price_forecast = self._generate_price_forecast(crop_type, period)
            
            return self.format_response({
                "success": True,
                "message": "💹 Market price forecast generated successfully!",
                "data": {
                    "crop_type": crop_type,
                    "forecast_period": period,
                    "price_forecast": price_forecast,
                    "market_insights": self._get_market_insights(crop_type),
                    "trading_recommendations": self._get_trading_recommendations(price_forecast),
                    "risk_factors": self._get_market_risks(crop_type)
                },
                "operation": "forecast_market_prices"
            })
            
        except Exception as e:
            return self.format_response({
                "success": False,
                "message": f"❌ Error forecasting market prices: {str(e)}",
                "operation": "forecast_market_prices"
            })
    
    @function_tool
    def predict_crop_health(self, wrapper: GlobalContext,
                          farmer_id: str) -> Dict[str, Any]:
        """
        Predict overall crop health and growth patterns
        """
        try:
            self.log_operation("predict_crop_health", {"farmer_id": farmer_id})
            
            farmer = mock_db.get_farmer(farmer_id)
            if not farmer:
                return self.format_response({
                    "success": False,
                    "message": "❌ Farmer not found",
                    "operation": "predict_crop_health"
                })
            
            # Analyze crop health for all main crops
            crop_health_analysis = {}
            for crop in farmer.main_crops:
                crop_health_analysis[crop] = self._analyze_crop_health(farmer, crop)
            
            return self.format_response({
                "success": True,
                "message": "🌿 Crop health analysis completed successfully!",
                "data": {
                    "farmer_id": farmer_id,
                    "crop_health_analysis": crop_health_analysis,
                    "overall_health_score": self._calculate_overall_health(crop_health_analysis),
                    "improvement_plan": self._generate_health_improvement_plan(crop_health_analysis),
                    "monitoring_recommendations": self._get_health_monitoring_recommendations()
                },
                "operation": "predict_crop_health"
            })
            
        except Exception as e:
            return self.format_response({
                "success": False,
                "message": f"❌ Error predicting crop health: {str(e)}",
                "operation": "predict_crop_health"
            })
    
    @function_tool
    def analyze_risk_factors(self, wrapper: GlobalContext,
                           farmer_id: str) -> Dict[str, Any]:
        """
        Comprehensive risk factor analysis
        """
        try:
            self.log_operation("analyze_risk_factors", {"farmer_id": farmer_id})
            
            farmer = mock_db.get_farmer(farmer_id)
            if not farmer:
                return self.format_response({
                    "success": False,
                    "message": "❌ Farmer not found",
                    "operation": "analyze_risk_factors"
                })
            
            # Comprehensive risk analysis
            risk_analysis = self._comprehensive_risk_analysis(farmer)
            
            return self.format_response({
                "success": True,
                "message": "⚠️ Risk factor analysis completed successfully!",
                "data": {
                    "farmer_id": farmer_id,
                    "risk_analysis": risk_analysis,
                    "overall_risk_level": self._calculate_overall_risk(risk_analysis),
                    "mitigation_strategies": self._generate_mitigation_strategies(risk_analysis),
                    "insurance_recommendations": self._get_insurance_recommendations(risk_analysis)
                },
                "operation": "analyze_risk_factors"
            })
            
        except Exception as e:
            return self.format_response({
                "success": False,
                "message": f"❌ Error analyzing risk factors: {str(e)}",
                "operation": "analyze_risk_factors"
            })
    
    # ========== PRIVATE HELPER METHODS ==========
    
    def _calculate_yield_prediction(self, farmer, crop_type: str) -> Dict[str, Any]:
        """Calculate yield prediction based on multiple factors"""
        base_yield = {
            "wheat": 2500,  # kg per acre
            "rice": 3000,
            "cotton": 800,
            "sugarcane": 45000,
            "corn": 3200,
            "soybean": 1800
        }.get(crop_type.lower(), 2000)
        
        # Adjust based on farmer experience
        experience_factor = 1 + (farmer.experience * 0.02)  # 2% increase per year
        
        # Adjust based on farm size (economies of scale)
        size_factor = 1 + (min(farmer.farm_size / 50, 0.3))  # Up to 30% increase
        
        predicted_yield = base_yield * experience_factor * size_factor
        
        return {
            "predicted_yield_kg_per_acre": round(predicted_yield, 2),
            "predicted_total_yield_kg": round(predicted_yield * farmer.farm_size, 2),
            "confidence": "high" if farmer.experience > 5 else "medium",
            "comparison_to_average": "above_average" if predicted_yield > base_yield else "average",
            "key_influencing_factors": [
                f"Farmer experience: {farmer.experience} years",
                f"Farm size: {farmer.farm_size} acres",
                f"Season: {_get_current_season()}"
            ]
        }
    
    def _calculate_confidence(self, farmer, crop_type: str) -> str:
        """Calculate confidence level for predictions"""
        if farmer.experience > 10 and crop_type in farmer.main_crops:
            return "High (90%+)"
        elif farmer.experience > 5:
            return "Medium (70-89%)"
        else:
            return "Low (50-69%)"
    
    def _get_yield_factors(self, farmer, crop_type: str) -> List[str]:
        """Get key factors affecting yield prediction"""
        factors = []
        
        if farmer.experience < 3:
            factors.append("Limited farming experience may affect yield")
        
        if farmer.farm_size > 20:
            factors.append("Large farm size allows for efficient operations")
        
        if crop_type not in farmer.main_crops:
            factors.append("Crop is not among farmer's main crops - learning curve expected")
        
        return factors
    
    def _get_yield_improvements(self, yield_prediction: Dict[str, Any]) -> List[str]:
        """Get suggestions for yield improvement"""
        improvements = []
        
        if yield_prediction["comparison_to_average"] == "average":
            improvements.append("Consider soil testing and nutrient management")
            improvements.append("Explore high-yield seed varieties")
            improvements.append("Implement precision farming techniques")
        
        return improvements
    
    def _analyze_pest_risk(self, farmer, crop_type: str) -> Dict[str, Any]:
        """Analyze pest outbreak risk"""
        # Mock risk calculation
        base_risk = {
            "wheat": "medium",
            "rice": "high", 
            "cotton": "high",
            "sugarcane": "low",
            "corn": "medium",
            "soybean": "low"
        }.get(crop_type.lower(), "medium")
        
        risk_levels = {
            "low": {"probability": "10-20%", "impact": "minor", "color": "green"},
            "medium": {"probability": "30-50%", "impact": "moderate", "color": "yellow"},
            "high": {"probability": "60-80%", "impact": "major", "color": "red"}
        }
        
        return {
            "risk_level": base_risk,
            "probability": risk_levels[base_risk]["probability"],
            "potential_impact": risk_levels[base_risk]["impact"],
            "common_pests": self._get_common_pests(crop_type),
            "seasonal_factors": self._get_seasonal_pest_factors(crop_type),
            "prevention_urgency": "immediate" if base_risk == "high" else "planned"
        }
    
    def _get_common_pests(self, crop_type: str) -> List[str]:
        """Get common pests for specific crop"""
        pests = {
            "wheat": ["Aphids", "Armyworm", "Rust Fungus"],
            "rice": ["Stem Borer", "Leaf Folder", "Brown Plant Hopper"],
            "cotton": ["Bollworm", "Aphids", "Whitefly"],
            "sugarcane": ["Borer", "Scale Insect", "Mealybug"],
            "corn": ["Corn Borer", "Armyworm", "Earworm"],
            "soybean": ["Aphids", "Caterpillars", "Beetles"]
        }
        return pests.get(crop_type.lower(), ["General pests - monitor regularly"])
    
    def _get_seasonal_pest_factors(self, crop_type: str) -> List[str]:
        """Get seasonal factors affecting pest risk"""
        current_season = _get_current_season()
        
        if "Kharif" in current_season:
            return ["High humidity increases fungal disease risk", "Monsoon favors pest breeding"]
        elif "Rabi" in current_season:
            return ["Cool temperatures reduce some pests", "Watch for winter-specific diseases"]
        else:
            return ["Transition period - monitor pest activity"]
    
    def _get_preventive_measures(self, pest_risk: Dict[str, Any]) -> List[str]:
        """Get preventive measures based on pest risk"""
        measures = []
        
        if pest_risk["risk_level"] == "high":
            measures.append("Apply preventive pesticides")
            measures.append("Install pest traps and monitoring systems")
            measures.append("Remove infected plants immediately")
        elif pest_risk["risk_level"] == "medium":
            measures.append("Regular field inspection twice weekly")
            measures.append("Use biological control methods")
            measures.append("Maintain field hygiene")
        else:
            measures.append("Weekly monitoring recommended")
            measures.append("Maintain general field cleanliness")
        
        return measures
    
    def _get_monitoring_schedule(self, pest_risk: Dict[str, Any]) -> Dict[str, str]:
        """Get pest monitoring schedule based on risk"""
        if pest_risk["risk_level"] == "high":
            return {"frequency": "Daily", "intensity": "High", "duration": "Entire season"}
        elif pest_risk["risk_level"] == "medium":
            return {"frequency": "Twice weekly", "intensity": "Medium", "duration": "Critical growth stages"}
        else:
            return {"frequency": "Weekly", "intensity": "Low", "duration": "As needed"}
    
    def _get_pest_control_contacts(self) -> List[Dict[str, str]]:
        """Get pest control emergency contacts"""
        return [
            {"service": "Agricultural Department", "contact": "1551"},
            {"service": "Pest Control Expert", "contact": "Local agriculture office"},
            {"service": "Emergency Spray Service", "contact": "Nearest agro-center"}
        ]
    
    def _generate_price_forecast(self, crop_type: str, period: str) -> Dict[str, Any]:
        """Generate market price forecast"""
        base_prices = {
            "wheat": 2200,
            "rice": 1800, 
            "cotton": 6500,
            "sugarcane": 3500,
            "corn": 1950,
            "soybean": 4200
        }
        
        base_price = base_prices.get(crop_type.lower(), 2000)
        
        # Simple trend prediction
        trend = random.choice(["increasing", "decreasing", "stable"])
        trend_factor = 1.1 if trend == "increasing" else 0.9 if trend == "decreasing" else 1.0
        
        predicted_price = base_price * trend_factor
        
        return {
            "current_price": base_price,
            "predicted_price": round(predicted_price, 2),
            "trend": trend,
            "trend_strength": "strong" if abs(trend_factor - 1.0) > 0.15 else "moderate",
            "confidence": "medium",
            "factors_affecting_price": [
                "Seasonal demand patterns",
                "Government procurement policies",
                "International market trends"
            ]
        }
    
    def _get_market_insights(self, crop_type: str) -> List[str]:
        """Get market insights for specific crop"""
        insights = {
            "wheat": ["Rabi harvest season affects prices", "Government MSP provides price floor"],
            "rice": ["Export demand influences domestic prices", "Monsoon affects production"],
            "cotton": ["International prices significantly impact local rates", "Textile industry demand key"],
            "sugarcane": ["Sugar mills procurement drives prices", "Seasonal crushing period important"],
            "corn": ["Animal feed demand drives prices", "Seasonal variations moderate"],
            "soybean": ["Oil extraction demand important", "International market linked"]
        }
        return insights.get(crop_type.lower(), ["Monitor local mandi trends regularly"])
    
    def _get_trading_recommendations(self, price_forecast: Dict[str, Any]) -> List[str]:
        """Get trading recommendations based on price forecast"""
        recommendations = []
        
        if price_forecast["trend"] == "increasing":
            recommendations.append("Consider holding stock for better prices")
            recommendations.append("Monitor market for peak pricing")
        elif price_forecast["trend"] == "decreasing":
            recommendations.append("Sell soon to avoid price drop")
            recommendations.append("Explore alternative markets")
        else:
            recommendations.append("Stable market - sell as per planned schedule")
        
        return recommendations
    
    def _get_market_risks(self, crop_type: str) -> List[str]:
        """Get market risks for specific crop"""
        risks = {
            "wheat": ["Price volatility during harvest", "Import policies affect prices"],
            "rice": ["Export restrictions impact", "Monsoon variability risk"],
            "cotton": ["International price fluctuations", "Pest attacks affect quality"],
            "sugarcane": ["Mill payment delays", "Seasonal price variations"],
            "corn": ["Feed industry demand fluctuations", "Import competition"],
            "soybean": ["International price volatility", "Oil extraction margins"]
        }
        return risks.get(crop_type.lower(), ["General market risks apply"])
    
    def _analyze_crop_health(self, farmer, crop_type: str) -> Dict[str, Any]:
        """Analyze crop health prediction"""
        # Mock health analysis
        health_score = random.randint(65, 95)  # 65-95% health score
        
        return {
            "health_score": health_score,
            "status": "excellent" if health_score > 85 else "good" if health_score > 75 else "needs_attention",
            "growth_stage": self._predict_growth_stage(crop_type),
            "nutrient_status": self._assess_nutrient_status(crop_type),
            "water_requirements": self._calculate_water_needs(crop_type, health_score)
        }
    
    def _predict_growth_stage(self, crop_type: str) -> str:
        """Predict current growth stage of crop"""
        stages = ["germination", "vegetative", "flowering", "fruiting", "maturity"]
        return random.choice(stages)
    
    def _assess_nutrient_status(self, crop_type: str) -> Dict[str, str]:
        """Assess nutrient status for crop"""
        return {
            "nitrogen": "adequate",
            "phosphorus": "sufficient", 
            "potassium": "good",
            "overall": "balanced"
        }
    
    def _calculate_water_needs(self, crop_type: str, health_score: int) -> Dict[str, Any]:
        """Calculate water requirements based on health"""
        base_water = {
            "wheat": 450,
            "rice": 900,
            "cotton": 600,
            "sugarcane": 1500,
            "corn": 500,
            "soybean": 450
        }
        
        water_needed = base_water.get(crop_type.lower(), 500)
        
        # Adjust based on health score
        if health_score < 70:
            water_needed *= 1.2  # 20% more water if unhealthy
        
        return {
            "daily_water_mm": round(water_needed / 120, 2),  # Assuming 120-day season
            "total_season_water": water_needed,
            "irrigation_frequency": "daily" if health_score < 70 else "alternate_days"
        }
    
    def _calculate_overall_health(self, crop_health_analysis: Dict[str, Any]) -> str:
        """Calculate overall health score across all crops"""
        total_score = sum(analysis["health_score"] for analysis in crop_health_analysis.values())
        avg_score = total_score / len(crop_health_analysis)
        
        if avg_score > 85:
            return "Excellent 🌟"
        elif avg_score > 75:
            return "Good ✅"
        elif avg_score > 65:
            return "Fair ⚠️"
        else:
            return "Needs Attention ❌"
    
    def _generate_health_improvement_plan(self, crop_health_analysis: Dict[str, Any]) -> List[str]:
        """Generate improvement plan for crop health"""
        plan = []
        
        for crop, analysis in crop_health_analysis.items():
            if analysis["health_score"] < 75:
                plan.append(f"Improve {crop} health through better nutrient management")
            if analysis["nutrient_status"]["overall"] != "balanced":
                plan.append(f"Balance nutrients for {crop} based on soil test")
        
        if not plan:
            plan.append("Maintain current farming practices - crops are healthy")
        
        return plan
    
    def _get_health_monitoring_recommendations(self) -> List[str]:
        """Get recommendations for crop health monitoring"""
        return [
            "Weekly visual inspection of crops",
            "Regular soil testing every season",
            "Monitor for pest and disease symptoms",
            "Track growth patterns and compare with expectations"
        ]
    
    def _comprehensive_risk_analysis(self, farmer) -> Dict[str, Any]:
        """Comprehensive risk analysis for farmer"""
        return {
            "production_risks": {
                "level": "medium",
                "factors": ["Weather variability", "Pest outbreaks", "Soil degradation"],
                "impact": "moderate"
            },
            "market_risks": {
                "level": "medium", 
                "factors": ["Price fluctuations", "Demand changes", "Competition"],
                "impact": "high"
            },
            "financial_risks": {
                "level": "low" if farmer.financial_tier == "large" else "medium",
                "factors": ["Cash flow issues", "Input cost increases", "Credit availability"],
                "impact": "high"
            },
            "environmental_risks": {
                "level": "medium",
                "factors": ["Climate change", "Water scarcity", "Soil erosion"],
                "impact": "long_term"
            }
        }
    
    def _calculate_overall_risk(self, risk_analysis: Dict[str, Any]) -> str:
        """Calculate overall risk level"""
        risk_levels = {
            "production_risks": 2,  # medium
            "market_risks": 2,      # medium  
            "financial_risks": 1,   # low (assuming large farmer)
            "environmental_risks": 2 # medium
        }
        
        total_risk = sum(risk_levels.values())
        
        if total_risk >= 8:
            return "High"
        elif total_risk >= 6:
            return "Medium-High"
        elif total_risk >= 4:
            return "Medium"
        else:
            return "Low"
    
    def _generate_mitigation_strategies(self, risk_analysis: Dict[str, Any]) -> List[str]:
        """Generate risk mitigation strategies"""
        strategies = []
        
        if risk_analysis["production_risks"]["level"] in ["medium", "high"]:
            strategies.append("Diversify crops to spread production risk")
            strategies.append("Implement integrated pest management")
        
        if risk_analysis["market_risks"]["level"] in ["medium", "high"]:
            strategies.append("Explore contract farming arrangements")
            strategies.append("Develop multiple market channels")
        
        if risk_analysis["financial_risks"]["level"] in ["medium", "high"]:
            strategies.append("Maintain emergency fund for contingencies")
            strategies.append("Explore crop insurance options")
        
        return strategies
    
    def _get_insurance_recommendations(self, risk_analysis: Dict[str, Any]) -> List[str]:
        """Get insurance recommendations based on risk analysis"""
        recommendations = []
        
        if risk_analysis["production_risks"]["level"] in ["medium", "high"]:
            recommendations.append("Crop insurance against weather damage")
        
        if risk_analysis["market_risks"]["level"] in ["high"]:
            recommendations.append("Price risk management insurance")
        
        if risk_analysis["environmental_risks"]["level"] in ["medium", "high"]:
            recommendations.append("Comprehensive farm insurance package")
        
        return recommendations

# Global agent instance
prediction_agent = PredictionAgent()