# Deployment Guide - Automated Voyage Planner

This guide will help you deploy the Automated Voyage Planner application using:
- **Backend**: Render (Python Flask)
- **Frontend**: Vercel or Netlify (React)

## Prerequisites

1. GitHub account with your project repository
2. Render account (for backend)
3. Vercel or Netlify account (for frontend)

## Backend Deployment (Render)

### Step 1: Deploy to Render

1. **Sign up/Login to Render**: Go to [render.com](https://render.com) and create an account

2. **Connect GitHub Repository**:
   - Click "New +" → "Web Service"
   - Connect your GitHub account
   - Select your `automated-voyage-planner` repository

3. **Configure the Service**:
   - **Name**: `automated-voyage-planner-backend`
   - **Root Directory**: `backend`
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app_simple:app --bind 0.0.0.0:$PORT`

4. **Environment Variables** (optional):
   - `FLASK_ENV`: `production`
   - `PYTHON_VERSION`: `3.9.16`

5. **Deploy**: Click "Create Web Service"

6. **Note the URL**: Render will provide a URL like `https://your-app-name.onrender.com`

### Step 2: Update CORS Configuration

After deployment, update the CORS origins in `backend/app_simple.py`:

```python
CORS(app, origins=[
    "http://localhost:3000",
    "https://your-frontend-domain.vercel.app",  # Replace with your actual frontend URL
    "https://your-frontend-domain.netlify.app"  # Replace with your actual frontend URL
], supports_credentials=True)
```

## Frontend Deployment

### Option A: Deploy to Vercel

1. **Sign up/Login to Vercel**: Go to [vercel.com](https://vercel.com)

2. **Import Project**:
   - Click "New Project"
   - Import your GitHub repository
   - Set the **Root Directory** to `frontend`

3. **Configure Build Settings**:
   - **Framework Preset**: Create React App
   - **Build Command**: `npm run build`
   - **Output Directory**: `build`
   - **Install Command**: `npm install`

4. **Environment Variables**:
   - `REACT_APP_API_URL`: `https://your-backend-domain.onrender.com` (replace with your actual backend URL)

5. **Deploy**: Click "Deploy"

### Option B: Deploy to Netlify

1. **Sign up/Login to Netlify**: Go to [netlify.com](https://netlify.com)

2. **Import Project**:
   - Click "New site from Git"
   - Connect your GitHub account
   - Select your repository

3. **Configure Build Settings**:
   - **Base directory**: `frontend`
   - **Build command**: `npm run build`
   - **Publish directory**: `build`

4. **Environment Variables**:
   - Go to Site settings → Environment variables
   - Add `REACT_APP_API_URL` with value `https://your-backend-domain.onrender.com`

5. **Deploy**: Click "Deploy site"

## Post-Deployment Configuration

### 1. Update Frontend API URL

After deploying the backend, update the frontend environment variables:

**For Vercel**:
- Go to your project dashboard
- Settings → Environment Variables
- Update `REACT_APP_API_URL` with your Render backend URL

**For Netlify**:
- Go to Site settings → Environment variables
- Update `REACT_APP_API_URL` with your Render backend URL

### 2. Update CORS in Backend

Update the CORS origins in your backend code with your actual frontend URLs:

```python
CORS(app, origins=[
    "http://localhost:3000",
    "https://your-actual-frontend-domain.vercel.app",
    "https://your-actual-frontend-domain.netlify.app"
], supports_credentials=True)
```

### 3. Redeploy Backend

After updating the CORS configuration, redeploy your backend on Render.

## Testing the Deployment

1. **Test Backend**: Visit `https://your-backend-domain.onrender.com/api/health`
2. **Test Frontend**: Visit your frontend URL and try planning a voyage
3. **Check API Calls**: Open browser dev tools and verify API calls are working

## Troubleshooting

### Common Issues

1. **CORS Errors**:
   - Ensure frontend URL is added to CORS origins in backend
   - Check that environment variables are set correctly

2. **API Connection Issues**:
   - Verify `REACT_APP_API_URL` is set correctly
   - Check that backend is running and accessible

3. **Build Failures**:
   - Check that all dependencies are in `requirements.txt` (backend) or `package.json` (frontend)
   - Verify Python/Node.js versions are compatible

4. **Environment Variables**:
   - Ensure all environment variables are set in your deployment platform
   - Check that variable names match exactly (case-sensitive)

### Support

- **Render**: [docs.render.com](https://docs.render.com)
- **Vercel**: [vercel.com/docs](https://vercel.com/docs)
- **Netlify**: [docs.netlify.com](https://docs.netlify.com)

## Security Considerations

1. **Environment Variables**: Never commit sensitive data to your repository
2. **CORS**: Only allow necessary origins in production
3. **HTTPS**: All production deployments should use HTTPS
4. **API Keys**: Store API keys securely in environment variables

## Monitoring

- **Render**: Built-in logs and monitoring
- **Vercel**: Analytics and performance monitoring
- **Netlify**: Form submissions and analytics

## Cost Considerations

- **Render**: Free tier available, paid plans start at $7/month
- **Vercel**: Free tier available, paid plans start at $20/month
- **Netlify**: Free tier available, paid plans start at $19/month
