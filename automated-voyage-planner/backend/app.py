from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from dotenv import load_dotenv
from services.ai_agent import AIAgent
from services.weather_service import WeatherService
from services.bunker_service import BunkerService
from services.port_service import PortService
from models.voyage_optimizer import VoyageOptimizer
from models.route_planner import RoutePlanner
from utils.helpers import validate_input, format_response
from utils.data_processor import DataProcessor

# Load environment variables
load_dotenv()

app = Flask(__name__)
CORS(app)

# Initialize services
ai_agent = AIAgent()
weather_service = WeatherService()
bunker_service = BunkerService()
port_service = PortService()
voyage_optimizer = VoyageOptimizer()
route_planner = RoutePlanner()
data_processor = DataProcessor()

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'message': 'Automated Voyage Planner API is running'
    })

@app.route('/api/plan-voyage', methods=['POST'])
def plan_voyage():
    """Main endpoint for voyage planning"""
    try:
        data = request.get_json()
        
        # Validate input
        if not validate_input(data):
            return jsonify({'error': 'Invalid input data'}), 400
        
        # Extract voyage parameters
        origin = data.get('origin')
        destination = data.get('destination')
        vessel_type = data.get('vessel_type')
        cargo_type = data.get('cargo_type')
        departure_date = data.get('departure_date')
        
        # Get weather forecast
        weather_data = weather_service.get_forecast(origin, destination, departure_date)
        
        # Get bunker prices
        bunker_prices = bunker_service.get_prices()
        
        # Get port information
        port_info = port_service.get_port_data(origin, destination)
        
        # Optimize route
        optimal_route = route_planner.optimize_route(
            origin, destination, weather_data, bunker_prices
        )
        
        # Generate voyage plan
        voyage_plan = voyage_optimizer.create_plan(
            optimal_route, weather_data, bunker_prices, port_info
        )
        
        # Process with AI for additional insights
        ai_insights = ai_agent.analyze_voyage(voyage_plan)
        
        response = format_response({
            'voyage_plan': voyage_plan,
            'weather_data': weather_data,
            'bunker_prices': bunker_prices,
            'port_info': port_info,
            'ai_insights': ai_insights
        })
        
        return jsonify(response)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/weather', methods=['GET'])
def get_weather():
    """Get weather data for specific coordinates"""
    try:
        lat = request.args.get('lat', type=float)
        lon = request.args.get('lon', type=float)
        
        if not lat or not lon:
            return jsonify({'error': 'Latitude and longitude required'}), 400
        
        weather_data = weather_service.get_current_weather(lat, lon)
        return jsonify(weather_data)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/bunker-prices', methods=['GET'])
def get_bunker_prices():
    """Get current bunker fuel prices"""
    try:
        prices = bunker_service.get_prices()
        return jsonify(prices)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/ports', methods=['GET'])
def get_ports():
    """Get port information"""
    try:
        port_code = request.args.get('port_code')
        
        if not port_code:
            return jsonify({'error': 'Port code required'}), 400
        
        port_data = port_service.get_port_data(port_code)
        return jsonify(port_data)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/chat', methods=['POST'])
def chat_with_ai():
    """Chat interface with AI agent"""
    try:
        data = request.get_json()
        message = data.get('message')
        
        if not message:
            return jsonify({'error': 'Message required'}), 400
        
        response = ai_agent.chat(message)
        return jsonify({'response': response})
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('DEBUG', 'False').lower() == 'true'
    app.run(host='0.0.0.0', port=port, debug=debug) 