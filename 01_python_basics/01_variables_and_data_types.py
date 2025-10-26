"""
Python Basics: Variables and Data Types
=======================================

This module covers fundamental Python data types and variable assignments.
"""

import os
import platform

def clear_screen():
    """Clear the terminal screen for better readability"""
    if platform.system() == "Windows":
        os.system('cls')
    else:
        os.system('clear')

### Basic variable assignments ###
# These are the most commonly used data types in Python. Below are examples of:
# String, Integer, Float, Boolean, List, Tuple, Dictionary, Set

# Example of a person dictionary (used in demonstrations)
person_example = {
    "name": "Alice",
    "age": 30,
    "city": "New York"
}


class Student:
    """Student class representing a student"""
    def __init__(self, name, age, student_id, major):
        self.name = name
        self.age = age
        self.student_id = student_id
        self.major = major
    def introduce(self):
        return f"Hi, I'm {self.name}, a {self.major} major."


def visualize_variables():
    """Visual learning aid for understanding variables"""
    print("\n--- Visual Learning: How Variables Work ---")
    print("""
Variables are like labeled boxes that store values in computer memory.

Example: name = "Alice"

Memory Visualization:
┌─────────────────┐
│  Variable Name  │
│     "name"      │
└────────┬────────┘
         │ points to
         ▼
    ┌─────────┐
    │ "Alice" │  ← Value stored in memory
    └─────────┘

When you assign: age = 25
┌──────┐
│ age  │ ──────► [ 25 ]
└──────┘

Multiple assignments:
┌───────┐         ┌──────────┐
│ first │ ──────► │  "John"  │
└───────┘         └──────────┘
┌───────┐         ┌──────────┐
│ last  │ ──────► │  "Doe"   │
└───────┘         └──────────┘
""")
    input("Press Enter to continue...")


def visualize_data_structures():
    """Visual learning aid for data structures"""
    print("\n--- Visual Learning: Data Structures ---")
    print("""
LIST (Mutable - can be modified):
fruits = ["apple", "banana", "cherry"]

Memory Layout:
         ┌───────┐
fruits ──│   •   │ points to list object
         └───┬───┘
             │
             ▼
    ┌────┬────┬────┬────┐
    │ •  │ •  │ •  │... │
    └─┬──┴─┬──┴─┬──┴────┘
      │    │    │
      ▼    ▼    ▼
   "apple" "banana" "cherry"
   Index:  0     1      2


TUPLE (Immutable - cannot be modified):
coordinates = (10, 20)

    ┌──────────────┐
    │  (10, 20)    │  Fixed - cannot change!
    └──────────────┘


DICTIONARY (Key-Value Pairs):
person = {"name": "Alice", "age": 30}

    ┌─────────────────────────┐
    │ "name"  ──►  "Alice"    │
    │ "age"   ──►   30        │
    └─────────────────────────┘


SET (Unique values only):
numbers = {1, 2, 3, 3, 4}  → {1, 2, 3, 4}

    ┌───────────────┐
    │  1  2  3  4   │  Duplicates removed!
    └───────────────┘
""")
    input("Press Enter to continue...")


def try_it_now():
    """Interactive code playground"""
    print("\n" + "="*60)
    print("           🚀 TRY IT NOW - Code Playground")
    print("="*60)
    print("\nWrite and execute Python code interactively!")
    print("Available options:")
    print("  - Test variable assignments")
    print("  - Try data structure operations")
    print("  - Experiment with any Python code")
    print("\nType 'exit' to return to main menu")
    print("Type 'help' for examples")
    print("="*60)
    
    # Store variables between executions
    user_namespace = {}
    
    while True:
        try:
            code = input("\n>>> ")
            
            if code.lower() == 'exit':
                print("Exiting playground...")
                break
            elif code.lower() == 'help':
                print("\n📚 Example commands to try:")
                print("  name = 'Alice'")
                print("  age = 25")
                print("  print(f'Hello, {name}!')")
                print("  fruits = ['apple', 'banana', 'cherry']")
                print("  print(fruits[0])")
                print("  person = {'name': 'Bob', 'age': 30}")
                print("  print(person['name'])")
                continue
            elif code.strip() == '':
                continue
            
            # Try to evaluate as expression first
            try:
                result = eval(code, {"__builtins__": __builtins__}, user_namespace)
                if result is not None:
                    print(result)
                    user_namespace['_'] = result  # Store last result
            except SyntaxError:
                # If it fails, try to execute as statement
                exec(code, {"__builtins__": __builtins__}, user_namespace)
                
        except Exception as e:
            print(f"❌ Error: {type(e).__name__}: {e}")
            print("💡 Tip: Check your syntax and try again")


