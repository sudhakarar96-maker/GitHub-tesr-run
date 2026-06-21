# hello_world.py
# A simple Python script for GitHub testing

def greet(name: str) -> str:
    """Return a greeting message."""
    return f"Hello, {name}! Welcome to GitHub testing."

if __name__ == "__main__":
    user_name = input("Enter your name: ")
    print(greet(user_name))
