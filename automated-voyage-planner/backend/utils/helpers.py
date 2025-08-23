import re
import logging
from typing import Dict, List, Any, Optional, Union
from datetime import datetime, date
import json

def validate_input(data: Dict) -> bool:
    """
    Validate input data for voyage planning
    
    Args:
        data: Input data dictionary
        
    Returns:
        bool: True if valid, False otherwise
    """
    try:
        # Required fields
        required_fields = ['origin', 'destination']
        
        for field in required_fields:
            if field not in data or not data[field]:
                logging.warning(f"Missing required field: {field}")
                return False
        
        # Validate origin and destination
        if not _validate_location(data.get('origin')):
            logging.warning("Invalid origin location")
            return False
        
        if not _validate_location(data.get('destination')):
            logging.warning("Invalid destination location")
            return False
        
        # Validate vessel type if provided
        if 'vessel_type' in data:
            valid_vessel_types = [
                'bulk_carrier', 'container_ship', 'tanker', 
                'lng_carrier', 'passenger_ship', 'general_cargo'
            ]
            if data['vessel_type'] not in valid_vessel_types:
                logging.warning(f"Invalid vessel type: {data['vessel_type']}")
                return False
        
        # Validate cargo type if provided
        if 'cargo_type' in data:
            valid_cargo_types = [
                'dry_bulk', 'liquid_bulk', 'containerized', 
                'break_bulk', 'lng', 'lpg', 'passengers'
            ]
            if data['cargo_type'] not in valid_cargo_types:
                logging.warning(f"Invalid cargo type: {data['cargo_type']}")
                return False
        
        # Validate departure date if provided
        if 'departure_date' in data:
            if not _validate_date(data['departure_date']):
                logging.warning("Invalid departure date")
                return False
        
        return True
        
    except Exception as e:
        logging.error(f"Error validating input: {str(e)}")
        return False

def format_response(data: Dict) -> Dict:
    """
    Format API response data
    
    Args:
        data: Raw response data
        
    Returns:
        Dict: Formatted response
    """
    try:
        formatted = {
            'status': 'success',
            'timestamp': datetime.now().isoformat(),
            'data': data
        }
        
        # Add metadata if available
        if 'voyage_plan' in data:
            voyage_plan = data['voyage_plan']
            formatted['metadata'] = {
                'total_distance': voyage_plan.get('total_distance', 0),
                'total_duration': str(voyage_plan.get('total_duration', '')),
                'total_cost': voyage_plan.get('estimated_cost', 0),
                'optimization_score': voyage_plan.get('optimization_score', 0)
            }
        
        return formatted
        
    except Exception as e:
        logging.error(f"Error formatting response: {str(e)}")
        return {
            'status': 'error',
            'timestamp': datetime.now().isoformat(),
            'error': str(e)
        }

def validate_location(location: str) -> bool:
    """
    Validate location format (port code or coordinates)
    
    Args:
        location: Location string
        
    Returns:
        bool: True if valid, False otherwise
    """
    return _validate_location(location)

def _validate_location(location: str) -> bool:
    """Internal location validation"""
    if not location or not isinstance(location, str):
        return False
    
    # Check if it's coordinates (lat,lon format)
    if ',' in location:
        try:
            lat, lon = map(float, location.split(','))
            return -90 <= lat <= 90 and -180 <= lon <= 180
        except ValueError:
            return False
    
    # Check if it's a valid port code (3-4 letters)
    if re.match(r'^[A-Z]{3,4}$', location.upper()):
        return True
    
    # Check if it's a valid port name
    if len(location) >= 2 and location.replace(' ', '').isalpha():
        return True
    
    return False

def _validate_date(date_str: str) -> bool:
    """Validate date string format"""
    try:
        # Try different date formats
        formats = [
            '%Y-%m-%d',
            '%Y-%m-%dT%H:%M:%S',
            '%Y-%m-%dT%H:%M:%SZ',
            '%d/%m/%Y',
            '%m/%d/%Y'
        ]
        
        for fmt in formats:
            try:
                datetime.strptime(date_str, fmt)
                return True
            except ValueError:
                continue
        
        return False
        
    except Exception:
        return False

