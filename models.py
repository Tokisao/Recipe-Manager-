"""
Object-oriented models for Recipe Manager
Includes classes, inheritance, and polymorphism
"""

import json
from datetime import datetime
from typing import List, Dict, Any, Optional


class Ingredient:
    """Represents a single ingredient with name and quantity"""
    
    def __init__(self, name: str, quantity: float, unit: str = "units"):
        self.name = name.lower().strip()
        self.quantity = quantity
        self.unit = unit.lower()
    
    def to_dict(self) -> Dict[str, Any]:
        return {"name": self.name, "quantity": self.quantity, "unit": self.unit}
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Ingredient':
        return cls(data["name"], data["quantity"], data["unit"])
    
    def __str__(self) -> str:
        return f"{self.quantity} {self.unit} of {self.name}"


class RecipeItem:
    """Base class for recipe-related items (demonstrates inheritance)"""
    
    def __init__(self, name: str):
        self.name = name
        self.created_at = datetime.now()
    
    def get_info(self) -> str:
        return f"{self.name} (created: {self.created_at.strftime('%Y-%m-%d')})"


class Recipe(RecipeItem):
    """Recipe class inherits from RecipeItem"""
    
    def __init__(self, name: str, ingredients: List[Ingredient], instructions: str, prep_time: int):
        super().__init__(name)
        self.ingredients = ingredients
        self.instructions = instructions
        self.prep_time = prep_time  # in minutes
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "ingredients": [ing.to_dict() for ing in self.ingredients],
            "instructions": self.instructions,
            "prep_time": self.prep_time,
            "created_at": self.created_at.isoformat()
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Recipe':
        ingredients = [Ingredient.from_dict(ing) for ing in data["ingredients"]]
        recipe = cls(data["name"], ingredients, data["instructions"], data["prep_time"])
        recipe.created_at = datetime.fromisoformat(data["created_at"])
        return recipe
    
    def can_make(self, inventory: 'Inventory') -> tuple:
        """Polymorphic method: checks if recipe can be made with current inventory"""
        missing = []
        for ingredient in self.ingredients:
            if not inventory.has_ingredient(ingredient.name, ingredient.quantity):
                missing.append(ingredient.name)
        return (len(missing) == 0, missing)
    
    def __str__(self) -> str:
        return f"{self.name} ({self.prep_time} min) - {len(self.ingredients)} ingredients"


class Inventory:
    """Manages available ingredients - demonstrates composition"""
    
    def __init__(self):
        self.items: Dict[str, Dict[str, Any]] = {}
    
    def add_item(self, name: str, quantity: float, unit: str = "units"):
        name = name.lower().strip()
        if name in self.items:
            self.items[name]["quantity"] += quantity
        else:
            self.items[name] = {"quantity": quantity, "unit": unit}
    
    def remove_item(self, name: str, quantity: float) -> bool:
        name = name.lower().strip()
        if name in self.items and self.items[name]["quantity"] >= quantity:
            self.items[name]["quantity"] -= quantity
            if self.items[name]["quantity"] <= 0:
                del self.items[name]
            return True
        return False
    
    def has_ingredient(self, name: str, quantity: float) -> bool:
        name = name.lower().strip()
        return name in self.items and self.items[name]["quantity"] >= quantity
    
    def consume_for_recipe(self, recipe: Recipe) -> bool:
        """Consumes ingredients from inventory to make a recipe"""
        can_make, missing = recipe.can_make(self)
        if not can_make:
            return False
        
        for ingredient in recipe.ingredients:
            self.remove_item(ingredient.name, ingredient.quantity)
        return True
    
    def to_dict(self) -> Dict[str, Any]:
        return self.items
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Inventory':
        inventory = cls()
        inventory.items = data
        return inventory
    
    def get_low_stock(self, threshold: float = 2.0) -> List[str]:
        """Generator-friendly method to list low stock items"""
        return [name for name, info in self.items.items() if info["quantity"] < threshold]
    
    def __str__(self) -> str:
        if not self.items:
            return "Inventory is empty"
        result = "Current Inventory:\n"
        for name, info in self.items.items():
            result += f"  - {name}: {info['quantity']} {info['unit']}\n"
        return result


class RecipeBook:
    """Manages collection of recipes - demonstrates composition"""
    
    def __init__(self):
        self.recipes: Dict[str, Recipe] = {}
    
    def add_recipe(self, recipe: Recipe):
        self.recipes[recipe.name.lower()] = recipe
    
    def remove_recipe(self, name: str) -> bool:
        name = name.lower()
        if name in self.recipes:
            del self.recipes[name]
            return True
        return False
    
    def get_recipe(self, name: str) -> Optional[Recipe]:
        return self.recipes.get(name.lower())
    
    def search_by_ingredient(self, ingredient_name: str) -> List[Recipe]:
        """Searches recipes containing a specific ingredient"""
        ingredient_name = ingredient_name.lower()
        results = []
        for recipe in self.recipes.values():
            for ing in recipe.ingredients:
                if ing.name == ingredient_name:
                    results.append(recipe)
                    break
        return results
    
    def search_by_name(self, keyword: str) -> List[Recipe]:
        keyword = keyword.lower()
        return [r for r in self.recipes.values() if keyword in r.name.lower()]
    
    def to_dict(self) -> Dict[str, Any]:
        return {name: recipe.to_dict() for name, recipe in self.recipes.items()}
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'RecipeBook':
        book = cls()
        for name, recipe_data in data.items():
            book.add_recipe(Recipe.from_dict(recipe_data))
        return book
    
    def __len__(self) -> int:
        return len(self.recipes)
    
    def __iter__(self):
        return iter(self.recipes.values())