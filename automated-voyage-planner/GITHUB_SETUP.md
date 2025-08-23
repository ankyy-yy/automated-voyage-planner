# GitHub Repository Setup Guide

This guide will walk you through creating a new GitHub repository and pushing your automated voyage planner project to GitHub.

## Prerequisites

1. **Install Git** (if not already installed):
   - Windows: Download from https://git-scm.com/download/win
   - macOS: `brew install git` or download from https://git-scm.com/download/mac
   - Linux: `sudo apt-get install git` (Ubuntu/Debian) or `sudo yum install git` (CentOS/RHEL)

2. **Install GitHub CLI** (optional but recommended):
   - Windows: `winget install GitHub.cli`
   - macOS: `brew install gh`
   - Linux: Follow instructions at https://github.com/cli/cli#installation

3. **Configure Git** (if first time):
   ```bash
   git config --global user.name "Your Name"
   git config --global user.email "your.email@example.com"
   ```

## Method 1: Using GitHub CLI (Recommended)

### Step 1: Login to GitHub
```bash
gh auth login
```
Follow the prompts to authenticate with GitHub.

### Step 2: Create Repository
```bash
# Navigate to your project directory
cd automated-voyage-planner

# Create a new repository on GitHub
gh repo create automated-voyage-planner --public --description "AI-powered maritime voyage planning and optimization system" --source=. --remote=origin --push
```

This command will:
- Create a new public repository named "automated-voyage-planner"
- Set the description
- Initialize the local repository
- Add the remote origin
- Push all files to GitHub

## Method 2: Manual Setup

### Step 1: Create Repository on GitHub

1. Go to https://github.com
2. Click the "+" icon in the top right corner
3. Select "New repository"
4. Fill in the details:
   - **Repository name**: `automated-voyage-planner`
   - **Description**: `AI-powered maritime voyage planning and optimization system`
   - **Visibility**: Choose Public or Private
   - **Do NOT** initialize with README, .gitignore, or license (we already have these)
5. Click "Create repository"

### Step 2: Initialize Local Repository

```bash
# Navigate to your project directory
cd automated-voyage-planner

# Initialize Git repository
git init

# Add all files to staging
git add .

# Create initial commit
git commit -m "Initial commit: Automated Voyage Planner project structure

- Flask backend with AI/ML models and services
- React frontend with Material-UI components
- Jupyter notebooks for data exploration and model training
- Docker Compose configuration
- Comprehensive documentation and setup guides"

# Add remote repository (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/automated-voyage-planner.git

# Push to GitHub
git branch -M main
git push -u origin main
```

## Method 3: Using GitHub Desktop

1. Download and install GitHub Desktop from https://desktop.github.com/
2. Sign in with your GitHub account
3. Click "Clone a repository from the Internet"
4. Create a new repository:
   - Name: `automated-voyage-planner`
   - Description: `AI-powered maritime voyage planning and optimization system`
   - Choose local path
5. Copy your project files to the repository folder
6. Commit and push through the GitHub Desktop interface

## Post-Setup Steps

### Step 1: Verify Repository
1. Go to your GitHub repository URL: `https://github.com/YOUR_USERNAME/automated-voyage-planner`
2. Verify all files are uploaded correctly
3. Check that the README.md is displaying properly

### Step 2: Set Up Repository Settings (Optional)

1. **Add Topics**: Go to repository settings and add relevant topics:
   - `maritime`
   - `voyage-planning`
   - `ai-ml`
   - `flask`
   - `react`
   - `python`
   - `javascript`
   - `docker`

2. **Enable GitHub Pages** (Optional):
   - Go to Settings > Pages
   - Source: Deploy from a branch
   - Branch: main
   - Folder: / (root)
   - Save

3. **Set Up Branch Protection** (Recommended):
   - Go to Settings > Branches
   - Add rule for `main` branch
   - Enable "Require pull request reviews before merging"
   - Enable "Require status checks to pass before merging"

### Step 3: Create Issues and Project Board (Optional)

1. **Create Issues** for tracking development:
   - "Set up development environment"
   - "Implement core voyage planning algorithm"
   - "Add weather integration"
   - "Create user authentication system"
   - "Add real-time vessel tracking"
   - "Implement cost optimization features"

2. **Create Project Board**:
   - Go to Projects tab
   - Create new project
   - Add columns: Backlog, In Progress, Review, Done
   - Add the issues to the board

## Repository Structure Verification

After pushing, your repository should have this structure:

```
automated-voyage-planner/
├── backend/
│   ├── app.py
│   ├── config.py
│   ├── requirements.txt
│   ├── .env
│   ├── models/
│   ├── services/
│   └── utils/
├── frontend/
│   ├── package.json
│   ├── public/
│   └── src/
├── notebooks/
│   ├── data_exploration.ipynb
│   └── model_training.ipynb
├── README.md
├── docker-compose.yml
├── .gitignore
└── GITHUB_SETUP.md
```

## Next Steps

1. **Clone the repository** on other machines:
   ```bash
   git clone https://github.com/YOUR_USERNAME/automated-voyage-planner.git
   ```

2. **Set up development environment**:
   ```bash
   cd automated-voyage-planner
   # Follow the README.md instructions for backend and frontend setup
   ```

3. **Start development**:
   - Create feature branches: `git checkout -b feature/voyage-optimization`
   - Make changes and commit: `git commit -m "Add voyage optimization algorithm"`
   - Push changes: `git push origin feature/voyage-optimization`
   - Create pull requests for review

## Troubleshooting

### Common Issues:

1. **Git not found**: Install Git from https://git-scm.com/
2. **Authentication failed**: Use GitHub CLI or set up SSH keys
3. **Large file uploads**: Ensure .gitignore excludes large files
4. **Permission denied**: Check repository permissions and authentication

### Useful Commands:

```bash
# Check Git status
git status

# Check remote configuration
git remote -v

# View commit history
git log --oneline

# Create and switch to new branch
git checkout -b feature-name

# Merge changes from main
git checkout main
git pull origin main
git checkout feature-name
git merge main
```

## Security Notes

1. **Never commit sensitive data**:
   - API keys in `.env` files are already in `.gitignore`
   - Review all files before committing

2. **Use environment variables** for configuration
3. **Regular security updates** for dependencies
4. **Code review** for all changes

## Support

If you encounter any issues:
1. Check the GitHub documentation: https://docs.github.com/
2. Review the project README.md for setup instructions
3. Create an issue in the repository for bugs or feature requests

---

**Happy coding! 🚢⚓**
