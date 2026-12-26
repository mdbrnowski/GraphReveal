import sqlite3
from contextlib import closing

import pytest
from typer.testing import CliRunner

from graphreveal.cli import app

runner = CliRunner()


def test_app_search():
    result = runner.invoke(app, ["search", "1 vertex"])
    assert result.exit_code == 0
    assert result.stdout == "@\n"
    assert result.stderr == ""


def test_app_count():
    result = runner.invoke(app, ["count", "6 vertices, connected"])
    assert result.exit_code == 0
    assert result.stdout == "112\n"
    assert result.stderr == ""


def test_app_sql():
    result = runner.invoke(app, ["to-sql", "5 vertices, planar"])
    assert result.exit_code == 0
    assert (
        result.stdout == "SELECT * FROM graphs WHERE vertices = 5 AND planar = TRUE\n"
    )
    assert result.stderr == ""


@pytest.mark.parametrize("command", ["search", "count", "to-sql"])
def test_app_lexer_error(command):
    result = runner.invoke(app, [command, "invalid"])
    assert result.exit_code == 2


@pytest.mark.parametrize("command", ["search", "count", "to-sql"])
def test_app_parser_error(command):
    result = runner.invoke(app, [command, "vertices"])
    assert result.exit_code == 2


def test_create_database_error_too_small():
    result = runner.invoke(app, ["create-database", "--n", "0"])
    assert result.exit_code == 1


def test_create_database_error_too_large():
    result = runner.invoke(app, ["create-database", "--n", "10"])
    assert result.exit_code == 1


def _create_outdated_database(path):
    with closing(sqlite3.connect(path)) as con:
        con.execute("CREATE TABLE graphs (id VARCHAR(20) PRIMARY KEY, vertices INT)")


@pytest.mark.parametrize(
    "create_file",
    [
        lambda path: None,
        lambda path: path.touch(),
        lambda path: path.write_text("not a database" * 100),
        _create_outdated_database,
    ],
)
def test_unusable_database(tmp_path, monkeypatch, create_file):
    path = tmp_path / "graphs.db"
    for module in ("graphreveal", "graphreveal.cli", "graphreveal.db_creator.create"):
        monkeypatch.setattr(f"{module}.DATABASE_PATH", str(path))
    create_file(path)

    for command in ("search", "count"):
        result = runner.invoke(app, [command, "1 vertex"])
        assert result.exit_code == 1
        assert "graphreveal create-database" in result.stdout

    result = runner.invoke(app, ["create-database", "--n", "3"], input="y\n")
    assert result.exit_code == 0
    assert runner.invoke(app, ["count", "<=3 vertices"]).stdout == "7\n"