def visualize_type_conversion():
    """Visual demonstration of type conversion"""
    print("\n--- Visual Learning: Type Conversion ---")
    print("""
Converting between data types:

String to Integer:
    "123"  ───────► int("123") ───────► 123
    (str)          conversion         (int)

Integer to String:
    456    ───────► str(456)  ───────► "456"
    (int)          conversion         (str)

String to List:
    "hello" ──────► list("hello") ───► ['h','e','l','l','o']

List to String:
    ['a','b'] ────► ''.join(['a','b']) ──► "ab"

Visualization of int("100") + 50:
    Step 1: "100" (string)
    Step 2: 100 (converted to int)
    Step 3: 100 + 50 = 150 (calculation)
    """)
    
    print("\n🔬 Live Example:")
    x = "100"
    y = 50
    print(f"x = \"{x}\" (type: {type(x).__name__})")
    print(f"y = {y} (type: {type(y).__name__})")
    print(f"\nint(x) + y = {int(x) + y}")
    
    input("\nPress Enter to continue...")


def demonstrate_string_operations():
    """Visual demonstration of string operations"""
    print("\n--- Visual Learning: String Operations ---")
    
    text = "Python"
    print(f"Original string: '{text}'")
    print("""
String Indexing (0-based):
    P  y  t  h  o  n
    0  1  2  3  4  5  ← Positive indices
   -6 -5 -4 -3 -2 -1  ← Negative indices

Examples:
""")
    print(f"  text[0]   = '{text[0]}'   (first character)")
    print(f"  text[-1]  = '{text[-1]}'  (last character)")
    print(f"  text[1:4] = '{text[1:4]}' (slice from index 1 to 3)")
    print(f"  text[:3]  = '{text[:3]}'  (first 3 characters)")
    print(f"  text[3:]  = '{text[3:]}'  (from index 3 to end)")
    
    print("\nString Methods:")
    email = "USER@EXAMPLE.COM"
    print(f"  Original: '{email}'")
    print(f"  .lower() → '{email.lower()}'")
    print(f"  .replace('@', ' at ') → '{email.replace('@', ' at ')}'")
    
    input("\nPress Enter to continue...")


def demonstrate_strings():
    """Demonstrate string variables"""
    print("\n" + "="*60)
    print("   Lesson 1: String Variables")
    print("="*60)
    
    print("\n📚 What are Strings?")
    print("-" * 40)
    print("Strings are sequences of characters (text)")
    print("They must be enclosed in quotes: 'single' or \"double\"")
    
    print("\n1️⃣ Creating Strings")
    print("-" * 40)
    name = "Alice"
    print(f"name = \"Alice\"")
    print(f"  → Value: {name}")
    print(f"  → Type: {type(name)}")
    
    greeting = 'Hello, World!'
    print(f"\ngreeting = 'Hello, World!'")
    print(f"  → Value: {greeting}")
    
    print("\n2️⃣ String Operations")
    print("-" * 40)
    first_name = "John"
    last_name = "Doe"
    full_name = first_name + " " + last_name
    print(f"first_name = \"John\"")
    print(f"last_name = \"Doe\"")
    print(f"full_name = first_name + \" \" + last_name")
    print(f"  → Result: {full_name}")
    
    print("\n3️⃣ String Methods")
    print("-" * 40)
    email = "JOHN.DOE@EXAMPLE.COM"
    print(f"email = \"JOHN.DOE@EXAMPLE.COM\"")
    print(f"  email.lower() → {email.lower()}")
    print(f"  email.upper() → {email.upper()}")
    print(f"  len(email) → {len(email)} characters")
    
    input("\n✅ Press Enter to return to menu...")


