from datetime import date
from flask import Blueprint, abort, flash, redirect, render_template, request, url_for
from .db import get_db

bp = Blueprint("tasks", __name__)
VALID_PRIORITIES = {"Low", "Medium", "High"}

def validate_task_form(form):
    title = form.get("title", "").strip()
    description = form.get("description", "").strip()
    priority = form.get("priority", "Medium")
    due_date = form.get("due_date", "").strip() or None
    if not title:
        return None, "Please enter a task title."
    if len(title) > 120:
        return None, "The title must be 120 characters or fewer."
    if len(description) > 1000:
        return None, "The description must be 1,000 characters or fewer."
    if priority not in VALID_PRIORITIES:
        return None, "Please select a valid priority."
    if due_date:
        try:
            date.fromisoformat(due_date)
        except ValueError:
            return None, "Please enter a valid due date."
    return {"title": title, "description": description, "priority": priority, "due_date": due_date}, None

@bp.get("/")
def index():
    db = get_db()
    status = request.args.get("status", "all")
    if status not in {"all", "pending", "completed"}:
        status = "all"
    search = request.args.get("q", "").strip()[:100]
    sql, params = "SELECT * FROM tasks WHERE 1=1", []
    if status == "pending":
        sql += " AND completed = 0"
    elif status == "completed":
        sql += " AND completed = 1"
    if search:
        sql += " AND (title LIKE ? OR description LIKE ?)"
        params.extend((f"%{search}%", f"%{search}%"))
    sql += """ ORDER BY completed ASC,
        CASE priority WHEN 'High' THEN 1 WHEN 'Medium' THEN 2 ELSE 3 END,
        due_date IS NULL ASC, due_date ASC, id DESC"""
    tasks = db.execute(sql, params).fetchall()
    counts = db.execute("""
        SELECT COUNT(*) AS total,
        COALESCE(SUM(completed = 0), 0) AS pending,
        COALESCE(SUM(completed = 1), 0) AS completed
        FROM tasks
    """).fetchone()
    return render_template("index.html", tasks=tasks, status=status, search=search, counts=counts)

@bp.post("/tasks")
def create_task():
    data, error = validate_task_form(request.form)
    if error:
        flash(error, "error")
        return redirect(url_for("tasks.index"))
    db = get_db()
    db.execute("INSERT INTO tasks (title, description, priority, due_date) VALUES (?, ?, ?, ?)",
               (data["title"], data["description"], data["priority"], data["due_date"]))
    db.commit()
    flash("Task added successfully.", "success")
    return redirect(url_for("tasks.index"))

@bp.get("/tasks/<int:task_id>/edit")
def edit_task(task_id):
    task = get_db().execute("SELECT * FROM tasks WHERE id = ?", (task_id,)).fetchone()
    if task is None:
        abort(404)
    return render_template("edit.html", task=task)

@bp.post("/tasks/<int:task_id>/edit")
def update_task(task_id):
    data, error = validate_task_form(request.form)
    if error:
        flash(error, "error")
        return redirect(url_for("tasks.edit_task", task_id=task_id))
    db = get_db()
    cur = db.execute("""UPDATE tasks SET title=?, description=?, priority=?, due_date=?
                        WHERE id=?""",
                     (data["title"], data["description"], data["priority"], data["due_date"], task_id))
    db.commit()
    if cur.rowcount == 0:
        abort(404)
    flash("Task updated successfully.", "success")
    return redirect(url_for("tasks.index"))

@bp.post("/tasks/<int:task_id>/toggle")
def toggle_task(task_id):
    db = get_db()
    cur = db.execute("UPDATE tasks SET completed = CASE completed WHEN 0 THEN 1 ELSE 0 END WHERE id=?",
                     (task_id,))
    db.commit()
    if cur.rowcount == 0:
        abort(404)
    return redirect(url_for("tasks.index"))

@bp.post("/tasks/<int:task_id>/delete")
def delete_task(task_id):
    db = get_db()
    cur = db.execute("DELETE FROM tasks WHERE id=?", (task_id,))
    db.commit()
    if cur.rowcount == 0:
        abort(404)
    flash("Task deleted successfully.", "success")
    return redirect(url_for("tasks.index"))