def sanitize_input(data: Dict) -> Dict:
    """
    Sanitize input data to prevent injection attacks
    
    Args:
        data: Input data dictionary
        
    Returns:
        Dict: Sanitized data
    """
    try:
        sanitized = {}
        
        for key, value in data.items():
            if isinstance(value, str):
                # Remove potentially dangerous characters
                sanitized_value = re.sub(r'[<>"\']', '', value)
                sanitized_value = sanitized_value.strip()
                sanitized[key] = sanitized_value
            elif isinstance(value, (int, float, bool)):
                sanitized[key] = value
            elif isinstance(value, dict):
                sanitized[key] = sanitize_input(value)
            elif isinstance(value, list):
                sanitized[key] = [sanitize_input(item) if isinstance(item, dict) else item for item in value]
            else:
                sanitized[key] = str(value)
        
        return sanitized
        
    except Exception as e:
        logging.error(f"Error sanitizing input: {str(e)}")
        return {}

def calculate_distance(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """
    Calculate distance between two points using Haversine formula
    
    Args:
        lat1: Latitude of first point
        lon1: Longitude of first point
        lat2: Latitude of second point
        lon2: Longitude of second point
        
    Returns:
        float: Distance in kilometers
    """
    try:
        import math
        
        R = 6371  # Earth's radius in kilometers
        
        lat1, lon1, lat2, lon2 = map(math.radians, [lat1, lon1, lat2, lon2])
        dlat = lat2 - lat1
        dlon = lon2 - lon1
        
        a = math.sin(dlat/2)**2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon/2)**2
        c = 2 * math.asin(math.sqrt(a))
        
        return R * c
        
    except Exception as e:
        logging.error(f"Error calculating distance: {str(e)}")
        return 0.0

def format_currency(amount: float, currency: str = 'USD') -> str:
    """
    Format currency amount
    
    Args:
        amount: Amount to format
        currency: Currency code
        
    Returns:
        str: Formatted currency string
    """
    try:
        if currency == 'USD':
            return f"${amount:,.2f}"
        elif currency == 'EUR':
            return f"€{amount:,.2f}"
        elif currency == 'GBP':
            return f"£{amount:,.2f}"
        else:
            return f"{amount:,.2f} {currency}"
            
    except Exception as e:
        logging.error(f"Error formatting currency: {str(e)}")
        return str(amount)

def format_duration(duration_seconds: float) -> str:
    """
    Format duration in human-readable format
    
    Args:
        duration_seconds: Duration in seconds
        
    Returns:
        str: Formatted duration string
    """
    try:
        if duration_seconds < 60:
            return f"{duration_seconds:.0f} seconds"
        elif duration_seconds < 3600:
            minutes = duration_seconds / 60
            return f"{minutes:.1f} minutes"
        elif duration_seconds < 86400:
            hours = duration_seconds / 3600
            return f"{hours:.1f} hours"
        else:
            days = duration_seconds / 86400
            return f"{days:.1f} days"
            
    except Exception as e:
        logging.error(f"Error formatting duration: {str(e)}")
        return str(duration_seconds)

def parse_coordinates(location: str) -> Optional[tuple]:
    """
    Parse coordinates from location string
    
    Args:
        location: Location string (coordinates or port code)
        
    Returns:
        Optional[tuple]: (lat, lon) tuple or None
    """
    try:
        if ',' in location:
            lat, lon = map(float, location.split(','))
            return (lat, lon)
        
        # Port code to coordinates mapping
        port_coordinates = {
            'ROT': (51.9225, 4.4792),
            'SIN': (1.2903, 103.8520),
            'SHA': (31.2304, 121.4737),
            'LAX': (34.0522, -118.2437),
            'NYC': (40.7128, -74.0060),
            'HKG': (22.3193, 114.1694),
            'HAM': (53.5511, 9.9937),
            'ANT': (51.2194, 4.4025),
            'BUS': (35.1796, 129.0756),
        }
        
        return port_coordinates.get(location.upper())
        
    except Exception as e:
        logging.error(f"Error parsing coordinates: {str(e)}")
        return None

def generate_voyage_id() -> str:
    """
    Generate unique voyage ID
    
    Returns:
        str: Unique voyage ID
    """
    try:
        import uuid
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        unique_id = str(uuid.uuid4())[:8]
        return f"VOY_{timestamp}_{unique_id}"
        
    except Exception as e:
        logging.error(f"Error generating voyage ID: {str(e)}")
        return f"VOY_{datetime.now().strftime('%Y%m%d_%H%M%S')}"