def exercise_strings():
    """Interactive exercise for strings"""
    print("\n" + "="*60)
    print("   🎯 Exercise: Practice with Strings")
    print("="*60)
    
    print("\nCreate variables for your information:")
    first = input("\nEnter your first name: ")
    print(f"✍️ Python: first_name = \"{first}\"")
    
    last = input("Enter your last name: ")
    print(f"✍️ Python: last_name = \"{last}\"")
    
    print(f"\n✅ Great! Now let's combine them...")
    full = first + " " + last
    print(f"✍️ Python: full_name = first_name + \" \" + last_name")
    print(f"📤 Output: {full}")
    
    print(f"\n🔤 Let's try some string methods:")
    print(f"  full_name.upper() → {full.upper()}")
    print(f"  full_name.lower() → {full.lower()}")
    print(f"  len(full_name) → {len(full)} characters")
    
    input("\n✅ Great work! Press Enter to return to menu...")


def demonstrate_numbers():
    """Demonstrate numeric variables"""
    print("\n" + "="*60)
    print("   Lesson 2: Numbers (Integers & Floats)")
    print("="*60)
    
    print("\n📚 Two Types of Numbers")
    print("-" * 40)
    print("Integers (int): Whole numbers without decimals")
    print("Floats (float): Numbers with decimal points")
    
    print("\n1️⃣ Integers")
    print("-" * 40)
    age = 25
    year = 2025
    print(f"age = 25")
    print(f"  → Value: {age}")
    print(f"  → Type: {type(age)}")
    print(f"\nyear = 2025")
    print(f"  → Value: {year}")
    
    print("\n2️⃣ Floats")
    print("-" * 40)
    height = 5.6
    temperature = 98.6
    print(f"height = 5.6")
    print(f"  → Value: {height}")
    print(f"  → Type: {type(height)}")
    print(f"\ntemperature = 98.6")
    print(f"  → Value: {temperature}")
    
    print("\n3️⃣ Arithmetic Operations")
    print("-" * 40)
    x = 10
    y = 3
    print(f"x = 10, y = 3")
    print(f"  x + y = {x + y}  (addition)")
    print(f"  x - y = {x - y}  (subtraction)")
    print(f"  x * y = {x * y}  (multiplication)")
    print(f"  x / y = {x / y}  (division - always returns float)")
    print(f"  x // y = {x // y}  (integer division - no decimals)")
    print(f"  x % y = {x % y}  (modulo - remainder)")
    print(f"  x ** y = {x ** y}  (exponent - x to the power of y)")
    
    input("\n✅ Press Enter to return to menu...")


def exercise_numbers():
    """Interactive exercise for numbers"""
    print("\n" + "="*60)
    print("   🎯 Exercise: Practice with Numbers")
    print("="*60)
    
    print("\nLet's calculate the area of a rectangle!")
    
    try:
        length = float(input("\nEnter length: "))
        print(f"✍️ Python: length = {length}")
        
        width = float(input("Enter width: "))
        print(f"✍️ Python: width = {width}")
        
        area = length * width
        perimeter = 2 * (length + width)
        
        print(f"\n✅ Calculations:")
        print(f"✍️ Python: area = length * width")
        print(f"📤 Area = {area}")
        
        print(f"\n✍️ Python: perimeter = 2 * (length + width)")
        print(f"📤 Perimeter = {perimeter}")
        
        print(f"\n💡 Try these operations:")
        print(f"  10 / 3 = {10 / 3}")
        print(f"  10 // 3 = {10 // 3} (integer division)")
        print(f"  10 % 3 = {10 % 3} (remainder)")
        
    except ValueError:
        print("❌ Please enter valid numbers!")
    
    input("\n✅ Press Enter to return to menu...")


def demonstrate_booleans():
    """Demonstrate boolean variables"""
    print("\n" + "="*60)
    print("   Lesson 3: Booleans (True/False)")
    print("="*60)
    
    print("\n📚 What are Booleans?")
    print("-" * 40)
    print("Booleans represent truth values: True or False")
    print("Used for making decisions in programs")
    
    print("\n1️⃣ Boolean Values")
    print("-" * 40)
    is_student = True
    is_teacher = False
    print(f"is_student = True")
    print(f"  → Value: {is_student}")
    print(f"  → Type: {type(is_student)}")
    print(f"\nis_teacher = False")
    print(f"  → Value: {is_teacher}")
    
    print("\n2️⃣ Comparison Operators (return booleans)")
    print("-" * 40)
    age = 20
    print(f"age = 20")
    print(f"  age > 18 → {age > 18}")
    print(f"  age < 18 → {age < 18}")
    print(f"  age == 20 → {age == 20}")
    print(f"  age != 25 → {age != 25}")
    
    print("\n3️⃣ Logical Operators")
    print("-" * 40)
    has_license = True
    has_car = False
    print(f"has_license = True, has_car = False")
    print(f"  has_license and has_car → {has_license and has_car}")
    print(f"  has_license or has_car → {has_license or has_car}")
    print(f"  not has_car → {not has_car}")
    
    input("\n✅ Press Enter to return to menu...")


