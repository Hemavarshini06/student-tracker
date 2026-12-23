
from flask import Flask, request, redirect

app = Flask(__name__)

tasks = []

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":
        task = request.form.get("task", "").strip()

        if task:
            tasks.append({"name": task, "completed": False})

        return redirect("/")

    items = ""

    for i, task in enumerate(tasks):
        status = "Completed" if task["completed"] else "Pending"

        items += f"""
        <li>
            {task["name"]} - {status}

            <form method="post" action="/complete/{i}" style="display:inline">
                <button type="submit">Complete</button>
            </form>

            <form method="post" action="/delete/{i}" style="display:inline">
                <button type="submit">Delete</button>
            </form>
        </li>
        """

    return f"""
    <html>
    <head>
        <title>Student Task Tracker</title>
    </head>
    <body style="font-family:Arial; margin:40px">

        <h1>Student Task Tracker - Version 2</h1>
        <p>Welcome! Manage your daily tasks efficiently.</p>

        <form method="post">
            <input name="task" placeholder="Enter a task" required>
            <button type="submit">Add Task</button>
        </form>

        <h2>My Tasks</h2>
        <ul>{items}</ul>

    </body>
    </html>
    """

@app.route("/complete/<int:index>", methods=["POST"])
def complete(index):
    if 0 <= index < len(tasks):
        tasks[index]["completed"] = True

    return redirect("/")

@app.route("/delete/<int:index>", methods=["POST"])
def delete(index):
    if 0 <= index < len(tasks):
        tasks.pop(index)

    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
