from app.database_helpers import Connection
from app.schemas import CategoryCreate
from app.repositories import category_repository


def create_category(conn: Connection, payload: CategoryCreate) -> dict:
    category = category_repository.create(conn, payload.model_dump())
    conn.commit()
    return category

def get_category(conn: Connection, category_id: int) -> dict | None:
    return category_repository.get_by_id(conn, category_id)

def get_categories(conn: Connection) -> list[dict]:
    return category_repository.get_all(conn)

def rename_category(conn: Connection, category_id: int, payload: CategoryCreate) -> dict | None:
    if category_repository.get_by_id(conn, category_id) is None:
        return None
    category = category_repository.update(conn, category_id, payload.model_dump())
    conn.commit()
    return category

def delete_category(conn: Connection, category_id: int) -> bool:
    deleted = category_repository.delete(conn, category_id)
    conn.commit()
    return deleted