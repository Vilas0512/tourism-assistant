"""
Flask Web Application for Tourism Multi-Agent System
"""

from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from parent_agent import TourismParentAgent

app = Flask(__name__)
CORS(app)

# Initialize the parent agent
parent_agent = TourismParentAgent()


@app.route('/')
def index():
    """Render the main page"""
    return render_template('index.html')


@app.route('/api/query', methods=['POST'])
def query():
    """
    API endpoint to process user travel queries
    
    Expected JSON:
    {
        "user_input": "I'm going to Bangalore, let's plan my trip."
    }
    
    Returns JSON:
    {
        "response": "In Bangalore these are the places you can go:...",
        "weather": "Currently 24°C with a 35% chance of rain.",
        "places": ["Lalbagh", "Bangalore Palace", ...],
        "location": "Bangalore",
        "error": False
    }
    """
    try:
        data = request.get_json()
        user_input = data.get('user_input', '').strip()
        
        if not user_input:
            return jsonify({
                'response': "I'd be happy to help plan your trip! Could you please tell me which place you'd like to visit?",
                'error': False
            }), 400
        
        # Process the request through the parent agent and get structured data
        response_data = parent_agent.process_request_structured(user_input)
        
        return jsonify({
            'response': response_data['response'],
            'weather': response_data.get('weather'),
            'places': response_data.get('places', []),
            'location': response_data.get('location'),
            'error': False
        }), 200
        
    except Exception as e:
        return jsonify({
            'response': f"An error occurred: {str(e)}",
            'error': True
        }), 500


if __name__ == '__main__':
    import os
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('FLASK_ENV') == 'development'
    app.run(debug=debug, host='0.0.0.0', port=port)

