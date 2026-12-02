from datetime import date
from flask import Flask, render_template, request, redirect, url_for, flash, abort
import sqlite3
from pathlib import Path
from contextlib import contextmanager

BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / "tarefas.db"

app = Flask(__name__)
app.config["SECRET_KEY"] = "organizafacil-chave-local"


@contextmanager
def get_db():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row

    try:
        yield connection
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


def init_db():
    with get_db() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS tarefas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                titulo TEXT NOT NULL,
                descricao TEXT NOT NULL,
                data_entrega TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'Pendente'
                    CHECK(status IN ('Pendente', 'Concluída'))
            )
        """)


@app.route("/")
def index():
    with get_db() as db:
        tarefas = db.execute(
            "SELECT * FROM tarefas ORDER BY data_entrega ASC, id DESC"
        ).fetchall()
    return render_template("index.html", tarefas=tarefas, hoje=date.today().isoformat())


def validar_tarefa(titulo, descricao, data_entrega):
    if not titulo.strip():
        return "Informe o título da tarefa."
    if not descricao.strip():
        return "Informe a descrição da tarefa."
    try:
        date.fromisoformat(data_entrega)
    except (TypeError, ValueError):
        return "Informe uma data de entrega válida."
    return None


@app.route("/adicionar", methods=["POST"])
def adicionar():
    titulo = request.form.get("titulo", "")
    descricao = request.form.get("descricao", "")
    data_entrega = request.form.get("data_entrega", "")
    erro = validar_tarefa(titulo, descricao, data_entrega)
    if erro:
        flash(erro, "erro")
        return redirect(url_for("index"))
    with get_db() as db:
        db.execute(
            "INSERT INTO tarefas (titulo, descricao, data_entrega) VALUES (?, ?, ?)",
            (titulo.strip(), descricao.strip(), data_entrega)
        )
    flash("Tarefa cadastrada com sucesso.", "sucesso")
    return redirect(url_for("index"))


@app.route("/editar/<int:tarefa_id>", methods=["GET", "POST"])
def editar(tarefa_id):
    with get_db() as db:
        tarefa = db.execute("SELECT * FROM tarefas WHERE id = ?", (tarefa_id,)).fetchone()
        if tarefa is None:
            abort(404)
        if request.method == "POST":
            titulo = request.form.get("titulo", "")
            descricao = request.form.get("descricao", "")
            data_entrega = request.form.get("data_entrega", "")
            erro = validar_tarefa(titulo, descricao, data_entrega)
            if erro:
                flash(erro, "erro")
                return render_template("editar.html", tarefa=tarefa)
            db.execute("""
                UPDATE tarefas
                SET titulo = ?, descricao = ?, data_entrega = ?
                WHERE id = ?
            """, (titulo.strip(), descricao.strip(), data_entrega, tarefa_id))
            flash("Tarefa atualizada com sucesso.", "sucesso")
            return redirect(url_for("index"))
    return render_template("editar.html", tarefa=tarefa)


@app.route("/excluir/<int:tarefa_id>", methods=["POST"])
def excluir(tarefa_id):
    with get_db() as db:
        db.execute("DELETE FROM tarefas WHERE id = ?", (tarefa_id,))
    flash("Tarefa excluída.", "sucesso")
    return redirect(url_for("index"))


@app.route("/alternar-status/<int:tarefa_id>", methods=["POST"])
def alternar_status(tarefa_id):
    with get_db() as db:
        tarefa = db.execute("SELECT status FROM tarefas WHERE id = ?", (tarefa_id,)).fetchone()
        if tarefa is None:
            abort(404)
        novo_status = "Concluída" if tarefa["status"] == "Pendente" else "Pendente"
        db.execute("UPDATE tarefas SET status = ? WHERE id = ?", (novo_status, tarefa_id))
    flash("Status da tarefa atualizado.", "sucesso")
    return redirect(url_for("index"))


init_db()

if __name__ == "__main__":
    app.run(debug=True)
