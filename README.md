# Recipe Manager with Ingredient Inventory

A Python application that manages recipes, tracks kitchen inventory, and shows what you can cook with available ingredients.

---

## Features

- Add, view, search, and remove recipes
- Track ingredient inventory with quantities
- Check which recipes can be made with current inventory
- Cook recipes (auto-consumes ingredients)
- Save/load data to JSON file
- Export inventory reports to TXT
- Search recipes by name or ingredient

---

## Technical Requirements Met

| Requirement | Implementation |
|-------------|----------------|
| Clean syntax, variables, I/O | All files |
| Conditionals, loops, operators | recipe_manager.py |
| Lists, dicts, tuples, sets | models.py |
| File I/O (JSON + TXT) | data_manager.py |
| Functions & modules | 5 modules |
| OOP + inheritance | 6 classes, RecipeItem->Recipe |
| Exception handling | validators.py |
| Generators (advanced) | generators.py |

---

## Installation


# No external libraries required (Python 3.8+) 
python recipe_manager.py

---

## Usage
Main menu options:

1. View all recipes
2. Add new recipe
3. Search recipes
4. Check what I can cook
5. Manage inventory
6. Cook a recipe
7. Remove recipe
8. Export inventory report
9. Save data
0. Exit

---

## Example Workflow
1. Option 2 - Add recipe "Pasta Carbonara"
2. Option 5 - Add ingredients to inventory (eggs, pasta, cheese)
3. Option 4 - Check what you can cook
4. Option 6 - Cook the recipe (ingredients auto-consumed)
5. Option 8 - Export inventory report to TXT

---

### Project Structure

recipe_manager/
├── recipe_manager.py   # Main app & CLI menu
├── models.py           # Classes (Recipe, Inventory, RecipeBook)
├── data_manager.py     # JSON save/load
├── validators.py       # Input validation
├── generators.py       # Generator functions
└── recipes_data.json   # Data file (auto-created)

---

### Key Classes
Class	        Parent	    Description
RecipeItem	        -	        Base class for recipe items
Recipe	        RecipeItem	    Recipe with ingredients & instructions
Ingredient	        -	        Single ingredient with quantity/unit
Inventory	        -	        Manages ingredient stock
RecipeBook	        -	        Collection of recipes
DataManager	        -	        JSON file operations

---

Advanced Feature: Generators
Two generator functions for memory-efficient processing:

python
# Yields cookable recipes one at a time
recipe_search_generator(recipes, inventory)

# Yields low-stock items one at a time  
low_stock_generator(inventory)
Benefits: Lazy evaluation, lower memory usage for large datasets.

---

## Error Handling
Input validation for numbers, strings, and empty values

Try/except blocks for file operations

Custom exceptions (RecipeError, InventoryError)

Graceful handling of corrupted JSON files

---

### Future Improvements
Tkinter GUI interface
Unit tests
Shopping list generator
Meal history tracking
Flask web interface
Recipe recommendations

---

## Requirements
Python 3.8 or higher

No external dependencies (standard library only)

---

## Authors
Dayana Zharylgapova, Medina Alish

## License
Educational use only.
