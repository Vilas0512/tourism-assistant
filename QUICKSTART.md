# Quick Start Guide

## Running the Web Application

The Flask web server is now running! 

### Access the Application

Open your web browser and navigate to:

```
http://localhost:5000
```

### Using the Web Interface

1. **Enter your travel query** in the text area
   - Example: "I'm going to Bangalore, let's plan my trip."
   - Example: "I'm going to Bangalore, what is the temperature there"
   - Example: "I'm going to Bangalore, what is the temperature there? And what are the places I can visit?"

2. **Click "Plan My Trip"** or press Enter (Shift+Enter for new line)

3. **View the response** with weather and/or tourist attractions

### API Endpoint

You can also interact with the system via API:

**POST** `/api/query`

Request body:
```json
{
  "user_input": "I'm going to Bangalore, let's plan my trip."
}
```

Response:
```json
{
  "response": "In Bangalore these are the places you can go:\n• Lalbagh\n• ...",
  "error": false
}
```

### Stopping the Server

Press `Ctrl+C` in the terminal where the server is running to stop it.

### Restarting the Server

If you need to restart:
```bash
python app.py
```

## Features

✨ **Clean, Minimal Design** - Apple/Nike inspired interface  
🌍 **Real-time Weather** - Current temperature and precipitation  
🗺️ **Tourist Attractions** - Up to 5 recommendations  
🎯 **Smart Parsing** - Understands natural language queries  
❌ **Error Handling** - Gracefully handles unknown locations

