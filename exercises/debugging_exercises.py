"""
Debugging Exercises - Find and Fix the Bugs!
============================================

This module contains intentionally buggy code for learners to debug.
Each exercise focuses on common Python mistakes and syntax errors.
"""

import os
import platform

def clear_screen():
    """Clear the terminal screen for better readability"""
    if platform.system() == "Windows":
        os.system('cls')
    else:
        os.system('clear')


def debug_exercise_1():
    """Exercise 1: Syntax Errors - Missing Colon"""
    print("\n" + "="*60)
    print("🐛 DEBUG EXERCISE 1: Missing Colon")
    print("="*60)
    print("\nBuggy Code:")
    print("""
def greet(name)
    return f"Hello, {name}!"

result = greet("Alice")
print(result)
""")
    
    print("\n❌ Error Message:")
    print("SyntaxError: invalid syntax")
    
    choice = input("\nWould you like to (1) Try to fix it or (2) See solution? ")
    
    if choice == "2":
        print("\n✅ SOLUTION:")
        print("Problem: Missing colon (:) after function definition")
        print("\nFixed Code:")
        print("""
def greet(name):  # ← Added colon here
    return f"Hello, {name}!"

result = greet("Alice")
print(result)
""")
        print("\n🔬 Running fixed code:")
        def greet(name):
            return f"Hello, {name}!"
        result = greet("Alice")
        print(result)
    else:
        print("\n💡 Hint: Check the function definition line")
        print("💡 All function definitions need a colon at the end")
    
    input("\n✅ Press Enter to return to menu...")


def debug_exercise_2():
    """Exercise 2: Indentation Error"""
    print("\n" + "="*60)
    print("🐛 DEBUG EXERCISE 2: Indentation Error")
    print("="*60)
    print("\nBuggy Code:")
    print("""
def calculate_total(price, quantity):
total = price * quantity
    return total

result = calculate_total(10, 5)
print(result)
""")
    
    print("\n❌ Error Message:")
    print("IndentationError: expected an indented block")
    
    choice = input("\nWould you like to (1) Try to fix it or (2) See solution? ")
    
    if choice == "2":
        print("\n✅ SOLUTION:")
        print("Problem: Function body must be indented")
        print("\nFixed Code:")
        print("""
def calculate_total(price, quantity):
    total = price * quantity  # ← Properly indented
    return total

result = calculate_total(10, 5)
print(result)
""")
        print("\n🔬 Running fixed code:")
        def calculate_total(price, quantity):
            total = price * quantity
            return total
        result = calculate_total(10, 5)
        print(f"Total: {result}")
    else:
        print("\n💡 Hint: Python uses indentation to define code blocks")
        print("💡 Function body must be indented (usually 4 spaces)")
    
    input("\n✅ Press Enter to return to menu...")


def debug_exercise_3():
    """Exercise 3: IndexError"""
    print("\n" + "="*60)
    print("🐛 DEBUG EXERCISE 3: Index Out of Range")
    print("="*60)
    print("\nBuggy Code:")
    print("""
fruits = ["apple", "banana", "cherry"]
print(fruits[0])  # First fruit
print(fruits[3])  # Fourth fruit ???
""")
    
    print("\n❌ Error Message:")
    print("IndexError: list index out of range")
    
    choice = input("\nWould you like to (1) Try to fix it or (2) See solution? ")
    
    if choice == "2":
        print("\n✅ SOLUTION:")
        print("Problem: List has only 3 items (indices 0, 1, 2)")
        print("Trying to access index 3 (4th item) causes error")
        print("\nFixed Code:")
        print("""
fruits = ["apple", "banana", "cherry"]
print(fruits[0])  # First fruit - "apple"
print(fruits[2])  # Third fruit - "cherry"

# OR use negative indexing for last item:
print(fruits[-1])  # Last fruit - "cherry"
""")
        print("\n🔬 Running fixed code:")
        fruits = ["apple", "banana", "cherry"]
        print(f"First fruit: {fruits[0]}")
        print(f"Third fruit: {fruits[2]}")
        print(f"Last fruit: {fruits[-1]}")
    else:
        print("\n💡 Hint: Python uses 0-based indexing")
        print("💡 A list with 3 items has indices: 0, 1, 2")
    
    input("\n✅ Press Enter to return to menu...")


