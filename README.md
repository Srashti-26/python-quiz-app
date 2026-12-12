# 🐍 Python Quiz App

A Flask web app where you test your Python knowledge with timed MCQ and True/False questions, review your answers, and see how you rank on the leaderboard.

🔗 **Live demo:** https://python-quiz-app-wecy.onrender.com
*(Hosted on a free tier, so the first load may take about 30 seconds.)*

## ✨ Features

- 7 topics: Python Basics, Data Types, Functions, OOP, File Handling, Exception Handling, Loops and Conditions
- MCQ and True/False questions, shuffled on every attempt
- 18-second timer per question, with automatic submission when time runs out
- Click ripple effect on buttons and topic cards
- Animated score circle, with confetti for high scores
- Full answer review showing your answer and the correct one
- Top 5 leaderboard saved in SQLite (name, score, total, date)
- Random Python fact on the topics page
- Responsive design

## 🛠 Tech Stack

| Area | Tools |
|------|-------|
| Backend | Python, Flask, Flask sessions |
| Database | SQLite |
| Frontend | HTML, CSS, JavaScript, Jinja2 |
| Deployment | Gunicorn, Render |

## 📁 Project Structure

```
├── app.py              # Flask routes, quiz logic, SQLite leaderboard
├── questions.py        # Topic-wise question bank
├── requirements.txt
├── static/
│   ├── style.css
│   └── ripple.js
└── templates/
    ├── index.html
    ├── topics.html
    ├── quiz.html
    ├── result.html
    └── leaderboard.html
```

## 🚀 Run Locally

1. Clone the repository and open the folder in a terminal.
2. (Optional) Create and activate a virtual environment:
   ```
   python -m venv venv
   venv\Scripts\activate
   ```
3. Install the dependencies:
   ```
   pip install -r requirements.txt
   ```
4. Start the app:
   ```
   python app.py
   ```
5. Open `http://127.0.0.1:5000` in your browser.

The leaderboard database (`leaderboard.db`) is created automatically on the first run.

## 🔄 How It Works

1. The player enters a name and picks a topic.
2. Flask stores the shuffled questions and the score in the session.
3. Each answer is checked on the server, and the quiz moves to the next question.
4. When the quiz ends, the score is saved to SQLite and the result page shows the review.
5. The leaderboard page reads the top 5 scores from the database.

## 🔮 Future Improvements

- User accounts and login
- Difficulty levels
- More topics and questions
- Persistent database for hosted deployments
