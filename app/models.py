class User:
    def __init__(self, id, name):
        self.id = id
        self.name = name

    def dict(self):
        return {"id": self.id, "name": self.name}

    @classmethod
    def parse_obj(cls, data):
        return cls(**data)


def serialize_user(user):
    if hasattr(user, "dict"):
        return user.dict()
    return {"id": getattr(user, "id", None), "name": getattr(user, "name", None)}


def create_user(data):
    return User.parse_obj(data)