def exercise_booleans():
    """Interactive exercise for booleans"""
    print("\n" + "="*60)
    print("   🎯 Exercise: Practice with Booleans")
    print("="*60)
    
    print("\nLet's check if you can vote!")
    
    try:
        age = int(input("\nEnter your age: "))
        print(f"✍️ Python: age = {age}")
        
        can_vote = age >= 18
        print(f"\n✍️ Python: can_vote = age >= 18")
        print(f"📤 can_vote = {can_vote}")
        
        if can_vote:
            print("✅ You are eligible to vote!")
        else:
            years_until = 18 - age
            print(f"❌ Not yet! Wait {years_until} more year(s)")
        
        print(f"\n💡 More comparisons:")
        print(f"  age > 21 → {age > 21}")
        print(f"  age == 18 → {age == 18}")
        print(f"  age < 65 → {age < 65}")
        
    except ValueError:
        print("❌ Please enter a valid number!")
    
    input("\n✅ Press Enter to return to menu...")


def demonstrate_lists():
    """Demonstrate lists"""
    print("\n" + "="*60)
    print("   Lesson 4: Lists (Mutable Collections)")
    print("="*60)
    
    print("\n📚 What are Lists?")
    print("-" * 40)
    print("Lists store multiple values in order")
    print("They are MUTABLE - you can change them after creation")
    print("Created with square brackets: [item1, item2, item3]")
    
    print("\n1️⃣ Creating Lists")
    print("-" * 40)
    fruits = ["apple", "banana", "cherry"]
    print(f"fruits = {fruits}")
    print(f"  → Type: {type(fruits)}")
    print(f"  → Length: {len(fruits)} items")
    
    print("\n2️⃣ Accessing Items (indexing)")
    print("-" * 40)
    print(f"fruits[0] → {fruits[0]} (first item)")
    print(f"fruits[1] → {fruits[1]} (second item)")
    print(f"fruits[-1] → {fruits[-1]} (last item)")
    
    print("\n3️⃣ Modifying Lists")
    print("-" * 40)
    print(f"Original: {fruits}")
    
    fruits.append("orange")
    print(f"After fruits.append('orange'): {fruits}")
    
    fruits.remove("banana")
    print(f"After fruits.remove('banana'): {fruits}")
    
    fruits[0] = "kiwi"
    print(f"After fruits[0] = 'kiwi': {fruits}")
    
    input("\n✅ Press Enter to return to menu...")


def exercise_lists():
    """Interactive exercise for lists"""
    print("\n" + "="*60)
    print("   🎯 Exercise: Practice with Lists")
    print("="*60)
    
    print("\nCreate your shopping list!")
    shopping = []
    
    print(f"\n✍️ Python: shopping = []")
    print(f"📤 Current list: {shopping}")
    
    for i in range(3):
        item = input(f"\nEnter item #{i+1}: ")
        shopping.append(item)
        print(f"✍️ Python: shopping.append('{item}')")
        print(f"📤 Current list: {shopping}")
    
    print(f"\n✅ Your complete shopping list: {shopping}")
    print(f"✍️ Python: len(shopping) = {len(shopping)} items")
    
    if shopping:
        print(f"\n🔄 Let's modify the list:")
        print(f"  First item: {shopping[0]}")
        print(f"  Last item: {shopping[-1]}")
        
        new_item = input("\nAdd one more item: ")
        shopping.append(new_item)
        print(f"✍️ Python: shopping.append('{new_item}')")
        print(f"📤 Final list: {shopping}")
    
    input("\n✅ Great work! Press Enter to return to menu...")


