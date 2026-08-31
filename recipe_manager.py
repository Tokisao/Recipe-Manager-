import sys
from typing import List
from models import Recipe, Ingredient, RecipeBook, Inventory
from data_manager import DataManager
from validators import (
    validate_positive_float,
    validate_positive_int,
    validate_non_empty_string,
    get_yes_no
)
from generators import recipe_search_generator, low_stock_generator

class RecipeManagerApp:
    
    def __init__(self):
        self.recipe_book = RecipeBook()
        self.inventory = Inventory()
        self.data_manager = DataManager()
        self.load_data()
    
    def load_data(self):
        try:
            self.recipe_book, self.inventory = self.data_manager.load_data()
            print(f"[OK] Loaded {len(self.recipe_book)} recipes and inventory with {len(self.inventory.items)} items")
        except Exception as e:
            print(f"[Warning] Could not load data: {e}")
            self.recipe_book = RecipeBook()
            self.inventory = Inventory()
    
    def save_data(self):
        if self.data_manager.save_data(self.recipe_book, self.inventory):
            print("[OK] Data saved successfully")
        else:
            print("[FAILED] Failed to save data")
    
    def display_menu(self):
        print("\n" + "=" * 50)
        print("RECIPE MANAGER WITH INVENTORY")
        print("=" * 50)
        print("1. View all recipes")
        print("2. Add new recipe")
        print("3. Search recipes")
        print("4. Check what I can cook")
        print("5. Manage inventory")
        print("6. Cook a recipe")
        print("7. Remove recipe")
        print("8. Export inventory report")
        print("9. Save data")
        print("0. Exit")
        print("-" * 50)
    
    def view_recipes(self):
        if len(self.recipe_book) == 0:
            print("\n[Empty] No recipes yet. Add some first!")
            return
        
        print("\n" + "=" * 50)
        print("YOUR RECIPES")
        print("=" * 50)
        for i, recipe in enumerate(self.recipe_book, 1):
            print(f"{i}. {recipe}")
            for ing in recipe.ingredients:
                print(f"     - {ing}")
            print(f"   Instructions: {recipe.instructions}")
            print()
    
    def add_recipe(self):
        print("\n" + "=" * 50)
        print("ADD NEW RECIPE")
        print("=" * 50)
        
        try:
            # Get recipe name
            name = validate_non_empty_string(input("Recipe name: "), "Recipe name")
            # Check if recipe already exists
            if self.recipe_book.get_recipe(name):
                print(f"[Warning] Recipe '{name}' already exists!")
                if not get_yes_no("Do you want to overwrite it?"):
                    return
            
            # Get preparation time
            prep_time_str = input("Preparation time (minutes): ")
            prep_time = validate_positive_int(prep_time_str, "Preparation time")
            
            # Get ingredients
            ingredients = []
            print("\nEnter ingredients (leave name empty to finish):")
            while True:
                ing_name = input("  Ingredient name (or press Enter to finish): ").strip()
                if not ing_name:
                    if len(ingredients) == 0:
                        print("[Warning] You need at least one ingredient!")
                        continue
                    break
                
                try:
                    quantity_str = input(f"  Quantity for {ing_name}: ")
                    quantity = validate_positive_float(quantity_str, "Quantity")
                    unit = input("  Unit (e.g., cups, grams, units): ").strip()
                    if not unit:
                        unit = "units"
                    
                    ingredients.append(Ingredient(ing_name, quantity, unit))
                    print(f"  [OK] Added {quantity} {unit} of {ing_name}")
                except ValueError as e:
                    print(f"  [FAILED] {e}")
                    continue
            
            # Get instructions
            print("\nEnter instructions (type 'END' on a new line when done):")
            instructions_lines = []
            while True:
                line = input()
                if line.strip().upper() == 'END':
                    break
                instructions_lines.append(line)
            
            instructions = ' '.join(instructions_lines) if instructions_lines else "No instructions provided"
            
            # Create and add recipe
            recipe = Recipe(name, ingredients, instructions, prep_time)
            self.recipe_book.add_recipe(recipe)
            print(f"\n[OK] Recipe '{name}' added successfully!")
            
            # Auto-save after adding
            self.save_data()
            
        except ValueError as e:
            print(f"[FAILED] Invalid input: {e}")
        except Exception as e:
            print(f"[FAILED] Unexpected error: {e}")
    
    def search_recipes(self):
        if len(self.recipe_book) == 0:
            print("\n[Empty] No recipes yet.")
            return
        
        print("\n" + "=" * 50)
        print("SEARCH RECIPES")
        print("=" * 50)
        print("1. Search by name")
        print("2. Search by ingredient")
        
        choice = input("\nChoose (1-2): ").strip()
        
        if choice == '1':
            keyword = input("Enter recipe name keyword: ").strip()
            results = self.recipe_book.search_by_name(keyword)
        elif choice == '2':
            ingredient = input("Enter ingredient name: ").strip()
            results = self.recipe_book.search_by_ingredient(ingredient)
        else:
            print("[FAILED] Invalid choice")
            return
        
        if results:
            print(f"\n[OK] Found {len(results)} recipe(s):")
            for i, recipe in enumerate(results, 1):
                print(f"\n{i}. {recipe}")
                for ing in recipe.ingredients:
                    print(f"     - {ing}")
        else:
            print("\n[FAILED] No recipes found matching your search.")
    
    def check_what_i_can_cook(self):
        if len(self.recipe_book) == 0:
            print("\n[Empty] No recipes yet. Add some first!")
            return
        
        print("\n" + "=" * 50)
        print("WHAT YOU CAN COOK WITH CURRENT INVENTORY")
        print("=" * 50)
        
        # Using generator for memory efficiency
        recipes_list = list(self.recipe_book.recipes.values())
        cookable_generator = recipe_search_generator(recipes_list, self.inventory)
        
        cookable = list(cookable_generator)
        
        if cookable:
            print(f"\n[OK] You can make {len(cookable)} recipe(s):")
            for recipe in cookable:
                print(f"  - {recipe.name} ({recipe.prep_time} min)")
        else:
            print("\n[FAILED] You cannot make any recipes with current inventory.")
            print("   Try adding more ingredients to your inventory!")
    
    def manage_inventory(self):
        print("\n" + "=" * 50)
        print("INVENTORY MANAGEMENT")
        print("=" * 50)
        print("1. View inventory")
        print("2. Add ingredient")
        print("3. Remove ingredient")
        print("4. Check low stock items (using generator)")
        
        choice = input("\nChoose (1-4): ").strip()
        
        if choice == '1':
            print(self.inventory)
        
        elif choice == '2':
            try:
                name = validate_non_empty_string(input("Ingredient name: "), "Name")
                quantity_str = input("Quantity: ")
                quantity = validate_positive_float(quantity_str, "Quantity")
                unit = input("Unit (e.g., cups, grams, units): ").strip()
                if not unit:
                    unit = "units"
                
                self.inventory.add_item(name, quantity, unit)
                print(f"[OK] Added {quantity} {unit} of {name}")
                self.save_data()
            except ValueError as e:
                print(f"[FAILED] {e}")
        
        elif choice == '3':
            name = input("Ingredient name to remove: ").strip()
            if not name:
                print("[FAILED] Name cannot be empty")
                return
            
            try:
                quantity_str = input("Quantity to remove: ")
                quantity = validate_positive_float(quantity_str, "Quantity")
                
                if self.inventory.remove_item(name, quantity):
                    print(f"[OK] Removed {quantity} of {name}")
                    self.save_data()
                else:
                    print(f"[FAILED] Not enough {name} in inventory or ingredient not found")
            except ValueError as e:
                print(f"[FAILED] {e}")
        
        elif choice == '4':
            print("\nLOW STOCK ITEMS (less than 2 units):")
            low_stock_items = list(low_stock_generator(self.inventory))
            if low_stock_items:
                for name, qty, unit in low_stock_items:
                    print(f"  - {name}: {qty} {unit}")
            else:
                print("  No low stock items!")
        
        else:
            print("[FAILED] Invalid choice")
    
    def cook_recipe(self):
        if len(self.recipe_book) == 0:
            print("\n[Empty] No recipes yet.")
            return
        
        print("\n" + "=" * 50)
        print("COOK A RECIPE")
        print("=" * 50)
        
        # List available recipes
        recipes_list = list(self.recipe_book.recipes.values())
        for i, recipe in enumerate(recipes_list, 1):
            print(f"{i}. {recipe.name} ({recipe.prep_time} min)")
        
        try:
            choice = int(input("\nChoose recipe number (0 to cancel): "))
            if choice == 0:
                return
            if 1 <= choice <= len(recipes_list):
                recipe = recipes_list[choice - 1]
                
                # Check if can make
                can_make, missing = recipe.can_make(self.inventory)
                
                if can_make:
                    print(f"\n{recipe.name} - Instructions:")
                    print(f"   {recipe.instructions}")
                    print(f"\nPrep time: {recipe.prep_time} minutes")
                    
                    if get_yes_no(f"\nDo you want to cook {recipe.name}?"):
                        if self.inventory.consume_for_recipe(recipe):
                            print(f"[OK] Successfully cooked {recipe.name}! Enjoy your meal!")
                            self.save_data()
                        else:
                            print("[FAILED] Failed to consume ingredients. Something went wrong.")
                else:
                    print(f"\n[FAILED] Cannot make {recipe.name}. Missing ingredients:")
                    for ing in missing:
                        print(f"  - {ing}")
            else:
                print("[FAILED] Invalid choice")
        except ValueError:
            print("[FAILED] Please enter a valid number")
        except Exception as e:
            print(f"[FAILED] Error: {e}")
    
    def remove_recipe(self):
        if len(self.recipe_book) == 0:
            print("\n[Empty] No recipes to remove.")
            return
        
        print("\n" + "=" * 50)
        print("REMOVE RECIPE")
        print("=" * 50)
        
        name = input("Enter recipe name to remove: ").strip()
        if not name:
            print("[FAILED] Name cannot be empty")
            return
        
        if self.recipe_book.remove_recipe(name):
            print(f"[OK] Recipe '{name}' removed successfully!")
            self.save_data()
        else:
            print(f"[FAILED] Recipe '{name}' not found")
    
    def export_inventory_report(self):
        if self.data_manager.export_inventory_report():
            print("[OK] Inventory report exported to 'inventory_report.txt'")
        else:
            print("[FAILED] Failed to export report")
    
    def run(self):
        print("\nWelcome to Recipe Manager!")
        print("Manage your recipes and track your ingredient inventory.")
        
        while True:
            self.display_menu()
            choice = input("\nEnter your choice: ").strip()
            
            if choice == '0':
                print("\nSaving data before exit...")
                self.save_data()
                print("Goodbye! Happy cooking!")
                sys.exit(0)
            elif choice == '1':
                self.view_recipes()
            elif choice == '2':
                self.add_recipe()
            elif choice == '3':
                self.search_recipes()
            elif choice == '4':
                self.check_what_i_can_cook()
            elif choice == '5':
                self.manage_inventory()
            elif choice == '6':
                self.cook_recipe()
            elif choice == '7':
                self.remove_recipe()
            elif choice == '8':
                self.export_inventory_report()
            elif choice == '9':
                self.save_data()
            else:
                print("[FAILED] Invalid choice. Please enter 0-9.")
            
            input("\nPress Enter to continue...")

if __name__ == "__main__":
    app = RecipeManagerApp()
    app.run()