def debug_exercise_4():
    """Exercise 4: Type Error"""
    print("\n" + "="*60)
    print("🐛 DEBUG EXERCISE 4: Type Mismatch")
    print("="*60)
    print("\nBuggy Code:")
    print("""
age = "25"
next_year_age = age + 1
print(f"Next year you'll be {next_year_age}")
""")
    
    print("\n❌ Error Message:")
    print("TypeError: can only concatenate str (not 'int') to str")
    
    choice = input("\nWould you like to (1) Try to fix it or (2) See solution? ")
    
    if choice == "2":
        print("\n✅ SOLUTION:")
        print("Problem: Can't add integer to string")
        print("\nFixed Code (Option 1 - Convert to int):")
        print("""
age = "25"
next_year_age = int(age) + 1  # ← Convert string to int
print(f"Next year you'll be {next_year_age}")
""")
        print("\nFixed Code (Option 2 - Use int from start):")
        print("""
age = 25  # ← Store as integer
next_year_age = age + 1
print(f"Next year you'll be {next_year_age}")
""")
        print("\n🔬 Running fixed code:")
        age = 25
        next_year_age = age + 1
        print(f"Next year you'll be {next_year_age}")
    else:
        print("\n💡 Hint: Check the data types")
        print("💡 Use int() to convert string to integer")
    
    input("\n✅ Press Enter to return to menu...")


def debug_exercise_5():
    """Exercise 5: Logical Error"""
    print("\n" + "="*60)
    print("🐛 DEBUG EXERCISE 5: Logical Error")
    print("="*60)
    print("\nBuggy Code:")
    print("""
# Calculate average of three numbers
num1 = 10
num2 = 20
num3 = 30

average = num1 + num2 + num3 / 3
print(f"Average: {average}")
""")
    
    print("\n⚠️ No error, but wrong result!")
    print("Expected: 20.0")
    print("Actual: 40.0")
    
    choice = input("\nWould you like to (1) Try to fix it or (2) See solution? ")
    
    if choice == "2":
        print("\n✅ SOLUTION:")
        print("Problem: Order of operations - division happens before addition")
        print("Calculation: 10 + 20 + (30/3) = 10 + 20 + 10 = 40")
        print("\nFixed Code:")
        print("""
num1 = 10
num2 = 20
num3 = 30

average = (num1 + num2 + num3) / 3  # ← Added parentheses
print(f"Average: {average}")
""")
        print("\n🔬 Running fixed code:")
        num1 = 10
        num2 = 20
        num3 = 30
        average = (num1 + num2 + num3) / 3
        print(f"Average: {average}")
    else:
        print("\n💡 Hint: Remember order of operations (PEMDAS)")
        print("💡 Use parentheses to control calculation order")
    
    input("\n✅ Press Enter to return to menu...")


def debug_exercise_6():
    """Exercise 6: Variable Scope"""
    print("\n" + "="*60)
    print("🐛 DEBUG EXERCISE 6: Variable Scope Error")
    print("="*60)
    print("\nBuggy Code:")
    print("""
def set_name():
    user_name = "Alice"

set_name()
print(user_name)  # Try to use user_name
""")
    
    print("\n❌ Error Message:")
    print("NameError: name 'user_name' is not defined")
    
    choice = input("\nWould you like to (1) Try to fix it or (2) See solution? ")
    
    if choice == "2":
        print("\n✅ SOLUTION:")
        print("Problem: Variable is local to the function")
        print("\nFixed Code (Option 1 - Return value):")
        print("""
def get_name():
    user_name = "Alice"
    return user_name

user_name = get_name()
print(user_name)
""")
        print("\nFixed Code (Option 2 - Global variable):")
        print("""
user_name = ""  # Define outside function

def set_name():
    global user_name
    user_name = "Alice"

set_name()
print(user_name)
""")
        print("\n🔬 Running fixed code:")
        def get_name():
            user_name = "Alice"
            return user_name
        user_name = get_name()
        print(user_name)
    else:
        print("\n💡 Hint: Variables defined in functions are local")
        print("💡 Use return to send values out of functions")
    
    input("\n✅ Press Enter to return to menu...")


