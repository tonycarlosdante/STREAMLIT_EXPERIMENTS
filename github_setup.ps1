# GitHub Repository Setup Script
# Run this script after creating your GitHub repository

# Replace these variables with your GitHub information
$GITHUB_USERNAME = "your-github-username"
$REPO_NAME = "streamlit-analytics-laboratory"

# Instructions displayed to the user
Write-Host "=== GitHub Repository Setup ===" -ForegroundColor Cyan
Write-Host "Before running this script:" -ForegroundColor Yellow
Write-Host "1. Create a new repository on GitHub named '$REPO_NAME'" -ForegroundColor Yellow
Write-Host "2. Do NOT initialize it with README, .gitignore, or license" -ForegroundColor Yellow
Write-Host "3. Replace the GitHub username in this script with your own" -ForegroundColor Yellow
Write-Host ""
Write-Host "Press Enter to continue or Ctrl+C to cancel..." -ForegroundColor Cyan
Read-Host

# Check if the variables have been updated
if ($GITHUB_USERNAME -eq "your-github-username") {
    Write-Host "Error: Please update the GitHub username in the script before running." -ForegroundColor Red
    exit 1
}

# Configure the remote repository
Write-Host "Setting up remote repository..." -ForegroundColor Green
git remote add origin "https://github.com/$GITHUB_USERNAME/$REPO_NAME.git"

# Create a tag for v1.0.0
Write-Host "Creating v1.0.0 tag..." -ForegroundColor Green
git tag -a "v1.0.0" -m "First official release of Streamlit Analytics Laboratory"

# Push to GitHub
Write-Host "Pushing code to GitHub..." -ForegroundColor Green
git push -u origin master
git push --tags

Write-Host ""
Write-Host "=== Setup Complete ===" -ForegroundColor Cyan
Write-Host "Your code has been pushed to GitHub!" -ForegroundColor Green
Write-Host "Repository URL: https://github.com/$GITHUB_USERNAME/$REPO_NAME" -ForegroundColor Green
Write-Host ""
Write-Host "Next Steps:" -ForegroundColor Yellow
Write-Host "1. Visit Streamlit Community Cloud: https://streamlit.io/cloud" -ForegroundColor Yellow
Write-Host "2. Connect your GitHub account" -ForegroundColor Yellow
Write-Host "3. Deploy your app from the repository" -ForegroundColor Yellow
Write-Host "4. Share the deployed URL with your UX Designer" -ForegroundColor Yellow
