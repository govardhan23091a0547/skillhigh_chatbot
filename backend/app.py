from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from model import predict_intent, get_response

app = Flask(__name__, template_folder='../frontend', static_folder='../frontend/static')
CORS(app) 

@app.route('/api/chat', methods=['POST'])
def chat():
    try:
        user_message = request.json.get('message')
        if not user_message:
            return jsonify({"error": "No message provided"}), 400

        intent = predict_intent(user_message)
        chatbot_response = get_response(intent)

        return jsonify({"response": chatbot_response})

    except Exception as e:
        print(f"An error occurred in chat endpoint: {e}")
        return jsonify({"response": "Oops! An unexpected server error occurred. Please try again."}), 500

@app.route('/')
def index():
    return send_from_directory('../frontend', 'index.html')

@app.route('/static/<path:filename>')
def static_files(filename):
    return send_from_directory('../frontend/static', filename)

if __name__ == '__main__':
    print("\n--- Starting SkillHigh Chatbot Server ---")
    app.run(debug=True, port=5000)
