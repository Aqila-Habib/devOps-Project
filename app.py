from flask import Flask, request

app = Flask(__name__)

tasks = []

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        task = request.form.get("task")
        if task:
            tasks.append(task)
    return f"""
    <h1>Task Manager</h1>
    <form method='POST'>
        <input name='task' placeholder='Enter task'>
        <button>Add</button>
    </form>
    <ul>
        {''.join(f'<li>{t}</li>' for t in tasks)}
    </ul>
    """

if __name__ == "__main__":
    app.run(debug=True)