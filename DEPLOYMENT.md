# Deployment Guide

This guide covers deploying the Tourism Multi-Agent System to various platforms.

## Quick Deploy Options

### Option 1: Render (Recommended - Easiest)

1. **Create an account** at [render.com](https://render.com)

2. **Create a new Web Service**:
   - Click "New +" → "Web Service"
   - Connect your GitHub repository (or upload files)
   - Or use Render's GitHub integration

3. **Configure the service**:
   - **Name**: `tourism-assistant` (or your choice)
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `python app.py`
   - **Instance Type**: Free tier available

4. **Deploy**:
   - Click "Create Web Service"
   - Wait for deployment (5-10 minutes)
   - Your site will be live at `https://your-app-name.onrender.com`

### Option 2: Railway

1. **Create an account** at [railway.app](https://railway.app)

2. **Create a new project**:
   - Click "New Project"
   - Select "Deploy from GitHub repo" or upload files
   - Railway auto-detects Flask apps

3. **Configure**:
   - No additional configuration needed!
   - Railway automatically detects `Procfile` and `requirements.txt`

4. **Deploy**:
   - Click "Deploy"
   - Get your live URL immediately

### Option 3: Heroku

1. **Install Heroku CLI** from [heroku.com](https://devcenter.heroku.com/articles/heroku-cli)

2. **Login and create app**:
   ```bash
   heroku login
   heroku create your-app-name
   ```

3. **Deploy**:
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git push heroku main
   ```

4. **Open your app**:
   ```bash
   heroku open
   ```

### Option 4: PythonAnywhere

1. **Create account** at [pythonanywhere.com](https://www.pythonanywhere.com)

2. **Upload files** via Files tab or Git

3. **Configure Web App**:
   - Go to Web tab
   - Add new web app
   - Choose Flask and Python 3.11
   - Set source code path
   - Set WSGI configuration file

4. **Set working directory**:
   - Update WSGI file to point to your app
   - Reload web app

### Option 5: Fly.io

1. **Install Fly CLI**:
   ```bash
   # Windows (PowerShell)
   iwr https://fly.io/install.ps1 -useb | iex
   ```

2. **Login and launch**:
   ```bash
   fly auth login
   fly launch
   ```

3. **Follow prompts** to configure and deploy

## Environment Variables (Optional)

Set these in your hosting platform if needed:

- `PORT`: Server port (usually auto-set by platform)
- `FLASK_ENV`: Set to `production` for production mode

## Pre-Deployment Checklist

- [ ] All dependencies in `requirements.txt`
- [ ] `Procfile` created for Heroku/Render
- [ ] `.gitignore` configured
- [ ] Test locally with `python app.py`
- [ ] Check all API endpoints work

## Post-Deployment

1. **Test your live site**:
   - Visit your deployed URL
   - Try a test query: "I'm going to Paris, let's plan my trip."

2. **Monitor logs**:
   - Check platform dashboard for any errors
   - Test API endpoints

3. **Custom domain** (optional):
   - Most platforms allow custom domain setup
   - Follow platform-specific instructions

## Troubleshooting

### Common Issues:

**"Module not found"**:
- Ensure all dependencies are in `requirements.txt`
- Check Python version matches `runtime.txt`

**"Port already in use"**:
- Platform handles this automatically
- Don't hardcode port 5000

**API not working**:
- Check CORS settings if needed
- Verify external APIs (Open-Meteo, Nominatim, Overpass) are accessible

**Build fails**:
- Check platform logs for specific error
- Verify Python version compatibility
- Ensure all files are committed

## Support

For platform-specific issues, refer to:
- [Render Docs](https://render.com/docs)
- [Railway Docs](https://docs.railway.app)
- [Heroku Docs](https://devcenter.heroku.com)
- [PythonAnywhere Docs](https://help.pythonanywhere.com)

## Recommended Platform

**For beginners**: Render or Railway (easiest setup)
**For flexibility**: Heroku (most features)
**For Python-specific**: PythonAnywhere (free tier available)

