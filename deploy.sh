#!/bin/bash
# Quick deployment script

echo "🚀 Tourism Assistant - Deployment Helper"
echo "========================================"
echo ""
echo "Choose your deployment platform:"
echo "1) Render"
echo "2) Railway"
echo "3) Heroku"
echo "4) Fly.io"
echo ""
read -p "Enter choice (1-4): " choice

case $choice in
    1)
        echo "📋 Render Deployment:"
        echo "1. Go to https://render.com"
        echo "2. Create new Web Service"
        echo "3. Connect your repository"
        echo "4. Build: pip install -r requirements.txt"
        echo "5. Start: gunicorn app:app"
        echo "6. Deploy!"
        ;;
    2)
        echo "📋 Railway Deployment:"
        echo "1. Go to https://railway.app"
        echo "2. Create new project"
        echo "3. Connect GitHub repo"
        echo "4. Railway auto-detects Flask!"
        echo "5. Deploy automatically"
        ;;
    3)
        echo "📋 Heroku Deployment:"
        if command -v heroku &> /dev/null; then
            read -p "App name: " appname
            heroku create $appname
            git push heroku main
            heroku open
        else
            echo "Install Heroku CLI first: https://devcenter.heroku.com/articles/heroku-cli"
        fi
        ;;
    4)
        echo "📋 Fly.io Deployment:"
        if command -v fly &> /dev/null; then
            fly launch
        else
            echo "Install Fly CLI first: https://fly.io/docs/getting-started/installing-flyctl/"
        fi
        ;;
    *)
        echo "Invalid choice"
        ;;
esac

echo ""
echo "✅ See DEPLOYMENT.md for detailed instructions"

