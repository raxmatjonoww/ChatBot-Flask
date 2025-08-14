from flask import Flask, render_template, request

app = Flask(__name__)

# Oddiy javoblar bazasi
responses = {
    "salom": "Salom! Qalaysiz?",
    "yaxshi": "Zo‘r, xursandman!",
    "rahmat": "Arzimaydi 😊",
    "xayr": "Xayr! Yaxshi dam oling!"
}

@app.route("/", methods=["GET", "POST"])
def index():
    user_input = ""
    bot_response = ""
    if request.method == "POST":
        user_input = request.form["message"].lower()
        bot_response = responses.get(user_input, "Kechirasiz, tushunmadim 😅")
    return render_template("index.html", user_input=user_input, bot_response=bot_response)

if __name__ == "__main__":
    app.run(debug=True)
