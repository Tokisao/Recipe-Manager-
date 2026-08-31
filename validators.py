"""
Input validation and custom exceptions
Demonstrates exception handling and validation logic
"""

class RecipeError(Exception):
    """Custom exception for recipe-related errors"""
    pass


class InventoryError(Exception):
    """Custom exception for inventory-related errors"""
    pass


def validate_positive_float(value: str, field_name: str = "Quantity") -> float:
    """Validates that input is a positive number"""
    try:
        num = float(value)
        if num <= 0:
            raise ValueError(f"{field_name} must be positive")
        return num
    except ValueError as e:
        raise ValueError(f"Invalid {field_name}: {value}. {e}")


def validate_positive_int(value: str, field_name: str = "Value") -> int:
    """Validates that input is a positive integer"""
    try:
        num = int(value)
        if num <= 0:
            raise ValueError(f"{field_name} must be positive")
        return num
    except ValueError as e:
        raise ValueError(f"Invalid {field_name}: {value}. {e}")


def validate_non_empty_string(value: str, field_name: str = "Field") -> str:
    """Validates that string is not empty"""
    cleaned = value.strip()
    if not cleaned:
        raise ValueError(f"{field_name} cannot be empty")
    return cleaned


def get_yes_no(prompt: str) -> bool:
    """Gets yes/no input with validation"""
    while True:
        response = input(prompt + " (y/n): ").lower().strip()
        if response in ['y', 'yes']:
            return True
        elif response in ['n', 'no']:
            return False
        print("Please enter 'y' or 'n'")