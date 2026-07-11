from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base

Base = declarative_base()


class UserTable(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    name = Column(String)


def get_user(session, user_id):
    return (
        session.query(UserTable)
        .filter(UserTable.id == user_id)
        .first()
    )