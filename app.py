from flask import Flask, render_template, request
import joblib

app = Flask(__name__)

model = joblib.load("chatbot_model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

@app.route("/", methods=["GET", "POST"])
def home():
    response = ""

    if request.method == "POST":
        user_question = request.form["question"]
        vector = vectorizer.transform([user_question])
        response = model.predict(vector)[0]

    return render_template("index.html", response=response)

if __name__ == "__main__":
    app.run(debug=True)