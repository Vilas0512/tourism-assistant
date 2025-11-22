# Automatic Deployment Script for Tourism Assistant
# This script helps you deploy with minimal steps

Write-Host "🚀 Tourism Assistant - Auto Deployment Helper" -ForegroundColor Cyan
Write-Host "================================================" -ForegroundColor Cyan
Write-Host ""

# Check if code is pushed to GitHub
Write-Host "📋 Checking GitHub status..." -ForegroundColor Yellow
$gitStatus = git status -sb
if ($gitStatus -match "ahead") {
    Write-Host "⚠️  You have unpushed commits. Pushing now..." -ForegroundColor Yellow
    git push origin main
}

Write-Host "✅ Code is on GitHub: https://github.com/Vilas0512/tourism-assistant" -ForegroundColor Green
Write-Host ""

Write-Host "🎯 DEPLOYMENT OPTIONS (Choose one):" -ForegroundColor Cyan
Write-Host ""
Write-Host "1️⃣  RENDER (Recommended - Fastest Setup)" -ForegroundColor Green
Write-Host "    • Go to: https://render.com" -ForegroundColor White
Write-Host "    • Click: New + → Web Service" -ForegroundColor White
Write-Host "    • Connect: GitHub → Vilas0512/tourism-assistant" -ForegroundColor White
Write-Host "    • Build Command: pip install -r requirements.txt" -ForegroundColor White
Write-Host "    • Start Command: gunicorn app:app" -ForegroundColor White
Write-Host "    • Click: Create Web Service" -ForegroundColor White
Write-Host "    ⏱️  Deploys in 5-10 minutes" -ForegroundColor Yellow
Write-Host ""

Write-Host "2️⃣  RAILWAY (Easiest - Auto-detects Flask)" -ForegroundColor Green
Write-Host "    • Go to: https://railway.app" -ForegroundColor White
Write-Host "    • Click: New Project → Deploy from GitHub repo" -ForegroundColor White
Write-Host "    • Select: Vilas0512/tourism-assistant" -ForegroundColor White
Write-Host "    • Railway auto-detects everything!" -ForegroundColor White
Write-Host "    ⏱️  Deploys in 2-5 minutes" -ForegroundColor Yellow
Write-Host ""

Write-Host "3️⃣  VERCEL (Good for Static + API)" -ForegroundColor Green
Write-Host "    • Go to: https://vercel.com" -ForegroundColor White
Write-Host "    • Click: Add New → Project" -ForegroundColor White
Write-Host "    • Import: Vilas0512/tourism-assistant" -ForegroundColor White
Write-Host "    • Framework: Other" -ForegroundColor White
Write-Host "    ⏱️  Deploys in 1-3 minutes" -ForegroundColor Yellow
Write-Host ""

Write-Host "💡 TIP: After connecting GitHub repo, platforms auto-deploy on every push!" -ForegroundColor Cyan
Write-Host ""

# Open browser to GitHub
$openGitHub = Read-Host "Open GitHub repository in browser? (Y/n)"
if ($openGitHub -ne "n" -and $openGitHub -ne "N") {
    Start-Process "https://github.com/Vilas0512/tourism-assistant"
}

# Open Render
$openRender = Read-Host "Open Render.com for deployment? (Y/n)"
if ($openRender -ne "n" -and $openRender -ne "N") {
    Start-Process "https://render.com"
}

Write-Host ""
Write-Host "✅ Setup complete! Follow the steps above to deploy." -ForegroundColor Green

