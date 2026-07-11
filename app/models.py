from pydantic import BaseModel


class User(BaseModel):
    id: int
    name: str


def serialize_user(user):
    return user.dict()


def create_user(data):
    return User.parse_obj(data)