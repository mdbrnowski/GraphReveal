import os
from sqlite3 import OperationalError

import rich
import typer
from rich.prompt import Confirm

from graphreveal import DATABASE_PATH, ParsingError, __version__, get_ids
from graphreveal.db_creator import create_db
from graphreveal.translator import translate

app = typer.Typer(no_args_is_help=True, help=f"GraphReveal v{__version__}")


def _print_parsing_error(query: str, e: ParsingError):
    rich.print("[bold red]Query error:\n")
    for i, query_line in enumerate(query.split("\n")):
        query_line += " "
        rich.print("  ", end="")
        for j, char in enumerate(query_line):
            if (i, j) in e.errors_coordinates:
                rich.print(f"[bold red]{char}", end="")
            else:
                rich.print(f"[not bold cyan]{char}", end="")
        rich.print()
        rich.print("  ", end="")
        for j, char in enumerate(query_line):
            if (i, j) in e.errors_coordinates:
                rich.print("[bold red]^", end="")
            else:
                rich.print("[not bold cyan] ", end="")
        rich.print()
    rich.print()


@app.command()
def search(query: str):
    """
    Get all graphs with given properties.
    """
    try:
        sql_query = translate(query)
        print("\n".join(get_ids(sql_query)))
    except ParsingError as e:
        _print_parsing_error(query, e)
        raise typer.Exit(code=2)
    except OperationalError as e:
        rich.print("[bold red]Error:", str(e) + ".")
        rich.print(
            "Try to create the database first. Run `[cyan]graphreveal create-database[/cyan]`."
        )
        raise typer.Exit(code=1)


@app.command()
def count(query: str):
    """
    Count all graphs with given properties.
    """
    try:
        sql_query = translate(query)
        print(len(get_ids(sql_query)))
    except ParsingError as e:
        _print_parsing_error(query, e)
        raise typer.Exit(code=2)
    except OperationalError as e:
        rich.print("[bold red]Error:", str(e) + ".")
        rich.print(
            "Try to create the database first. Run `[cyan]graphreveal create-database[/cyan]`."
        )
        raise typer.Exit(code=1)


@app.command()
def create_database(n: int = 7):
    """
    Create the database.
    """
    if n > 9 or n < 1:
        rich.print("[bold red]Error: Choose n between 1 and 9.")
        raise typer.Exit(code=1)
    try:
        if not os.path.exists(DATABASE_PATH) or Confirm.ask(
            "Are you sure you want to overwrite the database?"
        ):
            create_db(n)
    except OperationalError as e:
        rich.print("[bold red]Error:", str(e) + ".")
        raise typer.Exit(code=1)


@app.command(hidden=True)
def to_sql(query: str):
    """
    Translate your query to SQL.
    """
    try:
        sql_query = translate(query)
        print(sql_query)
    except ParsingError as e:
        _print_parsing_error(query, e)
        raise typer.Exit(code=2)


if __name__ == "__main__":
    app()
