from app.database_helpers import Connection
from app.repositories import expense_repository
from app.schemas import ExpenseCreate, ExpenseUpdate


def create_expense(conn: Connection, payload: ExpenseCreate) -> dict:
    expense = expense_repository.create(conn, payload.model_dump())
    conn.commit()
    return expense

def get_expense(conn: Connection, expense_id: int) -> dict | None:
    return expense_repository.get_by_id(conn, expense_id)

def search_expense(conn: Connection, **filters) -> list[dict]:
    return expense_repository.search(conn, **filters)

def update_expense( conn: Connection, expense_id: int, payload: ExpenseUpdate ) -> dict | None:
    if expense_repository.get_by_id(conn, expense_id) is None:
        return None
    expense = expense_repository.update(conn, expense_id, payload.model_dump(exclude_unset=True))
    conn.commit()
    return expense

def delete_expense(conn: Connection, expense_id: int) -> bool:
    deleted = expense_repository.delete(conn, expense_id)
    conn.commit()
    return deleted