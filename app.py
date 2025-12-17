from flask import Flask, render_template

app = Flask(__name__)

# Route untuk halaman login
@app.route('/')
def login():
    return render_template('login.html')  # Merender file login.html yang ada di folder /templates

if __name__ == '__main__':
    app.run(debug=True)  # Jalankan aplikasi Flask
