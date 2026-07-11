from app.models import User
from app.models import serialize_user


def test_user_serialization():
    user = User(
        id=1,
        name="Raj"
    )

    data = serialize_user(user)

    assert data["name"] == "Raj"