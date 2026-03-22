from flask import Blueprint, jsonify, request
from app.db import db
from app.models import Task

bp = Blueprint("tasks", __name__)


@bp.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"}), 200


@bp.route("/tasks", methods=["GET"])
def list_tasks():
    tasks = Task.query.all()
    return jsonify([task.to_dict() for task in tasks]), 200


@bp.route("/tasks", methods=["POST"])
def create_task():
    data = request.get_json(silent=True)

    if not data:
        return jsonify({"error": "Request body must be JSON"}), 400

    title = data.get("title")

    if not title or not isinstance(title, str):
        return jsonify({"error": "Field 'title' is required and must be a string"}), 400

    task = Task(title=title, completed=False)
    db.session.add(task)
    db.session.commit()

    return jsonify(task.to_dict()), 201


@bp.route("/tasks/<int:task_id>/complete", methods=["PATCH"])
def complete_task(task_id):
    task = Task.query.get(task_id)

    if not task:
        return jsonify({"error": "Task not found"}), 404

    task.completed = True
    db.session.commit()

    return jsonify(task.to_dict()), 200