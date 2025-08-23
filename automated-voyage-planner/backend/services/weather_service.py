import requests
import logging
from typing import Dict, List, Optional, Tuple
from datetime import datetime, timedelta
import json
from config import Config

class WeatherService:
    """Service for retrieving and processing maritime weather data"""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.api_key = Config.WEATHER_API_KEY
        self.base_url = Config.WEATHER_API_BASE_URL
        self.forecast_days = Config.WEATHER_FORECAST_DAYS
        
        # Cache for weather data
        self.weather_cache = {}
        self.cache_timeout = Config.CACHE_TIMEOUT
        
        # Weather thresholds for maritime operations
        self.maritime_thresholds = {
            'severe_wind': 35.0,  # knots
            'severe_waves': 6.0,  # meters
            'poor_visibility': 2.0,  # nautical miles
            'storm_threshold': 48.0,  # knots
        }
    
    def get_forecast(self, origin: str, destination: str, departure_date: str) -> Dict:
        """
        Get weather forecast for a voyage route
        
        Args:
            origin: Origin location
            destination: Destination location
            departure_date: Departure date
            
        Returns:
            Dict: Weather forecast data
        """
        try:
            # Get coordinates for origin and destination
            origin_coords = self._get_location_coordinates(origin)
            dest_coords = self._get_location_coordinates(destination)
            
            if not origin_coords or not dest_coords:
                raise ValueError("Invalid origin or destination coordinates")
            
            # Generate waypoints along the route
            waypoints = self._generate_route_waypoints(origin_coords, dest_coords)
            
            # Get weather data for each waypoint
            forecast_data = []
            for i, waypoint in enumerate(waypoints):
                weather = self.get_current_weather(waypoint[0], waypoint[1])
                
                # Add forecast data for future dates
                for day in range(self.forecast_days):
                    forecast_date = datetime.now() + timedelta(days=day)
                    future_weather = self._get_forecast_weather(waypoint[0], waypoint[1], forecast_date)
                    
                    forecast_data.append({
                        'lat': waypoint[0],
                        'lon': waypoint[1],
                        'timestamp': forecast_date.isoformat(),
                        'weather': future_weather,
                        'waypoint_index': i
                    })
            
            # Process and structure the forecast data
            processed_forecast = self._process_forecast_data(forecast_data, waypoints)
            
            return {
                'forecast': processed_forecast,
                'waypoints': waypoints,
                'departure_date': departure_date,
                'forecast_days': self.forecast_days,
                'generated_at': datetime.now().isoformat()
            }
            
        except Exception as e:
            self.logger.error(f"Error getting weather forecast: {str(e)}")
            return self._get_fallback_forecast(origin, destination, departure_date)
    
    def get_current_weather(self, lat: float, lon: float) -> Dict:
        """
        Get current weather conditions for a specific location
        
        Args:
            lat: Latitude
            lon: Longitude
            
        Returns:
            Dict: Current weather data
        """
        try:
            # Check cache first
            cache_key = f"current_{lat}_{lon}"
            if self._is_cache_valid(cache_key):
                return self.weather_cache[cache_key]['data']
            
            # Make API request
            url = f"{self.base_url}/weather"
            params = {
                'lat': lat,
                'lon': lon,
                'appid': self.api_key,
                'units': 'metric'
            }
            
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            
            weather_data = response.json()
            
            # Process and structure the weather data
            processed_data = self._process_current_weather(weather_data)
            
            # Cache the result
            self._cache_weather_data(cache_key, processed_data)
            
            return processed_data
            
        except Exception as e:
            self.logger.error(f"Error getting current weather: {str(e)}")
            return self._get_fallback_weather(lat, lon)
    
    def get_marine_weather(self, lat: float, lon: float) -> Dict:
        """
        Get marine-specific weather data
        
        Args:
            lat: Latitude
            lon: Longitude
            
        Returns:
            Dict: Marine weather data
        """
        try:
            # Check cache first
            cache_key = f"marine_{lat}_{lon}"
            if self._is_cache_valid(cache_key):
                return self.weather_cache[cache_key]['data']
            
            # Make API request for marine weather
            url = f"{self.base_url}/forecast"
            params = {
                'lat': lat,
                'lon': lon,
                'appid': self.api_key,
                'units': 'metric'
            }
            
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            
            weather_data = response.json()
            
            # Process marine weather data
            marine_data = self._process_marine_weather(weather_data)
            
            # Cache the result
            self._cache_weather_data(cache_key, marine_data)
            
            return marine_data
            
        except Exception as e:
            self.logger.error(f"Error getting marine weather: {str(e)}")
            return self._get_fallback_marine_weather(lat, lon)
    
    def get_weather_alerts(self, lat: float, lon: float) -> List[Dict]:
        """
        Get weather alerts for a specific location
        
        Args:
            lat: Latitude
            lon: Longitude
            
        Returns:
            List[Dict]: Weather alerts
        """
        try:
            # Check cache first
            cache_key = f"alerts_{lat}_{lon}"
            if self._is_cache_valid(cache_key):
                return self.weather_cache[cache_key]['data']
            
            # Make API request for weather alerts
            url = f"{self.base_url}/onecall"
            params = {
                'lat': lat,
                'lon': lon,
                'appid': self.api_key,
                'exclude': 'current,minutely,hourly,daily',
                'units': 'metric'
            }
            
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            
            weather_data = response.json()
            
            # Process alerts
            alerts = self._process_weather_alerts(weather_data.get('alerts', []))
            
            # Cache the result
            self._cache_weather_data(cache_key, alerts)
            
            return alerts
            
        except Exception as e:
            self.logger.error(f"Error getting weather alerts: {str(e)}")
            return []
    
    def _get_location_coordinates(self, location: str) -> Optional[Tuple[float, float]]:
        """Get coordinates for a location"""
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
    
    def _generate_route_waypoints(self, origin: Tuple[float, float], 
                                destination: Tuple[float, float]) -> List[Tuple[float, float]]:
        """Generate waypoints along a route"""
        waypoints = []
        
        # Calculate great circle distance
        distance = self._calculate_distance(origin, destination)
        
        # Determine number of waypoints based on distance
        num_waypoints = max(3, min(20, int(distance / 100)))
        
        # Generate intermediate waypoints
        for i in range(num_waypoints + 1):
            ratio = i / num_waypoints
            lat = origin[0] + ratio * (destination[0] - origin[0])
            lon = origin[1] + ratio * (destination[1] - origin[1])
            waypoints.append((lat, lon))
        
        return waypoints
    
    def _get_forecast_weather(self, lat: float, lon: float, date: datetime) -> Dict:
        """Get forecast weather for a specific date"""
        try:
            # In practice, this would use a forecast API
            # For now, generate synthetic data
            import random
            
            return {
                'temperature': random.uniform(10, 30),
                'wind_speed': random.uniform(5, 25),
                'wind_direction': random.uniform(0, 360),
                'wave_height': random.uniform(0.5, 3.0),
                'wave_direction': random.uniform(0, 360),
                'visibility': random.uniform(5, 20),
                'precipitation': random.uniform(0, 10),
                'pressure': random.uniform(1000, 1020),
                'humidity': random.uniform(60, 90),
                'forecast_date': date.isoformat()
            }
        except Exception as e:
            self.logger.error(f"Error getting forecast weather: {str(e)}")
            return self._get_fallback_weather(lat, lon)
    
    def _process_current_weather(self, weather_data: Dict) -> Dict:
        """Process current weather data from API"""
        try:
            main = weather_data.get('main', {})
            wind = weather_data.get('wind', {})
            clouds = weather_data.get('clouds', {})
            weather = weather_data.get('weather', [{}])[0]
            
            return {
                'temperature': main.get('temp'),
                'feels_like': main.get('feels_like'),
                'pressure': main.get('pressure'),
                'humidity': main.get('humidity'),
                'wind_speed': wind.get('speed'),
                'wind_direction': wind.get('deg'),
                'clouds': clouds.get('all'),
                'description': weather.get('description'),
                'icon': weather.get('icon'),
                'timestamp': datetime.now().isoformat(),
                'location': {
                    'lat': weather_data.get('coord', {}).get('lat'),
                    'lon': weather_data.get('coord', {}).get('lon')
                }
            }
        except Exception as e:
            self.logger.error(f"Error processing current weather: {str(e)}")
            return {}
    
    def _process_marine_weather(self, weather_data: Dict) -> Dict:
        """Process marine weather data"""
        try:
            # Extract marine-specific data
            marine_data = {
                'wave_height': self._estimate_wave_height(weather_data),
                'wave_direction': self._estimate_wave_direction(weather_data),
                'visibility': self._estimate_visibility(weather_data),
                'current_weather': self._process_current_weather(weather_data),
                'marine_conditions': self._assess_marine_conditions(weather_data)
            }
            
            return marine_data
            
        except Exception as e:
            self.logger.error(f"Error processing marine weather: {str(e)}")
            return {}
    
    def _process_weather_alerts(self, alerts_data: List[Dict]) -> List[Dict]:
        """Process weather alerts"""
        processed_alerts = []
        
        for alert in alerts_data:
            processed_alert = {
                'event': alert.get('event'),
                'description': alert.get('description'),
                'start': alert.get('start'),
                'end': alert.get('end'),
                'severity': self._assess_alert_severity(alert),
                'marine_impact': self._assess_marine_impact(alert)
            }
            processed_alerts.append(processed_alert)
        
        return processed_alerts
    
    def _process_forecast_data(self, forecast_data: List[Dict], 
                             waypoints: List[Tuple[float, float]]) -> List[Dict]:
        """Process and structure forecast data"""
        processed_forecast = []
        
        for data_point in forecast_data:
            weather = data_point['weather']
            
            # Add maritime-specific assessments
            weather['marine_risk'] = self._assess_marine_risk(weather)
            weather['operational_impact'] = self._assess_operational_impact(weather)
            
            processed_forecast.append({
                'lat': data_point['lat'],
                'lon': data_point['lon'],
                'timestamp': data_point['timestamp'],
                'weather': weather,
                'waypoint_index': data_point['waypoint_index']
            })
        
        return processed_forecast
    
    def _estimate_wave_height(self, weather_data: Dict) -> float:
        """Estimate wave height based on wind conditions"""
        wind_speed = weather_data.get('wind', {}).get('speed', 0)
        
        # Simplified wave height estimation (Beaufort scale)
        if wind_speed < 3:
            return 0.1
        elif wind_speed < 7:
            return 0.5
        elif wind_speed < 12:
            return 1.0
        elif wind_speed < 18:
            return 2.0
        elif wind_speed < 25:
            return 3.0
        else:
            return 4.0
    
    def _estimate_wave_direction(self, weather_data: Dict) -> float:
        """Estimate wave direction based on wind direction"""
        wind_direction = weather_data.get('wind', {}).get('deg', 0)
        return wind_direction
    
    def _estimate_visibility(self, weather_data: Dict) -> float:
        """Estimate visibility based on weather conditions"""
        clouds = weather_data.get('clouds', {}).get('all', 0)
        weather_desc = weather_data.get('weather', [{}])[0].get('description', '').lower()
        
        if 'fog' in weather_desc or 'mist' in weather_desc:
            return 1.0
        elif 'rain' in weather_desc or 'drizzle' in weather_desc:
            return 5.0
        elif clouds > 80:
            return 8.0
        else:
            return 15.0
    
    def _assess_marine_conditions(self, weather_data: Dict) -> Dict:
        """Assess marine weather conditions"""
        wind_speed = weather_data.get('wind', {}).get('speed', 0)
        wave_height = self._estimate_wave_height(weather_data)
        visibility = self._estimate_visibility(weather_data)
        
        return {
            'wind_condition': self._classify_wind_condition(wind_speed),
            'wave_condition': self._classify_wave_condition(wave_height),
            'visibility_condition': self._classify_visibility_condition(visibility),
            'overall_condition': self._classify_overall_condition(wind_speed, wave_height, visibility)
        }
    
    def _assess_marine_risk(self, weather: Dict) -> str:
        """Assess marine risk level"""
        wind_speed = weather.get('wind_speed', 0)
        wave_height = weather.get('wave_height', 0)
        visibility = weather.get('visibility', 10)
        
        if (wind_speed > self.maritime_thresholds['severe_wind'] or 
            wave_height > self.maritime_thresholds['severe_waves'] or
            visibility < self.maritime_thresholds['poor_visibility']):
            return 'high'
        elif (wind_speed > 20 or wave_height > 3 or visibility < 5):
            return 'moderate'
        else:
            return 'low'
    
    def _assess_operational_impact(self, weather: Dict) -> Dict:
        """Assess operational impact of weather conditions"""
        wind_speed = weather.get('wind_speed', 0)
        wave_height = weather.get('wave_height', 0)
        visibility = weather.get('visibility', 10)
        
        impact = {
            'speed_reduction': 0,
            'route_adjustment': False,
            'safety_concerns': [],
            'operational_notes': []
        }
        
        if wind_speed > 25:
            impact['speed_reduction'] = 20
            impact['safety_concerns'].append('High winds')
            impact['operational_notes'].append('Reduce speed for safety')
        
        if wave_height > 4:
            impact['speed_reduction'] = max(impact['speed_reduction'], 30)
            impact['safety_concerns'].append('High waves')
            impact['operational_notes'].append('Consider route adjustment')
        
        if visibility < 3:
            impact['route_adjustment'] = True
            impact['safety_concerns'].append('Poor visibility')
            impact['operational_notes'].append('Use radar and navigation aids')
        
        return impact
    
    def _classify_wind_condition(self, wind_speed: float) -> str:
        """Classify wind condition"""
        if wind_speed < 10:
            return 'light'
        elif wind_speed < 20:
            return 'moderate'
        elif wind_speed < 30:
            return 'strong'
        else:
            return 'severe'
    
    def _classify_wave_condition(self, wave_height: float) -> str:
        """Classify wave condition"""
        if wave_height < 1:
            return 'calm'
        elif wave_height < 2:
            return 'slight'
        elif wave_height < 4:
            return 'moderate'
        else:
            return 'rough'
    
    def _classify_visibility_condition(self, visibility: float) -> str:
        """Classify visibility condition"""
        if visibility > 10:
            return 'good'
        elif visibility > 5:
            return 'moderate'
        elif visibility > 2:
            return 'poor'
        else:
            return 'very_poor'
    
    def _classify_overall_condition(self, wind_speed: float, wave_height: float, visibility: float) -> str:
        """Classify overall marine condition"""
        if (wind_speed < 15 and wave_height < 2 and visibility > 5):
            return 'favorable'
        elif (wind_speed < 25 and wave_height < 4 and visibility > 2):
            return 'acceptable'
        else:
            return 'challenging'
    
    def _assess_alert_severity(self, alert: Dict) -> str:
        """Assess severity of weather alert"""
        event = alert.get('event', '').lower()
        
        if any(word in event for word in ['storm', 'hurricane', 'typhoon']):
            return 'severe'
        elif any(word in event for word in ['warning', 'advisory']):
            return 'moderate'
        else:
            return 'minor'
    
    def _assess_marine_impact(self, alert: Dict) -> Dict:
        """Assess marine impact of weather alert"""
        event = alert.get('event', '').lower()
        
        impact = {
            'vessel_operations': 'normal',
            'route_planning': 'normal',
            'safety_measures': []
        }
        
        if any(word in event for word in ['storm', 'hurricane', 'typhoon']):
            impact['vessel_operations'] = 'restricted'
            impact['route_planning'] = 'avoid_area'
            impact['safety_measures'].extend(['Seek shelter', 'Reduce speed', 'Monitor weather'])
        
        return impact
    
    def _calculate_distance(self, point1: Tuple[float, float], 
                          point2: Tuple[float, float]) -> float:
        """Calculate distance between two points"""
        import math
        
        lat1, lon1 = point1
        lat2, lon2 = point2
        
        R = 6371  # Earth's radius in kilometers
        
        lat1, lon1, lat2, lon2 = map(math.radians, [lat1, lon1, lat2, lon2])
        dlat = lat2 - lat1
        dlon = lon2 - lon1
        
        a = math.sin(dlat/2)**2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon/2)**2
        c = 2 * math.asin(math.sqrt(a))
        
        return R * c
    
    def _is_cache_valid(self, cache_key: str) -> bool:
        """Check if cached data is still valid"""
        if cache_key not in self.weather_cache:
            return False
        
        cache_time = self.weather_cache[cache_key]['timestamp']
        age = (datetime.now() - cache_time).total_seconds()
        
        return age < self.cache_timeout
    
    def _cache_weather_data(self, cache_key: str, data: Dict):
        """Cache weather data"""
        self.weather_cache[cache_key] = {
            'data': data,
            'timestamp': datetime.now()
        }
    
    # Fallback methods
    def _get_fallback_forecast(self, origin: str, destination: str, departure_date: str) -> Dict:
        """Fallback forecast when API is unavailable"""
        return {
            'forecast': [],
            'waypoints': [],
            'departure_date': departure_date,
            'forecast_days': self.forecast_days,
            'generated_at': datetime.now().isoformat(),
            'note': 'Using fallback weather data'
        }
    
    def _get_fallback_weather(self, lat: float, lon: float) -> Dict:
        """Fallback weather data"""
        import random
        
        return {
            'temperature': random.uniform(15, 25),
            'wind_speed': random.uniform(5, 15),
            'wind_direction': random.uniform(0, 360),
            'wave_height': random.uniform(0.5, 2.0),
            'wave_direction': random.uniform(0, 360),
            'visibility': random.uniform(8, 15),
            'pressure': random.uniform(1010, 1020),
            'humidity': random.uniform(60, 80),
            'timestamp': datetime.now().isoformat(),
            'note': 'Fallback weather data'
        }
    
    def _get_fallback_marine_weather(self, lat: float, lon: float) -> Dict:
        """Fallback marine weather data"""
        return {
            'wave_height': 1.5,
            'wave_direction': 180,
            'visibility': 10,
            'current_weather': self._get_fallback_weather(lat, lon),
            'marine_conditions': {
                'wind_condition': 'moderate',
                'wave_condition': 'slight',
                'visibility_condition': 'good',
                'overall_condition': 'favorable'
            },
            'note': 'Fallback marine weather data'
        } 