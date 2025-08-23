import pandas as pd
import numpy as np
import json
import logging
from typing import Dict, List, Any, Optional, Union
from datetime import datetime, timedelta
import math

class DataProcessor:
    """Utility class for data processing and transformations"""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
    
    def process_voyage_data(self, raw_data: Dict) -> Dict:
        """
        Process and clean voyage data
        
        Args:
            raw_data: Raw voyage data
            
        Returns:
            Dict: Processed voyage data
        """
        try:
            processed = raw_data.copy()
            
            # Clean and validate coordinates
            if 'waypoints' in processed:
                processed['waypoints'] = self._clean_waypoints(processed['waypoints'])
            
            # Process weather data
            if 'weather_data' in processed:
                processed['weather_data'] = self._process_weather_data(processed['weather_data'])
            
            # Calculate additional metrics
            processed = self._calculate_additional_metrics(processed)
            
            # Add processing metadata
            processed['processing_info'] = {
                'processed_at': datetime.now().isoformat(),
                'data_quality_score': self._calculate_data_quality(processed),
                'processing_version': '1.0'
            }
            
            return processed
            
        except Exception as e:
            self.logger.error(f"Error processing voyage data: {str(e)}")
            return raw_data
    
    def aggregate_weather_data(self, weather_data: List[Dict]) -> Dict:
        """
        Aggregate weather data from multiple sources
        
        Args:
            weather_data: List of weather data points
            
        Returns:
            Dict: Aggregated weather data
        """
        try:
            if not weather_data:
                return {}
            
            # Convert to DataFrame for easier processing
            df = pd.DataFrame(weather_data)
            
            # Aggregate by location and time
            aggregated = {}
            
            if 'lat' in df.columns and 'lon' in df.columns:
                # Group by location
                for _, group in df.groupby(['lat', 'lon']):
                    location_key = f"{group['lat'].iloc[0]:.2f},{group['lon'].iloc[0]:.2f}"
                    
                    aggregated[location_key] = {
                        'coordinates': {
                            'lat': group['lat'].iloc[0],
                            'lon': group['lon'].iloc[0]
                        },
                        'weather_summary': self._calculate_weather_summary(group),
                        'data_points': len(group),
                        'last_updated': group.get('timestamp', datetime.now().isoformat()).iloc[-1]
                    }
            
            return aggregated
            
        except Exception as e:
            self.logger.error(f"Error aggregating weather data: {str(e)}")
            return {}
    
    def calculate_route_statistics(self, route_data: Dict) -> Dict:
        """
        Calculate comprehensive route statistics
        
        Args:
            route_data: Route data dictionary
            
        Returns:
            Dict: Route statistics
        """
        try:
            waypoints = route_data.get('waypoints', [])
            
            if not waypoints:
                return {}
            
            # Calculate basic statistics
            total_distance = self._calculate_total_distance(waypoints)
            total_duration = self._calculate_total_duration(waypoints)
            
            # Calculate fuel statistics
            fuel_stats = self._calculate_fuel_statistics(waypoints)
            
            # Calculate weather statistics
            weather_stats = self._calculate_weather_statistics(waypoints)
            
            # Calculate risk statistics
            risk_stats = self._calculate_risk_statistics(waypoints)
            
            return {
                'total_distance_nm': total_distance,
                'total_duration_hours': total_duration,
                'average_speed_knots': total_distance / total_duration if total_duration > 0 else 0,
                'fuel_statistics': fuel_stats,
                'weather_statistics': weather_stats,
                'risk_statistics': risk_stats,
                'waypoint_count': len(waypoints),
                'calculated_at': datetime.now().isoformat()
            }
            
        except Exception as e:
            self.logger.error(f"Error calculating route statistics: {str(e)}")
            return {}
    
    def optimize_route_waypoints(self, waypoints: List[Dict], 
                               optimization_criteria: str = 'balanced') -> List[Dict]:
        """
        Optimize route waypoints based on criteria
        
        Args:
            waypoints: List of waypoints
            optimization_criteria: Optimization criteria ('distance', 'time', 'fuel', 'safety', 'balanced')
            
        Returns:
            List[Dict]: Optimized waypoints
        """
        try:
            if not waypoints or len(waypoints) < 2:
                return waypoints
            
            # Convert to DataFrame for processing
            df = pd.DataFrame(waypoints)
            
            if optimization_criteria == 'distance':
                return self._optimize_for_distance(df)
            elif optimization_criteria == 'time':
                return self._optimize_for_time(df)
            elif optimization_criteria == 'fuel':
                return self._optimize_for_fuel(df)
            elif optimization_criteria == 'safety':
                return self._optimize_for_safety(df)
            else:  # balanced
                return self._optimize_balanced(df)
                
        except Exception as e:
            self.logger.error(f"Error optimizing route waypoints: {str(e)}")
            return waypoints
    
    def generate_route_report(self, voyage_data: Dict) -> Dict:
        """
        Generate comprehensive route report
        
        Args:
            voyage_data: Complete voyage data
            
        Returns:
            Dict: Route report
        """
        try:
            report = {
                'report_id': self._generate_report_id(),
                'generated_at': datetime.now().isoformat(),
                'voyage_summary': self._generate_voyage_summary(voyage_data),
                'route_analysis': self._analyze_route(voyage_data),
                'weather_analysis': self._analyze_weather(voyage_data),
                'cost_analysis': self._analyze_costs(voyage_data),
                'risk_assessment': self._assess_risks(voyage_data),
                'recommendations': self._generate_recommendations(voyage_data)
            }
            
            return report
            
        except Exception as e:
            self.logger.error(f"Error generating route report: {str(e)}")
            return {}
    
    def _clean_waypoints(self, waypoints: List[Dict]) -> List[Dict]:
        """Clean and validate waypoints"""
        cleaned = []
        
        for waypoint in waypoints:
            try:
                # Validate coordinates
                lat = float(waypoint.get('lat', 0))
                lon = float(waypoint.get('lon', 0))
                
                if -90 <= lat <= 90 and -180 <= lon <= 180:
                    cleaned_waypoint = waypoint.copy()
                    cleaned_waypoint['lat'] = lat
                    cleaned_waypoint['lon'] = lon
                    cleaned.append(cleaned_waypoint)
                else:
                    self.logger.warning(f"Invalid coordinates: {lat}, {lon}")
                    
            except (ValueError, TypeError) as e:
                self.logger.warning(f"Error cleaning waypoint: {str(e)}")
                continue
        
        return cleaned
    
    def _process_weather_data(self, weather_data: Dict) -> Dict:
        """Process and clean weather data"""
        try:
            processed = weather_data.copy()
            
            # Clean numeric values
            numeric_fields = ['temperature', 'wind_speed', 'wave_height', 'visibility', 'pressure', 'humidity']
            
            for field in numeric_fields:
                if field in processed:
                    try:
                        processed[field] = float(processed[field])
                    except (ValueError, TypeError):
                        processed[field] = None
            
            # Add derived fields
            if 'wind_speed' in processed and processed['wind_speed']:
                processed['beaufort_scale'] = self._calculate_beaufort_scale(processed['wind_speed'])
            
            return processed
            
        except Exception as e:
            self.logger.error(f"Error processing weather data: {str(e)}")
            return weather_data
    
    def _calculate_additional_metrics(self, data: Dict) -> Dict:
        """Calculate additional metrics for voyage data"""
        try:
            # Calculate fuel efficiency
            if 'total_fuel_consumption' in data and 'total_distance' in data:
                data['fuel_efficiency'] = data['total_distance'] / data['total_fuel_consumption'] if data['total_fuel_consumption'] > 0 else 0
            
            # Calculate cost per nautical mile
            if 'estimated_cost' in data and 'total_distance' in data:
                data['cost_per_nm'] = data['estimated_cost'] / data['total_distance'] if data['total_distance'] > 0 else 0
            
            # Calculate average speed
            if 'total_duration' in data and 'total_distance' in data:
                duration_hours = data['total_duration'].total_seconds() / 3600 if hasattr(data['total_duration'], 'total_seconds') else 0
                data['average_speed'] = data['total_distance'] / duration_hours if duration_hours > 0 else 0
            
            return data
            
        except Exception as e:
            self.logger.error(f"Error calculating additional metrics: {str(e)}")
            return data
    
    def _calculate_data_quality(self, data: Dict) -> float:
        """Calculate data quality score (0-100)"""
        try:
            score = 100.0
            
            # Check for missing required fields
            required_fields = ['origin', 'destination', 'waypoints']
            for field in required_fields:
                if field not in data or not data[field]:
                    score -= 20
            
            # Check waypoint quality
            if 'waypoints' in data and data['waypoints']:
                waypoint_count = len(data['waypoints'])
                if waypoint_count < 3:
                    score -= 10
                elif waypoint_count > 100:
                    score -= 5
            
            # Check weather data quality
            if 'weather_data' in data and data['weather_data']:
                weather_fields = ['temperature', 'wind_speed', 'visibility']
                missing_weather = sum(1 for field in weather_fields if field not in data['weather_data'])
                score -= missing_weather * 5
            
            return max(0, score)
            
        except Exception as e:
            self.logger.error(f"Error calculating data quality: {str(e)}")
            return 50.0
    
    def _calculate_weather_summary(self, weather_group: pd.DataFrame) -> Dict:
        """Calculate weather summary for a group of weather data"""
        try:
            summary = {}
            
            # Calculate statistics for numeric fields
            numeric_fields = ['temperature', 'wind_speed', 'wave_height', 'visibility', 'pressure', 'humidity']
            
            for field in numeric_fields:
                if field in weather_group.columns:
                    values = weather_group[field].dropna()
                    if len(values) > 0:
                        summary[field] = {
                            'min': float(values.min()),
                            'max': float(values.max()),
                            'mean': float(values.mean()),
                            'std': float(values.std())
                        }
            
            return summary
            
        except Exception as e:
            self.logger.error(f"Error calculating weather summary: {str(e)}")
            return {}
    
    def _calculate_total_distance(self, waypoints: List[Dict]) -> float:
        """Calculate total distance from waypoints"""
        try:
            total_distance = 0.0
            
            for i in range(1, len(waypoints)):
                prev_point = waypoints[i-1]
                curr_point = waypoints[i]
                
                lat1, lon1 = prev_point['lat'], prev_point['lon']
                lat2, lon2 = curr_point['lat'], curr_point['lon']
                
                distance = self._haversine_distance(lat1, lon1, lat2, lon2)
                total_distance += distance
            
            return total_distance
            
        except Exception as e:
            self.logger.error(f"Error calculating total distance: {str(e)}")
            return 0.0
    
    def _calculate_total_duration(self, waypoints: List[Dict]) -> float:
        """Calculate total duration from waypoints"""
        try:
            if len(waypoints) < 2:
                return 0.0
            
            # Estimate duration based on distance and speed
            total_distance = self._calculate_total_distance(waypoints)
            average_speed = 12.0  # knots (default)
            
            return total_distance / average_speed  # hours
            
        except Exception as e:
            self.logger.error(f"Error calculating total duration: {str(e)}")
            return 0.0
    
    def _calculate_fuel_statistics(self, waypoints: List[Dict]) -> Dict:
        """Calculate fuel consumption statistics"""
        try:
            fuel_consumptions = [wp.get('fuel_consumption', 0) for wp in waypoints]
            fuel_consumptions = [f for f in fuel_consumptions if f > 0]
            
            if not fuel_consumptions:
                return {}
            
            return {
                'total_consumption': sum(fuel_consumptions),
                'average_consumption': np.mean(fuel_consumptions),
                'max_consumption': max(fuel_consumptions),
                'min_consumption': min(fuel_consumptions)
            }
            
        except Exception as e:
            self.logger.error(f"Error calculating fuel statistics: {str(e)}")
            return {}
    
    def _calculate_weather_statistics(self, waypoints: List[Dict]) -> Dict:
        """Calculate weather statistics"""
        try:
            weather_data = []
            
            for wp in waypoints:
                if 'weather_conditions' in wp and wp['weather_conditions']:
                    weather_data.append(wp['weather_conditions'])
            
            if not weather_data:
                return {}
            
            # Calculate statistics for weather fields
            stats = {}
            weather_fields = ['wind_speed', 'wave_height', 'visibility']
            
            for field in weather_fields:
                values = [w.get(field, 0) for w in weather_data if w.get(field) is not None]
                if values:
                    stats[field] = {
                        'average': np.mean(values),
                        'max': max(values),
                        'min': min(values)
                    }
            
            return stats
            
        except Exception as e:
            self.logger.error(f"Error calculating weather statistics: {str(e)}")
            return {}
    
    def _calculate_risk_statistics(self, waypoints: List[Dict]) -> Dict:
        """Calculate risk statistics"""
        try:
            risk_scores = []
            
            for wp in waypoints:
                if 'weather_conditions' in wp and wp['weather_conditions']:
                    weather = wp['weather_conditions']
                    risk_score = self._calculate_weather_risk(weather)
                    risk_scores.append(risk_score)
            
            if not risk_scores:
                return {}
            
            return {
                'average_risk': np.mean(risk_scores),
                'max_risk': max(risk_scores),
                'high_risk_segments': sum(1 for r in risk_scores if r > 0.7),
                'total_segments': len(risk_scores)
            }
            
        except Exception as e:
            self.logger.error(f"Error calculating risk statistics: {str(e)}")
            return {}
    
    def _calculate_weather_risk(self, weather: Dict) -> float:
        """Calculate weather risk score (0-1)"""
        try:
            risk_score = 0.0
            
            # Wind risk
            wind_speed = weather.get('wind_speed', 0)
            if wind_speed > 35:
                risk_score += 0.4
            elif wind_speed > 25:
                risk_score += 0.2
            
            # Wave risk
            wave_height = weather.get('wave_height', 0)
            if wave_height > 6:
                risk_score += 0.3
            elif wave_height > 4:
                risk_score += 0.15
            
            # Visibility risk
            visibility = weather.get('visibility', 10)
            if visibility < 2:
                risk_score += 0.3
            elif visibility < 5:
                risk_score += 0.15
            
            return min(1.0, risk_score)
            
        except Exception as e:
            self.logger.error(f"Error calculating weather risk: {str(e)}")
            return 0.0
    
    def _haversine_distance(self, lat1: float, lon1: float, lat2: float, lon2: float) -> float:
        """Calculate distance between two points using Haversine formula"""
        try:
            R = 3440.065  # Earth's radius in nautical miles
            
            lat1, lon1, lat2, lon2 = map(math.radians, [lat1, lon1, lat2, lon2])
            dlat = lat2 - lat1
            dlon = lon2 - lon1
            
            a = math.sin(dlat/2)**2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon/2)**2
            c = 2 * math.asin(math.sqrt(a))
            
            return R * c
            
        except Exception as e:
            self.logger.error(f"Error calculating Haversine distance: {str(e)}")
            return 0.0
    
    def _calculate_beaufort_scale(self, wind_speed: float) -> int:
        """Calculate Beaufort scale from wind speed"""
        try:
            if wind_speed < 1:
                return 0
            elif wind_speed < 3:
                return 1
            elif wind_speed < 6:
                return 2
            elif wind_speed < 10:
                return 3
            elif wind_speed < 16:
                return 4
            elif wind_speed < 21:
                return 5
            elif wind_speed < 27:
                return 6
            elif wind_speed < 33:
                return 7
            elif wind_speed < 40:
                return 8
            elif wind_speed < 47:
                return 9
            elif wind_speed < 55:
                return 10
            elif wind_speed < 63:
                return 11
            else:
                return 12
                
        except Exception as e:
            self.logger.error(f"Error calculating Beaufort scale: {str(e)}")
            return 0
    
    def _generate_report_id(self) -> str:
        """Generate unique report ID"""
        try:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            import uuid
            unique_id = str(uuid.uuid4())[:8]
            return f"RPT_{timestamp}_{unique_id}"
            
        except Exception as e:
            self.logger.error(f"Error generating report ID: {str(e)}")
            return f"RPT_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
    
    def _generate_voyage_summary(self, voyage_data: Dict) -> Dict:
        """Generate voyage summary"""
        try:
            return {
                'origin': voyage_data.get('origin', 'Unknown'),
                'destination': voyage_data.get('destination', 'Unknown'),
                'vessel_type': voyage_data.get('vessel_type', 'Unknown'),
                'total_distance': voyage_data.get('total_distance', 0),
                'total_duration': str(voyage_data.get('total_duration', '')),
                'estimated_cost': voyage_data.get('estimated_cost', 0),
                'optimization_score': voyage_data.get('optimization_score', 0)
            }
            
        except Exception as e:
            self.logger.error(f"Error generating voyage summary: {str(e)}")
            return {}
    
    def _analyze_route(self, voyage_data: Dict) -> Dict:
        """Analyze route characteristics"""
        try:
            waypoints = voyage_data.get('waypoints', [])
            
            return {
                'waypoint_count': len(waypoints),
                'route_efficiency': self._calculate_route_efficiency(waypoints),
                'geographic_distribution': self._analyze_geographic_distribution(waypoints),
                'route_complexity': self._calculate_route_complexity(waypoints)
            }
            
        except Exception as e:
            self.logger.error(f"Error analyzing route: {str(e)}")
            return {}
    
    def _analyze_weather(self, voyage_data: Dict) -> Dict:
        """Analyze weather conditions"""
        try:
            weather_data = voyage_data.get('weather_data', {})
            
            return {
                'weather_summary': weather_data,
                'weather_risks': self._identify_weather_risks(weather_data),
                'seasonal_factors': self._analyze_seasonal_factors(voyage_data)
            }
            
        except Exception as e:
            self.logger.error(f"Error analyzing weather: {str(e)}")
            return {}
    
    def _analyze_costs(self, voyage_data: Dict) -> Dict:
        """Analyze voyage costs"""
        try:
            return {
                'total_cost': voyage_data.get('estimated_cost', 0),
                'cost_breakdown': voyage_data.get('cost_breakdown', {}),
                'cost_efficiency': voyage_data.get('cost_per_nm', 0),
                'fuel_cost': voyage_data.get('fuel_cost', 0)
            }
            
        except Exception as e:
            self.logger.error(f"Error analyzing costs: {str(e)}")
            return {}
    
    def _assess_risks(self, voyage_data: Dict) -> Dict:
        """Assess voyage risks"""
        try:
            return {
                'overall_risk': voyage_data.get('overall_risk', 'low'),
                'weather_risks': voyage_data.get('weather_risks', []),
                'operational_risks': voyage_data.get('operational_risks', []),
                'mitigation_strategies': voyage_data.get('mitigation_strategies', [])
            }
            
        except Exception as e:
            self.logger.error(f"Error assessing risks: {str(e)}")
            return {}
    
    def _generate_recommendations(self, voyage_data: Dict) -> List[str]:
        """Generate recommendations based on voyage data"""
        try:
            recommendations = []
            
            # Add recommendations based on various factors
            if voyage_data.get('optimization_score', 0) < 70:
                recommendations.append("Consider route optimization to improve efficiency")
            
            if voyage_data.get('estimated_cost', 0) > 1000000:
                recommendations.append("High voyage costs - consider alternative routes or timing")
            
            weather_risks = voyage_data.get('weather_risks', [])
            if len(weather_risks) > 3:
                recommendations.append("Multiple weather risks identified - consider route adjustment")
            
            return recommendations
            
        except Exception as e:
            self.logger.error(f"Error generating recommendations: {str(e)}")
            return []
    
    # Placeholder methods for optimization algorithms
    def _optimize_for_distance(self, df: pd.DataFrame) -> List[Dict]:
        """Optimize route for minimum distance"""
        return df.to_dict('records')
    
    def _optimize_for_time(self, df: pd.DataFrame) -> List[Dict]:
        """Optimize route for minimum time"""
        return df.to_dict('records')
    
    def _optimize_for_fuel(self, df: pd.DataFrame) -> List[Dict]:
        """Optimize route for minimum fuel consumption"""
        return df.to_dict('records')
    
    def _optimize_for_safety(self, df: pd.DataFrame) -> List[Dict]:
        """Optimize route for maximum safety"""
        return df.to_dict('records')
    
    def _optimize_balanced(self, df: pd.DataFrame) -> List[Dict]:
        """Optimize route with balanced criteria"""
        return df.to_dict('records')
    
    # Additional helper methods
    def _calculate_route_efficiency(self, waypoints: List[Dict]) -> float:
        """Calculate route efficiency score"""
        try:
            if len(waypoints) < 2:
                return 0.0
            
            # Calculate straight-line distance vs actual distance
            start = waypoints[0]
            end = waypoints[-1]
            
            straight_distance = self._haversine_distance(
                start['lat'], start['lon'], end['lat'], end['lon']
            )
            
            actual_distance = self._calculate_total_distance(waypoints)
            
            if actual_distance > 0:
                return straight_distance / actual_distance
            else:
                return 0.0
                
        except Exception as e:
            self.logger.error(f"Error calculating route efficiency: {str(e)}")
            return 0.0
    
    def _analyze_geographic_distribution(self, waypoints: List[Dict]) -> Dict:
        """Analyze geographic distribution of waypoints"""
        try:
            lats = [wp['lat'] for wp in waypoints]
            lons = [wp['lon'] for wp in waypoints]
            
            return {
                'lat_range': {'min': min(lats), 'max': max(lats)},
                'lon_range': {'min': min(lons), 'max': max(lons)},
                'geographic_center': {
                    'lat': sum(lats) / len(lats),
                    'lon': sum(lons) / len(lons)
                }
            }
            
        except Exception as e:
            self.logger.error(f"Error analyzing geographic distribution: {str(e)}")
            return {}
    
    def _calculate_route_complexity(self, waypoints: List[Dict]) -> float:
        """Calculate route complexity score"""
        try:
            if len(waypoints) < 3:
                return 0.0
            
            # Calculate average turn angle
            angles = []
            for i in range(1, len(waypoints) - 1):
                angle = self._calculate_turn_angle(
                    waypoints[i-1], waypoints[i], waypoints[i+1]
                )
                angles.append(abs(angle))
            
            if angles:
                return np.mean(angles)
            else:
                return 0.0
                
        except Exception as e:
            self.logger.error(f"Error calculating route complexity: {str(e)}")
            return 0.0
    
    def _calculate_turn_angle(self, p1: Dict, p2: Dict, p3: Dict) -> float:
        """Calculate turn angle between three points"""
        try:
            # Calculate bearings
            bearing1 = self._calculate_bearing(p1['lat'], p1['lon'], p2['lat'], p2['lon'])
            bearing2 = self._calculate_bearing(p2['lat'], p2['lon'], p3['lat'], p3['lon'])
            
            # Calculate turn angle
            angle = bearing2 - bearing1
            
            # Normalize to -180 to 180 degrees
            if angle > 180:
                angle -= 360
            elif angle < -180:
                angle += 360
            
            return angle
            
        except Exception as e:
            self.logger.error(f"Error calculating turn angle: {str(e)}")
            return 0.0
    
    def _calculate_bearing(self, lat1: float, lon1: float, lat2: float, lon2: float) -> float:
        """Calculate bearing between two points"""
        try:
            lat1, lon1, lat2, lon2 = map(math.radians, [lat1, lon1, lat2, lon2])
            
            dlon = lon2 - lon1
            y = math.sin(dlon) * math.cos(lat2)
            x = math.cos(lat1) * math.sin(lat2) - math.sin(lat1) * math.cos(lat2) * math.cos(dlon)
            
            bearing = math.atan2(y, x)
            bearing = math.degrees(bearing)
            
            return (bearing + 360) % 360
            
        except Exception as e:
            self.logger.error(f"Error calculating bearing: {str(e)}")
            return 0.0
    
    def _identify_weather_risks(self, weather_data: Dict) -> List[str]:
        """Identify weather risks"""
        try:
            risks = []
            
            if weather_data.get('wind_speed', 0) > 25:
                risks.append("High wind conditions")
            
            if weather_data.get('wave_height', 0) > 4:
                risks.append("High wave conditions")
            
            if weather_data.get('visibility', 10) < 5:
                risks.append("Poor visibility")
            
            return risks
            
        except Exception as e:
            self.logger.error(f"Error identifying weather risks: {str(e)}")
            return []
    
    def _analyze_seasonal_factors(self, voyage_data: Dict) -> Dict:
        """Analyze seasonal factors"""
        try:
            # This would analyze seasonal patterns
            return {
                'season': 'unknown',
                'seasonal_risks': [],
                'seasonal_benefits': []
            }
            
        except Exception as e:
            self.logger.error(f"Error analyzing seasonal factors: {str(e)}")
            return {} 