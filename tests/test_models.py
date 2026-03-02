from models.user import User


def test_user_creation():
    user = User("Test", "test@email.com")
    assert user.name == "Test"
    assert user.email == "test@email.com"