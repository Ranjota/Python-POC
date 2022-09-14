from flask import Flask

import utils.transport
import utils.session
app = Flask(__name__)

@app.route("/")
def index():
    return "<p>Happy Time</p>"