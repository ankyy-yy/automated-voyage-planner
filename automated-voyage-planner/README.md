# Automated Voyage Planner

An AI-powered maritime voyage planning and optimization system that combines machine learning, real-time weather data, and route optimization to help shipping companies plan efficient and cost-effective voyages.

## 🌊 Features

### Core Functionality
- **Intelligent Route Planning**: AI-optimized routes considering weather, fuel costs, and vessel characteristics
- **Real-time Weather Integration**: Live weather data and forecasts for maritime conditions
- **Cost Optimization**: Comprehensive cost analysis including fuel, port fees, and operational costs
- **Vessel Performance Analysis**: Machine learning models for fuel consumption and performance prediction
- **Interactive Maps**: Visual route planning with weather overlays and vessel tracking
- **AI Chat Assistant**: Natural language interface for voyage planning assistance

### Technical Features
- **Flask Backend**: RESTful API with Python-based AI/ML services
- **React Frontend**: Modern, responsive web interface with Material-UI
- **Real-time Data**: Live weather, bunker prices, and port information
- **Machine Learning**: Predictive models for fuel consumption, costs, and route optimization
- **Interactive Visualizations**: Charts, maps, and analytics dashboards

## 🏗️ Architecture

```
automated-voyage-planner/
├── backend/                   # Flask backend (Python API/AI)
│   ├── app.py                 # Main Flask app (entry point)
│   ├── config.py              # Configuration settings & environment loading
│   ├── requirements.txt       # Python dependencies
│   ├── .env                   # Environment variables (API keys, etc)
│   ├── models/                # Machine learning & optimization models
│   │   ├── voyage_optimizer.py
│   │   ├── weather_model.py
│   │   └── route_planner.py
│   ├── services/              # External/API integrations
│   │   ├── ai_agent.py        # OpenAI or LLM integration
│   │   ├── weather_service.py
│   │   ├── bunker_service.py
│   │   └── port_service.py
│   ├── utils/                 # Helper and utility functions
│   │   ├── helpers.py
│   │   └── data_processor.py
│   └── data/                  # Data storage
│       ├── sample_data/       # Sample datasets (CSV, JSON)
│       └── trained_models/    # Trained ML models
├── frontend/                  # React frontend (User UI)
│   ├── public/
│   │   └── index.html         # HTML template for React
│   ├── src/
│   │   ├── App.js             # Root React component
│   │   ├── components/        # React components
│   │   │   ├── ChatInterface.js
│   │   │   ├── VoyagePlanner.js
│   │   │   ├── WeatherMap.js
│   │   │   └── RouteMap.js
│   │   ├── services/          # Frontend API calls (fetch/axios)
│   │   │   └── api.js
│   │   └── utils/
│   │       └── helpers.js
│   ├── package.json           # NPM dependencies
│   └── README.md              # (optional) frontend docs
├── notebooks/                 # Jupyter notebooks for EDA/training
│   ├── data_exploration.ipynb
│   └── model_training.ipynb
├── README.md                  # Project-wide doc and instructions
└── docker-compose.yml         # (optional) orchestrates full stack
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Node.js 16+
- npm or yarn
- Git

### Backend Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd automated-voyage-planner
   ```

2. **Set up Python environment**
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Configure environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your API keys
   ```

4. **Run the Flask backend**
   ```bash
   python app.py
   ```
   The backend will be available at `http://localhost:5000`

### Frontend Setup

1. **Install dependencies**
   ```bash
   cd frontend
   npm install
   ```

2. **Start the development server**
   ```bash
   npm start
   ```
   The frontend will be available at `http://localhost:3000`

### Using Docker (Optional)

1. **Build and run with Docker Compose**
   ```bash
   docker-compose up --build
   ```

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the backend directory:

```env
# Flask Configuration
SECRET_KEY=your-super-secret-key-change-this-in-production
DEBUG=True
PORT=5000

# API Keys (Replace with your actual API keys)
OPENAI_API_KEY=your-openai-api-key-here
WEATHER_API_KEY=your-weather-api-key-here
MARINE_TRAFFIC_API_KEY=your-marine-traffic-api-key-here

# Database Configuration
DATABASE_URL=sqlite:///voyage_planner.db

# Redis Configuration (for caching)
REDIS_URL=redis://localhost:6379

# CORS Settings
CORS_ORIGINS=http://localhost:3000,http://127.0.0.1:3000
```

### Required API Keys

- **OpenAI API**: For AI chat and voyage analysis
- **Weather API**: For real-time weather data (OpenWeatherMap, etc.)
- **Marine Traffic API**: For vessel tracking and port information

## 📊 API Endpoints

### Core Endpoints

- `GET /api/health` - Health check
- `POST /api/plan-voyage` - Plan a new voyage
- `GET /api/voyages` - Get voyage history
- `GET /api/voyages/{id}` - Get specific voyage details

### Weather Endpoints