def demonstrate_dictionaries():
    """Demonstrate dictionaries"""
    print("\n" + "="*60)
    print("   Lesson 5: Dictionaries (Key-Value Pairs)")
    print("="*60)
    
    print("\n📚 What are Dictionaries?")
    print("-" * 40)
    print("Dictionaries store data as key-value pairs")
    print("Each key maps to a value")
    print("Created with curly braces: {key1: value1, key2: value2}")
    
    print("\n1️⃣ Creating Dictionaries")
    print("-" * 40)
    person = {
        "name": "Alice",
        "age": 30,
        "city": "New York"
    }
    print(f"person = {person}")
    print(f"  → Type: {type(person)}")
    
    print("\n2️⃣ Accessing Values")
    print("-" * 40)
    print(f"person['name'] → {person['name']}")
    print(f"person['age'] → {person['age']}")
    print(f"person['city'] → {person['city']}")
    
    print("\n3️⃣ Adding/Modifying Items")
    print("-" * 40)
    print(f"Original: {person}")
    
    person['email'] = "alice@example.com"
    print(f"\nAfter person['email'] = 'alice@example.com':")
    print(f"  → {person}")
    
    person['age'] = 31
    print(f"\nAfter person['age'] = 31:")
    print(f"  → {person}")
    
    print("\n4️⃣ Dictionary Methods")
    print("-" * 40)
    print(f"person.keys() → {list(person.keys())}")
    print(f"person.values() → {list(person.values())}")
    
    input("\n✅ Press Enter to return to menu...")


def exercise_dictionaries():
    """Interactive exercise for dictionaries"""
    print("\n" + "="*60)
    print("   🎯 Exercise: Practice with Dictionaries")
    print("="*60)
    
    print("\nCreate a profile for yourself!")
    
    name = input("\nEnter your name: ")
    age = input("Enter your age: ")
    city = input("Enter your city: ")
    
    profile = {
        "name": name,
        "age": age,
        "city": city
    }
    
    print(f"\n✍️ Python code:")
    print(f"profile = {{")
    print(f"    'name': '{name}',")
    print(f"    'age': '{age}',")
    print(f"    'city': '{city}'")
    print(f"}}")
    
    print(f"\n📤 Your profile: {profile}")
    
    print(f"\n🔍 Accessing values:")
    print(f"  profile['name'] → {profile['name']}")
    print(f"  profile['age'] → {profile['age']}")
    print(f"  profile['city'] → {profile['city']}")
    
    hobby = input("\nAdd your favorite hobby: ")
    profile['hobby'] = hobby
    print(f"\n✍️ Python: profile['hobby'] = '{hobby}'")
    print(f"📤 Updated profile: {profile}")
    
    input("\n✅ Excellent! Press Enter to return to menu...")


def demonstrate_tuples_sets():
    """Demonstrate tuples and sets"""
    print("\n" + "="*60)
    print("   Lesson 6: Tuples & Sets")
    print("="*60)
    
    print("\n📚 TUPLES (Immutable Collections)")
    print("-" * 40)
    print("Tuples are like lists, but CANNOT be changed after creation")
    print("Created with parentheses: (item1, item2, item3)")
    
    print("\n1️⃣ Creating Tuples")
    print("-" * 40)
    coordinates = (10, 20)
    print(f"coordinates = {coordinates}")
    print(f"  → Type: {type(coordinates)}")
    print(f"  → x: {coordinates[0]}, y: {coordinates[1]}")
    
    colors = ("red", "green", "blue")
    print(f"\ncolors = {colors}")
    print(f"  colors[0] → {colors[0]}")
    print(f"  colors[-1] → {colors[-1]}")
    
    print("\n2️⃣ Why Use Tuples?")
    print("-" * 40)
    print("✅ Faster than lists")
    print("✅ Protect data from accidental changes")
    print("✅ Can be used as dictionary keys")
    print("❌ Cannot add, remove, or change items")
    
    print("\n" + "="*60)
    print("\n📚 SETS (Unique Values Only)")
    print("-" * 40)
    print("Sets automatically remove duplicates")
    print("Created with curly braces: {item1, item2, item3}")
    
    print("\n1️⃣ Creating Sets")
    print("-" * 40)
    numbers = {1, 2, 3, 3, 4, 4, 5}
    print(f"numbers = {{1, 2, 3, 3, 4, 4, 5}}")
    print(f"  → Result: {numbers}")
    print(f"  → Notice: Duplicates removed!")
    
    print("\n2️⃣ Set Operations")
    print("-" * 40)
    set_a = {1, 2, 3}
    set_b = {3, 4, 5}
    print(f"set_a = {set_a}")
    print(f"set_b = {set_b}")
    print(f"  set_a | set_b → {set_a | set_b} (union)")
    print(f"  set_a & set_b → {set_a & set_b} (intersection)")
    print(f"  set_a - set_b → {set_a - set_b} (difference)")
    
    input("\n✅ Press Enter to return to menu...")


