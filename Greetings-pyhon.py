"""
Module Name: sample_script.py
Description: A basic template file demonstrating a simple Python calculator.
"""

def greet_user(name: str) -> str:
    """Returns a personalized greeting message."""
    return f"Hello, {name}! Welcome to your GitHub repository template."

def add_numbers(num1: float, num2: float) -> float:
    """Returns the sum of two numbers."""
    return num1 + num2

def main():
    # Program execution starts here
    user_name = "Developer"
    print(greet_user(user_name))
    
    # Simple math operation
    result = add_numbers(10, 5)
    print(f"Sample Calculation: 10 + 5 = {result}")

if __name__ == "__main__":
    main()
