import numpy as np
import pandas as pd
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass
from datetime import datetime, timedelta
import logging
from geopy.distance import geodesic
import networkx as nx
from ortools.constraint_solver import routing_enums_pb2
from ortools.constraint_solver import pywrapcp

@dataclass
class RoutePoint:
    """Data class for route waypoints"""
    lat: float
    lon: float
    timestamp: datetime
    distance_from_previous: float = 0.0
    estimated_time: timedelta = timedelta(0)
    weather_conditions: Dict = None
    fuel_consumption: float = 0.0

@dataclass
class RouteSegment:
    """Data class for route segments"""
    start_point: RoutePoint
    end_point: RoutePoint
    distance: float
    duration: timedelta
    weather_risk: float
    fuel_consumption: float
    restrictions: List[str]

@dataclass
class OptimizedRoute:
    """Data class for optimized route"""
    waypoints: List[RoutePoint]
    segments: List[RouteSegment]
    total_distance: float
    total_duration: timedelta
    total_fuel_consumption: float
    weather_risks: List[str]
    optimization_score: float
    alternative_routes: List['OptimizedRoute']

class RoutePlanner:
    """Maritime route planning and optimization"""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        
        # Maritime restrictions and constraints
        self.restrictions = {
            'shallow_water': 10.0,  # meters
            'max_wind_speed': 35.0,  # knots
            'max_wave_height': 6.0,  # meters
            'min_visibility': 2.0,   # nautical miles
        }
        
        # Vessel constraints
        self.vessel_constraints = {
            'max_draft': 15.0,  # meters
            'max_speed': 20.0,  # knots
            'min_speed': 5.0,   # knots
            'fuel_capacity': 2000.0,  # tons
        }
        
        # Load maritime data
        self.load_maritime_data()
    
    def load_maritime_data(self):
        """Load maritime charts and restrictions data"""
        # In practice, this would load from databases or files
        self.maritime_charts = {}
        self.restricted_areas = []
        self.shipping_lanes = []
        self.port_data = {}
        
        # Load sample data
        self._load_sample_data()
    
    def _load_sample_data(self):
        """Load sample maritime data for demonstration"""
        # Sample restricted areas
        self.restricted_areas = [
            {
                'name': 'Military Exercise Area',
                'bounds': [(30.0, -80.0), (35.0, -75.0)],
                'restriction_type': 'temporary',
                'valid_until': datetime.now() + timedelta(days=30)
            },
            {
                'name': 'Marine Protected Area',
                'bounds': [(25.0, -85.0), (30.0, -80.0)],
                'restriction_type': 'permanent',
                'valid_until': None
            }
        ]
        
        # Sample shipping lanes
        self.shipping_lanes = [
            {
                'name': 'Gulf Stream Route',
                'waypoints': [(25.0, -80.0), (30.0, -75.0), (35.0, -70.0)],
                'traffic_density': 'high'
            },
            {
                'name': 'Coastal Route',
                'waypoints': [(25.0, -85.0), (30.0, -80.0), (35.0, -75.0)],
                'traffic_density': 'medium'
            }
        ]
    
    def optimize_route(self, origin: str, destination: str, 
                      weather_data: Dict, bunker_prices: Dict,
                      vessel_type: str = 'bulk_carrier',
                      optimization_criteria: str = 'balanced') -> OptimizedRoute:
        """
        Optimize route between origin and destination
        
        Args:
            origin: Origin port/location
            destination: Destination port/location
            weather_data: Weather forecast data
            bunker_prices: Current bunker fuel prices
            vessel_type: Type of vessel
            optimization_criteria: 'distance', 'time', 'fuel', 'safety', 'balanced'
            
        Returns:
            OptimizedRoute: Optimized route plan
        """
        try:
            # Get coordinates for origin and destination
            origin_coords = self._get_location_coordinates(origin)
            dest_coords = self._get_location_coordinates(destination)
            
            if not origin_coords or not dest_coords:
                raise ValueError("Invalid origin or destination coordinates")
            
            # Generate waypoints
            waypoints = self._generate_waypoints(origin_coords, dest_coords, weather_data)
            
            # Create route segments
            segments = self._create_route_segments(waypoints, weather_data)
            
            # Optimize route based on criteria
            optimized_waypoints = self._optimize_waypoints(waypoints, segments, optimization_criteria)
            
            # Calculate route metrics
            total_distance = self._calculate_total_distance(optimized_waypoints)
            total_duration = self._calculate_total_duration(optimized_waypoints)
            total_fuel = self._calculate_total_fuel(optimized_waypoints)
            
            # Assess weather risks
            weather_risks = self._assess_weather_risks(optimized_waypoints, weather_data)
            
            # Calculate optimization score
            optimization_score = self._calculate_optimization_score(
                optimized_waypoints, weather_risks, total_fuel, optimization_criteria
            )
            
            # Generate alternative routes
            alternative_routes = self._generate_alternative_routes(
                origin_coords, dest_coords, weather_data, optimization_criteria
            )
            
            return OptimizedRoute(
                waypoints=optimized_waypoints,
                segments=segments,
                total_distance=total_distance,
                total_duration=total_duration,
                total_fuel_consumption=total_fuel,
                weather_risks=weather_risks,
                optimization_score=optimization_score,
                alternative_routes=alternative_routes
            )
            
        except Exception as e:
            self.logger.error(f"Error optimizing route: {str(e)}")
            raise
    
    def _get_location_coordinates(self, location: str) -> Optional[Tuple[float, float]]:
        """Get coordinates for a location (port name or coordinates)"""
        # Check if location is already coordinates
        if isinstance(location, str) and ',' in location:
            try:
                lat, lon = map(float, location.split(','))
                return (lat, lon)
            except ValueError:
                pass
        
        # Sample port coordinates (in practice, this would query a database)
        port_coordinates = {
            'rotterdam': (51.9225, 4.4792),
            'singapore': (1.2903, 103.8520),
            'shanghai': (31.2304, 121.4737),
            'los_angeles': (34.0522, -118.2437),
            'new_york': (40.7128, -74.0060),
            'hamburg': (53.5511, 9.9937),
            'antwerp': (51.2194, 4.4025),
            'busan': (35.1796, 129.0756),
        }
        
        return port_coordinates.get(location.lower())
    
    def _generate_waypoints(self, origin: Tuple[float, float], 
                           destination: Tuple[float, float], 
                           weather_data: Dict) -> List[RoutePoint]:
        """Generate waypoints between origin and destination"""
        waypoints = []
        
        # Calculate great circle distance
        distance = geodesic(origin, destination).nautical_miles
        
        # Determine number of waypoints based on distance
        num_waypoints = max(3, min(20, int(distance / 100)))
        
        # Generate intermediate waypoints
        for i in range(num_waypoints + 1):
            # Interpolate between origin and destination
            ratio = i / num_waypoints
            lat = origin[0] + ratio * (destination[0] - origin[0])
            lon = origin[1] + ratio * (destination[1] - origin[1])
            
            # Adjust for weather conditions
            lat, lon = self._adjust_for_weather(lat, lon, weather_data)
            
            # Calculate distance from previous point
            distance_from_previous = 0
            if i > 0:
                prev_point = waypoints[-1]
                distance_from_previous = geodesic((prev_point.lat, prev_point.lon), (lat, lon)).nautical_miles
            
            # Estimate arrival time
            estimated_time = datetime.now() + timedelta(hours=i * 24)
            
            waypoint = RoutePoint(
                lat=lat,
                lon=lon,
                timestamp=estimated_time,
                distance_from_previous=distance_from_previous,
                estimated_time=estimated_time,
                weather_conditions=self._get_weather_at_point(lat, lon, weather_data),
                fuel_consumption=self._estimate_fuel_consumption(distance_from_previous)
            )
            
            waypoints.append(waypoint)
        
        return waypoints
    
    def _adjust_for_weather(self, lat: float, lon: float, weather_data: Dict) -> Tuple[float, float]:
        """Adjust waypoint position based on weather conditions"""
        # Get weather at this location
        weather = self._get_weather_at_point(lat, lon, weather_data)
        
        # Adjust for high winds or storms
        wind_speed = weather.get('wind_speed', 0)
        if wind_speed > 25:
            # Move waypoint to avoid high winds (simplified adjustment)
            lat += 0.1 if wind_speed > 30 else 0.05
        
        return lat, lon
    
    def _get_weather_at_point(self, lat: float, lon: float, weather_data: Dict) -> Dict:
        """Get weather conditions at a specific point"""
        # Find closest weather data point
        closest_weather = {}
        min_distance = float('inf')
        
        for weather_point in weather_data.get('forecast', []):
            distance = geodesic((lat, lon), (weather_point['lat'], weather_point['lon'])).nautical_miles
            if distance < min_distance:
                min_distance = distance
                closest_weather = weather_point
        
        return closest_weather
    
    def _estimate_fuel_consumption(self, distance: float) -> float:
        """Estimate fuel consumption for a given distance"""
        # Simplified fuel consumption model
        # In practice, this would consider vessel type, speed, weather, etc.
        base_consumption = 30.0  # tons per day
        speed = 12.0  # knots
        time_hours = distance / speed
        return (base_consumption / 24) * time_hours
    
    def _create_route_segments(self, waypoints: List[RoutePoint], 
                             weather_data: Dict) -> List[RouteSegment]:
        """Create route segments between waypoints"""
        segments = []
        
        for i in range(len(waypoints) - 1):
            start_point = waypoints[i]
            end_point = waypoints[i + 1]
            
            # Calculate segment properties
            distance = geodesic((start_point.lat, start_point.lon), 
                              (end_point.lat, end_point.lon)).nautical_miles
            
            duration = end_point.timestamp - start_point.timestamp
            
            # Calculate weather risk
            weather_risk = self._calculate_segment_weather_risk(start_point, end_point, weather_data)
            
            # Estimate fuel consumption
            fuel_consumption = self._estimate_fuel_consumption(distance)
            
            # Check for restrictions
            restrictions = self._check_segment_restrictions(start_point, end_point)
            
            segment = RouteSegment(
                start_point=start_point,
                end_point=end_point,
                distance=distance,
                duration=duration,
                weather_risk=weather_risk,
                fuel_consumption=fuel_consumption,
                restrictions=restrictions
            )
            
            segments.append(segment)
        
        return segments
    
    def _calculate_segment_weather_risk(self, start_point: RoutePoint, 
                                      end_point: RoutePoint, 
                                      weather_data: Dict) -> float:
        """Calculate weather risk for a route segment"""
        risk_score = 0.0
        
        # Get weather at both points
        start_weather = start_point.weather_conditions
        end_weather = end_point.weather_conditions
        
        # Check wind conditions
        max_wind = max(start_weather.get('wind_speed', 0), end_weather.get('wind_speed', 0))
        if max_wind > self.restrictions['max_wind_speed']:
            risk_score += 0.4
        elif max_wind > 20:
            risk_score += 0.2
        
        # Check wave conditions
        max_waves = max(start_weather.get('wave_height', 0), end_weather.get('wave_height', 0))
        if max_waves > self.restrictions['max_wave_height']:
            risk_score += 0.3
        elif max_waves > 3:
            risk_score += 0.15
        
        # Check visibility
        min_visibility = min(start_weather.get('visibility', 10), end_weather.get('visibility', 10))
        if min_visibility < self.restrictions['min_visibility']:
            risk_score += 0.3
        
        return min(1.0, risk_score)
    
    def _check_segment_restrictions(self, start_point: RoutePoint, 
                                  end_point: RoutePoint) -> List[str]:
        """Check for restrictions along a route segment"""
        restrictions = []
        
        # Check if segment passes through restricted areas
        for area in self.restricted_areas:
            if self._segment_intersects_area(start_point, end_point, area):
                restrictions.append(f"Passes through {area['name']}")
        
        return restrictions
    
    def _segment_intersects_area(self, start_point: RoutePoint, 
                               end_point: RoutePoint, 
                               area: Dict) -> bool:
        """Check if route segment intersects with restricted area"""
        # Simplified intersection check
        # In practice, this would use proper geometric calculations
        bounds = area['bounds']
        min_lat, min_lon = bounds[0]
        max_lat, max_lon = bounds[1]
        
        # Check if either endpoint is in the area
        if (min_lat <= start_point.lat <= max_lat and 
            min_lon <= start_point.lon <= max_lon):
            return True
        
        if (min_lat <= end_point.lat <= max_lat and 
            min_lon <= end_point.lon <= max_lon):
            return True
        
        return False
    
    def _optimize_waypoints(self, waypoints: List[RoutePoint], 
                          segments: List[RouteSegment], 
                          criteria: str) -> List[RoutePoint]:
        """Optimize waypoints based on specified criteria"""
        if criteria == 'distance':
            return self._optimize_for_distance(waypoints)
        elif criteria == 'time':
            return self._optimize_for_time(waypoints)
        elif criteria == 'fuel':
            return self._optimize_for_fuel(waypoints, segments)
        elif criteria == 'safety':
            return self._optimize_for_safety(waypoints, segments)
        else:  # balanced
            return self._optimize_balanced(waypoints, segments)
    
    def _optimize_for_distance(self, waypoints: List[RoutePoint]) -> List[RoutePoint]:
        """Optimize route for minimum distance"""
        # Use great circle route (already implemented)
        return waypoints
    
    def _optimize_for_time(self, waypoints: List[RoutePoint]) -> List[RoutePoint]:
        """Optimize route for minimum time"""
        # Adjust speeds based on weather conditions
        optimized_waypoints = []
        
        for i, waypoint in enumerate(waypoints):
            if i > 0:
                # Adjust speed based on weather
                weather = waypoint.weather_conditions
                wind_speed = weather.get('wind_speed', 0)
                
                # Reduce speed in adverse conditions
                speed_factor = 1.0
                if wind_speed > 25:
                    speed_factor = 0.8
                elif wind_speed > 15:
                    speed_factor = 0.9
                
                # Adjust estimated time
                waypoint.estimated_time = waypoints[i-1].estimated_time + timedelta(hours=24 * speed_factor)
            
            optimized_waypoints.append(waypoint)
        
        return optimized_waypoints
    
    def _optimize_for_fuel(self, waypoints: List[RoutePoint], 
                          segments: List[RouteSegment]) -> List[RoutePoint]:
        """Optimize route for minimum fuel consumption"""
        # Adjust route to avoid high fuel consumption areas
        optimized_waypoints = []
        
        for i, waypoint in enumerate(waypoints):
            if i > 0:
                # Check if segment has high fuel consumption
                segment = segments[i-1]
                if segment.fuel_consumption > 50:  # High consumption threshold
                    # Try to find alternative waypoint
                    alt_lat, alt_lon = self._find_alternative_waypoint(waypoint)
                    waypoint.lat, waypoint.lon = alt_lat, alt_lon
            
            optimized_waypoints.append(waypoint)
        
        return optimized_waypoints
    
    def _optimize_for_safety(self, waypoints: List[RoutePoint], 
                           segments: List[RouteSegment]) -> List[RoutePoint]:
        """Optimize route for maximum safety"""
        # Adjust route to avoid high-risk segments
        optimized_waypoints = []
        
        for i, waypoint in enumerate(waypoints):
            if i > 0:
                # Check if segment has high weather risk
                segment = segments[i-1]
                if segment.weather_risk > 0.7:
                    # Find safer alternative
                    alt_lat, alt_lon = self._find_safer_waypoint(waypoint)
                    waypoint.lat, waypoint.lon = alt_lat, alt_lon
            
            optimized_waypoints.append(waypoint)
        
        return optimized_waypoints
    
    def _optimize_balanced(self, waypoints: List[RoutePoint], 
                          segments: List[RouteSegment]) -> List[RoutePoint]:
        """Optimize route with balanced criteria"""
        # Combine multiple optimization strategies
        distance_optimized = self._optimize_for_distance(waypoints)
        safety_optimized = self._optimize_for_safety(distance_optimized, segments)
        return safety_optimized
    
    def _find_alternative_waypoint(self, waypoint: RoutePoint) -> Tuple[float, float]:
        """Find alternative waypoint to reduce fuel consumption"""
        # Simplified alternative waypoint generation
        # In practice, this would use more sophisticated algorithms
        return waypoint.lat + 0.1, waypoint.lon + 0.1
    
    def _find_safer_waypoint(self, waypoint: RoutePoint) -> Tuple[float, float]:
        """Find safer waypoint to reduce weather risk"""
        # Simplified safer waypoint generation
        return waypoint.lat - 0.1, waypoint.lon - 0.1
    
    def _calculate_total_distance(self, waypoints: List[RoutePoint]) -> float:
        """Calculate total route distance"""
        return sum(point.distance_from_previous for point in waypoints)
    
    def _calculate_total_duration(self, waypoints: List[RoutePoint]) -> timedelta:
        """Calculate total route duration"""
        if len(waypoints) < 2:
            return timedelta(0)
        return waypoints[-1].timestamp - waypoints[0].timestamp
    
    def _calculate_total_fuel(self, waypoints: List[RoutePoint]) -> float:
        """Calculate total fuel consumption"""
        return sum(point.fuel_consumption for point in waypoints)
    
    def _assess_weather_risks(self, waypoints: List[RoutePoint], 
                            weather_data: Dict) -> List[str]:
        """Assess weather risks along the route"""
        risks = []
        
        for waypoint in waypoints:
            weather = waypoint.weather_conditions
            
            if weather.get('wind_speed', 0) > self.restrictions['max_wind_speed']:
                risks.append(f"High winds at {waypoint.timestamp}: {weather['wind_speed']} knots")
            
            if weather.get('wave_height', 0) > self.restrictions['max_wave_height']:
                risks.append(f"High waves at {waypoint.timestamp}: {weather['wave_height']}m")
            
            if weather.get('visibility', 10) < self.restrictions['min_visibility']:
                risks.append(f"Low visibility at {waypoint.timestamp}: {weather['visibility']}nm")
        
        return risks
    
    def _calculate_optimization_score(self, waypoints: List[RoutePoint], 
                                    weather_risks: List[str], 
                                    total_fuel: float, 
                                    criteria: str) -> float:
        """Calculate overall optimization score"""
        score = 100.0
        
        # Penalize for weather risks
        risk_penalty = len(weather_risks) * 5
        score -= risk_penalty
        
        # Penalize for high fuel consumption
        fuel_penalty = min(total_fuel / 1000, 20)
        score -= fuel_penalty
        
        # Bonus for efficient routing
        if len(waypoints) < 10:
            score += 10
        
        return max(0, min(100, score))
    
    def _generate_alternative_routes(self, origin: Tuple[float, float], 
                                   destination: Tuple[float, float], 
                                   weather_data: Dict, 
                                   criteria: str) -> List[OptimizedRoute]:
        """Generate alternative routes"""
        # Generate routes with different optimization criteria
        alternatives = []
        
        for alt_criteria in ['distance', 'time', 'fuel', 'safety']:
            if alt_criteria != criteria:
                try:
                    alt_route = self.optimize_route(
                        f"{origin[0]},{origin[1]}", 
                        f"{destination[0]},{destination[1]}", 
                        weather_data, {}, 'bulk_carrier', alt_criteria
                    )
                    alternatives.append(alt_route)
                except Exception as e:
                    self.logger.warning(f"Could not generate alternative route with {alt_criteria}: {str(e)}")
        
        return alternatives 