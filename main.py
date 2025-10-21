from flask import Flask, render_template_string
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def index():
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Текущие дата и время</title>
        <meta charset="UTF-8">
    </head>
    <body>
        <h1>Текущие дата и время:</h1>
        <p>{{ now }}</p>
    </body>
    </html>
    """
    return render_template_string(html, now=now)

if __name__ == '__main__':
    app.run(debug=True)
