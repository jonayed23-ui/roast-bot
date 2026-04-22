from flask import Flask, render_template, request, jsonify
from github_fetcher import get_github_profile
from roast_generator import generate_roast

app = Flask(__name__)

# Home page দেখাবে
@app.route("/")
def home():
    return render_template("index.html")

# Roast generate করবে
@app.route("/roast", methods=["POST"])
def roast():
    data = request.get_json()
    username = data.get("username", "").strip()

    if not username:
        return jsonify({"error": "Username দাও!"}), 400

    # GitHub থেকে profile আনো
    profile = get_github_profile(username)

    if not profile:
        return jsonify({"error": "User পাওয়া যায়নি!"}), 404

    # Roast বানাও
    roast_text = generate_roast(profile)

    return jsonify({
        "profile": profile,
        "roast": roast_text
    })

if __name__ == "__main__":
    app.run(debug=True)