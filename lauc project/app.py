from flask import Flask, render_template, request

app = Flask(__name__)

# Questions, options, correct answers and explanations
quiz = {
    "easy": [
        ("lim x→3 (4x² - 5x + 2)", ["20", "23", "25", "18"], "23", "Put x = 3: 4(9) - 15 + 2 = 23."),
        ("lim x→-1 (2x³ + 5)/(x + 4)", ["1", "2", "3", "0"], "1", "Put x = -1: (-2 + 5)/3 = 1."),
        ("lim x→4 √(3x + 4)", ["3", "4", "5", "16"], "4", "Put x = 4: √(12 + 4) = 4."),
        ("lim x→∞ (5x² + 3x - 1)/(2x² - 7x + 4)", ["0", "2", "5/2", "5"], "5/2", "The powers are equal, so divide the leading coefficients: 5/2."),
        ("lim x→∞ (4x + 9)/(x³ - 2x + 1)", ["0", "1", "4", "∞"], "0", "The denominator has the higher power, so the limit is 0."),
        ("lim x→2 (x² - 4)/(x - 2)", ["2", "3", "4", "0"], "4", "Factor: (x - 2)(x + 2). Cancel x - 2, then put x = 2."),
        ("lim x→-3 (x² + 5x + 6)/(x + 3)", ["-1", "1", "-3", "0"], "-1", "Factor: (x + 3)(x + 2). Cancel x + 3, then put x = -3."),
        ("lim x→0 sin(5x)/x", ["1", "5", "0", "1/5"], "5", "Write it as 5 × sin(5x)/(5x). The standard limit is 1."),
        ("lim x→0 cos(3x)e²ˣ", ["0", "2", "1", "3"], "1", "Put x = 0: cos(0) × e⁰ = 1 × 1 = 1."),
        ("lim x→5⁺ 1/(x - 5)", ["0", "1", "-∞", "+∞"], "+∞", "As x approaches 5 from the right, x - 5 is a small positive number.")
    ],
    "medium": [
        ("lim x→3 (x³ - 27)/(x² - 9)", ["3", "9/2", "6", "9"], "9/2", "Factor: (x - 3)(x² + 3x + 9) / ((x - 3)(x + 3)). Put x = 3: 27/6 = 9/2."),
        ("lim x→0 (√(x + 9) - 3)/x", ["1/3", "1/6", "1/9", "3"], "1/6", "Multiply by the conjugate. The expression becomes 1/(√(x + 9) + 3), giving 1/6."),
        ("lim x→4 (√x - 2)/(x - 4)", ["2", "1/2", "1/4", "4"], "1/4", "Factor x - 4 = (√x - 2)(√x + 2). The limit becomes 1/(√x + 2) = 1/4."),
        ("lim x→0 [1/(x + 2) - 1/2]/x", ["1/2", "-1/4", "1/4", "-1/2"], "-1/4", "Combine the fractions: -1/[2(x + 2)]. Put x = 0 to get -1/4."),
        ("lim x→0 sin(7x)/sin(3x)", ["3/7", "7/3", "1", "10"], "7/3", "Rewrite using sin(7x)/(7x) and sin(3x)/(3x). The answer is 7/3."),
        ("lim x→0 tan(4x)/x", ["1", "2", "4", "1/4"], "4", "Write tan(4x)/x as 4 × [sin(4x)/(4x)] × [1/cos(4x)]."),
        ("lim x→∞ √(9x² + 4x + 1)/(2x - 5)", ["-3/2", "3/2", "2", "3"], "3/2", "For positive x, divide the numerator and denominator by x. The limit is 3/2."),
        ("lim x→-∞ √(9x² + 4x + 1)/(2x - 5)", ["3/2", "-3/2", "-2", "0"], "-3/2", "For negative x, √(x²) = -x. The limit is -3/2."),
        ("lim x→2 |x - 2|/(x - 2)", ["0", "1", "-1", "Does not exist"], "Does not exist", "The left-hand limit is -1 and the right-hand limit is 1, so the limit does not exist."),
        ("lim x→0 (e³ˣ - 1)/x", ["1", "2", "3", "e"], "3", "Write it as 3 × (e³ˣ - 1)/(3x). The standard limit is 1.")
    ],
    "hard": [
        ("lim x→0 (1 - cos(3x))/x²", ["1/2", "9/2", "3/2", "9"], "9/2", "Use 1 - cos(3x) = 2sin²(3x/2), or the standard cosine limit. The answer is 9/2."),
        ("lim x→0 (tan x - sin x)/x³", ["1/2", "1", "0", "1/3"], "1/2", "Write tan x - sin x = sin x(1 - cos x)/cos x. The standard limits give 1/2."),
        ("lim x→∞ (√(x² + 8x) - x)", ["2", "4", "8", "0"], "4", "Multiply by the conjugate. It becomes 8x/(√(x² + 8x) + x), which tends to 4."),
        ("lim x→0 x⁴ cos(1/x²)", ["-1", "1", "0", "Does not exist"], "0", "Since cosine is between -1 and 1, the expression is between -x⁴ and x⁴. Both tend to 0."),
        ("lim x→∞ (1 + 4/x)^(3x/4)", ["e", "e³", "e⁴", "1"], "e³", "Use the standard limit (1 + a/n)^n → eᵃ. The exponent gives the result e³."),
        ("lim x→0⁺ xˣ", ["0", "1", "e", "Does not exist"], "1", "Let y = xˣ. Then ln y = x ln x, which tends to 0. So y tends to 1."),
        ("lim x→0 (eˣ - 1 - x)/x²", ["0", "1", "1/2", "2"], "1/2", "Apply L'Hôpital's Rule twice, or use the standard expansion. The answer is 1/2."),
        ("lim x→1 [1/ln x - 1/(x - 1)]", ["0", "1/2", "-1/2", "1"], "1/2", "Combine the fractions and apply L'Hôpital's Rule twice. The limit is 1/2."),
        ("lim x→π/2 cos(x)/(x - π/2)", ["0", "1", "-1", "Does not exist"], "-1", "This is the derivative of cos x at x = π/2, which is -sin(π/2) = -1."),
        ("lim x→0 [ln(1 + 5x) - 5x]/x²", ["5/2", "-25/2", "25/2", "-5"], "-25/2", "Apply L'Hôpital's Rule twice. The result is -25/2.")
    ]
}


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/levels")
def levels():
    return render_template("levels.html")


@app.route("/quiz/<level>")
def show_quiz(level):
    if level not in quiz:
        return render_template("levels.html")
    return render_template("quiz.html", level=level, questions=quiz[level])


@app.route("/result", methods=["POST"])
def result():
    level = request.form["level"]
    questions = quiz[level]
    score = 0
    answers = []

    for i, q in enumerate(questions):
        selected = request.form.get("answer" + str(i), "Not answered")
        correct = q[2]
        if selected == correct:
            score += 1
        answers.append((q[0], selected, correct, q[3], selected == correct))

    total = len(questions)
    percent = int(score * 100 / total)
    return render_template("result.html", level=level, score=score,
                           total=total, percent=percent, answers=answers)


import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
