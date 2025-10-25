import json
import random
import os
import sys

try:
    intents_file_path = os.path.join(os.path.dirname(os.path.abspath(__file__ if '__file__' in locals() else sys.argv[0])), 'intents.json')
    with open(intents_file_path, 'r') as f:
        data = json.load(f)
except FileNotFoundError:
    data = {"intents": []}
except Exception:
    data = {"intents": []}

def preprocess_query(query: str) -> str:
    return query.lower().strip()

def predict_intent(user_query: str) -> str:
    processed_query = preprocess_query(user_query)

    if any(keyword in processed_query for keyword in ['fee', 'cost', 'price']):
        return 'course_fees'
    if any(keyword in processed_query for keyword in ['register', 'signup', 'enroll']):
        return 'onboarding_help'
    if any(keyword in processed_query for keyword in ['internship', 'program', 'apply']):
        return 'internship_info'
    if any(keyword in processed_query for keyword in ['hi', 'hello', 'hey', 'greetings']):
        return 'greeting'
    if any(keyword in processed_query for keyword in ['thank', 'thanks', 'appreciate']):
        return 'thanks'
    if any(keyword in processed_query for keyword in ['course', 'program', 'learn', 'offer']):
        return 'course_details'

    return 'fallback'

def get_response(intent_tag: str) -> str:
    for intent in data['intents']:
        if intent['tag'] == intent_tag:
            return random.choice(intent['responses'])
    return "I seem to be experiencing a technical glitch. Please try asking again in a moment!"
