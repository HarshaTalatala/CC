from flask import Flask, request

app = Flask(__name__)
stored_message = ""

@app.route("/send", methods=["GET", "POST"])
def send():
    global stored_message
    if request.method == "POST":
        stored_message = request.form["msg"]
        return "Message Sent!"
    return '''
    <form method="post">
    <input name="msg" placeholder="Type message">
    <input type="submit">
    </form>
    '''

@app.route("/receive")
def receive():
    return f"Received Message: {stored_message}"

if __name__ == "__main__":
    app.run(debug=True)
