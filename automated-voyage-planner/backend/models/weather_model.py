import numpy as np
import pandas as pd
from typing import Dict, List, Tuple, Optional
from datetime import datetime, timedelta
import logging
from dataclasses import dataclass

@dataclass
class WeatherPoint:
    """Data class for weather data point"""
    lat: float
    lon: float
    timestamp: datetime
    temperature: float
    wind_speed: float
    wind_direction: float
    wave_height: float
    wave_direction: float
    visibility: float
    precipitation: float
    pressure: float
    humidity: float

@dataclass
class WeatherForecast:
    """Data class for weather forecast"""
    location: str
    forecast_points: List[WeatherPoint]
    confidence: float
    generated_at: datetime

class WeatherModel:
    """Weather forecasting and analysis model for maritime routes"""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.historical_data = {}
        self.forecast_cache = {}
        
        # Weather thresholds for maritime operations
        self.weather_thresholds = {
            'severe_wind': 35.0,  # knots
            'severe_waves': 6.0,  # meters
            'poor_visibility': 2.0,  # nautical miles
            'storm_threshold': 48.0,  # knots
        }
    
    def analyze_weather_patterns(self, historical_data: List[WeatherPoint]) -> Dict:
        """
        Analyze historical weather patterns
        
        Args:
            historical_data: List of historical weather points
            
        Returns:
            Dict: Analysis results including patterns, trends, and statistics
        """
        try:
            if not historical_data:
                return {}
            
            # Convert to DataFrame for analysis
            df = self._weather_points_to_dataframe(historical_data)
            
            analysis = {
                'statistics': self._calculate_statistics(df),
                'seasonal_patterns': self._analyze_seasonal_patterns(df),
                'extreme_events': self._identify_extreme_events(df),
                'trends': self._analyze_trends(df),
                'risk_assessment': self._assess_weather_risks(df)
            }
            
            return analysis
            
        except Exception as e:
            self.logger.error(f"Error analyzing weather patterns: {str(e)}")
            return {}
    
    def predict_weather_conditions(self, location: Tuple[float, float], 
                                 forecast_days: int = 7) -> WeatherForecast:
        """
        Predict weather conditions for a specific location
        
        Args:
            location: Tuple of (latitude, longitude)
            forecast_days: Number of days to forecast
            
        Returns:
            WeatherForecast: Predicted weather conditions
        """
        try:
            lat, lon = location
            
            # Generate forecast points
            forecast_points = []
            base_time = datetime.now()
            
            for day in range(forecast_days):
                for hour in range(0, 24, 6):  # 6-hour intervals
                    timestamp = base_time + timedelta(days=day, hours=hour)
                    
                    # Generate synthetic weather data (in practice, this would use ML models)
                    weather_point = self._generate_weather_point(lat, lon, timestamp)
                    forecast_points.append(weather_point)
            
            # Calculate confidence based on historical accuracy
            confidence = self._calculate_forecast_confidence(location)
            
            return WeatherForecast(
                location=f"{lat:.2f}, {lon:.2f}",
                forecast_points=forecast_points,
                confidence=confidence,
                generated_at=datetime.now()
            )
            
        except Exception as e:
            self.logger.error(f"Error predicting weather conditions: {str(e)}")
            raise
    
    def assess_route_weather_risks(self, route_points: List[Tuple[float, float, datetime]]) -> Dict:
        """
        Assess weather risks along a route
        
        Args:
            route_points: List of (lat, lon, timestamp) tuples
            
        Returns:
            Dict: Risk assessment for the route
        """
        try:
            risks = {
                'high_risk_segments': [],
                'moderate_risk_segments': [],
                'low_risk_segments': [],
                'overall_risk_score': 0.0,
                'recommendations': []
            }
            
            total_segments = len(route_points) - 1
            risk_scores = []
            
            for i in range(len(route_points) - 1):
                start_point = route_points[i]
                end_point = route_points[i + 1]
                
                # Get weather forecast for this segment
                segment_weather = self._get_segment_weather(start_point, end_point)
                
                # Calculate risk score for this segment
                risk_score = self._calculate_segment_risk(segment_weather)
                risk_scores.append(risk_score)
                
                # Categorize segment by risk level
                if risk_score > 0.7:
                    risks['high_risk_segments'].append({
                        'segment_id': i,
                        'start_point': start_point,
                        'end_point': end_point,
                        'risk_score': risk_score,
                        'weather_conditions': segment_weather
                    })
                elif risk_score > 0.4:
                    risks['moderate_risk_segments'].append({
                        'segment_id': i,
                        'start_point': start_point,
                        'end_point': end_point,
                        'risk_score': risk_score,
                        'weather_conditions': segment_weather
                    })
                else:
                    risks['low_risk_segments'].append({
                        'segment_id': i,
                        'start_point': start_point,
                        'end_point': end_point,
                        'risk_score': risk_score,
                        'weather_conditions': segment_weather
                    })
            
            # Calculate overall risk score
            risks['overall_risk_score'] = np.mean(risk_scores) if risk_scores else 0.0
            
            # Generate recommendations
            risks['recommendations'] = self._generate_weather_recommendations(risks)
            
            return risks
            
        except Exception as e:
            self.logger.error(f"Error assessing route weather risks: {str(e)}")
            return {}
    
    def _weather_points_to_dataframe(self, weather_points: List[WeatherPoint]) -> pd.DataFrame:
        """Convert weather points to pandas DataFrame"""
        data = []
        for point in weather_points:
            data.append({
                'lat': point.lat,
                'lon': point.lon,
                'timestamp': point.timestamp,
                'temperature': point.temperature,
                'wind_speed': point.wind_speed,
                'wind_direction': point.wind_direction,
                'wave_height': point.wave_height,
                'wave_direction': point.wave_direction,
                'visibility': point.visibility,
                'precipitation': point.precipitation,
                'pressure': point.pressure,
                'humidity': point.humidity
            })
        
        return pd.DataFrame(data)
    
    def _calculate_statistics(self, df: pd.DataFrame) -> Dict:
        """Calculate basic weather statistics"""
        return {
            'temperature': {
                'mean': df['temperature'].mean(),
                'std': df['temperature'].std(),
                'min': df['temperature'].min(),
                'max': df['temperature'].max()
            },
            'wind_speed': {
                'mean': df['wind_speed'].mean(),
                'std': df['wind_speed'].std(),
                'min': df['wind_speed'].min(),
                'max': df['wind_speed'].max()
            },
            'wave_height': {
                'mean': df['wave_height'].mean(),
                'std': df['wave_height'].std(),
                'min': df['wave_height'].min(),
                'max': df['wave_height'].max()
            },
            'visibility': {
                'mean': df['visibility'].mean(),
                'std': df['visibility'].std(),
                'min': df['visibility'].min(),
                'max': df['visibility'].max()
            }
        }
    
    def _analyze_seasonal_patterns(self, df: pd.DataFrame) -> Dict:
        """Analyze seasonal weather patterns"""
        df['month'] = df['timestamp'].dt.month
        df['season'] = df['timestamp'].dt.month % 12 // 3 + 1
        
        seasonal_stats = {}
        for season in range(1, 5):
            season_data = df[df['season'] == season]
            if not season_data.empty:
                seasonal_stats[f'season_{season}'] = {
                    'avg_wind_speed': season_data['wind_speed'].mean(),
                    'avg_wave_height': season_data['wave_height'].mean(),
                    'storm_frequency': len(season_data[season_data['wind_speed'] > self.weather_thresholds['severe_wind']]) / len(season_data)
                }
        
        return seasonal_stats
    
    def _identify_extreme_events(self, df: pd.DataFrame) -> Dict:
        """Identify extreme weather events"""
        extreme_events = {
            'storms': df[df['wind_speed'] > self.weather_thresholds['severe_wind']],
            'high_waves': df[df['wave_height'] > self.weather_thresholds['severe_waves']],
            'poor_visibility': df[df['visibility'] < self.weather_thresholds['poor_visibility']]
        }
        
        return {
            'storm_count': len(extreme_events['storms']),
            'high_wave_count': len(extreme_events['high_waves']),
            'poor_visibility_count': len(extreme_events['poor_visibility']),
            'events': extreme_events
        }
    
    def _analyze_trends(self, df: pd.DataFrame) -> Dict:
        """Analyze weather trends over time"""
        df_sorted = df.sort_values('timestamp')
        
        # Simple linear trend analysis
        x = np.arange(len(df_sorted))
        
        trends = {}
        for column in ['temperature', 'wind_speed', 'wave_height']:
            if column in df_sorted.columns:
                y = df_sorted[column].values
                if len(y) > 1:
                    slope = np.polyfit(x, y, 1)[0]
                    trends[column] = {
                        'slope': slope,
                        'trend_direction': 'increasing' if slope > 0 else 'decreasing',
                        'trend_strength': abs(slope)
                    }
        
        return trends
    
    def _assess_weather_risks(self, df: pd.DataFrame) -> Dict:
        """Assess overall weather risks"""
        risk_factors = {
            'high_wind_risk': len(df[df['wind_speed'] > 25]) / len(df),
            'high_wave_risk': len(df[df['wave_height'] > 4]) / len(df),
            'visibility_risk': len(df[df['visibility'] < 5]) / len(df),
            'storm_risk': len(df[df['wind_speed'] > self.weather_thresholds['severe_wind']]) / len(df)
        }
        
        overall_risk = np.mean(list(risk_factors.values()))
        
        return {
            'risk_factors': risk_factors,
            'overall_risk': overall_risk,
            'risk_level': 'high' if overall_risk > 0.3 else 'medium' if overall_risk > 0.1 else 'low'
        }
    
    def _generate_weather_point(self, lat: float, lon: float, timestamp: datetime) -> WeatherPoint:
        """Generate synthetic weather point (placeholder for ML model)"""
        # This would be replaced with actual ML model predictions
        import random
        
        return WeatherPoint(
            lat=lat,
            lon=lon,
            timestamp=timestamp,
            temperature=random.uniform(10, 30),
            wind_speed=random.uniform(5, 25),
            wind_direction=random.uniform(0, 360),
            wave_height=random.uniform(0.5, 3.0),
            wave_direction=random.uniform(0, 360),
            visibility=random.uniform(5, 20),
            precipitation=random.uniform(0, 10),
            pressure=random.uniform(1000, 1020),
            humidity=random.uniform(60, 90)
        )
    
    def _calculate_forecast_confidence(self, location: Tuple[float, float]) -> float:
        """Calculate forecast confidence based on historical accuracy"""
        # Placeholder - would use historical forecast accuracy data
        return 0.85
    
    def _get_segment_weather(self, start_point: Tuple, end_point: Tuple) -> Dict:
        """Get weather conditions for a route segment"""
        # Placeholder - would interpolate weather between points
        return {
            'avg_wind_speed': 15.0,
            'max_wind_speed': 25.0,
            'avg_wave_height': 2.0,
            'max_wave_height': 4.0,
            'avg_visibility': 10.0,
            'min_visibility': 5.0
        }
    
    def _calculate_segment_risk(self, weather: Dict) -> float:
        """Calculate risk score for a route segment"""
        risk_score = 0.0
        
        # Wind risk
        if weather['max_wind_speed'] > self.weather_thresholds['severe_wind']:
            risk_score += 0.4
        elif weather['avg_wind_speed'] > 20:
            risk_score += 0.2
        
        # Wave risk
        if weather['max_wave_height'] > self.weather_thresholds['severe_waves']:
            risk_score += 0.3
        elif weather['avg_wave_height'] > 3:
            risk_score += 0.15
        
        # Visibility risk
        if weather['min_visibility'] < self.weather_thresholds['poor_visibility']:
            risk_score += 0.3
        
        return min(1.0, risk_score)
    
    def _generate_weather_recommendations(self, risks: Dict) -> List[str]:
        """Generate weather-based recommendations"""
        recommendations = []
        
        if risks['overall_risk_score'] > 0.7:
            recommendations.append("Consider delaying departure due to high weather risks")
            recommendations.append("Plan alternative route to avoid severe weather conditions")
        
        if len(risks['high_risk_segments']) > 0:
            recommendations.append(f"Route contains {len(risks['high_risk_segments'])} high-risk segments")
            recommendations.append("Consider weather routing to minimize exposure to severe conditions")
        
        if risks['overall_risk_score'] < 0.3:
            recommendations.append("Weather conditions are favorable for the planned route")
        
        return recommendations 