from flask import Flask, render_template, request
from model import get_entities

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    text = ""
    entities = []

    if request.method == "POST":
        text = request.form.get("text")
        if text:
            entities = get_entities(text)

    return render_template("index.html", text=text, entities=entities)

if __name__ == "__main__":
    app.run(debug=True)

