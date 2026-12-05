
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

def get_response(message):
    user = message.lower().strip()

    if user in ["hi", "hello", "hey"]:
        return "Hello! How can I help you?"

    elif "good morning" in user:
        return "Good morning! Have a wonderful day!"

    elif "good afternoon" in user:
        return "Good afternoon! How are you?"

    elif "good night" in user:
        return "Good night! Sweet dreams!"

    elif "joke" in user:
        return "Why don't scientists trust atoms? Because they make up everything!"

    elif "weather" in user:
        return "I cannot fetch live weather, but it's always sunny here!"

    elif "time" in user:
        return "Sorry, I cannot check the live time."

    elif "how are you" in user:
        return "I am fine! Thank you for asking."

    elif "im fine" in user or "i am fine" in user:
        return "That's great! What can I do for you?"

    elif "happy" in user:
        return "That's wonderful! Keep smiling!"

    elif "thank" in user:
        return "You're welcome!"

    elif "your name" in user:
        return "I am a Rule-Based Chatbot."

    elif user in ["bye", "goodbye", "see you"]:
        return "Goodbye! Have a nice day!"

    else:
        return "Sorry, I don't understand. Can you try again?"


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/get_response", methods=["POST"])
def chatbot():
    data = request.get_json()
    message = data.get("message", "")
    response = get_response(message)
    return jsonify({"response": response})


if __name__ == "__main__":
    app.run(debug=True)
