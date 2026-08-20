def add(a, b):
    return a + b


def greet(name):
    return f"Hello, {name}! Welcome to Python CI v2."


if __name__ == "__main__":
    print(greet("Jenkins"))
    print(f"2 + 3 = {add(2, 3)}")