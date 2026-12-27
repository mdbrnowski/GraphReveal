import os
import sqlite3
from contextlib import closing

from platformdirs import user_data_dir

__version__ = "1.3.0"

DATABASE_PATH = os.path.join(
    user_data_dir(appname="graphreveal", appauthor="graphreveal"), "graphs.db"
)
DATABASE_COLUMNS = [
    "id",
    "vertices",
    "edges",
    "acyclic",
    "bipartite",
    "eulerian",
    "hamiltonian",
    "genus",
    "clique_number",
    "independence_number",
    "blocks",
    "components",
    "degree_max",
    "degree_min",
]


class ParsingError(Exception):
    def __init__(self, message: str, errors_coordinates: list[tuple[int, int, int]]):
        self.message = message
        self.errors_coordinates = set()
        for line, column, length in errors_coordinates:
            for i in range(length):
                self.errors_coordinates.add((line - 1, column + i))


def get_ids(sql_query: str) -> list[str]:
    sql_query = sql_query.replace("*", "id", 1)
    if not os.path.exists(DATABASE_PATH):
        raise sqlite3.OperationalError("The database does not exist")

    with closing(sqlite3.connect(DATABASE_PATH)) as con:
        columns = [row[1] for row in con.execute("PRAGMA table_info(graphs)")]
        if columns != DATABASE_COLUMNS:
            raise sqlite3.OperationalError(
                "The database is outdated or incomplete and has to be created again"
            )
        result = con.execute(sql_query).fetchall()
    return [graph_id for (graph_id,) in result]
