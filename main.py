from flask import Flask, request, redirect, render_template_string, abort

app = Flask(__name__)


tasks = []
task_id = 1

HTML = """
<h1>Lista de Tarefas</h1>

<form method="POST" action="/add">
    <input type="text" name="title" placeholder="Nova tarefa" required>
    <button type="submit">Adicionar</button>
</form>

<ul>
{% for task in tasks %}
    <li>
        {{task['id']}} - {{task['title']}}
        <a href="/delete/{{task['id']}}">Excluir</a>
        <a href="/edit/{{task['id']}}">Editar</a>
    </li>
{% endfor %}
</ul>
"""

@app.route("/")
def home():
    return render_template_string(HTML, tasks=tasks)



@app.route("/add", methods=["POST"])
def add():
    global task_id

    title = request.form.get("title", "").strip()

    if not title:
        return "Título não pode ser vazio", 400

    task = {
        "id": task_id,
        "title": title
    }

    tasks.append(task)
    task_id += 1

    return redirect("/")



@app.route("/delete/<int:id>")
def delete(id):
    global tasks

    tasks = [task for task in tasks if task["id"] != id]

    return redirect("/")



@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    task = next((t for t in tasks if t["id"] == id), None)

    if not task:
        abort(404)

    if request.method == "POST":
        new_title = request.form.get("title", "").strip()

        if not new_title:
            return "Título não pode ser vazio", 400

        task["title"] = new_title
        return redirect("/")

    return f"""
    <h1>Editar tarefa</h1>
    <form method="POST">
        <input type="text" name="title" value="{task['title']}" required>
        <button type="submit">Salvar</button>
    </form>
    """



if __name__ == "__main__":
    app.run(debug=False)