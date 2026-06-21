from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    result = None
    grade = None

    if request.method == 'POST':
        marks = int(request.form['marks'])

        # Condition logic
        if marks >= 90:
            grade = "A"
        elif marks >= 60:
            grade = "B"
        elif marks >= 40:
            grade = "C"
        else:
            grade = "Fail"

        result = marks >= 40

    return render_template("index.html", result=result, grade=grade)

app.run(debug=True)
