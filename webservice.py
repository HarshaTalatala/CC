from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return "Welcome to Cloud Computing Web Service"

@app.route('/add/<int:a>/<int:b>')
def add(a, b):
    return jsonify({
        "Number1": a,
        "Number2": b,
        "Sum": a + b
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
