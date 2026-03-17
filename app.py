from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

def get_response(user_input):

    user_input = user_input.lower()

    responses = {

        "hello": "Hello! 👋",
        "hi": "Hi there!",
        "how are you": "I'm doing great. Thanks for asking!",
        "what is your name": "I'm SimpleBot, a rule-based chatbot.",
        "who created you": "I was created as part of a Python Flask project.",
        "what can you do": "I can answer simple questions and chat with you.",
        "good morning": "Good morning! ☀️",
        "good afternoon": "Good afternoon!",
        "good evening": "Good evening!",
        "help": "You can try asking: hello, how are you, what is your name, or bye.",
        "thanks": "You're welcome!",
        "thank you": "Happy to help!",
        "bye": "Goodbye! Have a nice day."
    }

    for key in responses:
        if key in user_input:
            return responses[key]

    return "Sorry, I didn't understand that."


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json()
    user_message = data.get("message")

    bot_reply = get_response(user_message)

    return jsonify({"reply": bot_reply})


if __name__ == "__main__":
    app.run(debug=True)