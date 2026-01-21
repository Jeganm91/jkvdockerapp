from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Python app deployed from Azure DevOps to Docker on Azure VM!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
