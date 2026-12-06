import math

def calculate_circle_area(radius):
    """
    Calculates the area of a circle given the radius.
    Includes basic input validation.
    """
    if radius < 0:
        raise ValueError("Radius cannot be negative")
    return math.pi * (radius ** 2)

def get_user_greeting(name):
    """
    Returns a greeting string for the user.
    """
    if not name:
        return "Hello, Guest!"
    return f"Hello, {name}!"