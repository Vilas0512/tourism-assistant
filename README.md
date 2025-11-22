# Tourism Multi-Agent System

A clean, minimal, highly reliable multi-agent tourism system inspired by the precision and aesthetic of Apple/Nike digital experiences.

## Overview

This system consists of a **Parent Agent (Orchestrator)** that coordinates three **Child Agents**:

- **Geocoding Agent** - Converts location names to coordinates using Nominatim API
- **Weather Agent** - Fetches current weather using Open-Meteo API
- **Places Agent** - Suggests tourist attractions using Overpass API

## Features

- ✨ Clean, minimal, premium-quality responses
- 🌍 Real-time weather information
- 🗺️ Tourist attraction recommendations
- 🎯 Intelligent request parsing
- ❌ Graceful error handling for unknown locations
- 💻 Beautiful web interface (Apple/Nike inspired design)
- 🚀 RESTful API endpoint for integration

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Web Application (Recommended)

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the Flask web server:
```bash
python app.py
```

3. Open your browser and navigate to:
```
http://localhost:5000
```

### Command Line Interface

Alternatively, run the CLI version:
```bash
python main.py
```

### Example Queries

- `"I'm going to Bangalore, let's plan my trip."`
- `"I'm going to Bangalore, what is the temperature there"`
- `"I'm going to Bangalore, what is the temperature there? And what are the places I can visit?"`

## Architecture

```
Parent Agent (TourismParentAgent)
    ├── Geocoding Agent (Nominatim API)
    ├── Weather Agent (Open-Meteo API)
    └── Places Agent (Overpass API)
```

## API Endpoints Used

- **Nominatim API**: `https://nominatim.openstreetmap.org/search` - Geocoding
- **Open-Meteo API**: `https://api.open-meteo.com/v1/forecast` - Weather data
- **Overpass API**: `https://overpass-api.de/api/interpreter` - Tourist attractions

## Response Style

The system returns minimal, clear, friendly yet premium responses with no technical jargon or unnecessary details.

## Deployment

Ready to deploy! Your app is configured for multiple platforms:

### Quick Deploy Options:

**🚀 Render (Easiest)**:
1. Sign up at [render.com](https://render.com)
2. Connect GitHub repo or upload files
3. Select "Web Service"
4. Build command: `pip install -r requirements.txt`
5. Start command: `gunicorn app:app`
6. Deploy!

**🚂 Railway**:
1. Sign up at [railway.app](https://railway.app)
2. Create new project → Deploy from GitHub
3. Auto-detects Flask, no config needed!

**☁️ Heroku**:
```bash
heroku login
heroku create your-app-name
git push heroku main
```

**🐳 Docker**:
```bash
docker build -t tourism-assistant .
docker run -p 5000:5000 tourism-assistant
```

See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed deployment instructions for all platforms.

