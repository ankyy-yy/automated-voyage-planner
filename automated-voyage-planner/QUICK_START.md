# 🚀 Quick Start Guide

## 📋 Prerequisites

- **Git**: [Download here](https://git-scm.com/downloads)
- **Python 3.8+**: [Download here](https://www.python.org/downloads/)
- **Node.js 16+**: [Download here](https://nodejs.org/)
- **Docker** (optional): [Download here](https://www.docker.com/products/docker-desktop/)

## 🎯 Quick Setup Steps

### 1. Push to GitHub (Choose One Method)

#### Option A: Automated Setup (Recommended)
```bash
# Windows
setup-git.bat

# Linux/macOS
chmod +x setup-git.sh
./setup-git.sh
```

#### Option B: Manual Setup
```bash
# Initialize Git
git init
git add .
git commit -m "Initial commit: Automated Voyage Planner"

# Create repository on GitHub.com, then:
git remote add origin https://github.com/YOUR_USERNAME/automated-voyage-planner.git
git branch -M main
git push -u origin main
```

### 2. Set Up Development Environment

#### Backend Setup
```bash
cd backend
python -m venv venv
# Windows: venv\Scripts\activate
# Linux/macOS: source venv/bin/activate
pip install -r requirements.txt
# Edit .env with your API keys
python app.py
```

#### Frontend Setup
```bash
cd frontend
npm install
npm start
```

#### Using Docker (All-in-One)
```bash
docker-compose up --build
```

### 3. Access the Application

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:5000
- **API Documentation**: http://localhost:5000/api/docs

## 🔧 Configuration

### Required API Keys (Edit `backend/.env`)
```env
OPENAI_API_KEY=your-openai-api-key
WEATHER_API_KEY=your-weather-api-key
MARINE_TRAFFIC_API_KEY=your-marine-traffic-api-key
```

### Optional Services
- **Redis**: For caching (included in Docker)
- **PostgreSQL**: For production database
- **Celery**: For background tasks

## 📁 Project Structure

```
automated-voyage-planner/
├── backend/                 # Flask API server
│   ├── app.py              # Main application
│   ├── models/             # AI/ML models
│   ├── services/           # External API services
│   └── utils/              # Helper functions
├── frontend/               # React application
│   ├── src/components/     # React components
│   ├── src/services/       # API services
│   └── src/utils/          # Helper functions
├── notebooks/              # Jupyter notebooks
├── docker-compose.yml      # Docker orchestration
└── README.md              # Detailed documentation
```

## 🚢 Key Features

- **AI-Powered Route Planning**: Optimize maritime routes using ML
- **Weather Integration**: Real-time weather data and forecasting
- **Cost Optimization**: Fuel consumption and cost analysis
- **Interactive Maps**: Route visualization with Leaflet
- **Chat Interface**: AI assistant for voyage planning
- **Dashboard**: Analytics and monitoring

## 🛠️ Development

### Backend Development
```bash
cd backend
# Install development dependencies
pip install -r requirements.txt
pip install pytest black flake8 mypy

# Run tests
pytest

# Code formatting
black .
flake8 .
mypy .
```

### Frontend Development
```bash
cd frontend
# Install additional dev dependencies
npm install --save-dev @testing-library/react @testing-library/jest-dom

# Run tests
npm test

# Build for production
npm run build
```

## 📚 Documentation

- **[README.md](README.md)**: Comprehensive project documentation
- **[GITHUB_SETUP.md](GITHUB_SETUP.md)**: Detailed GitHub setup guide
- **[API Documentation](http://localhost:5000/api/docs)**: Backend API reference

## 🐛 Troubleshooting

### Common Issues

1. **Port already in use**:
   ```bash
   # Find process using port
   netstat -ano | findstr :5000  # Windows
   lsof -i :5000                 # Linux/macOS
   ```

2. **Node modules issues**:
   ```bash
   cd frontend
   rm -rf node_modules package-lock.json
   npm install
   ```

3. **Python environment issues**:
   ```bash
   cd backend
   rm -rf venv
   python -m venv venv
   source venv/bin/activate  # or venv\Scripts\activate
   pip install -r requirements.txt
   ```

4. **Docker issues**:
   ```bash
   docker-compose down
   docker system prune -a
   docker-compose up --build
   ```

### Getting Help

1. Check the [README.md](README.md) for detailed setup instructions
2. Review the [GITHUB_SETUP.md](GITHUB_SETUP.md) for repository setup
3. Check the API documentation at http://localhost:5000/api/docs
4. Create an issue in the GitHub repository

## 🎉 Next Steps

1. **Explore the Application**: Visit http://localhost:3000
2. **Try the Chat Interface**: Ask the AI about voyage planning
3. **Create a Test Voyage**: Use the voyage planner interface
4. **Review the Code**: Explore the backend and frontend code
5. **Contribute**: Fork the repository and submit pull requests

---

**Happy sailing! ⚓🚢**
