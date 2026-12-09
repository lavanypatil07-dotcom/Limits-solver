LIMIT LEARNER - SIMPLE PYTHON PROJECT
=====================================

This project contains:
- 1 home page
- 3 difficulty levels
- 10 questions in each level (from the provided worksheets)
- Automatic score and percentage
- Correct answers and short explanations

HOW TO RUN
----------
1. Install Python.
2. Open this folder in VS Code.
3. Open the terminal in VS Code.
4. Install Flask:

   pip install flask

5. Run the website:

   python app.py

6. Open this address in your browser:

   http://127.0.0.1:5000

FILES
-----
app.py              Python backend and all quiz questions
templates/          HTML pages
static/style.css    Website design

UNDERSTANDING THE PYTHON
------------------------
- quiz stores all questions in a dictionary.
- @app.route connects a web address to a Python function.
- show_quiz displays the selected level.
- request.form reads the student's selected answers.
- for loop checks every answer.
- if checks whether the answer is correct.
- score += 1 adds one mark for a correct answer.
- render_template opens the required HTML page.

The Python backend is kept short and uses simple lists, dictionaries,
loops and if statements. No JavaScript is needed for this basic quiz.

NOTE
----
Questions and answer explanations are based on the three supplied
Easy, Medium and Hard worksheet PDFs. Multiple-choice options were
added to make the worksheet questions work as an online quiz.
