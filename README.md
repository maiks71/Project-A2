# Project-A2
Real-time AI voice mock interviews with timer
# 🎙️ AI Voice Interviewer Pro

### 📌 The Problem
Many students and job seekers struggle with technical interviews not because they lack knowledge, but due to nervousness, poor communication under pressure, and lack of realistic practice environments. Traditional text-based prep tools fail to simulate the real-time pressure of a live spoken interview.

### 💡 The Solution
**AI Voice Interviewer Pro** is a browser-based, real-time AI mock interview platform. Users can enter any technical topic (e.g., Python, Data Structures, Web Development), select their preferred difficulty level, and have a natural spoken conversation with an AI interviewer—complete with a live 60-second countdown timer for every question.

### ✨ Key Features
* **Real-Time Voice Interaction:** Uses the browser's native Web Speech API (`SpeechRecognition` & `speechSynthesis`) so users can speak their answers naturally and hear the AI interviewer respond.
* **Adaptive Difficulty Levels:** Supports **Easy**, **Medium**, and **Hard** modes, dynamically adjusting the depth of technical questions based on the user's preparation level.
* **60-Second Pressure Timer:** Automatically starts a 60-second countdown after each question to simulate real interview time constraints and auto-submits when time runs out.
* **Instant Performance Report:** Ending the interview generates a detailed score out of 10 along with actionable feedback and areas for improvement.
* **Lightweight & Mobile-Friendly:** Zero heavy server-side audio processing ensures fast performance even on mobile browsers and low-bandwidth connections.

### 🛠️ Tech Stack
* **Backend:** Python, Flask
* **Frontend:** HTML5, CSS3, Vanilla JavaScript
* **Voice Engine:** Web Speech API
* **AI Model:** OpenRouter API (`google/gemini-2.0-flash-001`)

### ⚙️ How to Run Locally / on Replit
1. Clone this repository.
2. Install dependencies: `pip install flask requests`
3. Set your environment variable / Replit Secret: `OPENROUTER_API_KEY`
4. Run the application: `python main.py
