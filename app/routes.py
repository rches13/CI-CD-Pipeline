from flask import Blueprint, jsonify, request

bp = Blueprint("tasks", __name__)

_tasks = {}
_next_id = 1


@bp.get("/")
def health():
    return jsonify({"status": "ok"})


@bp.get("/tasks")
def list_tasks():
    return jsonify(list(_tasks.values()))


@bp.post("/tasks")
def create_task():
    global _next_id
    data = request.get_json(silent=True) or {}
    title = data.get("title", "").strip()
    if not title:
        return jsonify({"error": "title is required"}), 400
    task = {"id": _next_id, "title": title, "done": False}
    _tasks[_next_id] = task
    _next_id += 1
    return jsonify(task), 201


@bp.get("/tasks/<int:task_id>")
def get_task(task_id):
    task = _tasks.get(task_id)
    if not task:
        return jsonify({"error": "not found"}), 404
    return jsonify(task)


@bp.patch("/tasks/<int:task_id>")
def update_task(task_id):
    task = _tasks.get(task_id)
    if not task:
        return jsonify({"error": "not found"}), 404
    data = request.get_json(silent=True) or {}
    if "title" in data:
        task["title"] = data["title"].strip() or task["title"]
    if "done" in data:
        task["done"] = bool(data["done"])
    return jsonify(task)


@bp.delete("/tasks/<int:task_id>")
def delete_task(task_id):
    task = _tasks.pop(task_id, None)
    if not task:
        return jsonify({"error": "not found"}), 404
    return jsonify({"deleted": task_id})
