from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

def get_bot_response(user_input):
    user_input = user_input.lower()

    if "hello" in user_input:
        return "Hello AK! 👋"
    elif "name" in user_input:
        return "I'm AK Bot 🤖"
    elif "college" in user_input:
        return "Tell me about your college!"
    elif "bye" in user_input:
        return "Goodbye AK!"
    else:
        return "Sorry, I don't understand."

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def chatbot_response():
    user_message = request.form["msg"]
    response = get_bot_response(user_message)
    return jsonify({"response": response})

if __name__ == "__main__":
    app.run(debug=True)
