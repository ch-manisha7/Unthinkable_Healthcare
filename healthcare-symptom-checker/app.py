from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import requests
from datetime import datetime
import os

app = Flask(__name__)
CORS(app)

# Gemini API configuration
GEMINI_API_KEY = "AIzaSyCgKs8JU_eZGuiJQmqydtCYDWDkdBi7zIQ"
GEMINI_API_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent"

# Simple in-memory storage (replace with DB for production)
query_history = []


def query_gemini(prompt):
    """Send prompt to Gemini API and return the text response."""
    headers = {
        "x-goog-api-key": GEMINI_API_KEY,
        "Content-Type": "application/json"
    }

    payload = {
        "contents": [
            {"parts": [{"text": prompt}]}
        ]
    }

    try:
        response = requests.post(GEMINI_API_URL, headers=headers, json=payload)
        response.raise_for_status()
        result = response.json()

        # Extract text response safely
        if "candidates" in result and len(result["candidates"]) > 0:
            content = result["candidates"][0].get("content", {})
            if "parts" in content and len(content["parts"]) > 0:
                return content["parts"][0].get("text", "No response text found.")
        return "No valid response received from Gemini API."

    except Exception as e:
        return f"⚠️ Error querying Gemini API: {str(e)}"


def create_symptom_prompt(symptoms):
    """Generate a structured medical information prompt."""
    prompt = f"""
You are a helpful and safe AI healthcare information assistant.
A user reports the following symptoms: {symptoms}

Please provide:
1. Three most probable conditions that could cause these symptoms (in order of likelihood)
2. Brief explanation for each condition
3. Recommended next steps
4. Warning signs that require immediate medical attention

Format your response clearly with numbered sections.

Important: This is educational information only and NOT a medical diagnosis.
"""
    return prompt


@app.route('/')
def home():
    """Serve the frontend page."""
    return render_template('index.html')


@app.route('/api/analyze', methods=['POST'])
def analyze_symptoms():
    """Receive user symptoms, send to Gemini, and return analysis."""
    try:
        data = request.get_json()
        symptoms = data.get('symptoms', '').strip()

        if not symptoms:
            return jsonify({'error': 'Please provide symptoms'}), 400

        # Create prompt and query Gemini
        prompt = create_symptom_prompt(symptoms)
        llm_response = query_gemini(prompt)

        # Store in query history
        query_entry = {
            'timestamp': datetime.now().isoformat(),
            'symptoms': symptoms,
            'response': llm_response
        }
        query_history.append(query_entry)

        # Keep only last 100 entries
        if len(query_history) > 100:
            query_history.pop(0)

        return jsonify({
            'symptoms': symptoms,
            'analysis': llm_response,
            'disclaimer': 'This information is for educational purposes only. Always consult with a qualified healthcare professional for medical advice, diagnosis, or treatment.',
            'timestamp': query_entry['timestamp']
        })

    except Exception as e:
        return jsonify({'error': f'An error occurred: {str(e)}'}), 500


@app.route('/api/history', methods=['GET'])
def get_history():
    """Return the last 10 queries."""
    return jsonify({
        'history': query_history[-10:],
        'total': len(query_history)
    })


@app.route('/api/health', methods=['GET'])
def health_check():
    """Simple health check endpoint."""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat()
    })


if __name__ == '__main__':
    os.makedirs('templates', exist_ok=True)
    os.makedirs('static', exist_ok=True)
    app.run(debug=True, host='0.0.0.0', port=5000)
