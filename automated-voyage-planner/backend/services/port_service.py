import requests
import logging
from typing import Dict, List, Optional, Tuple
from datetime import datetime
import json
from config import Config

class PortService:
    """Service for port information and data"""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.api_url = Config.MARINE_TRAFFIC_API_URL
        self.api_key = Config.MARINE_TRAFFIC_API_KEY
        
        # Cache for port data
        self.port_cache = {}
        self.cache_timeout = Config.CACHE_TIMEOUT
        
        # Load port database
        self.load_port_database()
    
    def load_port_database(self):
        """Load port database with sample data"""
        self.ports = {
            'ROT': {
                'name': 'Rotterdam',
                'country': 'Netherlands',
                'coordinates': (51.9225, 4.4792),
                'timezone': 'Europe/Amsterdam',
                'fees': {
                    'port_dues': 15000,
                    'pilotage': 5000,
                    'berth_fees': 8000,
                    'total': 28000
                },
                'facilities': ['bunkering', 'provisions', 'repairs', 'crew_change'],
                'restrictions': {
                    'max_draft': 24.0,
                    'max_length': 400,
                    'max_beam': 60,
                    'air_draft': 68
                },
                'operating_hours': '24/7',
                'contact': {
                    'phone': '+31 10 252 1000',
                    'email': 'info@portofrotterdam.com'
                }
            },
            'SIN': {
                'name': 'Singapore',
                'country': 'Singapore',
                'coordinates': (1.2903, 103.8520),
                'timezone': 'Asia/Singapore',
                'fees': {
                    'port_dues': 12000,
                    'pilotage': 4000,
                    'berth_fees': 6000,
                    'total': 22000
                },
                'facilities': ['bunkering', 'provisions', 'repairs', 'crew_change', 'medical'],
                'restrictions': {
                    'max_draft': 23.0,
                    'max_length': 380,
                    'max_beam': 55,
                    'air_draft': 65
                },
                'operating_hours': '24/7',
                'contact': {
                    'phone': '+65 6271 1888',
                    'email': 'info@mpa.gov.sg'
                }
            },
            'SHA': {
                'name': 'Shanghai',
                'country': 'China',
                'coordinates': (31.2304, 121.4737),
                'timezone': 'Asia/Shanghai',
                'fees': {
                    'port_dues': 18000,
                    'pilotage': 6000,
                    'berth_fees': 10000,
                    'total': 34000
                },
                'facilities': ['bunkering', 'provisions', 'repairs', 'crew_change'],
                'restrictions': {
                    'max_draft': 22.0,
                    'max_length': 350,
                    'max_beam': 50,
                    'air_draft': 60
                },
                'operating_hours': '24/7',
                'contact': {
                    'phone': '+86 21 6329 0000',
                    'email': 'info@portshanghai.com.cn'
                }
            },
            'LAX': {
                'name': 'Los Angeles',
                'country': 'USA',
                'coordinates': (34.0522, -118.2437),
                'timezone': 'America/Los_Angeles',
                'fees': {
                    'port_dues': 20000,
                    'pilotage': 7000,
                    'berth_fees': 12000,
                    'total': 39000
                },
                'facilities': ['bunkering', 'provisions', 'repairs', 'crew_change', 'medical'],
                'restrictions': {
                    'max_draft': 21.0,
                    'max_length': 400,
                    'max_beam': 60,
                    'air_draft': 70
                },
                'operating_hours': '24/7',
                'contact': {
                    'phone': '+1 310 732 7678',
                    'email': 'info@portoflosangeles.org'
                }
            },
            'NYC': {
                'name': 'New York',
                'country': 'USA',
                'coordinates': (40.7128, -74.0060),
                'timezone': 'America/New_York',
                'fees': {
                    'port_dues': 22000,
                    'pilotage': 8000,
                    'berth_fees': 14000,
                    'total': 44000
                },
                'facilities': ['bunkering', 'provisions', 'repairs', 'crew_change', 'medical'],
                'restrictions': {
                    'max_draft': 20.0,
                    'max_length': 380,
                    'max_beam': 55,
                    'air_draft': 65
                },
                'operating_hours': '24/7',
                'contact': {
                    'phone': '+1 212 435 4600',
                    'email': 'info@nyc.gov'
                }
            },
            'HKG': {
                'name': 'Hong Kong',
                'country': 'China',
                'coordinates': (22.3193, 114.1694),
                'timezone': 'Asia/Hong_Kong',
                'fees': {
                    'port_dues': 16000,
                    'pilotage': 5000,
                    'berth_fees': 9000,
                    'total': 30000
                },
                'facilities': ['bunkering', 'provisions', 'repairs', 'crew_change', 'medical'],
                'restrictions': {
                    'max_draft': 22.5,
                    'max_length': 360,
                    'max_beam': 52,
                    'air_draft': 62
                },
                'operating_hours': '24/7',
                'contact': {
                    'phone': '+852 2858 4882',
                    'email': 'info@mardep.gov.hk'
                }
            },
            'HAM': {
                'name': 'Hamburg',
                'country': 'Germany',
                'coordinates': (53.5511, 9.9937),
                'timezone': 'Europe/Berlin',
                'fees': {
                    'port_dues': 14000,
                    'pilotage': 4500,
                    'berth_fees': 7000,
                    'total': 25500
                },
                'facilities': ['bunkering', 'provisions', 'repairs', 'crew_change'],
                'restrictions': {
                    'max_draft': 18.0,
                    'max_length': 350,
                    'max_beam': 50,
                    'air_draft': 58
                },
                'operating_hours': '24/7',
                'contact': {
                    'phone': '+49 40 37709 0',
                    'email': 'info@hafen-hamburg.de'
                }
            },
            'ANT': {
                'name': 'Antwerp',
                'country': 'Belgium',
                'coordinates': (51.2194, 4.4025),
                'timezone': 'Europe/Brussels',
                'fees': {
                    'port_dues': 13000,
                    'pilotage': 4000,
                    'berth_fees': 6500,
                    'total': 23500
                },
                'facilities': ['bunkering', 'provisions', 'repairs', 'crew_change'],
                'restrictions': {
                    'max_draft': 19.0,
                    'max_length': 340,
                    'max_beam': 48,
                    'air_draft': 56
                },
                'operating_hours': '24/7',
                'contact': {
                    'phone': '+32 3 205 2011',
                    'email': 'info@portofantwerp.com'
                }
            },
            'BUS': {
                'name': 'Busan',
                'country': 'South Korea',
                'coordinates': (35.1796, 129.0756),
                'timezone': 'Asia/Seoul',
                'fees': {
                    'port_dues': 15000,
                    'pilotage': 5000,
                    'berth_fees': 8000,
                    'total': 28000
                },
                'facilities': ['bunkering', 'provisions', 'repairs', 'crew_change'],
                'restrictions': {
                    'max_draft': 21.5,
                    'max_length': 360,
                    'max_beam': 52,
                    'air_draft': 60
                },
                'operating_hours': '24/7',
                'contact': {
                    'phone': '+82 51 888 1114',
                    'email': 'info@busanpa.com'
                }
            }
        }
    
    def get_port_data(self, origin: str, destination: str = None) -> Dict:
        """
        Get port data for origin and destination
        
        Args:
            origin: Origin port code
            destination: Destination port code (optional)
            
        Returns:
            Dict: Port data for both ports
        """
        try:
            result = {
                'origin': self._get_single_port_data(origin),
                'timestamp': datetime.now().isoformat()
            }
            
            if destination:
                result['destination'] = self._get_single_port_data(destination)
            
            return result
            
        except Exception as e:
            self.logger.error(f"Error getting port data: {str(e)}")
            return self._get_fallback_port_data(origin, destination)
    
    def get_single_port(self, port_code: str) -> Dict:
        """
        Get data for a single port
        
        Args:
            port_code: Port code
            
        Returns:
            Dict: Port data
        """
        try:
            # Check cache first
            cache_key = f"port_{port_code}"
            if self._is_cache_valid(cache_key):
                return self.port_cache[cache_key]['data']
            
            # Get port data
            port_data = self._get_single_port_data(port_code)
            
            # Cache the result
            self._cache_port_data(cache_key, port_data)
            
            return port_data
            
        except Exception as e:
            self.logger.error(f"Error getting single port data: {str(e)}")
            return self._get_fallback_single_port(port_code)
    
    def search_ports(self, query: str) -> List[Dict]:
        """
        Search ports by name or code
        
        Args:
            query: Search query
            
        Returns:
            List[Dict]: Matching ports
        """
        try:
            results = []
            query_lower = query.lower()
            
            for port_code, port_data in self.ports.items():
                if (query_lower in port_code.lower() or 
                    query_lower in port_data['name'].lower() or
                    query_lower in port_data['country'].lower()):
                    results.append({
                        'port_code': port_code,
                        **port_data
                    })
            
            return results
            
        except Exception as e:
            self.logger.error(f"Error searching ports: {str(e)}")
            return []
    
    def get_nearby_ports(self, lat: float, lon: float, radius_km: float = 100) -> List[Dict]:
        """
        Get ports within a specified radius
        
        Args:
            lat: Latitude
            lon: Longitude
            radius_km: Search radius in kilometers
            
        Returns:
            List[Dict]: Nearby ports
        """
        try:
            nearby_ports = []
            
            for port_code, port_data in self.ports.items():
                port_lat, port_lon = port_data['coordinates']
                distance = self._calculate_distance((lat, lon), (port_lat, port_lon))
                
                if distance <= radius_km:
                    nearby_ports.append({
                        'port_code': port_code,
                        'distance_km': distance,
                        **port_data
                    })
            
            # Sort by distance
            nearby_ports.sort(key=lambda x: x['distance_km'])
            
            return nearby_ports
            
        except Exception as e:
            self.logger.error(f"Error getting nearby ports: {str(e)}")
            return []
    
    def get_port_fees(self, port_code: str, vessel_type: str = 'bulk_carrier') -> Dict:
        """
        Get detailed port fees for a specific vessel type
        
        Args:
            port_code: Port code
            vessel_type: Type of vessel
            
        Returns:
            Dict: Detailed fee breakdown
        """
        try:
            port_data = self.get_single_port(port_code)
            
            if not port_data:
                return {}
            
            base_fees = port_data.get('fees', {})
            
            # Adjust fees based on vessel type
            vessel_adjustments = {
                'bulk_carrier': 1.0,
                'container_ship': 1.2,
                'tanker': 1.1,
                'lng_carrier': 1.3,
                'passenger_ship': 1.4
            }
            
            adjustment = vessel_adjustments.get(vessel_type, 1.0)
            
            adjusted_fees = {}
            for fee_type, amount in base_fees.items():
                if fee_type != 'total':
                    adjusted_fees[fee_type] = round(amount * adjustment, 2)
            
            adjusted_fees['total'] = sum(adjusted_fees.values())
            adjusted_fees['vessel_type'] = vessel_type
            adjusted_fees['adjustment_factor'] = adjustment
            
            return adjusted_fees
            
        except Exception as e:
            self.logger.error(f"Error getting port fees: {str(e)}")
            return {}
    
    def get_port_restrictions(self, port_code: str) -> Dict:
        """
        Get port restrictions and limitations
        
        Args:
            port_code: Port code
            
        Returns:
            Dict: Port restrictions
        """
        try:
            port_data = self.get_single_port(port_code)
            
            if not port_data:
                return {}
            
            restrictions = port_data.get('restrictions', {})
            
            # Add additional restriction information
            restrictions['operating_hours'] = port_data.get('operating_hours', 'Unknown')
            restrictions['facilities'] = port_data.get('facilities', [])
            
            return restrictions
            
        except Exception as e:
            self.logger.error(f"Error getting port restrictions: {str(e)}")
            return {}
    
    def get_port_contact(self, port_code: str) -> Dict:
        """
        Get port contact information
        
        Args:
            port_code: Port code
            
        Returns:
            Dict: Contact information
        """
        try:
            port_data = self.get_single_port(port_code)
            
            if not port_data:
                return {}
            
            contact = port_data.get('contact', {})
            contact['port_name'] = port_data.get('name', 'Unknown')
            contact['country'] = port_data.get('country', 'Unknown')
            
            return contact
            
        except Exception as e:
            self.logger.error(f"Error getting port contact: {str(e)}")
            return {}
    
    def get_port_weather(self, port_code: str) -> Dict:
        """
        Get current weather at port location
        
        Args:
            port_code: Port code
            
        Returns:
            Dict: Weather information
        """
        try:
            port_data = self.get_single_port(port_code)
            
            if not port_data:
                return {}
            
            lat, lon = port_data['coordinates']
            
            # In practice, this would call a weather service
            # For now, return sample weather data
            import random
            
            return {
                'port_code': port_code,
                'port_name': port_data['name'],
                'coordinates': port_data['coordinates'],
                'weather': {
                    'temperature': random.uniform(10, 30),
                    'wind_speed': random.uniform(5, 25),
                    'wind_direction': random.uniform(0, 360),
                    'visibility': random.uniform(5, 20),
                    'pressure': random.uniform(1000, 1020),
                    'humidity': random.uniform(60, 90)
                },
                'timestamp': datetime.now().isoformat()
            }
            
        except Exception as e:
            self.logger.error(f"Error getting port weather: {str(e)}")
            return {}
    
    def _get_single_port_data(self, port_code: str) -> Dict:
        """Get data for a single port"""
        port_data = self.ports.get(port_code.upper())
        
        if not port_data:
            return self._get_fallback_single_port(port_code)
        
        return {
            'port_code': port_code.upper(),
            **port_data
        }
    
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
        if cache_key not in self.port_cache:
            return False
        
        cache_time = self.port_cache[cache_key]['timestamp']
        age = (datetime.now() - cache_time).total_seconds()
        
        return age < self.cache_timeout
    
    def _cache_port_data(self, cache_key: str, data: Dict):
        """Cache port data"""
        self.port_cache[cache_key] = {
            'data': data,
            'timestamp': datetime.now()
        }
    
    # Fallback methods
    def _get_fallback_port_data(self, origin: str, destination: str = None) -> Dict:
        """Fallback port data"""
        result = {
            'origin': self._get_fallback_single_port(origin),
            'timestamp': datetime.now().isoformat()
        }
        
        if destination:
            result['destination'] = self._get_fallback_single_port(destination)
        
        return result
    
    def _get_fallback_single_port(self, port_code: str) -> Dict:
        """Fallback single port data"""
        return {
            'port_code': port_code.upper(),
            'name': f'Port {port_code.upper()}',
            'country': 'Unknown',
            'coordinates': (0.0, 0.0),
            'timezone': 'UTC',
            'fees': {
                'port_dues': 10000,
                'pilotage': 3000,
                'berth_fees': 5000,
                'total': 18000
            },
            'facilities': ['bunkering', 'provisions'],
            'restrictions': {
                'max_draft': 20.0,
                'max_length': 300,
                'max_beam': 45,
                'air_draft': 50
            },
            'operating_hours': '24/7',
            'contact': {
                'phone': 'Unknown',
                'email': 'Unknown'
            },
            'note': 'Fallback port data'
        } 