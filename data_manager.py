"""
Handles all file operations with JSON persistence
Includes exception handling for file errors
"""

import json
import os
from typing import Dict, Any
from models import RecipeBook, Inventory


DATA_FILE = "recipes_data.json"


class DataManager:
    """Manages saving and loading data to/from JSON file"""
    
    @staticmethod
    def save_data(recipe_book: RecipeBook, inventory: Inventory) -> bool:
        """Saves all data to JSON file with error handling"""
        try:
            data = {
                "recipe_book": recipe_book.to_dict(),
                "inventory": inventory.to_dict(),
                "version": "1.0"
            }
            
            # Create backup before saving
            if os.path.exists(DATA_FILE):
                backup_file = DATA_FILE + ".backup"
                with open(backup_file, 'w') as backup:
                    json.dump(data, backup, indent=2)
            
            with open(DATA_FILE, 'w') as file:
                json.dump(data, file, indent=2)
            return True
            
        except PermissionError:
            print("❌ Error: Permission denied when writing to file")
            return False
        except json.JSONEncodeError as e:
            print(f"❌ Error: Could not encode data to JSON - {e}")
            return False
        except Exception as e:
            print(f"❌ Unexpected error while saving: {e}")
            return False
    
    @staticmethod
    def load_data() -> tuple:
        """Loads data from JSON file, returns (RecipeBook, Inventory)"""
        if not os.path.exists(DATA_FILE):
            return RecipeBook(), Inventory()
        
        try:
            with open(DATA_FILE, 'r') as file:
                data = json.load(file)
            
            recipe_book = RecipeBook.from_dict(data.get("recipe_book", {}))
            inventory = Inventory.from_dict(data.get("inventory", {}))
            return recipe_book, inventory
            
        except FileNotFoundError:
            print("ℹNo saved data found. Starting fresh.")
            return RecipeBook(), Inventory()
        except json.JSONDecodeError as e:
            print(f"Warning: Data file corrupted ({e}). Starting fresh.")
            return RecipeBook(), Inventory()
        except Exception as e:
            print(f"Warning: Could not load data ({e}). Starting fresh.")
            return RecipeBook(), Inventory()
    
    @staticmethod
    def export_inventory_report(filename: str = "inventory_report.txt") -> bool:
        """Exports inventory report to text file"""
        try:
            recipe_book, inventory = DataManager.load_data()
            with open(filename, 'w') as f:
                f.write("=== INVENTORY REPORT ===\n")
                f.write(f"Generated: {__import__('datetime').datetime.now()}\n\n")
                f.write(str(inventory))
                f.write(f"\n\nTotal recipes available: {len(recipe_book)}\n")
            return True
        except Exception as e:
            print(f"Export failed: {e}")
            return False