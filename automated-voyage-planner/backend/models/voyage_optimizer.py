import numpy as np
import pandas as pd
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass
from datetime import datetime, timedelta
import logging

@dataclass
class VoyageParameters:
    """Data class for voyage parameters"""
    origin: str
    destination: str
    vessel_type: str
    cargo_type: str
    departure_date: datetime
    vessel_speed: float = 12.0  # knots
    fuel_consumption: float = 30.0  # tons per day
    cargo_capacity: float = 50000.0  # tons

@dataclass
class RoutePoint:
    """Data class for route points"""
    lat: float
    lon: float
    timestamp: datetime
    weather_conditions: Dict
    fuel_consumption: float
    distance_from_previous: float

@dataclass
class VoyagePlan:
    """Data class for complete voyage plan"""
    route_points: List[RoutePoint]
    total_distance: float
    total_duration: timedelta
    total_fuel_consumption: float
    estimated_cost: float
    weather_risks: List[str]
    optimization_score: float

class VoyageOptimizer:
    """Main class for voyage optimization"""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.weather_risk_thresholds = {
            'wind_speed': 25.0,  # knots
            'wave_height': 4.0,  # meters
            'visibility': 5.0,   # nautical miles
        }
        
    def create_plan(self, route_data: Dict, weather_data: Dict, 
                   bunker_prices: Dict, port_info: Dict) -> VoyagePlan:
        """
        Create an optimized voyage plan
        
        Args:
            route_data: Optimized route information
            weather_data: Weather forecast data
            bunker_prices: Current bunker fuel prices
            port_info: Port information for origin and destination
            
        Returns:
            VoyagePlan: Complete voyage plan
        """
        try:
            # Extract route points
            route_points = self._process_route_points(route_data, weather_data)
            
            # Calculate voyage metrics
            total_distance = self._calculate_total_distance(route_points)
            total_duration = self._calculate_total_duration(route_points)
            total_fuel = self._calculate_fuel_consumption(route_points)
            
            # Estimate costs
            estimated_cost = self._estimate_voyage_cost(
                total_fuel, bunker_prices, port_info
            )
            
            # Identify weather risks
            weather_risks = self._identify_weather_risks(route_points)
            
            # Calculate optimization score
            optimization_score = self._calculate_optimization_score(
                route_points, weather_risks, estimated_cost
            )
            
            return VoyagePlan(
                route_points=route_points,
                total_distance=total_distance,
                total_duration=total_duration,
                total_fuel_consumption=total_fuel,
                estimated_cost=estimated_cost,
                weather_risks=weather_risks,
                optimization_score=optimization_score
            )
            
        except Exception as e:
            self.logger.error(f"Error creating voyage plan: {str(e)}")
            raise
    
    def _process_route_points(self, route_data: Dict, weather_data: Dict) -> List[RoutePoint]:
        """Process route points with weather data"""
        route_points = []
        
        for point in route_data.get('points', []):
            # Get weather data for this point
            weather = self._get_weather_at_point(point, weather_data)
            
            # Calculate fuel consumption based on weather conditions
            fuel_consumption = self._calculate_point_fuel_consumption(point, weather)
            
            route_point = RoutePoint(
                lat=point['lat'],
                lon=point['lon'],
                timestamp=datetime.fromisoformat(point['timestamp']),
                weather_conditions=weather,
                fuel_consumption=fuel_consumption,
                distance_from_previous=point.get('distance_from_previous', 0)
            )
            route_points.append(route_point)
        
        return route_points
    
    def _get_weather_at_point(self, point: Dict, weather_data: Dict) -> Dict:
        """Get weather conditions at a specific point"""
        lat, lon = point['lat'], point['lon']
        timestamp = datetime.fromisoformat(point['timestamp'])
        
        # Find closest weather data point
        closest_weather = None
        min_distance = float('inf')
        
        for weather_point in weather_data.get('forecast', []):
            distance = self._calculate_distance(
                lat, lon, 
                weather_point['lat'], weather_point['lon']
            )
            if distance < min_distance:
                min_distance = distance
                closest_weather = weather_point
        
        return closest_weather or {}
    
    def _calculate_point_fuel_consumption(self, point: Dict, weather: Dict) -> float:
        """Calculate fuel consumption at a specific point based on weather"""
        base_consumption = 30.0  # tons per day
        
        # Adjust for weather conditions
        wind_speed = weather.get('wind_speed', 0)
        wave_height = weather.get('wave_height', 0)
        
        # Wind factor (higher wind = more fuel)
        wind_factor = 1 + (wind_speed / 50.0)
        
        # Wave factor (higher waves = more fuel)
        wave_factor = 1 + (wave_height / 10.0)
        
        return base_consumption * wind_factor * wave_factor
    
    def _calculate_total_distance(self, route_points: List[RoutePoint]) -> float:
        """Calculate total voyage distance"""
        return sum(point.distance_from_previous for point in route_points)
    
    def _calculate_total_duration(self, route_points: List[RoutePoint]) -> timedelta:
        """Calculate total voyage duration"""
        if len(route_points) < 2:
            return timedelta(0)
        
        start_time = route_points[0].timestamp
        end_time = route_points[-1].timestamp
        
        return end_time - start_time
    
    def _calculate_fuel_consumption(self, route_points: List[RoutePoint]) -> float:
        """Calculate total fuel consumption"""
        return sum(point.fuel_consumption for point in route_points)
    
    def _estimate_voyage_cost(self, total_fuel: float, bunker_prices: Dict, 
                            port_info: Dict) -> float:
        """Estimate total voyage cost"""
        # Fuel cost
        fuel_price = bunker_prices.get('IFO380', 500)  # USD per ton
        fuel_cost = total_fuel * fuel_price
        
        # Port fees
        origin_fees = port_info.get('origin', {}).get('fees', 0)
        destination_fees = port_info.get('destination', {}).get('fees', 0)
        port_fees = origin_fees + destination_fees
        
        # Canal fees (if applicable)
        canal_fees = self._estimate_canal_fees(port_info)
        
        # Operational costs (crew, maintenance, etc.)
        operational_cost = fuel_cost * 0.3  # 30% of fuel cost
        
        return fuel_cost + port_fees + canal_fees + operational_cost
    
    def _estimate_canal_fees(self, port_info: Dict) -> float:
        """Estimate canal fees if route passes through canals"""
        # Simplified estimation - in practice, this would be more complex
        canals = ['suez', 'panama', 'kiel']
        total_fees = 0
        
        for canal in canals:
            if canal in str(port_info).lower():
                total_fees += 50000  # USD per canal passage
        
        return total_fees
    
    def _identify_weather_risks(self, route_points: List[RoutePoint]) -> List[str]:
        """Identify weather-related risks along the route"""
        risks = []
        
        for point in route_points:
            weather = point.weather_conditions
            
            if weather.get('wind_speed', 0) > self.weather_risk_thresholds['wind_speed']:
                risks.append(f"High winds at {point.timestamp}: {weather['wind_speed']} knots")
            
            if weather.get('wave_height', 0) > self.weather_risk_thresholds['wave_height']:
                risks.append(f"High waves at {point.timestamp}: {weather['wave_height']}m")
            
            if weather.get('visibility', 10) < self.weather_risk_thresholds['visibility']:
                risks.append(f"Low visibility at {point.timestamp}: {weather['visibility']}nm")
        
        return risks
    
    def _calculate_optimization_score(self, route_points: List[RoutePoint], 
                                    weather_risks: List[str], cost: float) -> float:
        """Calculate overall optimization score (0-100)"""
        # Base score
        score = 100.0
        
        # Penalize for weather risks
        risk_penalty = len(weather_risks) * 5
        score -= risk_penalty
        
        # Penalize for high costs (normalize to 0-100 scale)
        cost_penalty = min(cost / 1000000, 20)  # Max 20 point penalty
        score -= cost_penalty
        
        # Bonus for efficient routing
        if len(route_points) < 50:  # Fewer waypoints = more efficient
            score += 10
        
        return max(0, min(100, score))
    
    def _calculate_distance(self, lat1: float, lon1: float, 
                          lat2: float, lon2: float) -> float:
        """Calculate distance between two points using Haversine formula"""
        R = 6371  # Earth's radius in kilometers
        
        lat1, lon1, lat2, lon2 = map(np.radians, [lat1, lon1, lat2, lon2])
        dlat = lat2 - lat1
        dlon = lon2 - lon1
        
        a = np.sin(dlat/2)**2 + np.cos(lat1) * np.cos(lat2) * np.sin(dlon/2)**2
        c = 2 * np.arcsin(np.sqrt(a))
        
        return R * c
    
    def optimize_for_cost(self, voyage_plan: VoyagePlan, 
                         constraints: Dict) -> VoyagePlan:
        """Optimize voyage plan for cost reduction"""
        # This would implement cost optimization algorithms
        # For now, return the original plan
        return voyage_plan
    
    def optimize_for_safety(self, voyage_plan: VoyagePlan, 
                           safety_constraints: Dict) -> VoyagePlan:
        """Optimize voyage plan for safety"""
        # This would implement safety optimization algorithms
        # For now, return the original plan
        return voyage_plan 