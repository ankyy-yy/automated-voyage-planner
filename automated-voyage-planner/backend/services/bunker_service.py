import requests
import logging
from typing import Dict, List, Optional
from datetime import datetime, timedelta
import json
from config import Config

class BunkerService:
    """Service for bunker fuel prices and planning"""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.api_url = Config.BUNKER_API_URL
        self.api_key = Config.MARINE_TRAFFIC_API_KEY
        
        # Cache for bunker data
        self.bunker_cache = {}
        self.cache_timeout = Config.CACHE_TIMEOUT
        
        # Fuel types and their characteristics
        self.fuel_types = {
            'IFO380': {
                'name': 'Intermediate Fuel Oil 380',
                'density': 0.991,  # kg/l
                'sulfur_content': 3.5,  # %
                'typical_consumption': 30.0,  # tons/day
                'price_volatility': 'medium'
            },
            'IFO180': {
                'name': 'Intermediate Fuel Oil 180',
                'density': 0.991,
                'sulfur_content': 2.5,
                'typical_consumption': 28.0,
                'price_volatility': 'medium'
            },
            'MGO': {
                'name': 'Marine Gas Oil',
                'density': 0.840,
                'sulfur_content': 0.1,
                'typical_consumption': 25.0,
                'price_volatility': 'high'
            },
            'LNG': {
                'name': 'Liquefied Natural Gas',
                'density': 0.450,
                'sulfur_content': 0.0,
                'typical_consumption': 20.0,
                'price_volatility': 'low'
            }
        }
    
    def get_prices(self, port_code: Optional[str] = None) -> Dict:
        """
        Get current bunker fuel prices
        
        Args:
            port_code: Optional port code for specific port prices
            
        Returns:
            Dict: Current bunker fuel prices
        """
        try:
            # Check cache first
            cache_key = f"prices_{port_code or 'global'}"
            if self._is_cache_valid(cache_key):
                return self.bunker_cache[cache_key]['data']
            
            # Get prices from API or fallback
            prices = self._fetch_bunker_prices(port_code)
            
            # Cache the result
            self._cache_bunker_data(cache_key, prices)
            
            return prices
            
        except Exception as e:
            self.logger.error(f"Error getting bunker prices: {str(e)}")
            return self._get_fallback_prices(port_code)
    
    def get_port_prices(self, port_code: str) -> Dict:
        """
        Get bunker prices for a specific port
        
        Args:
            port_code: Port code (e.g., 'ROT', 'SIN', 'SHA')
            
        Returns:
            Dict: Port-specific bunker prices
        """
        try:
            # Check cache first
            cache_key = f"port_prices_{port_code}"
            if self._is_cache_valid(cache_key):
                return self.bunker_cache[cache_key]['data']
            
            # Get port-specific prices
            port_prices = self._fetch_port_prices(port_code)
            
            # Cache the result
            self._cache_bunker_data(cache_key, port_prices)
            
            return port_prices
            
        except Exception as e:
            self.logger.error(f"Error getting port prices: {str(e)}")
            return self._get_fallback_port_prices(port_code)
    
    def calculate_fuel_cost(self, fuel_type: str, quantity: float, 
                          port_code: Optional[str] = None) -> Dict:
        """
        Calculate fuel cost for a given quantity and type
        
        Args:
            fuel_type: Type of fuel (IFO380, IFO180, MGO, LNG)
            quantity: Quantity in tons
            port_code: Optional port code for specific pricing
            
        Returns:
            Dict: Cost calculation details
        """
        try:
            # Get current prices
            prices = self.get_prices(port_code)
            
            # Get fuel characteristics
            fuel_info = self.fuel_types.get(fuel_type, {})
            
            # Calculate cost
            price_per_ton = prices.get(fuel_type, 500)  # Default price
            total_cost = quantity * price_per_ton
            
            # Calculate volume
            density = fuel_info.get('density', 0.991)
            volume_liters = quantity * 1000 / density  # Convert tons to liters
            
            return {
                'fuel_type': fuel_type,
                'quantity_tons': quantity,
                'volume_liters': volume_liters,
                'price_per_ton': price_per_ton,
                'total_cost': total_cost,
                'currency': 'USD',
                'calculation_date': datetime.now().isoformat(),
                'fuel_characteristics': fuel_info
            }
            
        except Exception as e:
            self.logger.error(f"Error calculating fuel cost: {str(e)}")
            return {}
    
    def optimize_bunkering(self, voyage_plan: Dict, vessel_capacity: float) -> Dict:
        """
        Optimize bunkering strategy for a voyage
        
        Args:
            voyage_plan: Voyage plan with route and fuel requirements
            vessel_capacity: Vessel fuel capacity in tons
            
        Returns:
            Dict: Optimized bunkering strategy
        """
        try:
            total_fuel_required = voyage_plan.get('total_fuel_consumption', 0)
            route_waypoints = voyage_plan.get('waypoints', [])
            
            # Analyze bunkering opportunities along the route
            bunkering_opportunities = self._analyze_bunkering_opportunities(route_waypoints)
            
            # Optimize bunkering strategy
            strategy = self._optimize_bunkering_strategy(
                total_fuel_required, vessel_capacity, bunkering_opportunities
            )
            
            return {
                'total_fuel_required': total_fuel_required,
                'vessel_capacity': vessel_capacity,
                'bunkering_opportunities': bunkering_opportunities,
                'optimized_strategy': strategy,
                'cost_analysis': self._analyze_bunkering_costs(strategy),
                'recommendations': self._generate_bunkering_recommendations(strategy)
            }
            
        except Exception as e:
            self.logger.error(f"Error optimizing bunkering: {str(e)}")
            return {}
    
    def get_price_trends(self, fuel_type: str, days: int = 30) -> Dict:
        """
        Get price trends for a fuel type
        
        Args:
            fuel_type: Type of fuel
            days: Number of days for trend analysis
            
        Returns:
            Dict: Price trend data
        """
        try:
            # Check cache first
            cache_key = f"trends_{fuel_type}_{days}"
            if self._is_cache_valid(cache_key):
                return self.bunker_cache[cache_key]['data']
            
            # Get historical price data
            trends = self._fetch_price_trends(fuel_type, days)
            
            # Cache the result
            self._cache_bunker_data(cache_key, trends)
            
            return trends
            
        except Exception as e:
            self.logger.error(f"Error getting price trends: {str(e)}")
            return self._get_fallback_trends(fuel_type, days)
    
    def _fetch_bunker_prices(self, port_code: Optional[str] = None) -> Dict:
        """Fetch bunker prices from API"""
        try:
            if not self.api_key:
                return self._get_fallback_prices(port_code)
            
            # In practice, this would make an API call
            # For now, return sample data
            base_prices = {
                'IFO380': 450,
                'IFO180': 480,
                'MGO': 650,
                'LNG': 350
            }
            
            # Adjust prices based on port if specified
            if port_code:
                port_adjustments = {
                    'ROT': 1.0,  # Rotterdam - base price
                    'SIN': 1.05,  # Singapore - 5% premium
                    'SHA': 1.08,  # Shanghai - 8% premium
                    'LAX': 1.12,  # Los Angeles - 12% premium
                    'NYC': 1.15,  # New York - 15% premium
                }
                adjustment = port_adjustments.get(port_code, 1.0)
                base_prices = {k: v * adjustment for k, v in base_prices.items()}
            
            return {
                'prices': base_prices,
                'currency': 'USD',
                'last_updated': datetime.now().isoformat(),
                'source': 'bunker_index_api'
            }
            
        except Exception as e:
            self.logger.error(f"Error fetching bunker prices: {str(e)}")
            return self._get_fallback_prices(port_code)
    
    def _fetch_port_prices(self, port_code: str) -> Dict:
        """Fetch port-specific bunker prices"""
        try:
            # Get base prices
            base_prices = self._fetch_bunker_prices()
            
            # Add port-specific information
            port_info = self._get_port_info(port_code)
            
            return {
                'port_code': port_code,
                'port_name': port_info.get('name', 'Unknown Port'),
                'prices': base_prices.get('prices', {}),
                'availability': port_info.get('availability', '24/7'),
                'payment_terms': port_info.get('payment_terms', 'Standard'),
                'last_updated': datetime.now().isoformat()
            }
            
        except Exception as e:
            self.logger.error(f"Error fetching port prices: {str(e)}")
            return self._get_fallback_port_prices(port_code)
    
    def _fetch_price_trends(self, fuel_type: str, days: int) -> Dict:
        """Fetch price trends from API"""
        try:
            # Generate sample trend data
            import random
            
            trend_data = []
            base_price = 500  # Base price for trend generation
            
            for day in range(days):
                date = datetime.now() - timedelta(days=days - day)
                
                # Add some price variation
                variation = random.uniform(-0.05, 0.05)  # ±5% variation
                price = base_price * (1 + variation)
                
                trend_data.append({
                    'date': date.isoformat(),
                    'price': round(price, 2),
                    'volume': random.uniform(1000, 5000)
                })
            
            return {
                'fuel_type': fuel_type,
                'trend_data': trend_data,
                'analysis': self._analyze_price_trend(trend_data),
                'forecast': self._generate_price_forecast(trend_data)
            }
            
        except Exception as e:
            self.logger.error(f"Error fetching price trends: {str(e)}")
            return self._get_fallback_trends(fuel_type, days)
    
    def _analyze_bunkering_opportunities(self, waypoints: List[Dict]) -> List[Dict]:
        """Analyze bunkering opportunities along the route"""
        opportunities = []
        
        # Major bunkering ports
        bunkering_ports = {
            'ROT': {'lat': 51.9225, 'lon': 4.4792, 'name': 'Rotterdam'},
            'SIN': {'lat': 1.2903, 'lon': 103.8520, 'name': 'Singapore'},
            'SHA': {'lat': 31.2304, 'lon': 121.4737, 'name': 'Shanghai'},
            'LAX': {'lat': 34.0522, 'lon': -118.2437, 'name': 'Los Angeles'},
            'NYC': {'lat': 40.7128, 'lon': -74.0060, 'name': 'New York'},
            'HKG': {'lat': 22.3193, 'lon': 114.1694, 'name': 'Hong Kong'},
            'FJR': {'lat': 25.2048, 'lon': 55.2708, 'name': 'Fujairah'},
        }
        
        for waypoint in waypoints:
            lat, lon = waypoint.get('lat'), waypoint.get('lon')
            
            # Check if waypoint is near a bunkering port
            for port_code, port_info in bunkering_ports.items():
                distance = self._calculate_distance(
                    (lat, lon), (port_info['lat'], port_info['lon'])
                )
                
                if distance < 50:  # Within 50km of bunkering port
                    opportunities.append({
                        'port_code': port_code,
                        'port_name': port_info['name'],
                        'distance_km': distance,
                        'waypoint': waypoint,
                        'prices': self.get_port_prices(port_code)
                    })
        
        return opportunities
    
    def _optimize_bunkering_strategy(self, total_fuel_required: float, 
                                   vessel_capacity: float, 
                                   opportunities: List[Dict]) -> Dict:
        """Optimize bunkering strategy"""
        strategy = {
            'bunkering_stops': [],
            'total_cost': 0,
            'fuel_remaining': vessel_capacity,
            'risk_assessment': 'low'
        }
        
        # Simple optimization: bunker when fuel is low and prices are good
        current_fuel = vessel_capacity
        fuel_consumption_rate = total_fuel_required / len(opportunities) if opportunities else 0
        
        for opportunity in opportunities:
            if current_fuel < vessel_capacity * 0.3:  # Bunker when below 30%
                # Calculate optimal bunkering quantity
                bunker_quantity = min(
                    vessel_capacity - current_fuel,
                    total_fuel_required * 0.4  # Bunker 40% of total requirement
                )
                
                if bunker_quantity > 0:
                    stop = {
                        'port_code': opportunity['port_code'],
                        'port_name': opportunity['port_name'],
                        'bunker_quantity': bunker_quantity,
                        'cost': self._calculate_stop_cost(opportunity, bunker_quantity),
                        'waypoint': opportunity['waypoint']
                    }
                    
                    strategy['bunkering_stops'].append(stop)
                    strategy['total_cost'] += stop['cost']
                    current_fuel += bunker_quantity
        
        strategy['fuel_remaining'] = current_fuel
        
        return strategy
    
    def _calculate_stop_cost(self, opportunity: Dict, quantity: float) -> float:
        """Calculate cost for a bunkering stop"""
        prices = opportunity.get('prices', {}).get('prices', {})
        price_per_ton = prices.get('IFO380', 500)  # Default to IFO380
        return quantity * price_per_ton
    
    def _analyze_bunkering_costs(self, strategy: Dict) -> Dict:
        """Analyze bunkering costs"""
        total_cost = strategy.get('total_cost', 0)
        total_quantity = sum(stop.get('bunker_quantity', 0) for stop in strategy.get('bunkering_stops', []))
        
        return {
            'total_cost': total_cost,
            'total_quantity': total_quantity,
            'average_price': total_cost / total_quantity if total_quantity > 0 else 0,
            'cost_breakdown': [
                {
                    'port': stop.get('port_name'),
                    'quantity': stop.get('bunker_quantity'),
                    'cost': stop.get('cost')
                }
                for stop in strategy.get('bunkering_stops', [])
            ]
        }
    
    def _generate_bunkering_recommendations(self, strategy: Dict) -> List[str]:
        """Generate bunkering recommendations"""
        recommendations = []
        
        stops = strategy.get('bunkering_stops', [])
        
        if len(stops) == 0:
            recommendations.append("Consider bunkering before departure if fuel is low")
        elif len(stops) == 1:
            recommendations.append("Single bunkering stop planned - monitor fuel consumption")
        else:
            recommendations.append(f"Multiple bunkering stops planned ({len(stops)}) - optimize timing")
        
        total_cost = strategy.get('total_cost', 0)
        if total_cost > 1000000:  # High cost threshold
            recommendations.append("High bunkering costs - consider alternative ports or timing")
        
        return recommendations
    
    def _analyze_price_trend(self, trend_data: List[Dict]) -> Dict:
        """Analyze price trend data"""
        if not trend_data:
            return {}
        
        prices = [point['price'] for point in trend_data]
        
        return {
            'current_price': prices[-1],
            'price_change': prices[-1] - prices[0],
            'price_change_percent': ((prices[-1] - prices[0]) / prices[0]) * 100,
            'min_price': min(prices),
            'max_price': max(prices),
            'average_price': sum(prices) / len(prices),
            'volatility': self._calculate_volatility(prices)
        }
    
    def _generate_price_forecast(self, trend_data: List[Dict]) -> Dict:
        """Generate price forecast"""
        if len(trend_data) < 7:
            return {}
        
        # Simple linear trend forecast
        prices = [point['price'] for point in trend_data[-7:]]  # Last 7 days
        
        # Calculate trend
        n = len(prices)
        x = list(range(n))
        y = prices
        
        # Simple linear regression
        sum_x = sum(x)
        sum_y = sum(y)
        sum_xy = sum(x[i] * y[i] for i in range(n))
        sum_xx = sum(x[i] * x[i] for i in range(n))
        
        slope = (n * sum_xy - sum_x * sum_y) / (n * sum_xx - sum_x * sum_x)
        intercept = (sum_y - slope * sum_x) / n
        
        # Forecast next 7 days
        forecast = []
        for day in range(1, 8):
            forecast_price = slope * (n + day) + intercept
            forecast.append({
                'day': day,
                'price': max(0, forecast_price)  # Ensure non-negative price
            })
        
        return {
            'trend_direction': 'increasing' if slope > 0 else 'decreasing',
            'trend_strength': abs(slope),
            'forecast_prices': forecast
        }
    
    def _calculate_volatility(self, prices: List[float]) -> float:
        """Calculate price volatility"""
        if len(prices) < 2:
            return 0.0
        
        returns = []
        for i in range(1, len(prices)):
            returns.append((prices[i] - prices[i-1]) / prices[i-1])
        
        return sum(returns) / len(returns) if returns else 0.0
    
    def _get_port_info(self, port_code: str) -> Dict:
        """Get port information"""
        port_info = {
            'ROT': {'name': 'Rotterdam', 'availability': '24/7', 'payment_terms': 'Standard'},
            'SIN': {'name': 'Singapore', 'availability': '24/7', 'payment_terms': 'Standard'},
            'SHA': {'name': 'Shanghai', 'availability': '24/7', 'payment_terms': 'Standard'},
            'LAX': {'name': 'Los Angeles', 'availability': '24/7', 'payment_terms': 'Standard'},
            'NYC': {'name': 'New York', 'availability': '24/7', 'payment_terms': 'Standard'},
            'HKG': {'name': 'Hong Kong', 'availability': '24/7', 'payment_terms': 'Standard'},
            'FJR': {'name': 'Fujairah', 'availability': '24/7', 'payment_terms': 'Standard'},
        }
        
        return port_info.get(port_code, {'name': 'Unknown Port', 'availability': 'Unknown', 'payment_terms': 'Unknown'})
    
    def _calculate_distance(self, point1: tuple, point2: tuple) -> float:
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
        if cache_key not in self.bunker_cache:
            return False
        
        cache_time = self.bunker_cache[cache_key]['timestamp']
        age = (datetime.now() - cache_time).total_seconds()
        
        return age < self.cache_timeout
    
    def _cache_bunker_data(self, cache_key: str, data: Dict):
        """Cache bunker data"""
        self.bunker_cache[cache_key] = {
            'data': data,
            'timestamp': datetime.now()
        }
    
    # Fallback methods
    def _get_fallback_prices(self, port_code: Optional[str] = None) -> Dict:
        """Fallback bunker prices"""
        return {
            'prices': {
                'IFO380': 450,
                'IFO180': 480,
                'MGO': 650,
                'LNG': 350
            },
            'currency': 'USD',
            'last_updated': datetime.now().isoformat(),
            'source': 'fallback_data'
        }
    
    def _get_fallback_port_prices(self, port_code: str) -> Dict:
        """Fallback port prices"""
        return {
            'port_code': port_code,
            'port_name': 'Unknown Port',
            'prices': self._get_fallback_prices()['prices'],
            'availability': 'Unknown',
            'payment_terms': 'Unknown',
            'last_updated': datetime.now().isoformat()
        }
    
    def _get_fallback_trends(self, fuel_type: str, days: int) -> Dict:
        """Fallback price trends"""
        return {
            'fuel_type': fuel_type,
            'trend_data': [],
            'analysis': {},
            'forecast': {},
            'note': 'Fallback trend data'
        } 