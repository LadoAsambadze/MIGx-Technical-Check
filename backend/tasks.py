from invoke import task


@task
def format(c):
    c.run("black .")
    c.run("ruff check . --fix")


@task
def lint(c):
    c.run("ruff check .")


@task
def run(c):
    c.run("uvicorn app.main:app --reload --port 8000")
