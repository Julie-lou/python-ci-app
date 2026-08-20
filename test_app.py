from app import add
from app import add, greet


def test_add():
    assert add(2, 3) == 5


def test_greet():
    assert greet("Jenkins") == "Hello, Jenkins! Welcome to Python CI v2."