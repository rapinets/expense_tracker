from app.database_helpers import Connection
from app.repositories import stats_repository


def get_summary(conn: Connection) -> dict:
    return stats_repository.get_summary(conn)

def by_category(conn: Connection, min_count: int = 0) -> list[dict]:
    return stats_repository.by_category(conn, min_count)

def by_month(conn: Connection) -> list[dict]:
    return stats_repository.by_month(conn)