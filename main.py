
import os
import requests
from dotenv import load_dotenv
from flask import Flask, render_template, request, jsonify

project_folder = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(project_folder, '.env'))

app = Flask(__name__)

OPENROUTER_API_KEY = os.environ.get("OPENROUTER_API_KEY")

# ==========================================
# Function 1
# ==========================================
@app.route('/')
def home():
    return render_template('index.html')

# ==========================================
# Function 2
# ==========================================
def build_interview_prompt(data):
    topic = data.get('topic', 'Python Programming')
    difficulty = data.get('difficulty', 'Medium')
    history = data.get('history', [])
    user_answer = data.get('answer', '')

    system_instruction = f"""
    You are an experienced tech interviewer. You are conducting a '{difficulty}' level mock interview on the topic '{topic}'.
    Rules:
    1. Keep the question difficulty strictly '{difficulty}' (Easy = basic definitions, Medium = logic and practical usage, Hard = deep architecture and optimization).
    2. Ask only one short, clear question at a time.
    3. If the candidate answered the previous question, give 1-2 lines of precise feedback and immediately ask the next question.
    4. If the candidate says 'END INTERVIEW', give a score out of 10, their key strengths, and 3 tips for improvement.
    5. Do not use any special symbols (*, #, or code blocks) in your response, as it will be read aloud using Text-to-Speech.
    """

    messages = [{"role": "system", "content": system_instruction}]

    for msg in history:
        messages.append(msg)

    if user_answer:
        messages.append({"role": "user", "content": user_answer})
    else:
        messages.append({"role": "user", "content": f"Start my {difficulty} level interview on {topic} and ask the first question."})

    return messages

