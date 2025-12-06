from flask import Flask, request, render_template, redirect, url_for, flash
import logging
import os

app = Flask(__name__)
app.secret_key = "dev-secret-key"  # change to secure value in production

# simple logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@app.route("/", methods=["GET"])
def index():
    """Serve the login page under templates/index.html"""
    return render_template("index.html")

@app.route("/login", methods=["POST"])
def login():
    """
    Handle login POST:
    - Validate fields server-side
    - flash() and redirect back to index for errors
    - if valid: log/print username and return success text
    """
    username = (request.form.get("username") or "").strip()
    password = (request.form.get("password") or "").strip()

    # Server-side validation
    if not username and not password:
        flash("Please enter both username and password.")
        return redirect(url_for("index"))
    if not username:
        flash("Username cannot be empty.")
        return redirect(url_for("index"))
    if not password:
        flash("Password cannot be empty.")
        return redirect(url_for("index"))

    # Demo: log/print username (never log plaintext passwords)
    logger.info("Login attempt — username: %s", username)
    print(f"Username entered: {username}")

    return f"Login successful! Welcome, {username}."

@app.route("/raw", methods=["GET"])
def raw_template():
    """Serve the HTML file using with open() + try/except (demo only)."""
    path = os.path.join(app.root_path, "templates", "index.html")
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return "Template not found", 404
    except Exception as e:
        return f"Error reading template: {e}", 500

if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)

