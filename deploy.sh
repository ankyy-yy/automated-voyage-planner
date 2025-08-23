#!/bin/bash

# Automated Voyage Planner Deployment Script
# This script helps prepare your project for deployment

echo "🚀 Automated Voyage Planner Deployment Setup"
echo "============================================="

# Check if git is initialized
if [ ! -d ".git" ]; then
    echo "❌ Git repository not found. Please initialize git first:"
    echo "   git init"
    echo "   git add ."
    echo "   git commit -m 'Initial commit'"
    echo "   git remote add origin <your-github-repo-url>"
    echo "   git push -u origin main"
    exit 1
fi

# Check if backend requirements.txt exists
if [ ! -f "backend/requirements.txt" ]; then
    echo "❌ backend/requirements.txt not found"
    exit 1
fi

# Check if frontend package.json exists
if [ ! -f "frontend/package.json" ]; then
    echo "❌ frontend/package.json not found"
    exit 1
fi

echo "✅ Project structure looks good!"

# Create .env files if they don't exist
if [ ! -f "frontend/.env" ]; then
    echo "📝 Creating frontend/.env file..."
    cat > frontend/.env << EOF
# API Configuration
REACT_APP_API_URL=http://localhost:5000

# For production, update this to your Render backend URL
# REACT_APP_API_URL=https://your-backend-domain.onrender.com
EOF
    echo "✅ Created frontend/.env file"
fi

# Test backend locally
echo "🧪 Testing backend locally..."
cd backend
python -m pip install -r requirements.txt
if [ $? -eq 0 ]; then
    echo "✅ Backend dependencies installed successfully"
else
    echo "❌ Failed to install backend dependencies"
    exit 1
fi
cd ..

# Test frontend build
echo "🧪 Testing frontend build..."
cd frontend
npm install
if [ $? -eq 0 ]; then
    echo "✅ Frontend dependencies installed successfully"
else
    echo "❌ Failed to install frontend dependencies"
    exit 1
fi

npm run build
if [ $? -eq 0 ]; then
    echo "✅ Frontend builds successfully"
else
    echo "❌ Frontend build failed"
    exit 1
fi
cd ..

echo ""
echo "🎉 Deployment preparation completed!"
echo ""
echo "📋 Next steps:"
echo "1. Push your code to GitHub:"
echo "   git add ."
echo "   git commit -m 'Prepare for deployment'"
echo "   git push"
echo ""
echo "2. Deploy backend to Render:"
echo "   - Go to render.com"
echo "   - Create new Web Service"
echo "   - Connect your GitHub repo"
echo "   - Set root directory to 'backend'"
echo "   - Use build command: pip install -r requirements.txt"
echo "   - Use start command: gunicorn app_simple:app --bind 0.0.0.0:\$PORT"
echo ""
echo "3. Deploy frontend to Vercel or Netlify:"
echo "   - Import your GitHub repo"
echo "   - Set root directory to 'frontend'"
echo "   - Set environment variable REACT_APP_API_URL to your backend URL"
echo ""
echo "📖 See DEPLOYMENT.md for detailed instructions"
