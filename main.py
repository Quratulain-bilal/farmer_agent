"""
Main Farm AI System - Simple version without base agent
"""

import asyncio
from typing import Dict, Any
from agents.ledger_agent import ledger_agent
from agents.sensor_agent import sensor_agent
from agents.prediction_agent import prediction_agent
from agents.advisory_agent import advisory_agent
from Context.global_context import GlobalContext, FarmerProfile
from database.mock_manager import mock_db
from utils._helpers import _get_current_season

class FarmAISystem:
    def __init__(self):
        self.agents = {
            'ledger': ledger_agent,
            'sensor': sensor_agent, 
            'prediction': prediction_agent,
            'advisory': advisory_agent
        }
        self.current_farmer = None
        self.context = None
    
    async def initialize_system(self, farmer_id: str = "FARMER001"):
        try:
            self.current_farmer = mock_db.get_farmer(farmer_id)
            if not self.current_farmer:
                self.current_farmer = FarmerProfile(
                    farmer_id=farmer_id,
                    name="Rajesh Kumar",
                    phone="+919876543210",
                    location="Punjab",
                    farm_size=25.5,
                    experience=15,
                    main_crops=["wheat", "rice", "cotton"],
                    financial_tier="medium"
                )
            
            self.context = GlobalContext(
                farmer=self.current_farmer,
                current_season=_get_current_season(),
                market_trends={"wheat": "stable", "rice": "increasing"},
                agent_config="enhanced"
            )
            
            print("✅ Farm AI System initialized successfully!")
            return True
            
        except Exception as e:
            print(f"❌ System initialization failed: {e}")
            return False
    
    async def process_farm_cycle(self, operation_data: Dict[str, Any]) -> Dict[str, Any]:
        try:
            results = {}
            
            # Step 1: Sensor Agent
            print("🔍 Step 1: Collecting sensor data...")
            if 'location' in operation_data:
                sensor_result = await self.agents['sensor'].get_live_weather(
                    self.context, operation_data['location']
                )
                results['sensor'] = sensor_result
            
            # Step 2: Ledger Agent
            print("📊 Step 2: Recording in ledger...")
            ledger_result = {}
            if 'transaction' in operation_data:
                txn_data = operation_data['transaction']
                ledger_result['transaction'] = self.agents['ledger'].record_transaction(
                    self.context,
                    farmer_id=self.current_farmer.farmer_id,
                    amount=txn_data['amount'],
                    category=txn_data['category'],
                    description=txn_data['description'],
                    transaction_type=txn_data.get('type', 'expense')
                )
            
            if 'soil_data' in operation_data:
                soil_data = operation_data['soil_data']
                ledger_result['soil'] = self.agents['ledger'].record_soil_data(
                    self.context,
                    farmer_id=self.current_farmer.farmer_id,
                    **soil_data
                )
            
            ledger_result['finance'] = self.agents['ledger'].get_financial_summary(
                self.context, self.current_farmer.farmer_id
            )
            results['ledger'] = ledger_result
            
            # Step 3: Prediction Agent
            print("📈 Step 3: Making predictions...")
            prediction_result = {}
            for crop in self.current_farmer.main_crops:
                prediction_result[f'yield_{crop}'] = self.agents['prediction'].predict_yield(
                    self.context, self.current_farmer.farmer_id, crop
                )
                prediction_result[f'pest_{crop}'] = self.agents['prediction'].predict_pest_outbreak(
                    self.context, self.current_farmer.farmer_id, crop
                )
            results['prediction'] = prediction_result
            
            # Step 4: Advisory Agent
            print("🤖 Step 4: Getting AI advice...")
            advisory_result = {}
            advisory_result['general_advice'] = await self.agents['advisory'].get_ai_advice(
                self.context, self.current_farmer.farmer_id, 
                "Based on my farm data, what should I focus on?"
            )
            results['advisory'] = advisory_result
            
            return {
                "success": True,
                "message": "🎯 Complete farm analysis completed!",
                "results": results,
                "farmer_id": self.current_farmer.farmer_id
            }
            
        except Exception as e:
            return {
                "success": False,
                "message": f"❌ Farm cycle processing failed: {str(e)}",
                "results": {}
            }

# Global system instance
farm_system = FarmAISystem()

async def main():
    await farm_system.initialize_system("FARMER001")
    
    operation_data = {
        "location": "Punjab, India",
        "transaction": {
            "amount": 5000,
            "category": "fertilizer",
            "description": "Organic fertilizer purchase",
            "type": "expense"
        },
        "soil_data": {
            "soil_type": "loamy",
            "ph_level": 6.8,
            "moisture_content": 45.5,
            "nitrogen": 25.0,
            "phosphorus": 18.0,
            "potassium": 30.0,
            "location": "Field A"
        }
    }
    
    result = await farm_system.process_farm_cycle(operation_data)
    print(f"Success: {result['success']}")
    print(f"Message: {result['message']}")

if __name__ == "__main__":
    asyncio.run(main())