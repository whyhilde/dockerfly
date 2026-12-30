import nox

nox.options.default_venv_backend = "uv|virtualenv"


@nox.session(python=["3.14"])
def tests(session: nox.Session):
    session.install("--no-deps", "-e", ".")
    session.install("pytest")
    session.run("pytest")


@nox.session(python=["3.14"])
def ruff(session: nox.Session):
    check_files = ["noxfile.py", "dockerfly", "tests"]
    session.install("ruff")
    session.run("ruff", "check", *check_files)