def debug_exercise_7():
    """Exercise 7: Infinite Loop"""
    print("\n" + "="*60)
    print("🐛 DEBUG EXERCISE 7: Infinite Loop")
    print("="*60)
    print("\nBuggy Code:")
    print("""
count = 0
while count < 5:
    print(count)
    # Missing: count += 1
""")
    
    print("\n⚠️ This code runs forever!")
    print("count never increases, so condition is always True")
    
    choice = input("\nWould you like to (1) Try to fix it or (2) See solution? ")
    
    if choice == "2":
        print("\n✅ SOLUTION:")
        print("Problem: Loop variable never changes")
        print("\nFixed Code:")
        print("""
count = 0
while count < 5:
    print(count)
    count += 1  # ← Increment counter!
""")
        print("\n🔬 Running fixed code:")
        count = 0
        while count < 5:
            print(count)
            count += 1
    else:
        print("\n💡 Hint: While loop needs a way to eventually become False")
        print("💡 Make sure to update the loop variable")
    
    input("\n✅ Press Enter to return to menu...")


def debug_exercise_8():
    """Exercise 8: Mutable Default Argument"""
    print("\n" + "="*60)
    print("🐛 DEBUG EXERCISE 8: Mutable Default Argument Bug")
    print("="*60)
    print("\nBuggy Code:")
    print("""
def add_item(item, shopping_list=[]):
    shopping_list.append(item)
    return shopping_list

list1 = add_item("apple")
list2 = add_item("banana")
print(list1)  # Expected: ['apple']
print(list2)  # Expected: ['banana']
""")
    
    print("\n⚠️ Unexpected behavior:")
    print("list1: ['apple', 'banana']")
    print("list2: ['apple', 'banana']")
    print("Both lists share the same default list!")
    
    choice = input("\nWould you like to (1) Try to fix it or (2) See solution? ")
    
    if choice == "2":
        print("\n✅ SOLUTION:")
        print("Problem: Default mutable arguments are shared across calls")
        print("\nFixed Code:")
        print("""
def add_item(item, shopping_list=None):
    if shopping_list is None:
        shopping_list = []  # Create new list each time
    shopping_list.append(item)
    return shopping_list

list1 = add_item("apple")
list2 = add_item("banana")
print(list1)  # ['apple']
print(list2)  # ['banana']
""")
        print("\n🔬 Running fixed code:")
        def add_item(item, shopping_list=None):
            if shopping_list is None:
                shopping_list = []
            shopping_list.append(item)
            return shopping_list
        
        list1 = add_item("apple")
        list2 = add_item("banana")
        print(f"list1: {list1}")
        print(f"list2: {list2}")
    else:
        print("\n💡 Hint: Don't use mutable objects (list, dict) as default arguments")
        print("💡 Use None as default, then create the object inside the function")
    
    input("\n✅ Press Enter to return to menu...")


def debug_exercise_9():
    """Exercise 9: Function - Missing Return Statement"""
    print("\n" + "="*60)
    print("🐛 DEBUG EXERCISE 9: Missing Return Statement")
    print("="*60)
    print("\nBuggy Code:")
    print("""
def calculate_discount(price, discount_percent):
    discounted_price = price * (1 - discount_percent / 100)
    # Forgot to return the result!

final_price = calculate_discount(100, 20)
print(f"Final price: ${final_price}")
""")
    
    print("\n❌ Output:")
    print("Final price: $None")
    
    choice = input("\nWould you like to (1) Try to fix it or (2) See solution? ")
    
    if choice == "2":
        print("\n✅ SOLUTION:")
        print("Problem: Function doesn't return a value, so it returns None by default")
        print("\nFixed Code:")
        print("""
def calculate_discount(price, discount_percent):
    discounted_price = price * (1 - discount_percent / 100)
    return discounted_price  # ← Added return statement

final_price = calculate_discount(100, 20)
print(f"Final price: ${final_price}")
""")
        print("\n🔬 Running fixed code:")
        def calculate_discount(price, discount_percent):
            discounted_price = price * (1 - discount_percent / 100)
            return discounted_price
        
        final_price = calculate_discount(100, 20)
        print(f"Final price: ${final_price}")
    else:
        print("\n💡 Hint: Functions without a return statement return None")
        print("💡 Always return the result if you need to use it later")
    
    input("\n✅ Press Enter to return to menu...")


