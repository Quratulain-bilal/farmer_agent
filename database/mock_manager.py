"""
Mock Database Manager - Simulates database operations with realistic mock data
"""

from typing import Dict, List, Optional, Any
from datetime import datetime, timedelta
import random
from Context.global_context import FarmerProfile, TransactionRecord, SoilDataRecord, WeatherDataRecord
from Context.global_context import TransactionType, TransactionCategory, SoilType, WeatherCondition

class MockDatabase:
    """
    Mock database with realistic farming data
    Simulates database operations without actual database
    """
    
    def __init__(self):
        """Initialize with mock data"""
        self.farmers = {}
        self.transactions = []
        self.soil_data = []
        self.weather_data = []
        
        # Initialize with sample data
        self._initialize_sample_data()
    
    def _initialize_sample_data(self):
        """Initialize with realistic sample data"""
        # Sample farmers
        sample_farmers = [
            FarmerProfile(
                farmer_id="FARMER001",
                name="Rajesh Kumar",
                phone="+919876543210",
                location="Punjab",
                farm_size=25.5,
                experience=15,
                main_crops=["wheat", "rice", "cotton"],
                financial_tier="medium"
            ),
            FarmerProfile(
                farmer_id="FARMER002", 
                name="Suresh Patel",
                phone="+919876543211",
                location="Maharashtra",
                farm_size=12.0,
                experience=8,
                main_crops=["sugarcane", "cotton", "soybean"],
                financial_tier="small"
            ),
            FarmerProfile(
                farmer_id="FARMER003",
                name="Amit Singh",
                phone="+919876543212", 
                location="Uttar Pradesh",
                farm_size=45.0,
                experience=20,
                main_crops=["wheat", "sugarcane", "potato"],
                financial_tier="large"
            )
        ]
        
        for farmer in sample_farmers:
            self.farmers[farmer.farmer_id] = farmer
        
        # Sample transactions
        self._generate_sample_transactions()
        
        # Sample soil data
        self._generate_sample_soil_data()
        
        # Sample weather data  
        self._generate_sample_weather_data()
    
    def _generate_sample_transactions(self):
        """Generate realistic sample transactions"""
        farmer_ids = list(self.farmers.keys())
        categories = list(TransactionCategory)
        types = list(TransactionType)
        
        # Generate 20 sample transactions
        for i in range(20):
            farmer_id = random.choice(farmer_ids)
            transaction_type = random.choice(types)
            category = random.choice(categories)
            
            # Realistic amount ranges based on category and type
            amount_ranges = {
                "seeds": (500, 5000),
                "fertilizer": (1000, 8000),
                "pesticides": (500, 3000),
                "labor": (2000, 15000),
                "irrigation": (1000, 5000),
                "equipment": (5000, 50000),
                "crop_sales": (10000, 100000),
                "livestock_sales": (5000, 50000)
            }
            
            min_amt, max_amt = amount_ranges.get(category.value, (100, 10000))
            amount = random.uniform(min_amt, max_amt)
            
            descriptions = {
                "seeds": ["High-yield seeds purchase", "Organic seeds", "Hybrid seeds"],
                "fertilizer": ["NPK fertilizer", "Organic manure", "Urea purchase"],
                "pesticides": ["Insecticide spray", "Weed control", "Fungicide"],
                "labor": ["Harvesting labor", "Field preparation", "Irrigation work"],
                "irrigation": ["Diesel for pump", "Electricity bill", "Pipe repair"],
                "equipment": ["Tractor maintenance", "New sprayer", "Tool purchase"],
                "crop_sales": ["Wheat sale to mandi", "Rice wholesale", "Cotton auction"],
                "livestock_sales": ["Milk sales", "Cattle sale", "Poultry products"]
            }
            
            description = random.choice(descriptions.get(category.value, ["Farm transaction"]))
            
            transaction = TransactionRecord(
                transaction_id=f"TXN{1000 + i}",
                farmer_id=farmer_id,
                type=transaction_type,
                category=category,
                amount=round(amount, 2),
                description=description,
                timestamp=(datetime.now() - timedelta(days=random.randint(1, 90))).isoformat(),
                location="Farm"
            )
            
            self.transactions.append(transaction)
    
    def _generate_sample_soil_data(self):
        """Generate realistic sample soil data"""
        farmer_ids = list(self.farmers.keys())
        
        for i in range(15):
            farmer_id = random.choice(farmer_ids)
            soil_type = random.choice(list(SoilType))
            
            soil_data = SoilDataRecord(
                soil_id=f"SOIL{100 + i}",
                farmer_id=farmer_id,
                soil_type=soil_type,
                ph_level=round(random.uniform(5.5, 7.8), 1),
                moisture_content=round(random.uniform(25, 65), 1),
                nutrient_levels={
                    "nitrogen": round(random.uniform(15, 35), 1),
                    "phosphorus": round(random.uniform(10, 25), 1),
                    "potassium": round(random.uniform(20, 40), 1)
                },
                location=f"Field {random.choice(['A', 'B', 'C', 'D'])}",
                timestamp=(datetime.now() - timedelta(days=random.randint(1, 60))).isoformat()
            )
            
            self.soil_data.append(soil_data)
    
    def _generate_sample_weather_data(self):
        """Generate realistic sample weather data"""
        farmer_ids = list(self.farmers.keys())
        
        for i in range(20):
            farmer_id = random.choice(farmer_ids)
            weather_condition = random.choice(list(WeatherCondition))
            
            # Location-based temperature ranges
            temp_ranges = {
                "Punjab": (15, 35),
                "Maharashtra": (20, 38),
                "Uttar Pradesh": (18, 36),
                "Karnataka": (22, 32)
            }
            
            farmer = self.farmers[farmer_id]
            min_temp, max_temp = temp_ranges.get(farmer.location, (20, 35))
            
            weather_data = WeatherDataRecord(
                weather_id=f"WTH{200 + i}",
                farmer_id=farmer_id,
                temperature=round(random.uniform(min_temp, max_temp), 1),
                humidity=random.randint(40, 85),
                rainfall=round(random.uniform(0, 25), 1),
                wind_speed=round(random.uniform(5, 20), 1),
                weather_condition=weather_condition,
                timestamp=(datetime.now() - timedelta(days=random.randint(1, 30))).isoformat()
            )
            
            self.weather_data.append(weather_data)
    
    # Farmer operations
    def get_farmer(self, farmer_id: str) -> Optional[FarmerProfile]:
        """Get farmer by ID"""
        return self.farmers.get(farmer_id)
    
    def save_farmer(self, farmer: FarmerProfile) -> bool:
        """Save farmer data"""
        self.farmers[farmer.farmer_id] = farmer
        return True
    
    def get_all_farmers(self) -> List[FarmerProfile]:
        """Get all farmers"""
        return list(self.farmers.values())
    
    # Transaction operations
    def save_transaction(self, transaction: TransactionRecord) -> bool:
        """Save transaction"""
        self.transactions.append(transaction)
        return True
    
    def get_farmer_transactions(self, farmer_id: str) -> List[TransactionRecord]:
        """Get transactions for specific farmer"""
        return [t for t in self.transactions if t.farmer_id == farmer_id]
    
    def get_transactions_by_category(self, category: TransactionCategory) -> List[TransactionRecord]:
        """Get transactions by category"""
        return [t for t in self.transactions if t.category == category]
    
    def get_recent_transactions(self, days: int = 30) -> List[TransactionRecord]:
        """Get recent transactions"""
        cutoff_date = datetime.now() - timedelta(days=days)
        return [t for t in self.transactions if datetime.fromisoformat(t.timestamp) > cutoff_date]
    
    # Soil data operations
    def save_soil_data(self, soil_data: SoilDataRecord) -> bool:
        """Save soil data"""
        self.soil_data.append(soil_data)
        return True
    
    def get_farmer_soil_data(self, farmer_id: str) -> List[SoilDataRecord]:
        """Get soil data for specific farmer"""
        return [s for s in self.soil_data if s.farmer_id == farmer_id]
    
    def get_recent_soil_data(self, days: int = 60) -> List[SoilDataRecord]:
        """Get recent soil data"""
        cutoff_date = datetime.now() - timedelta(days=days)
        return [s for s in self.soil_data if datetime.fromisoformat(s.timestamp) > cutoff_date]
    
    # Weather data operations
    def save_weather_data(self, weather_data: WeatherDataRecord) -> bool:
        """Save weather data"""
        self.weather_data.append(weather_data)
        return True
    
    def get_farmer_weather_data(self, farmer_id: str) -> List[WeatherDataRecord]:
        """Get weather data for specific farmer"""
        return [w for w in self.weather_data if w.farmer_id == farmer_id]
    
    def get_recent_weather_data(self, days: int = 30) -> List[WeatherDataRecord]:
        """Get recent weather data"""
        cutoff_date = datetime.now() - timedelta(days=days)
        return [w for w in self.weather_data if datetime.fromisoformat(w.timestamp) > cutoff_date]
    
    # Analytics methods
    def get_financial_summary(self, farmer_id: str) -> Dict[str, Any]:
        """Get financial summary for farmer"""
        transactions = self.get_farmer_transactions(farmer_id)
        
        total_income = sum(t.amount for t in transactions if t.type == TransactionType.INCOME)
        total_expense = sum(t.amount for t in transactions if t.type == TransactionType.EXPENSE)
        net_profit = total_income - total_expense
        
        # Category breakdown
        category_breakdown = {}
        for txn in transactions:
            if txn.type == TransactionType.EXPENSE:
                category = txn.category.value
                category_breakdown[category] = category_breakdown.get(category, 0) + txn.amount
        
        return {
            "total_income": total_income,
            "total_expense": total_expense,
            "net_profit": net_profit,
            "transaction_count": len(transactions),
            "category_breakdown": category_breakdown,
            "profit_margin": (net_profit / total_income * 100) if total_income > 0 else 0
        }
    
    def get_soil_health_summary(self, farmer_id: str) -> Dict[str, Any]:
        """Get soil health summary for farmer"""
        soil_data = self.get_farmer_soil_data(farmer_id)
        
        if not soil_data:
            return {"message": "No soil data available"}
        
        latest_soil = soil_data[-1]  # Most recent
        
        # Calculate soil health score
        ph_score = 100 - abs(latest_soil.ph_level - 6.5) * 10  # Optimal pH 6.5
        moisture_score = min(latest_soil.moisture_content, 100)
        nutrient_score = (
            latest_soil.nutrient_levels["nitrogen"] +
            latest_soil.nutrient_levels["phosphorus"] +
            latest_soil.nutrient_levels["potassium"]
        ) / 3
        
        overall_score = (ph_score + moisture_score + nutrient_score) / 3
        
        return {
            "latest_reading": latest_soil,
            "health_score": round(overall_score, 1),
            "status": "Excellent" if overall_score > 80 else "Good" if overall_score > 60 else "Needs Attention",
            "recommendations": self._generate_soil_recommendations(latest_soil)
        }
    
    def _generate_soil_recommendations(self, soil_data: SoilDataRecord) -> List[str]:
        """Generate soil recommendations based on data"""
        recommendations = []
        
        if soil_data.ph_level < 6.0:
            recommendations.append("Add lime to increase soil pH")
        elif soil_data.ph_level > 7.5:
            recommendations.append("Add sulfur to decrease soil pH")
        
        if soil_data.moisture_content < 40:
            recommendations.append("Increase irrigation frequency")
        elif soil_data.moisture_content > 60:
            recommendations.append("Improve drainage to prevent waterlogging")
        
        nutrients = soil_data.nutrient_levels
        if nutrients["nitrogen"] < 20:
            recommendations.append("Apply nitrogen-rich fertilizers")
        if nutrients["phosphorus"] < 15:
            recommendations.append("Add phosphate fertilizers")
        if nutrients["potassium"] < 25:
            recommendations.append("Apply potash fertilizers")
        
        if not recommendations:
            recommendations.append("Soil conditions are optimal - maintain current practices")
        
        return recommendations

# Global database instance
mock_db = MockDatabase()