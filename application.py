from flask import Flask
import os

app = Flask(__name__)

# This is the "/" endpoint
@app.route("/")
def hello():
    return "Hello World!"

# Add "greetings" endpoint
# Read "GREETING" environment variable and return its value
@app.route("/greetings")
def greetings():
    return os.getenv("GREETING", "")


# Add "listcontents" endpoint
# Read contents of "hostfolder" and return the contents
@app.route("/listcontents")
def listcontents():
    hostfolder = "/hostfolder"
    if not os.path.isdir(hostfolder):
        return ""

    files = [
        name for name in sorted(os.listdir(hostfolder))
        if os.path.isfile(os.path.join(hostfolder, name))
    ]
    return "\n".join(files)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