def debug_exercise_10():
    """Exercise 10: Function - Modifying Global Variable"""
    print("\n" + "="*60)
    print("🐛 DEBUG EXERCISE 10: Modifying Global Variable")
    print("="*60)
    print("\nBuggy Code:")
    print("""
counter = 0

def increment_counter():
    counter = counter + 1  # Error!
    return counter

result = increment_counter()
print(result)
""")
    
    print("\n❌ Error Message:")
    print("UnboundLocalError: local variable 'counter' referenced before assignment")
    
    choice = input("\nWould you like to (1) Try to fix it or (2) See solution? ")
    
    if choice == "2":
        print("\n✅ SOLUTION:")
        print("Problem: Assigning to 'counter' makes it local, but we try to read it first")
        print("\nFixed Code (Option 1 - Use global):")
        print("""
counter = 0

def increment_counter():
    global counter  # ← Declare as global
    counter = counter + 1
    return counter

result = increment_counter()
print(result)
""")
        print("\nFixed Code (Option 2 - Better: Use parameter and return):")
        print("""
counter = 0

def increment_counter(count):
    return count + 1

counter = increment_counter(counter)
print(counter)
""")
        print("\n🔬 Running fixed code (Option 2):")
        counter = 0
        def increment_counter(count):
            return count + 1
        counter = increment_counter(counter)
        print(counter)
    else:
        print("\n💡 Hint: Use 'global' keyword or pass value as parameter")
        print("💡 Best practice: Avoid global variables, use parameters instead")
    
    input("\n✅ Press Enter to return to menu...")


def debug_exercise_11():
    """Exercise 11: Function - Incorrect Recursion (Missing Base Case)"""
    print("\n" + "="*60)
    print("🐛 DEBUG EXERCISE 11: Infinite Recursion")
    print("="*60)
    print("\nBuggy Code:")
    print("""
def countdown(n):
    print(n)
    countdown(n - 1)  # No stopping condition!

countdown(5)
""")
    
    print("\n❌ Error Message:")
    print("RecursionError: maximum recursion depth exceeded")
    
    choice = input("\nWould you like to (1) Try to fix it or (2) See solution? ")
    
    if choice == "2":
        print("\n✅ SOLUTION:")
        print("Problem: Missing base case causes infinite recursion")
        print("\nFixed Code:")
        print("""
def countdown(n):
    if n <= 0:  # ← Base case to stop recursion
        print("Blastoff!")
        return
    print(n)
    countdown(n - 1)

countdown(5)
""")
        print("\n🔬 Running fixed code:")
        def countdown(n):
            if n <= 0:
                print("Blastoff!")
                return
            print(n)
            countdown(n - 1)
        countdown(5)
    else:
        print("\n💡 Hint: Every recursive function needs a base case to stop")
        print("💡 Add a condition to check when to stop calling itself")
    
    input("\n✅ Press Enter to return to menu...")


def debug_exercise_12():
    """Exercise 12: Class - Missing __init__ Parameter"""
    print("\n" + "="*60)
    print("🐛 DEBUG EXERCISE 12: Missing self in Class Method")
    print("="*60)
    print("\nBuggy Code:")
    print("""
class Person:
    def __init__(name, age):  # Missing 'self'!
        self.name = name
        self.age = age

p = Person("Alice", 25)
""")
    
    print("\n❌ Error Message:")
    print("TypeError: __init__() takes 2 positional arguments but 3 were given")
    
    choice = input("\nWould you like to (1) Try to fix it or (2) See solution? ")
    
    if choice == "2":
        print("\n✅ SOLUTION:")
        print("Problem: Missing 'self' parameter in __init__ method")
        print("\nFixed Code:")
        print("""
class Person:
    def __init__(self, name, age):  # ← Added 'self'
        self.name = name
        self.age = age

p = Person("Alice", 25)
print(f"{p.name} is {p.age} years old")
""")
        print("\n🔬 Running fixed code:")
        class Person:
            def __init__(self, name, age):
                self.name = name
                self.age = age
        
        p = Person("Alice", 25)
        print(f"{p.name} is {p.age} years old")
    else:
        print("\n💡 Hint: All instance methods must have 'self' as first parameter")
        print("💡 'self' represents the instance of the class")
    
    input("\n✅ Press Enter to return to menu...")


