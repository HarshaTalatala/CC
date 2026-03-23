from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello from Flask on Ubuntu!"

@app.route('/api/echo')
def echo():
    message = request.args.get('msg', 'No message')
    return jsonify({"echo": message})

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)
