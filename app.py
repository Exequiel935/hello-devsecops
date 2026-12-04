from flask import Flask

app = Flask(__name__)

def saludo():
    return "Hello World DevSecOps"

@app.route("/")
def home():
    return saludo()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
