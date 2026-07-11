class UserTable:
    __tablename__ = "users"

    def __init__(self, id=None, name=None):
        self.id = id
        self.name = name


class Query:
    def __init__(self, session, model):
        self.session = session
        self.model = model
        self._filters = []

    def filter(self, condition):
        self._filters.append(condition)
        return self

    def first(self):
        rows = getattr(self.session, "rows", [])
        for row in rows:
            if getattr(row, "id", None) is None:
                continue
            if self._filters:
                if row.id == self._filters[0].right.value:
                    return row
            else:
                return row
        return None


class Session:
    def __init__(self, rows=None):
        self.rows = rows or []

    def query(self, model):
        return Query(self, model)


def get_user(session, user_id):
    if hasattr(session, "query"):
        query = session.query(UserTable)
        if hasattr(query, "filter"):
            query = query.filter(UserTable.id == user_id)
            if hasattr(query, "first"):
                return query.first()
    rows = getattr(session, "rows", [])
    for row in rows:
        if getattr(row, "id", None) == user_id:
            return row
    return None