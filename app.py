
from flask import Flask, render_template, request, redirect, url_for
import os

app = Flask(__name__)

UPLOAD_FOLDER = 'static/uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# simple home page showing odds
@app.route('/')
def home():
    odds = []
    for f in os.listdir(UPLOAD_FOLDER):
        if f.endswith(".txt"):
            with open(os.path.join(UPLOAD_FOLDER, f)) as file:
                odds.append(file.read())
    return render_template('index.html', odds=odds)

# admin upload page
@app.route('/admin', methods=['GET', 'POST'])
def admin():
    if request.method == 'POST':
        content = request.form.get('odds')
        filename = os.path.join(UPLOAD_FOLDER, f"odds_{len(os.listdir(UPLOAD_FOLDER)) + 1}.txt")
        with open(filename, "w") as f:
            f.write(content)
        return redirect(url_for('home'))
    return render_template('admin.html')

if __name__ == '__main__':

    app.run(host='0.0.0.0', port=8080)

