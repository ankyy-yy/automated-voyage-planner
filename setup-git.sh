#!/bin/bash

echo "========================================"
echo "Automated Voyage Planner - Git Setup"
echo "========================================"
echo

# Check if Git is installed
if ! command -v git &> /dev/null; then
    echo "ERROR: Git is not installed or not in PATH"
    echo "Please install Git:"
    echo "  Ubuntu/Debian: sudo apt-get install git"
    echo "  CentOS/RHEL: sudo yum install git"
    echo "  macOS: brew install git"
    echo "  Or download from: https://git-scm.com/"
    echo "Then run this script again."
    exit 1
fi

echo "Git is installed. Proceeding with repository setup..."
echo

# Initialize Git repository
echo "Initializing Git repository..."
git init
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to initialize Git repository"
    exit 1
fi

# Add all files
echo "Adding files to repository..."
git add .
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to add files to repository"
    exit 1
fi

# Create initial commit
echo "Creating initial commit..."
git commit -m "Initial commit: Automated Voyage Planner project structure

- Flask backend with AI/ML models and services
- React frontend with Material-UI components
- Jupyter notebooks for data exploration and model training
- Docker Compose configuration
- Comprehensive documentation and setup guides"
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to create initial commit"
    exit 1
fi

echo
echo "========================================"
echo "Git repository initialized successfully!"
echo "========================================"
echo
echo "Next steps:"
echo "1. Create a new repository on GitHub:"
echo "   - Go to https://github.com"
echo "   - Click '+' and select 'New repository'"
echo "   - Name: automated-voyage-planner"
echo "   - Description: AI-powered maritime voyage planning and optimization system"
echo "   - Choose Public or Private"
echo "   - DO NOT initialize with README, .gitignore, or license"
echo
echo "2. Add the remote repository:"
echo "   git remote add origin https://github.com/YOUR_USERNAME/automated-voyage-planner.git"
echo
echo "3. Push to GitHub:"
echo "   git branch -M main"
echo "   git push -u origin main"
echo
echo "For detailed instructions, see GITHUB_SETUP.md"
echo