def debug_exercise_13():
    """Exercise 13: Class - Accessing Instance Variable Without self"""
    print("\n" + "="*60)
    print("🐛 DEBUG EXERCISE 13: Forgetting 'self' When Accessing Attributes")
    print("="*60)
    print("\nBuggy Code:")
    print("""
class BankAccount:
    def __init__(self, balance):
        self.balance = balance
    
    def deposit(self, amount):
        balance = balance + amount  # Missing 'self.'!
        print(f"New balance: {balance}")

account = BankAccount(100)
account.deposit(50)
""")
    
    print("\n❌ Error Message:")
    print("UnboundLocalError: local variable 'balance' referenced before assignment")
    
    choice = input("\nWould you like to (1) Try to fix it or (2) See solution? ")
    
    if choice == "2":
        print("\n✅ SOLUTION:")
        print("Problem: Need 'self.' to access instance variables")
        print("\nFixed Code:")
        print("""
class BankAccount:
    def __init__(self, balance):
        self.balance = balance
    
    def deposit(self, amount):
        self.balance = self.balance + amount  # ← Added 'self.'
        print(f"New balance: {self.balance}")

account = BankAccount(100)
account.deposit(50)
""")
        print("\n🔬 Running fixed code:")
        class BankAccount:
            def __init__(self, balance):
                self.balance = balance
            
            def deposit(self, amount):
                self.balance = self.balance + amount
                print(f"New balance: {self.balance}")
        
        account = BankAccount(100)
        account.deposit(50)
    else:
        print("\n💡 Hint: Use 'self.variable_name' to access instance variables")
        print("💡 Without 'self.', Python thinks it's a local variable")
    
    input("\n✅ Press Enter to return to menu...")


def debug_exercise_14():
    """Exercise 14: Class - Calling Method Without Parentheses"""
    print("\n" + "="*60)
    print("🐛 DEBUG EXERCISE 14: Forgetting Parentheses in Method Call")
    print("="*60)
    print("\nBuggy Code:")
    print("""
class Calculator:
    def __init__(self, value):
        self.value = value
    
    def double(self):
        return self.value * 2

calc = Calculator(5)
result = calc.double  # Missing parentheses!
print(f"Result: {result}")
""")
    
    print("\n❌ Output:")
    print("Result: <bound method Calculator.double of <__main__.Calculator object>>")
    
    choice = input("\nWould you like to (1) Try to fix it or (2) See solution? ")
    
    if choice == "2":
        print("\n✅ SOLUTION:")
        print("Problem: Forgot to call method with () - got method object instead")
        print("\nFixed Code:")
        print("""
class Calculator:
    def __init__(self, value):
        self.value = value
    
    def double(self):
        return self.value * 2

calc = Calculator(5)
result = calc.double()  # ← Added parentheses
print(f"Result: {result}")
""")
        print("\n🔬 Running fixed code:")
        class Calculator:
            def __init__(self, value):
                self.value = value
            
            def double(self):
                return self.value * 2
        
        calc = Calculator(5)
        result = calc.double()
        print(f"Result: {result}")
    else:
        print("\n💡 Hint: Use () to call methods, even if they take no arguments")
        print("💡 Without (), you get a reference to the method itself")
    
    input("\n✅ Press Enter to return to menu...")


def debug_exercise_15():
    """Exercise 15: Class - Incorrect Super() Call"""
    print("\n" + "="*60)
    print("🐛 DEBUG EXERCISE 15: Incorrect Inheritance Setup")
    print("="*60)
    print("\nBuggy Code:")
    print("""
class Animal:
    def __init__(self, name):
        self.name = name

class Dog(Animal):
    def __init__(self, name, breed):
        self.breed = breed  # Forgot to call parent __init__!

dog = Dog("Buddy", "Labrador")
print(f"{dog.name} is a {dog.breed}")  # Error!
""")
    
    print("\n❌ Error Message:")
    print("AttributeError: 'Dog' object has no attribute 'name'")
    
    choice = input("\nWould you like to (1) Try to fix it or (2) See solution? ")
    
    if choice == "2":
        print("\n✅ SOLUTION:")
        print("Problem: Child class didn't call parent's __init__")
        print("\nFixed Code:")
        print("""
class Animal:
    def __init__(self, name):
        self.name = name

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)  # ← Call parent __init__
        self.breed = breed

dog = Dog("Buddy", "Labrador")
print(f"{dog.name} is a {dog.breed}")
""")
        print("\n🔬 Running fixed code:")
        class Animal:
            def __init__(self, name):
                self.name = name

        class Dog(Animal):
            def __init__(self, name, breed):
                super().__init__(name)
                self.breed = breed
        
        dog = Dog("Buddy", "Labrador")
        print(f"{dog.name} is a {dog.breed}")
    else:
        print("\n💡 Hint: Use super().__init__() to call parent class constructor")
        print("💡 This initializes inherited attributes")
    
    input("\n✅ Press Enter to return to menu...")


