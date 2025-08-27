# Test Streamlit Analytics Laboratory Locally
# Run this script to test the application before deploying

Write-Host "=== Testing Streamlit Analytics Laboratory ===" -ForegroundColor Cyan
Write-Host "This script will run the application locally to verify it works correctly." -ForegroundColor Yellow
Write-Host ""

# Check if Streamlit is installed
Write-Host "Checking Streamlit installation..." -ForegroundColor Green
$streamlitVersion = (pip list | Select-String -Pattern "streamlit").ToString()

if (-not $streamlitVersion) {
    Write-Host "Streamlit not found. Installing dependencies..." -ForegroundColor Yellow
    pip install -r requirements.txt
} else {
    Write-Host "Streamlit is installed: $streamlitVersion" -ForegroundColor Green
}

# Check if Bokeh version is correct
Write-Host "Checking Bokeh version..." -ForegroundColor Green
$bokehVersion = (pip list | Select-String -Pattern "bokeh").ToString()

if ($bokehVersion -and -not $bokehVersion.Contains("2.4.3")) {
    Write-Host "Warning: Streamlit requires Bokeh 2.4.3. Installing correct version..." -ForegroundColor Yellow
    pip install --force-reinstall --no-deps bokeh==2.4.3
} else {
    Write-Host "Bokeh version is correct: $bokehVersion" -ForegroundColor Green
}

# Run the application
Write-Host ""
Write-Host "Starting Streamlit application..." -ForegroundColor Green
Write-Host "The application will open in your default browser." -ForegroundColor Yellow
Write-Host "Press Ctrl+C in this terminal to stop the application." -ForegroundColor Yellow
Write-Host ""

streamlit run main.py

# Note: The script will continue running until the user presses Ctrl+C