def exercise_tuples_sets():
    """Interactive exercise for tuples and sets"""
    print("\n" + "="*60)
    print("   🎯 Exercise: Practice with Tuples & Sets")
    print("="*60)
    
    print("\n� Part 1: Tuples for Coordinates")
    print("-" * 40)
    try:
        x = int(input("Enter X coordinate: "))
        y = int(input("Enter Y coordinate: "))
        
        point = (x, y)
        print(f"\n✍️ Python: point = ({x}, {y})")
        print(f"📤 Point: {point}")
        print(f"  Accessing: point[0] = {point[0]}, point[1] = {point[1]}")
    except ValueError:
        print("❌ Please enter valid numbers!")
    
    print("\n" + "="*60)
    print("\n🔢 Part 2: Sets Remove Duplicates")
    print("-" * 40)
    print("Enter 5 numbers (duplicates will be removed):")
    
    numbers = []
    for i in range(5):
        num = input(f"  Number #{i+1}: ")
        numbers.append(num)
    
    unique = set(numbers)
    print(f"\n✍️ Python: numbers = {numbers}")
    print(f"✍️ Python: unique = set(numbers)")
    print(f"📤 Unique values: {unique}")
    print(f"  Original count: {len(numbers)}")
    print(f"  Unique count: {len(unique)}")
    
    if len(numbers) != len(unique):
        print(f"  → Removed {len(numbers) - len(unique)} duplicate(s)!")
    
    input("\n✅ Great job! Press Enter to return to menu...")


### Main Menu to Run Sections ###
def main():
    while True:
        clear_screen()
        print("\n" + "="*60)
        print("   Python Basics: Variables & Data Types - Learning Menu")
        print("="*60)
        print("\n📖 LEARN CONCEPTS (with interactive practice):")
        print("  1. Strings → 2. Practice Strings")
        print("  3. Numbers (int & float) → 4. Practice Numbers")
        print("  5. Booleans (True/False) → 6. Practice Booleans")
        print("  7. Lists → 8. Practice Lists")
        print("  9. Dictionaries → 10. Practice Dictionaries")
        print("  11. Tuples & Sets → 12. Practice Tuples & Sets")
        
        print("\n📊 VISUAL LEARNING AIDS:")
        print("  13. How Variables Work (Memory)")
        print("  14. Data Structures Visualization")
        print("  15. Type Conversion")
        print("  16. String Operations")
        
        print("\n🚀 INTERACTIVE:")
        print("  17. Try It Now - Code Playground")
        
        print("\n  0. Exit")
        print("="*60)
        
        choice = input("Enter your choice (0-17): ")
        
        if choice == "1":
            demonstrate_strings()
        elif choice == "2":
            exercise_strings()
        elif choice == "3":
            demonstrate_numbers()
        elif choice == "4":
            exercise_numbers()
        elif choice == "5":
            demonstrate_booleans()
        elif choice == "6":
            exercise_booleans()
        elif choice == "7":
            demonstrate_lists()
        elif choice == "8":
            exercise_lists()
        elif choice == "9":
            demonstrate_dictionaries()
        elif choice == "10":
            exercise_dictionaries()
        elif choice == "11":
            demonstrate_tuples_sets()
        elif choice == "12":
            exercise_tuples_sets()
        elif choice == "13":
            visualize_variables()
        elif choice == "14":
            visualize_data_structures()
        elif choice == "15":
            visualize_type_conversion()
        elif choice == "16":
            demonstrate_string_operations()
        elif choice == "17":
            try_it_now()
        elif choice == "0":
            print("\n" + "="*60)
            print("Great work! Keep practicing with variables and data types!")
            print("="*60)
            break
        else:
            print("\n⚠ Invalid choice. Please enter a number between 0-17.")
            input("Press Enter to continue...")

if __name__ == "__main__":
    main()