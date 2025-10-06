"""
Global Context Models - All Pydantic models for data structure
"""

from pydantic import BaseModel, Field
from typing import Dict, List, Optional, Any
from datetime import datetime
from enum import Enum

class TransactionType(str, Enum):
    """Types of financial transactions"""
    INCOME = "income"
    EXPENSE = "expense"
    INVESTMENT = "investment"

class TransactionCategory(str, Enum):
    """Categories for transaction classification"""
    SEEDS = "seeds"
    FERTILIZER = "fertilizer"
    PESTICIDES = "pesticides"
    LABOR = "labor"
    IRRIGATION = "irrigation"
    EQUIPMENT = "equipment"
    CROP_SALES = "crop_sales"
    LIVESTOCK_SALES = "livestock_sales"

class SoilType(str, Enum):
    """Types of soil"""
    CLAY = "clay"
    SANDY = "sandy"
    LOAMY = "loamy"
    SILTY = "silty"

class WeatherCondition(str, Enum):
    """Weather conditions"""
    SUNNY = "sunny"
    CLOUDY = "cloudy"
    RAINY = "rainy"
    WINDY = "windy"

class FarmerProfile(BaseModel):
    """
    Farmer profile information
    """
    farmer_id: str = Field(..., description="Unique identifier for the farmer")
    name: str = Field(..., description="Full name of the farmer")
    phone: str = Field(..., description="Contact phone number")
    location: str = Field(..., description="Village/City name")
    farm_size: float = Field(..., gt=0, description="Farm size in acres")
    experience: int = Field(..., ge=0, description="Years of farming experience")
    main_crops: List[str] = Field(..., description="List of main crops grown")
    financial_tier: str = Field("small", description="small/medium/large")
    
    def formatted_farmer(self) -> str:
        """
        Format farmer info for agent context
        """
        return f"""
        🌾 Farmer Profile:
        - ID: {self.farmer_id}
        - Name: {self.name}
        - Phone: {self.phone}
        - Location: {self.location}
        - Farm Size: {self.farm_size} acres
        - Experience: {self.experience} years
        - Main Crops: {', '.join(self.main_crops)}
        - Financial Tier: {self.financial_tier}
        """

class TransactionRecord(BaseModel):
    """
    Financial transaction record
    Stores all transaction details
    """
    transaction_id: str = Field(..., description="Unique transaction ID")
    farmer_id: str = Field(..., description="Farmer who made transaction")
    type: TransactionType = Field(..., description="Transaction type")
    category: TransactionCategory = Field(..., description="Transaction category")
    amount: float = Field(..., gt=0, description="Transaction amount")
    description: str = Field(..., description="Detailed description")
    timestamp: str = Field(..., description="ISO format timestamp")
    location: str = Field(..., description="Where transaction occurred")

class SoilDataRecord(BaseModel):
    """
    Soil data record
    Stores soil test results and conditions
    """
    soil_id: str = Field(..., description="Unique soil data ID")
    farmer_id: str = Field(..., description="Farmer who recorded data")
    soil_type: SoilType = Field(..., description="Type of soil")
    ph_level: float = Field(..., ge=0, le=14, description="Soil pH level")
    moisture_content: float = Field(..., ge=0, le=100, description="Moisture percentage")
    nutrient_levels: Dict[str, float] = Field(..., description="N, P, K levels")
    location: str = Field(..., description="Field location")
    timestamp: str = Field(..., description="ISO format timestamp")

class WeatherDataRecord(BaseModel):
    """
    Weather data record
    Stores weather observations and forecasts
    """
    weather_id: str = Field(..., description="Unique weather data ID")
    farmer_id: str = Field(..., description="Farmer who recorded data")
    temperature: float = Field(..., description="Temperature in Celsius")
    humidity: float = Field(..., ge=0, le=100, description="Humidity percentage")
    rainfall: float = Field(..., ge=0, description="Rainfall in mm")
    wind_speed: float = Field(..., ge=0, description="Wind speed in km/h")
    weather_condition: WeatherCondition = Field(..., description="Weather condition")
    timestamp: str = Field(..., description="ISO format timestamp")

class LedgerData(BaseModel):
    """
    Main ledger data container
    """
    transactions: List[TransactionRecord] = Field(default_factory=list)
    soil_data: List[SoilDataRecord] = Field(default_factory=list)
    weather_data: List[WeatherDataRecord] = Field(default_factory=list)
    
    def get_recent_summary(self) -> str:
        """
        Get summary of recent activity
        """
        if not self.transactions:
            return "📊 No recent transactions recorded"
        
        recent_txns = self.transactions[-5:]  # Last 5 transactions
        summary = "📊 Recent Transactions:\n"
        for txn in recent_txns:
            emoji = "💸" if txn.type == TransactionType.EXPENSE else "💰"
            summary += f"{emoji} {txn.type.value}: ₹{txn.amount} for {txn.category.value}\n"
        
        return summary

class GlobalContext(BaseModel):
    """
    Main global context container
    """
    farmer: FarmerProfile = Field(..., description="Farmer profile information")
    ledger: LedgerData = Field(default_factory=LedgerData, description="Ledger data")
    current_season: str = Field(..., description="Current agricultural season")
    market_trends: Dict[str, Any] = Field(default_factory=dict, description="Market data")
    agent_config: str = Field("default", description="Agent configuration")
    
    class Config:
        arbitrary_types_allowed = True