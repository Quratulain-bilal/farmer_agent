"""
Advisory Agent - Provides AI-powered farming recommendations
Uses mock AI for intelligent farming advice
"""

from typing import Dict, Any, List
from datetime import datetime
import random
from Context.global_context import GlobalContext
from database.mock_manager import mock_db
from utils._helpers import _get_current_season, _format_currency

def function_tool(func):
    """Decorator to mark methods as function tools"""
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    wrapper.is_function_tool = True
    return wrapper

class AdvisoryAgent:  
    def __init__(self):
        
        self.name = "advisory_agent"
        self.description = "AI-powered farm advisory agent"
        self.supported_operations = [
            "get_ai_advice",
            "suggest_crops", 
            "analyze_spending",
            "optimize_operations"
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
        Get formatted instructions for advisory agent
        """
        return """
## Role: AI Farming Advisor
You provide intelligent farming recommendations using AI analysis.
Help farmers make better decisions based on their data and conditions.
        """
    
    @function_tool
    async def get_ai_advice(self, wrapper: GlobalContext,
                          farmer_id: str, question: str) -> Dict[str, Any]:
        """
        Get AI-powered farming advice
        """
        try:
            self.log_operation("get_ai_advice", {"farmer_id": farmer_id, "question": question})
            
            farmer = mock_db.get_farmer(farmer_id)
            if not farmer:
                return self.format_response({
                    "success": False,
                    "message": "❌ Farmer not found",
                    "operation": "get_ai_advice"
                })
            
            # Generate AI advice using mock AI
            ai_advice = self._generate_mock_ai_advice(question, farmer)
            
            return self.format_response({
                "success": True,
                "message": "🤖 AI advice generated successfully!",
                "data": {
                    "farmer_id": farmer_id,
                    "question": question,
                    "ai_advice": ai_advice,
                    "model_used": "Mock AI Model v1.0",
                    "confidence": "high",
                    "follow_up_questions": self._generate_follow_up_questions(question)
                },
                "operation": "get_ai_advice"
            })
            
        except Exception as e:
            return self.format_response({
                "success": False,
                "message": f"❌ Error getting AI advice: {str(e)}",
                "operation": "get_ai_advice"
            })
    
    @function_tool
    async def suggest_crops(self, wrapper: GlobalContext,
                          farmer_id: str, season: str = None) -> Dict[str, Any]:
        """
        AI-powered crop suggestions
        """
        try:
            self.log_operation("suggest_crops", {"farmer_id": farmer_id, "season": season})
            
            farmer = mock_db.get_farmer(farmer_id)
            if not farmer:
                return self.format_response({
                    "success": False,
                    "message": "❌ Farmer not found",
                    "operation": "suggest_crops"
                })
            
            # Get AI-powered crop suggestions
            crop_suggestions = self._generate_crop_suggestions(farmer, season)
            
            return self.format_response({
                "success": True,
                "message": "🌾 AI crop suggestions generated!",
                "data": {
                    "farmer_id": farmer_id,
                    "season": season or _get_current_season(),
                    "ai_suggestions": crop_suggestions,
                    "reasoning": "Based on farm size, experience, and local conditions",
                    "model_used": "Mock AI Model v1.0"
                },
                "operation": "suggest_crops"
            })
            
        except Exception as e:
            return self.format_response({
                "success": False,
                "message": f"❌ Error generating crop suggestions: {str(e)}",
                "operation": "suggest_crops"
            })
    
    @function_tool
    async def analyze_spending(self, wrapper: GlobalContext,
                            farmer_id: str) -> Dict[str, Any]:
        """
        Analyze spending patterns and suggest optimizations
        """
        try:
            self.log_operation("analyze_spending", {"farmer_id": farmer_id})
            
            # Get financial data
            transactions = mock_db.get_farmer_transactions(farmer_id)
            
            if not transactions:
                return self.format_response({
                    "success": True,
                    "message": "💰 No spending data available for analysis",
                    "data": {
                        "farmer_id": farmer_id,
                        "analysis": "Insufficient data for spending analysis"
                    },
                    "operation": "analyze_spending"
                })
            
            # Analyze spending patterns
            spending_analysis = self._analyze_spending_patterns(transactions)
            
            return self.format_response({
                "success": True,
                "message": "💰 Spending analysis completed!",
                "data": {
                    "farmer_id": farmer_id,
                    "spending_analysis": spending_analysis,
                    "optimization_suggestions": self._generate_optimization_suggestions(spending_analysis),
                    "savings_potential": self._calculate_savings_potential(spending_analysis)
                },
                "operation": "analyze_spending"
            })
            
        except Exception as e:
            return self.format_response({
                "success": False,
                "message": f"❌ Error analyzing spending: {str(e)}",
                "operation": "analyze_spending"
            })
    
    @function_tool
    async def optimize_operations(self, wrapper: GlobalContext,
                               farmer_id: str) -> Dict[str, Any]:
        """
        Optimize farm operations for better efficiency
        """
        try:
            self.log_operation("optimize_operations", {"farmer_id": farmer_id})
            
            farmer = mock_db.get_farmer(farmer_id)
            if not farmer:
                return self.format_response({
                    "success": False,
                    "message": "❌ Farmer not found",
                    "operation": "optimize_operations"
                })
            
            # Generate optimization recommendations
            optimizations = self._generate_operation_optimizations(farmer)
            
            return self.format_response({
                "success": True,
                "message": "⚡ Operation optimizations generated!",
                "data": {
                    "farmer_id": farmer_id,
                    "optimizations": optimizations,
                    "expected_benefits": self._calculate_expected_benefits(optimizations),
                    "implementation_timeline": "1-3 months"
                },
                "operation": "optimize_operations"
            })
            
        except Exception as e:
            return self.format_response({
                "success": False,
                "message": f"❌ Error optimizing operations: {str(e)}",
                "operation": "optimize_operations"
            })
    
    # ========== MOCK AI METHODS ==========
    
    def _generate_mock_ai_advice(self, question: str, farmer) -> Dict[str, Any]:
        """Generate mock AI advice based on question"""
        
        advice_templates = {
            "crop": f"""
Based on your farm in {farmer.location} with {farmer.farm_size} acres, here's my advice:

🌱 **Crop Selection**: Consider diversifying with {random.choice(['soybean', 'corn', 'pulses'])} alongside your main crops.
💧 **Water Management**: Implement drip irrigation to save 30% water.
💰 **Cost Optimization**: Bulk purchase inputs during off-season for better prices.
📈 **Market Strategy**: Stagger planting for continuous harvest and better prices.

**Expected Impact**: 15-20% yield improvement potential.
            """,
            
            "soil": """
🌱 **Soil Health Recommendations**:

1. **Soil Testing**: Conduct comprehensive soil testing every season
2. **Organic Matter**: Add 2-3 tons of organic compost per acre
3. **pH Balance**: Maintain pH between 6.0-7.0 for optimal growth
4. **Crop Rotation**: Implement 3-year crop rotation cycle

**Immediate Actions**:
- Apply balanced NPK fertilizer
- Use green manure crops
- Practice conservation tillage
            """,
            
            "financial": """
💰 **Financial Optimization**:

**Cost Reduction**:
- Group input purchases with neighboring farmers (save 10-15%)
- Use renewable energy for irrigation (save 20% electricity)
- Implement precision farming (reduce input waste)

**Revenue Enhancement**:
- Explore contract farming for better prices
- Add value-added products (processing)
- Diversify income streams

**Expected Savings**: ₹15,000-25,000 per acre annually
            """,
            
            "general": f"""
🤖 **AI Farming Advice for {farmer.name}**:

**Farm Profile**: {farmer.experience} years experience, {farmer.farm_size} acres in {farmer.location}

**Key Recommendations**:
1. **Technology Adoption**: Use mobile apps for market price tracking
2. **Sustainable Practices**: Implement integrated pest management
3. **Financial Planning**: Maintain detailed expense records
4. **Market Intelligence**: Follow commodity price trends

**Growth Opportunities**:
- Organic farming certification
- Direct-to-consumer sales
- Agri-tourism potential

**Risk Management**: 
- Crop insurance for weather protection
- Diversified crop portfolio
            """
        }
        
        # Determine advice type based on question keywords
        question_lower = question.lower()
        if any(word in question_lower for word in ['crop', 'plant', 'seed']):
            advice_type = "crop"
        elif any(word in question_lower for word in ['soil', 'land', 'fert']):
            advice_type = "soil"
        elif any(word in question_lower for word in ['money', 'cost', 'price', 'profit']):
            advice_type = "financial"
        else:
            advice_type = "general"
        
        return {
            "advice": advice_templates[advice_type],
            "tokens_used": random.randint(150, 300),
            "response_time": "instant",
            "ai_model": "Mock AI Model v1.0",
            "confidence_score": random.randint(85, 95)
        }
    
    def _generate_crop_suggestions(self, farmer, season: str) -> Dict[str, Any]:
        """Generate crop suggestions based on farmer profile"""
        
        location_crops = {
            "Punjab": ["wheat", "rice", "cotton", "sugarcane", "maize"],
            "Maharashtra": ["sugarcane", "cotton", "soybean", "pulses", "fruits"],
            "Karnataka": ["coffee", "rice", "ragi", "sugarcane", "cotton"],
            "Uttar Pradesh": ["wheat", "rice", "sugarcane", "potato", "pulses"]
        }
        
        suitable_crops = location_crops.get(farmer.location, ["wheat", "rice", "pulses"])
        
        # Filter based on season
        current_season = season or _get_current_season()
        if "Kharif" in current_season:
            season_crops = ["rice", "cotton", "soybean", "maize", "pulses"]
        else:  # Rabi
            season_crops = ["wheat", "barley", "mustard", "chickpea", "potato"]
        
        # Intersect location and season crops
        recommended_crops = list(set(suitable_crops) & set(season_crops))
        
        if not recommended_crops:
            recommended_crops = suitable_crops[:3]
        
        return {
            "primary_crops": recommended_crops[:3],
            "alternative_crops": [c for c in suitable_crops if c not in recommended_crops][:2],
            "reasoning": f"Selected based on {farmer.location} climate and {current_season} season suitability",
            "profitability_ranking": self._rank_crop_profitability(recommended_crops),
            "risk_assessment": "Low to moderate risk for all recommended crops"
        }
    
    def _rank_crop_profitability(self, crops: List[str]) -> List[Dict[str, Any]]:
        """Rank crops by profitability"""
        base_profits = {
            "wheat": 25000, "rice": 30000, "cotton": 45000, "sugarcane": 60000,
            "soybean": 28000, "maize": 22000, "pulses": 32000, "potato": 40000
        }
        
        rankings = []
        for crop in crops:
            base_profit = base_profits.get(crop, 25000)
            # Add some variation
            profit = base_profit + random.randint(-5000, 10000)
            rankings.append({
                "crop": crop,
                "estimated_profit_per_acre": profit,
                "risk_level": random.choice(["low", "medium", "high"]),
                "market_demand": random.choice(["high", "medium", "stable"])
            })
        
        # Sort by profit
        rankings.sort(key=lambda x: x["estimated_profit_per_acre"], reverse=True)
        return rankings
    
    def _analyze_spending_patterns(self, transactions) -> Dict[str, Any]:
        """Analyze spending patterns from transactions"""
        expense_categories = {}
        total_expense = 0
        
        for txn in transactions:
            if hasattr(txn, 'type') and txn.type.value == "expense":
                category = txn.category.value
                amount = txn.amount
                expense_categories[category] = expense_categories.get(category, 0) + amount
                total_expense += amount
        
        # Calculate percentages
        category_percentages = {}
        for category, amount in expense_categories.items():
            category_percentages[category] = (amount / total_expense * 100) if total_expense > 0 else 0
        
        return {
            "total_expense": total_expense,
            "category_breakdown": expense_categories,
            "category_percentages": category_percentages,
            "largest_expense_category": max(expense_categories, key=expense_categories.get) if expense_categories else "N/A",
            "spending_efficiency": self._assess_spending_efficiency(expense_categories)
        }
    
    def _assess_spending_efficiency(self, expenses: Dict[str, float]) -> str:
        """Assess spending efficiency"""
        total = sum(expenses.values())
        if total == 0:
            return "No data"
        
        # High fertilizer spending might indicate inefficiency
        fertilizer_ratio = expenses.get('fertilizer', 0) / total
        if fertilizer_ratio > 0.4:
            return "Needs improvement"
        elif fertilizer_ratio > 0.3:
            return "Moderate"
        else:
            return "Efficient"
    
    def _generate_optimization_suggestions(self, spending_analysis: Dict[str, Any]) -> List[str]:
        """Generate spending optimization suggestions"""
        suggestions = []
        
        categories = spending_analysis.get("category_breakdown", {})
        total = spending_analysis.get("total_expense", 0)
        
        if total == 0:
            return ["Start tracking expenses to get optimization suggestions"]
        
        # Fertilizer optimization
        if categories.get('fertilizer', 0) / total > 0.35:
            suggestions.append("Optimize fertilizer usage through soil testing")
            suggestions.append("Consider organic alternatives to reduce chemical costs")
        
        # Labor optimization
        if categories.get('labor', 0) / total > 0.3:
            suggestions.append("Mechanize operations to reduce labor costs")
            suggestions.append("Train workers for multi-skilling")
        
        # General suggestions
        suggestions.append("Bulk purchase inputs during off-season")
        suggestions.append("Join farmer cooperatives for better prices")
        suggestions.append("Implement precision agriculture techniques")
        
        return suggestions
    
    def _calculate_savings_potential(self, spending_analysis: Dict[str, Any]) -> Dict[str, Any]:
        """Calculate potential savings"""
        total = spending_analysis.get("total_expense", 0)
        
        if total == 0:
            return {"estimated_savings": 0, "savings_percentage": 0}
        
        # Estimate 10-20% savings potential
        savings_percentage = random.uniform(10, 20)
        estimated_savings = total * (savings_percentage / 100)
        
        return {
            "estimated_savings": round(estimated_savings, 2),
            "savings_percentage": round(savings_percentage, 1),
            "payback_period": "3-6 months",
            "implementation_cost": "Low to moderate"
        }
    
    def _generate_operation_optimizations(self, farmer) -> List[Dict[str, Any]]:
        """Generate farm operation optimizations"""
        optimizations = [
            {
                "area": "Irrigation",
                "recommendation": "Implement drip irrigation system",
                "benefit": "Save 30-40% water, increase yield by 15%",
                "cost": "Moderate",
                "timeline": "2-3 months"
            },
            {
                "area": "Soil Management",
                "recommendation": "Adopt precision farming techniques",
                "benefit": "Reduce fertilizer usage by 25%, improve soil health",
                "cost": "Low",
                "timeline": "1-2 months"
            },
            {
                "area": "Crop Management",
                "recommendation": "Implement integrated pest management",
                "benefit": "Reduce pesticide costs by 40%, better crop quality",
                "cost": "Low",
                "timeline": "Immediate"
            },
            {
                "area": "Market Linkage",
                "recommendation": "Develop direct buyer relationships",
                "benefit": "Increase profit margins by 20-30%",
                "cost": "Low",
                "timeline": "3-6 months"
            }
        ]
        
        return optimizations
    
    def _calculate_expected_benefits(self, optimizations: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Calculate expected benefits from optimizations"""
        total_benefit = sum([random.randint(15000, 40000) for _ in optimizations])
        implementation_cost = sum([random.randint(5000, 20000) for _ in optimizations])
        
        return {
            "estimated_annual_benefit": total_benefit,
            "implementation_cost": implementation_cost,
            "roi_percentage": round((total_benefit / implementation_cost * 100), 1) if implementation_cost > 0 else 0,
            "payback_period_months": random.randint(6, 18)
        }
    
    def _generate_follow_up_questions(self, original_question: str) -> List[str]:
        """Generate relevant follow-up questions"""
        question_types = {
            "crop": [
                "What is the ideal planting time for these crops?",
                "What fertilizer schedule do you recommend?",
                "How much water do these crops need?"
            ],
            "financial": [
                "What are the expected costs and returns?",
                "Are there government subsidies available?",
                "What is the market demand for these crops?"
            ],
            "general": [
                "What are the common challenges I might face?",
                "How can I improve soil health for better yield?",
                "What sustainable practices do you recommend?"
            ]
        }
        
        # Simple keyword matching for question type
        if any(word in original_question.lower() for word in ['crop', 'plant', 'seed']):
            return question_types["crop"]
        elif any(word in original_question.lower() for word in ['cost', 'price', 'profit', 'money']):
            return question_types["financial"]
        else:
            return question_types["general"]

# Global agent instance
advisory_agent = AdvisoryAgent()