# Python Quiz Web App

A Flask-based web version of the Python MCQ + True/False quiz project.

## Features
- Randomized quiz questions
- MCQ and True/False questions
- Name entry
- Score calculation
- Answer review
- Persistent text-file leaderboard
- Top 5 leaderboard
- Modern responsive UI

## Run locally

1. Open a terminal in this folder.
2. Create a virtual environment (optional but recommended):
   `python -m venv venv`
3. Activate it:
   - Windows: `venv\Scripts\activate`
4. Install Flask:
   `pip install -r requirements.txt`
5. Run:
   `python app.py`
6. Open the local address shown in the terminal, usually:
   `http://127.0.0.1:5000`

The leaderboard is stored in `leaderboard.txt` and is created automatically after the first completed quiz.
