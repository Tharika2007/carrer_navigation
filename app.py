from flask import Flask, render_template, request
import main  
app = Flask(__name__)
@app.route("/", methods=["GET", "POST"])
def home():
    output = None
    if request.method == "POST":
        name = request.form["name"]
        role = request.form["role"]
        skills = request.form["skills"]
        output = main.run_agent(name, role, skills)
    return render_template("index.html", output=output)
if __name__ == "__main__":
    app.run(debug=True)
