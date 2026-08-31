"""
Demonstrates generator functions for memory-efficient recipe searching
"""

from typing import Generator, List
from models import Recipe, Inventory


def recipe_search_generator(recipes: List[Recipe], inventory: Inventory) -> Generator[Recipe, None, None]:
    """
    Generator that yields recipes that can be made with current inventory
    This is memory-efficient for large recipe collections
    """
    for recipe in recipes:
        can_make, missing = recipe.can_make(inventory)
        if can_make:
            yield recipe


def low_stock_generator(inventory) -> Generator[tuple, None, None]:
    """
    Generator that yields low-stock items one by one
    """
    for name, info in inventory.items.items():
        if info["quantity"] < 2.0:
            yield (name, info["quantity"], info["unit"])