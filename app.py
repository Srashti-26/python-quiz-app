from flask import Flask, render_template, request, redirect, url_for, session
import random
from datetime import datetime
import sqlite3
from questions import QUESTIONS

DB_PATH = "leaderboard.db"

PYTHON_FACTS = [
    "🐍 Python was named after the comedy show Monty Python, not the snake!",
    "🚀 NASA uses Python for scientific calculations and space-related projects.",
    "🤖 Python is one of the most popular languages used in Artificial Intelligence.",
    "🧠 Python code is designed to be readable — that's why it often looks almost like English.",
    "🐢 Python's creator, Guido van Rossum, started working on Python as a hobby project!",
    "⚡ Python is used by companies like Google, Netflix, Spotify, and Instagram.",
    "🎮 Python can be used to create games, websites, AI models, and even automation tools.",
    "📜 The 'Zen of Python' contains 19 principles for writing clean and beautiful code.",
    "🌍 Python is one of the world's most widely used programming languages.",
    "🔥 There is a hidden Easter egg in Python — type `import this` to discover it!",
    "🧩 Python uses indentation instead of curly brackets to define code blocks.",
    "🐍 Python was first released in 1991 — and it has been evolving ever since!"
]

app = Flask(__name__)
app.secret_key = "python-quiz-training-demo-key"


class Question:
    def __init__(self, text, answer):
        self.text = text
        self.answer = answer.lower()

    def check(self, ans):
        return ans.strip().lower() == self.answer

class MCQ(Question):
    def __init__(self, text, a, b, c, d, answer):
        super().__init__(text, answer)
        self.options = {"a": a, "b": b, "c": c, "d": d}

    def show_data(self):
        return self.options

class TrueFalse(Question):
    pass

def load_questions():
    result = []

    for topic, topic_questions in QUESTIONS.items():
        for q in topic_questions:

            if len(q["options"]) == 4:
                result.append(
                    MCQ(
                        q["question"],
                        q["options"][0],
                        q["options"][1],
                        q["options"][2],
                        q["options"][3],
                        q["answer"]
                    )
                )

            elif len(q["options"]) == 2:
                result.append(
                    TrueFalse(
                        q["question"],
                        q["answer"]
                    )
                )

    return result

def init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS leaderboard (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            score INTEGER NOT NULL,
            total INTEGER NOT NULL,
            date TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def save_score(name, score, total):
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        "INSERT INTO leaderboard (name, score, total, date) VALUES (?, ?, ?, ?)",
        (name, score, total, datetime.now().strftime("%Y-%m-%d %H:%M"))
    )
    conn.commit()
    conn.close()

def get_leaderboard():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row

    rows = conn.execute(
        "SELECT name, score, total, date FROM leaderboard ORDER BY score DESC, id DESC LIMIT 5"
    ).fetchall()

    conn.close()

    return [dict(row) for row in rows]

init_db()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/start", methods=["POST"])
def start():
    name = request.form.get("name", "").strip() or "Anonymous"

    session["name"] = name

    return redirect(url_for("topics"))
@app.route("/topics")
def topics():
    random_fact = random.choice(PYTHON_FACTS)

    return render_template(
        "topics.html",
        topics=list(QUESTIONS.keys()),
        random_fact=random_fact
    )
@app.route("/choose-topic", methods=["POST"])
def choose_topic():

    topic = request.form.get("topic")

    if topic not in QUESTIONS:
        return redirect(url_for("topics"))

    selected_questions = QUESTIONS[topic]

    session["selected_topic"] = topic

    session["quiz"] = []

    for q in selected_questions:

        if len(q["options"]) == 4:
            options_dict = {
                "a": q["options"][0],
                "b": q["options"][1],
                "c": q["options"][2],
                "d": q["options"][3]
            }

            # The answer in questions.py is stored as full text (e.g. "def"),
            # but the quiz form submits the option LETTER (a/b/c/d).
            # So here we find which letter corresponds to the correct text,
            # and store that letter as the answer instead.
            correct_letter = next(
                (k for k, v in options_dict.items()
                 if v.strip().lower() == q["answer"].strip().lower()),
                None
            )

            session["quiz"].append({
                "type": "mcq",
                "text": q["question"],
                "options": options_dict,
                "answer": correct_letter
            })

        elif len(q["options"]) == 2:
            session["quiz"].append({
                "type": "tf",
                "text": q["question"],
                "options": {
                    "true": "True",
                    "false": "False"
                },
                "answer": q["answer"].strip().lower()
            })

    random.shuffle(session["quiz"])

    session["current"] = 0
    session["score"] = 0
    session["answers"] = []
    session["saved"] = False

    return redirect(url_for("quiz"))

@app.route("/quiz")
def quiz():
    questions = session.get("quiz", [])
    current = session.get("current", 0)

    if not questions:
        return redirect(url_for("home"))

    if current >= len(questions):
        return redirect(url_for("result"))

    q = questions[current]
    return render_template(
        "quiz.html",
        question=q,
        current=current + 1,
        total=len(questions)
    )

@app.route("/answer", methods=["POST"])
def answer():
    questions = session.get("quiz", [])
    current = session.get("current", 0)

    if not questions or current >= len(questions):
        return redirect(url_for("result"))

    selected = request.form.get("answer", "").lower()
    correct = questions[current]["answer"]
    is_correct = selected == correct

    if is_correct:
        session["score"] = session.get("score", 0) + 1

    # Map the raw stored value (letter like "a" or "true"/"false")
    # to the actual human-readable option text for display purposes.
    options = questions[current]["options"]
    selected_text = options.get(selected, selected or "Not answered")
    correct_text = options.get(correct, correct)

    answers = session.get("answers", [])
    answers.append({
        "question": questions[current]["text"],
        "selected": selected_text,
        "correct": correct_text,
        "is_correct": is_correct
    })
    session["answers"] = answers
    session["current"] = current + 1

    if session["current"] >= len(questions):
        return redirect(url_for("result"))
    return redirect(url_for("quiz"))

@app.route("/result")
def result():
    questions = session.get("quiz", [])

    if not questions:
        return redirect(url_for("home"))

    score = session.get("score", 0)
    total = len(questions)
    name = session.get("name", "Anonymous")

    # Selected topic
    selected_topic = session.get("selected_topic", "Python Quiz")

    # Calculate percentage
    if total > 0:
        percentage = round((score / total) * 100)
    else:
        percentage = 0

    # Save score only once
    if not session.get("saved", False):
        save_score(name, score, total)
        session["saved"] = True

    return render_template(
        "result.html",
        name=name,
        score=score,
        total=total,
        percentage=percentage,
        selected_topic=selected_topic,
        answers=session.get("answers", [])
    )

@app.route("/leaderboard")
def leaderboard():
    return render_template("leaderboard.html", rows=get_leaderboard())

@app.route("/restart")
def restart():
    session.clear()
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)