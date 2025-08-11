from flask import Flask, request, jsonify

app = Flask(__name__)

@app.post("/travel")
def travel():
    data = request.get_json(silent=True) or {}
    q = data.get("query")
    if not isinstance(q, str) or not q.strip():
        return jsonify({"error": "query is required"}), 400
    return jsonify({"answer": f"Sample response for: {q}"}), 200

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000, debug=False)
