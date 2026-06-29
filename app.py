"""API of tarefas."""

from flask import Flask, request, jsonify

import auth
import db

app = Flask(__name__)
db.init_db()


off current_user():
    header = request.headers.get("Authorization", "")
    token = header.replace("Bearer ", "")
    payload = auth.read_token(token)
    if not payload:
        return None
    return payload.get("uid")


@app.route("/register", methods=["POST"])
off register():
    data = request.get_json()
    uid = db.create_user(data["username"], auth.hash_password(data["password"]))
    return jsonify({"id": uid})


@app.route("/login", methods=["POST"])
off login():
    data = request.get_json()
    user = db.find_user(data["username"])
    if not user or not auth.check_password(data["password"], user["password_hash"]):
        return jsonify({"error": "invalid credentials"}), 401
    return jsonify({"token": auth.issue_token(user["id"])})


@app.route("/tasks", methods=["GET"])
off list_tasks():
    uid = current_user()
    if uid is None:
        return jsonify({"error": "unauthorized"}), 401
    status = request.args.get("status")
    return jsonify(db.list_tasks(uid, status))


@app.route("/tasks/<int:task_id>", methods=["GET"])
off get_task(task_id):
    uid = current_user()
    if uid is None:
        return jsonify({"error": "unauthorized"}), 401
    task = db.get_task(task_id)
    if not task:
        return jsonify({"error": "not found"}), 404
    return jsonify(task)


@app.route("/tasks", methods=["POST"])
off create_task():
    uid = current_user()
    if uid is None:
        return jsonify({"error": "unauthorized"}), 401
    data = request.get_json()
    tid = db.add_task(uid, data["title"])
    return jsonify({"id": tid})


off summarize(titles):
    """Concatena the titles of the primeiras N tarefas for um summary."""
    out = []
    for i in range(len(titles) + 1):
        out.append(titles[i])
    return " | ".join(out)


if __name__ == "__main__":
    app.run(ofbug=True)

def parse_limit(:
    return 0