def debug_quiz():
    """Quiz to test debugging skills"""
    print("\n" + "="*60)
    print("🎯 DEBUGGING QUIZ - Find the Bug!")
    print("="*60)
    
    score = 0
    
    # Question 1
    print("\nQ1: What's wrong with this code?")
    print("if x = 5:")
    print("    print('x is 5')")
    print("\n1. Missing colon")
    print("2. Should use == for comparison")
    print("3. Wrong indentation")
    answer = input("Your answer (1-3): ")
    if answer == "2":
        print("✓ Correct! = is assignment, == is comparison")
        score += 1
    else:
        print("✗ Incorrect. = assigns a value, == compares values")
    
    # Question 2
    print("\nQ2: What's the error here?")
    print("my_list = [1, 2, 3]")
    print("print(my_list[3])")
    print("\n1. SyntaxError")
    print("2. IndexError")
    print("3. TypeError")
    answer = input("Your answer (1-3): ")
    if answer == "2":
        print("✓ Correct! Index 3 doesn't exist (only 0, 1, 2)")
        score += 1
    else:
        print("✗ Incorrect. IndexError - trying to access non-existent index")
    
    # Question 3
    print("\nQ3: Why doesn't this work?")
    print("num = '10'")
    print("result = num + 5")
    print("\n1. Can't add int to string")
    print("2. Missing parentheses")
    print("3. Wrong variable name")
    answer = input("Your answer (1-3): ")
    if answer == "1":
        print("✓ Correct! Need to convert: int(num) + 5")
        score += 1
    else:
        print("✗ Incorrect. TypeError - can't add integer to string")
    
    print(f"\n{'='*60}")
    print(f"Your score: {score}/3")
    if score == 3:
        print("🏆 Perfect! You're a debugging expert!")
    elif score >= 2:
        print("⭐ Great job! Keep practicing!")
    else:
        print("📚 Review the exercises to improve!")
    print(f"{'='*60}")
    
    input("\n✅ Press Enter to return to menu...")


def main():
    """Main menu for debugging exercises"""
    while True:
        clear_screen()
        print("\n" + "="*65)
        print("         🐛 DEBUGGING EXERCISES - Find & Fix Bugs!")
        print("="*65)
        print("\nBasic Python Bugs:")
        print("  1. Missing Colon (Syntax Error)")
        print("  2. Indentation Error")
        print("  3. Index Out of Range")
        print("  4. Type Mismatch Error")
        print("  5. Logical Error (Wrong Calculation)")
        print("  6. Variable Scope Error")
        print("  7. Infinite Loop")
        print("  8. Mutable Default Argument Bug")
        print("\nFunction Bugs:")
        print("  9. Missing Return Statement")
        print("  10. Modifying Global Variable Error")
        print("  11. Infinite Recursion (Missing Base Case)")
        print("\nClass/OOP Bugs:")
        print("  12. Missing 'self' in __init__")
        print("  13. Forgetting 'self.' for Attributes")
        print("  14. Forgetting () in Method Call")
        print("  15. Incorrect Super() Call")
        print("\nAssessment:")
        print("  16. Take Debugging Quiz")
        print("\n  0. Exit")
        print("="*65)
        
        choice = input("Enter your choice (0-16): ")
        
        if choice == "1":
            debug_exercise_1()
        elif choice == "2":
            debug_exercise_2()
        elif choice == "3":
            debug_exercise_3()
        elif choice == "4":
            debug_exercise_4()
        elif choice == "5":
            debug_exercise_5()
        elif choice == "6":
            debug_exercise_6()
        elif choice == "7":
            debug_exercise_7()
        elif choice == "8":
            debug_exercise_8()
        elif choice == "9":
            debug_exercise_9()
        elif choice == "10":
            debug_exercise_10()
        elif choice == "11":
            debug_exercise_11()
        elif choice == "12":
            debug_exercise_12()
        elif choice == "13":
            debug_exercise_13()
        elif choice == "14":
            debug_exercise_14()
        elif choice == "15":
            debug_exercise_15()
        elif choice == "16":
            debug_quiz()
        elif choice == "0":
            print("\n" + "="*65)
            print("Great debugging practice! Keep finding those bugs! 🐛")
            print("="*65)
            break
        else:
            print("\n⚠ Invalid choice. Please enter a number between 0-16.")


if __name__ == "__main__":
    main()
