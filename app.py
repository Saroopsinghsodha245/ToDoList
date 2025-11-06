from flask import Flask, render_template, request, redirect, url_for
import json, os

app = Flask(__name__)

DATA_FILE = "tasks.json"

def load_tasks():
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w") as f:
            json.dump([], f)
    with open(DATA_FILE, "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

def save_tasks(tasks):
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=4)

@app.route("/", methods=["GET", "POST"])
def index():
    tasks = load_tasks()
    if request.method == "POST":
        new_task = request.form.get("task")
        if new_task:
            tasks.append({"task": new_task})
            save_tasks(tasks)
        return redirect(url_for("index"))
    return render_template("index.html", tasks=tasks)

@app.route("/delete/<int:index>")
def delete_task(index):
    tasks = load_tasks()
    if 0 <= index < len(tasks):
        tasks.pop(index)
        save_tasks(tasks)
    return redirect(url_for("index"))

@app.route("/update/<int:index>", methods=["GET", "POST"])
def update_task(index):
    tasks = load_tasks()
    if request.method == "POST":
        updated_task = request.form.get("updated_task")
        if updated_task and 0 <= index < len(tasks):
            tasks[index]["task"] = updated_task
            save_tasks(tasks)
        return redirect(url_for("index"))
    task_to_update = tasks[index] if 0 <= index < len(tasks) else None
    return render_template("update.html", task=task_to_update, index=index)

if __name__ == "__main__":
    app.run(debug=True)
