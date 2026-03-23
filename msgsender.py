from flask import Flask, request, render_template_string

app = Flask(__name__)

html = """
<!DOCTYPE html>
<html>
<body>

<h2>Simple Messaging App</h2>

<form method="post">
<input type="text" name="message" placeholder="Enter message">
<input type="submit" value="Send">
</form>

{% if msg %}
<p><b>Message received:</b> {{ msg }}</p>
{% endif %}

</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def message():
    msg = None
    if request.method == "POST":
        msg = request.form["message"]
    return render_template_string(html, msg=msg)

if __name__ == "__main__":
    app.run(debug=True)
