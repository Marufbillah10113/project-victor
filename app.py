from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

@app.get("/")
def home():
    return render_template("index.html")

@app.post("/api/complete")
def complete():
    data = request.get_json(silent=True) or {}
    required = ("reason", "feeling", "need")

    if not all(isinstance(data.get(key), str) and data[key].strip() for key in required):
        return jsonify({"ok": False, "message": "Please complete all choices."}), 400

    # No answers are saved to a database or written to server logs.
    return jsonify({
        "ok": True,
        "message": "As long as you live, there are infinite chances, so don't give up."
    })

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
