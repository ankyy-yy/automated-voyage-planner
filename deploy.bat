@echo off
REM Automated Voyage Planner Deployment Script (Windows)
REM This script helps prepare your project for deployment

echo 🚀 Automated Voyage Planner Deployment Setup
echo =============================================

REM Check if git is initialized
if not exist ".git" (
    echo ❌ Git repository not found. Please initialize git first:
    echo    git init
    echo    git add .
    echo    git commit -m "Initial commit"
    echo    git remote add origin ^<your-github-repo-url^>
    echo    git push -u origin main
    pause
    exit /b 1
)

REM Check if backend requirements.txt exists
if not exist "backend\requirements.txt" (
    echo ❌ backend\requirements.txt not found
    pause
    exit /b 1
)

REM Check if frontend package.json exists
if not exist "frontend\package.json" (
    echo ❌ frontend\package.json not found
    pause
    exit /b 1
)

echo ✅ Project structure looks good!

REM Create .env files if they don't exist
if not exist "frontend\.env" (
    echo 📝 Creating frontend\.env file...
    (
        echo # API Configuration
        echo REACT_APP_API_URL=http://localhost:5000
        echo.
        echo # For production, update this to your Render backend URL
        echo # REACT_APP_API_URL=https://your-backend-domain.onrender.com
    ) > frontend\.env
    echo ✅ Created frontend\.env file
)

REM Test backend locally
echo 🧪 Testing backend locally...
cd backend
python -m pip install -r requirements.txt
if %errorlevel% equ 0 (
    echo ✅ Backend dependencies installed successfully
) else (
    echo ❌ Failed to install backend dependencies
    cd ..
    pause
    exit /b 1
)
cd ..

REM Test frontend build
echo 🧪 Testing frontend build...
cd frontend
npm install
if %errorlevel% equ 0 (
    echo ✅ Frontend dependencies installed successfully
) else (
    echo ❌ Failed to install frontend dependencies
    cd ..
    pause
    exit /b 1
)

npm run build
if %errorlevel% equ 0 (
    echo ✅ Frontend builds successfully
) else (
    echo ❌ Frontend build failed
    cd ..
    pause
    exit /b 1
)
cd ..

echo.
echo 🎉 Deployment preparation completed!
echo.
echo 📋 Next steps:
echo 1. Push your code to GitHub:
echo    git add .
echo    git commit -m "Prepare for deployment"
echo    git push
echo.
echo 2. Deploy backend to Render:
echo    - Go to render.com
echo    - Create new Web Service
echo    - Connect your GitHub repo
echo    - Set root directory to 'backend'
echo    - Use build command: pip install -r requirements.txt
echo    - Use start command: gunicorn app_simple:app --bind 0.0.0.0:$PORT
echo.
echo 3. Deploy frontend to Vercel or Netlify:
echo    - Import your GitHub repo
echo    - Set root directory to 'frontend'
echo    - Set environment variable REACT_APP_API_URL to your backend URL
echo.
echo 📖 See DEPLOYMENT.md for detailed instructions
pause
