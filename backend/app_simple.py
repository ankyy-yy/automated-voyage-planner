from flask import Flask, request, jsonify
from flask_cors import CORS
import os
import json
from datetime import datetime
import random

app = Flask(__name__)
# Configure CORS for production deployment
CORS(app, origins=[
    "http://localhost:3000",
    "https://your-frontend-domain.vercel.app",
    "https://your-frontend-domain.netlify.app"
], supports_credentials=True)

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'message': 'Automated Voyage Planner API is running',
        'timestamp': datetime.now().isoformat()
    })

@app.route('/api/plan-voyage', methods=['POST'])
def plan_voyage():
    """Main endpoint for voyage planning"""
    try:
        data = request.get_json()
        
        # Extract voyage parameters
        origin = data.get('origin', 'Rotterdam')
        destination = data.get('destination', 'Singapore')
        vessel_type = data.get('vessel_type', 'Container Ship')
        cargo_type = data.get('cargo_type', 'General Cargo')
        departure_date = data.get('departure_date', '2024-01-15')
        
        # Generate mock data
        weather_data = {
            'forecast': [
                {'date': '2024-01-15', 'wind_speed': 15, 'wave_height': 2.5, 'visibility': 'Good'},
                {'date': '2024-01-16', 'wind_speed': 20, 'wave_height': 3.0, 'visibility': 'Moderate'},
                {'date': '2024-01-17', 'wind_speed': 12, 'wave_height': 1.8, 'visibility': 'Good'}
            ],
            'summary': 'Favorable weather conditions with moderate winds'
        }
        
        bunker_prices = {
            'IFO380': 450,
            'MGO': 650,
            'LNG': 350,
            'currency': 'USD'
        }
        
        port_info = {
            'origin': {
                'name': origin,
                'coordinates': {'lat': 51.9225, 'lon': 4.4792},
                'facilities': ['Container Terminal', 'Bunker Station', 'Pilot Service']
            },
            'destination': {
                'name': destination,
                'coordinates': {'lat': 1.3521, 'lon': 103.8198},
                'facilities': ['Container Terminal', 'Bunker Station', 'Pilot Service']
            }
        }
        
        # Generate route
        route_waypoints = [
            {'lat': 51.9225, 'lon': 4.4792, 'name': origin},
            {'lat': 35.6762, 'lon': 139.6503, 'name': 'Tokyo'},
            {'lat': 22.3193, 'lon': 114.1694, 'name': 'Hong Kong'},
            {'lat': 1.3521, 'lon': 103.8198, 'name': destination}
        ]
        
        voyage_plan = {
            'route': {
                'waypoints': route_waypoints,
                'total_distance': 8500,
                'estimated_duration': 18,
                'fuel_consumption': 120
            },
            'schedule': {
                'departure': departure_date,
                'arrival': '2024-02-02',
                'stops': [
                    {'port': 'Tokyo', 'duration': 12, 'purpose': 'Bunkering'},
                    {'port': 'Hong Kong', 'duration': 8, 'purpose': 'Cargo Operations'}
                ]
            },
            'costs': {
                'fuel': 540000,
                'port_fees': 45000,
                'canal_fees': 0,
                'total': 585000
            }
        }
        
        ai_insights = {
            'recommendations': [
                'Consider bunkering in Tokyo for better fuel prices',
                'Monitor weather conditions in South China Sea',
                'Optimize speed for fuel efficiency'
            ],
            'risks': [
                'Moderate weather conditions expected',
                'Standard port congestion levels'
            ],
            'optimization': 'Route optimization suggests 2% fuel savings possible'
        }
        
        response = {
            'voyage_plan': voyage_plan,
            'weather_data': weather_data,
            'bunker_prices': bunker_prices,
            'port_info': port_info,
            'ai_insights': ai_insights,
            'status': 'success'
        }
        
        return jsonify(response)
        
    except Exception as e:
        return jsonify({'error': str(e), 'status': 'error'}), 500

@app.route('/api/weather', methods=['GET'])
def get_weather():
    """Get weather data for specific coordinates"""
    try:
        lat = request.args.get('lat', type=float)
        lon = request.args.get('lon', type=float)
        
        if not lat or not lon:
            return jsonify({'error': 'Latitude and longitude required'}), 400
        
        # Mock weather data
        weather_data = {
            'coordinates': {'lat': lat, 'lon': lon},
            'current': {
                'temperature': random.uniform(15, 25),
                'wind_speed': random.uniform(10, 25),
                'wave_height': random.uniform(1, 4),
                'visibility': random.choice(['Good', 'Moderate', 'Poor']),
                'description': 'Partly cloudy'
            },
            'forecast': [
                {
                    'date': '2024-01-15',
                    'temperature': random.uniform(15, 25),
                    'wind_speed': random.uniform(10, 25),
                    'wave_height': random.uniform(1, 4)
                }
            ]
        }
        
        return jsonify(weather_data)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/ports', methods=['GET'])
def get_ports():
    """Get list of available ports"""
    ports = [
        {'name': 'Rotterdam', 'country': 'Netherlands', 'coordinates': {'lat': 51.9225, 'lon': 4.4792}},
        {'name': 'Singapore', 'country': 'Singapore', 'coordinates': {'lat': 1.3521, 'lon': 103.8198}},
        {'name': 'Shanghai', 'country': 'China', 'coordinates': {'lat': 31.2304, 'lon': 121.4737}},
        {'name': 'Los Angeles', 'country': 'USA', 'coordinates': {'lat': 34.0522, 'lon': -118.2437}},
        {'name': 'Hamburg', 'country': 'Germany', 'coordinates': {'lat': 53.5511, 'lon': 9.9937}},
        {'name': 'Tokyo', 'country': 'Japan', 'coordinates': {'lat': 35.6762, 'lon': 139.6503}}
    ]
    return jsonify(ports)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
