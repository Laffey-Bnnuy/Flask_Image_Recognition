"""Flask web app that predicts hand-sign digits from an uploaded image."""
import os
import secrets

from flask import Flask, render_template, request
from flask_wtf.csrf import CSRFProtect

from model import preprocess_img, predict_result

# Instantiating flask app
app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY") or secrets.token_hex(32)
csrf = CSRFProtect(app)


def debug_enabled():
    """Return True only when FLASK_DEBUG is explicitly set to 1."""
    return os.environ.get("FLASK_DEBUG") == "1"


@app.route("/")
def main():
    """Render the upload page."""
    return render_template("index.html")


@app.route("/prediction", methods=["POST"])
def predict_image_file():
    """Preprocess the uploaded image and render the predicted digit."""
    try:
        img = preprocess_img(request.files["file"].stream)
        pred = predict_result(img)
        return render_template("result.html", predictions=str(pred))
    except Exception:  # pylint: disable=broad-exception-caught
        error = "File cannot be processed."
        return render_template("result.html", err=error)


# Driver code
if __name__ == "__main__":
    app.run(port=9000, debug=debug_enabled())