- `GET /api/weather/forecast` - Get weather forecast
- `GET /api/weather/current` - Get current weather
- `GET /api/weather/alerts` - Get weather alerts

### AI Endpoints

- `POST /api/ai/chat` - AI chat interface
- `POST /api/ai/analyze-voyage` - AI voyage analysis

### Route Optimization

- `POST /api/routes/optimize` - Optimize route
- `GET /api/routes/alternatives` - Get route alternatives

## 🤖 Machine Learning Models

The system includes several trained machine learning models:

### Fuel Consumption Predictor
- **Model Type**: Ensemble (Random Forest + Gradient Boosting + Ridge)
- **Features**: Distance, vessel type, weather, cargo type, season, vessel size
- **Performance**: R² > 0.95

### Cost Estimator
- **Model Type**: Gradient Boosting Regressor
- **Features**: Distance, fuel consumption, vessel type, weather conditions
- **Performance**: R² > 0.92

### Duration Predictor
- **Model Type**: Random Forest Regressor
- **Features**: Distance, speed, weather conditions
- **Performance**: R² > 0.89

## 🗺️ Frontend Components

### Core Components
- **Dashboard**: Overview of voyages, analytics, and quick actions
- **VoyagePlanner**: Multi-step form for planning new voyages
- **VoyageResults**: Detailed results with cost breakdown and recommendations
- **WeatherMap**: Interactive weather visualization
- **RouteMap**: Route visualization with vessel tracking
- **ChatInterface**: AI-powered chat assistant

### Features
- **Responsive Design**: Works on desktop, tablet, and mobile
- **Real-time Updates**: Live data from weather and vessel tracking APIs
- **Interactive Maps**: Leaflet-based maps with custom overlays
- **Data Visualization**: Charts and graphs using Recharts
- **Material-UI**: Consistent, modern design system

## 📈 Data Sources

### Weather Data
- OpenWeatherMap API
- Marine weather forecasts
- Historical weather patterns

### Maritime Data
- Marine Traffic API
- Port information databases
- Vessel specifications

### Economic Data
- Bunker fuel prices
- Port fees and charges
- Currency exchange rates

## 🔍 Usage Examples

### Planning a Voyage

1. **Navigate to the Voyage Planner**
   - Click "New Voyage" from the dashboard
   - Or use the AI chat: "Help me plan a voyage from New York to London"

2. **Enter Voyage Details**
   - Origin and destination ports
   - Vessel type and specifications
   - Cargo details
   - Departure date

3. **Review AI Recommendations**
   - Weather analysis
   - Route optimization
   - Cost estimates
   - Risk assessment

4. **Generate Voyage Plan**
   - View detailed route on map
   - Download voyage report
   - Share with team members

### Using the AI Assistant

```
User: "What's the best route from Rotterdam to Shanghai?"
AI: "Based on current conditions, I recommend:
     - Route: Rotterdam → Suez Canal → Red Sea → Indian Ocean → Malacca Strait → South China Sea → Shanghai
     - Distance: ~8,900 NM
     - Duration: ~18 days
     - Estimated fuel consumption: 2,100 MT
     - Total cost: ~$840,000
     
     Weather considerations:
     - Moderate conditions in North Atlantic
     - Calm seas in Mediterranean
     - Watch for monsoon season in Indian Ocean"
```

## 🧪 Development

### Running Tests

```bash
# Backend tests
cd backend
python -m pytest

# Frontend tests
cd frontend
npm test
```

### Code Quality

```bash
# Backend linting
cd backend
flake8 .
black .
mypy .

# Frontend linting
cd frontend
npm run lint
npm run format
```

### Database Migrations

```bash
cd backend
flask db upgrade
```

## 📚 Documentation

- **API Documentation**: Available at `/api/docs` when running the backend
- **Component Documentation**: See individual component files
- **Model Documentation**: See Jupyter notebooks in `/notebooks`

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Guidelines

- Follow PEP 8 for Python code
- Use ESLint and Prettier for JavaScript
- Write tests for new features
- Update documentation as needed
- Use conventional commit messages

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **OpenWeatherMap** for weather data
- **Marine Traffic** for maritime data
- **OpenAI** for AI capabilities
- **Material-UI** for the design system
- **Leaflet** for interactive maps

## 📞 Support

For support and questions:
- Create an issue in the GitHub repository
- Check the documentation in `/docs`
- Review the troubleshooting guide

## 🔮 Roadmap

### Phase 1 (Current)
- ✅ Basic voyage planning
- ✅ Weather integration
- ✅ AI chat assistant
- ✅ Route optimization

### Phase 2 (Next)
- 🔄 Real-time vessel tracking
- 🔄 Advanced weather routing
- 🔄 Port congestion analysis
- 🔄 Carbon footprint calculation

### Phase 3 (Future)
- 📋 Multi-vessel fleet management
- 📋 Predictive maintenance
- 📋 Blockchain integration
- 📋 Mobile applications

---

**Built with ❤️ for the maritime industry**