def validate_email(email: str) -> bool:
    """
    Validate email format
    
    Args:
        email: Email address
        
    Returns:
        bool: True if valid, False otherwise
    """
    try:
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return bool(re.match(pattern, email))
        
    except Exception:
        return False

def validate_phone(phone: str) -> bool:
    """
    Validate phone number format
    
    Args:
        phone: Phone number
        
    Returns:
        bool: True if valid, False otherwise
    """
    try:
        # Remove all non-digit characters
        digits_only = re.sub(r'\D', '', phone)
        return len(digits_only) >= 10
        
    except Exception:
        return False

def log_api_request(request_data: Dict, response_data: Dict, duration: float):
    """
    Log API request and response for monitoring
    
    Args:
        request_data: Request data
        response_data: Response data
        duration: Request duration in seconds
    """
    try:
        log_entry = {
            'timestamp': datetime.now().isoformat(),
            'request': {
                'method': request_data.get('method', 'POST'),
                'endpoint': request_data.get('endpoint', '/api/plan-voyage'),
                'data': request_data.get('data', {})
            },
            'response': {
                'status': response_data.get('status', 'unknown'),
                'data_keys': list(response_data.get('data', {}).keys()) if isinstance(response_data.get('data'), dict) else []
            },
            'duration_seconds': duration,
            'success': response_data.get('status') == 'success'
        }
        
        logging.info(f"API Request Log: {json.dumps(log_entry)}")
        
    except Exception as e:
        logging.error(f"Error logging API request: {str(e)}")

def create_error_response(error_message: str, error_code: str = 'GENERAL_ERROR') -> Dict:
    """
    Create standardized error response
    
    Args:
        error_message: Error message
        error_code: Error code
        
    Returns:
        Dict: Error response
    """
    return {
        'status': 'error',
        'timestamp': datetime.now().isoformat(),
        'error': {
            'code': error_code,
            'message': error_message
        }
    }

def create_success_response(data: Dict, message: str = 'Success') -> Dict:
    """
    Create standardized success response
    
    Args:
        data: Response data
        message: Success message
        
    Returns:
        Dict: Success response
    """
    return {
        'status': 'success',
        'timestamp': datetime.now().isoformat(),
        'message': message,
        'data': data
    }

def validate_vessel_constraints(vessel_type: str, constraints: Dict) -> bool:
    """
    Validate vessel constraints
    
    Args:
        vessel_type: Type of vessel
        constraints: Vessel constraints
        
    Returns:
        bool: True if valid, False otherwise
    """
    try:
        # Define valid constraints for each vessel type
        valid_constraints = {
            'bulk_carrier': ['max_draft', 'max_length', 'max_beam', 'cargo_capacity'],
            'container_ship': ['max_draft', 'max_length', 'max_beam', 'teu_capacity'],
            'tanker': ['max_draft', 'max_length', 'max_beam', 'cargo_capacity'],
            'lng_carrier': ['max_draft', 'max_length', 'max_beam', 'cargo_capacity'],
            'passenger_ship': ['max_draft', 'max_length', 'max_beam', 'passenger_capacity']
        }
        
        if vessel_type not in valid_constraints:
            return False
        
        required_constraints = valid_constraints[vessel_type]
        
        for constraint in required_constraints:
            if constraint not in constraints:
                return False
            
            # Validate constraint values
            value = constraints[constraint]
            if not isinstance(value, (int, float)) or value <= 0:
                return False
        
        return True
        
    except Exception as e:
        logging.error(f"Error validating vessel constraints: {str(e)}")
        return False

def format_weather_conditions(weather: Dict) -> str:
    """
    Format weather conditions for display
    
    Args:
        weather: Weather data dictionary
        
    Returns:
        str: Formatted weather string
    """
    try:
        parts = []
        
        if 'temperature' in weather:
            parts.append(f"{weather['temperature']:.1f}°C")
        
        if 'wind_speed' in weather:
            parts.append(f"Wind: {weather['wind_speed']:.1f} knots")
        
        if 'wave_height' in weather:
            parts.append(f"Waves: {weather['wave_height']:.1f}m")
        
        if 'visibility' in weather:
            parts.append(f"Visibility: {weather['visibility']:.1f}nm")
        
        return ", ".join(parts) if parts else "Weather data unavailable"
        
    except Exception as e:
        logging.error(f"Error formatting weather conditions: {str(e)}")
        return "Weather data unavailable" 