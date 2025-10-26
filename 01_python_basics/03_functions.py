"""
Python Basics: Functions
========================

This module covers function definition, parameters, return values, and scope.
Includes interactive exercises to master Python functions.
"""

import os
import platform

def clear_screen():
    """Clear the terminal screen for better readability"""
    if platform.system() == "Windows":
        os.system('cls')
    else:
        os.system('clear')


def visualize_function_call():
    """Visual demonstration of how function calls work"""
    print("\n--- Visual Learning: Function Call Mechanism ---")
    print("""
How a function call works:

def greet(name):
    return f"Hello, {name}!"

result = greet("Alice")

Execution Flow:
┌──────────────────────┐
│   Main Program       │
│   result = greet()   │
└──────────┬───────────┘
           │ Call function
           ▼
    ┌──────────────────┐
    │  Function: greet │
    │  Parameter: name │
    │  Value: "Alice"  │
    └──────┬───────────┘
           │ Execute
           ▼
    ┌──────────────────┐
    │ return "Hello,   │
    │        Alice!"   │
    └──────┬───────────┘
           │ Return value
           ▼
    ┌──────────────────┐
    │ result = "Hello, │
    │          Alice!" │
    └──────────────────┘

Memory During Call:
    Stack Frame:
    ┌─────────────────────┐
    │ greet("Alice")      │ ← Active
    │  name = "Alice"     │
    ├─────────────────────┤
    │ Main Program        │
    │  result = ?         │
    └─────────────────────┘
    
After Return:
    ┌─────────────────────┐
    │ Main Program        │
    │ result = "Hello,    │
    │          Alice!"    │
    └─────────────────────┘
""")
    input("Press Enter to continue...")


def visualize_parameters():
    """Visual demonstration of parameters and arguments"""
    print("\n--- Visual Learning: Parameters vs Arguments ---")
    print("""
Understanding Parameters and Arguments:

def calculate(x, y, operation='+'):
              └┬┘ └┬┘ └──────┬──────┘
           param1 param2   param3 (with default)

calculate(5, 3, '*')
          └┬┘└┬┘ └┬┘
         arg1 arg2 arg3

Parameter Passing:
    Definition:                    Call:
    ┌──────────────┐              ┌──────────────┐
    │ x (empty)    │◄─────────────│ 5            │
    │ y (empty)    │◄─────────────│ 3            │
    │ operation='+' │◄─────────────│ '*'          │
    └──────────────┘              └──────────────┘

Types of Parameters:

1. Positional: Must be in correct order
   def func(a, b, c):
   func(1, 2, 3)  ✓
   func(1, 3, 2)  ✓ but different!

2. Keyword: Can be in any order
   func(c=3, a=1, b=2)  ✓

3. Default: Optional parameters
   def func(a, b=10):
   func(5)      → a=5, b=10
   func(5, 20)  → a=5, b=20

4. *args: Variable positional arguments
   def func(*args):
   func(1, 2, 3, 4, 5)  → args = (1,2,3,4,5)

5. **kwargs: Variable keyword arguments
   def func(**kwargs):
   func(a=1, b=2, c=3)  → kwargs = {'a':1, 'b':2, 'c':3}
""")
    input("Press Enter to continue...")


def visualize_scope():
    """Visual demonstration of variable scope"""
    print("\n--- Visual Learning: Variable Scope ---")
    print("""
Understanding Scope (LEGB Rule):
Local → Enclosing → Global → Built-in

Example Code:
    global_var = "I'm global"
    
    def outer():
        enclosing_var = "I'm enclosing"
        
        def inner():
            local_var = "I'm local"
            print(local_var)      # Local
            print(enclosing_var)  # Enclosing
            print(global_var)     # Global

Scope Visualization:
┌─────────────────────────────────────────┐
│ GLOBAL SCOPE                            │
│ global_var = "I'm global"               │
│                                         │
│  ┌──────────────────────────────────┐  │
│  │ ENCLOSING SCOPE (outer)          │  │
│  │ enclosing_var = "I'm enclosing"  │  │
│  │                                  │  │
│  │  ┌───────────────────────────┐  │  │
│  │  │ LOCAL SCOPE (inner)       │  │  │
│  │  │ local_var = "I'm local"   │  │  │
│  │  │                           │  │  │
│  │  │ Can access:               │  │  │
│  │  │ ✓ local_var              │  │  │
│  │  │ ✓ enclosing_var ──┐      │  │  │
│  │  │ ✓ global_var ──┐  │      │  │  │
│  │  └────────────────┼──┼──────┘  │  │
│  │                   │  │          │  │
│  └───────────────────┼──┼──────────┘  │
│                      │  │              │
└──────────────────────┼──┼──────────────┘
                       │  │
    Access outer scopes─┴──┘

Variable Lookup Order:
    1. Local scope first
    2. Then enclosing function scopes
    3. Then global scope
    4. Finally built-in scope
    5. If not found → NameError
""")
    
    print("\n🔬 Live Example:")
    x = "global x"
    
    def outer():
        x = "enclosing x"
        
        def inner():
            x = "local x"
            print(f"  Inner sees: {x}")
        
        inner()
        print(f"  Outer sees: {x}")
    
    outer()
    print(f"  Global sees: {x}")
    
    input("\nPress Enter to continue...")


def visualize_recursion():
    """Visual demonstration of recursion"""
    print("\n--- Visual Learning: How Recursion Works ---")
    print("""
Recursion: A function calling itself

Example: factorial(3)

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n-1)

Call Stack Visualization:

factorial(3)
│
├─► 3 * factorial(2)
│        │
│        ├─► 2 * factorial(1)
│        │        │
│        │        └─► return 1
│        │
│        └─► 2 * 1 = 2
│
└─► 3 * 2 = 6

Stack Frames (Growing):
┌─────────────────┐
│ factorial(3)    │
│ n=3, waiting... │
├─────────────────┤
│ factorial(2)    │
│ n=2, waiting... │
├─────────────────┤
│ factorial(1)    │ ← Base case reached!
│ n=1, return 1   │
└─────────────────┘

Stack Frames (Unwinding):
┌─────────────────┐
│ factorial(3)    │
│ return 3 * 2=6  │ ← Final result
├─────────────────┤
│ factorial(2)    │
│ return 2 * 1=2  │
└─────────────────┘

Important Recursion Rules:
1. Must have BASE CASE (stopping condition)
2. Each call must move toward base case
3. Stack can overflow if too deep
""")
    
    print("\n🔬 Live Example - Countdown:")
    def countdown(n):
        if n <= 0:
            print("  🚀 Blastoff!")
        else:
            print(f"  {n}...")
            countdown(n - 1)
    
    countdown(5)
    
    input("\nPress Enter to continue...")


def visualize_lambda():
    """Visual demonstration of lambda functions"""
    print("\n--- Visual Learning: Lambda Functions ---")
    print("""
Lambda: Anonymous (unnamed) functions

Regular Function:          Lambda Equivalent:
def square(x):            square = lambda x: x**2
    return x**2

Anatomy of a Lambda:
    lambda x, y: x + y
    └──┬─┘ └┬┘  └──┬──┘
    keyword │     │
         params  expression (auto-returned)

Common Use Cases:

1. With map() - Apply to all items:
   numbers = [1, 2, 3, 4, 5]
   doubled = list(map(lambda x: x*2, numbers))
   
   Visualization:
   [1, 2, 3, 4, 5]
    │  │  │  │  │
    ↓  ↓  ↓  ↓  ↓  (lambda x: x*2)
   [2, 4, 6, 8, 10]

2. With filter() - Keep items matching condition:
   numbers = [1, 2, 3, 4, 5]
   evens = list(filter(lambda x: x%2==0, numbers))
   
   Visualization:
   [1, 2, 3, 4, 5]
    ✗  ✓  ✗  ✓  ✗  (lambda x: x%2==0)
      [2,    4]

3. With sorted() - Custom sorting:
   people = [('Alice', 25), ('Bob', 30), ('Charlie', 20)]
   sorted_by_age = sorted(people, key=lambda x: x[1])
   
   Sort by:     ('Alice', 25)  →  25
                ('Bob', 30)     →  30
                ('Charlie', 20) →  20
   Result: [('Charlie', 20), ('Alice', 25), ('Bob', 30)]

Lambda vs Regular Function:
    ┌─────────────────────┐  ┌──────────────────────┐
    │ Lambda              │  │ Regular Function      │
    ├─────────────────────┤  ├──────────────────────┤
    │ ✓ One-liners        │  │ ✓ Multiple statements│
    │ ✓ Quick operations  │  │ ✓ Complex logic      │
    │ ✓ Inside other funcs│  │ ✓ Docstrings         │
    │ ✗ No statements     │  │ ✓ Reusable           │
    └─────────────────────┘  └──────────────────────┘
""")
    
    print("\n🔬 Live Examples:")
    numbers = [1, 2, 3, 4, 5]
    print(f"Original: {numbers}")
    print(f"Doubled: {list(map(lambda x: x*2, numbers))}")
    print(f"Squared: {list(map(lambda x: x**2, numbers))}")
    print(f"Even only: {list(filter(lambda x: x%2==0, numbers))}")
    
    input("\nPress Enter to continue...")


def try_it_now_functions():
    """Interactive playground for functions"""
    print("\n" + "="*60)
    print("      🚀 TRY IT NOW - Functions Playground")
    print("="*60)
    print("\nExperiment with functions, parameters, and scope!")
    print("\nType 'exit' to return to main menu")
    print("Type 'help' for examples")
    print("="*60)
    
    user_namespace = {}
    
    while True:
        try:
            code = input("\n>>> ")
            
            if code.lower() == 'exit':
                print("Exiting playground...")
                break
            elif code.lower() == 'help':
                print("\n📚 Example commands to try:")
                print("\nDefine Functions:")
                print("  def greet(name): return f'Hello, {name}!'")
                print("  greet('Alice')")
                print("\nLambda Functions:")
                print("  square = lambda x: x**2")
                print("  square(5)")
                print("\nWith map/filter:")
                print("  list(map(lambda x: x*2, [1,2,3]))")
                print("  list(filter(lambda x: x>5, [1,5,10,15]))")
                print("\nRecursion:")
                print("  def factorial(n): return 1 if n<=1 else n*factorial(n-1)")
                print("  factorial(5)")
                continue
            elif code.strip() == '':
                continue
            
            try:
                result = eval(code, {"__builtins__": __builtins__}, user_namespace)
                if result is not None:
                    print(result)
                    user_namespace['_'] = result
            except SyntaxError:
                exec(code, {"__builtins__": __builtins__}, user_namespace)
                
        except Exception as e:
            print(f"❌ Error: {type(e).__name__}: {e}")
            print("💡 Tip: Check your syntax and try again")


def demonstrate_basic_functions():
    """Demonstrate basic function definition and calling"""
    print("\n--- Basic Function Definition ---")
    
    def greet():
        """A simple greeting function"""
        return "Hello, World!"
    
    print("Function: greet()")
    print(f"Output: {greet()}")
    print("\nFunctions are reusable blocks of code that perform specific tasks.")


def demonstrate_parameters():
    """Demonstrate functions with parameters"""
    print("\n--- Functions with Parameters ---")
    
    def greet_person(name):
        """Greet a specific person"""
        return f"Hello, {name}!"
    
    print("Function: greet_person(name)")
    print(f"greet_person('Alice') → {greet_person('Alice')}")
    print(f"greet_person('Bob') → {greet_person('Bob')}")
    
    print("\n--- Multiple Parameters with Defaults ---")
    
    def introduce(name, age, city="Unknown"):
        """Introduce a person with default parameter"""
        return f"Hi, I'm {name}, {age} years old, from {city}"
    
    print("Function: introduce(name, age, city='Unknown')")
    print(f"introduce('Charlie', 25) → {introduce('Charlie', 25)}")
    print(f"introduce('Diana', 30, 'Paris') → {introduce('Diana', 30, 'Paris')}")


def demonstrate_return_values():
    """Demonstrate return values"""
    print("\n--- Functions with Return Values ---")
    
    def add_numbers(a, b):
        """Add two numbers and return the result"""
        result = a + b
        return result
    
    sum_result = add_numbers(5, 3)
    print(f"add_numbers(5, 3) → {sum_result}")
    
    print("\n--- Returning Multiple Values ---")
    
    def get_name_parts(full_name):
        """Split full name into first and last name"""
        parts = full_name.split()
        first_name = parts[0]
        last_name = parts[-1] if len(parts) > 1 else ""
        return first_name, last_name
    
    first, last = get_name_parts("John Doe")
    print(f"get_name_parts('John Doe') → First: {first}, Last: {last}")


def demonstrate_args_kwargs():
    """Demonstrate *args and **kwargs"""
    print("\n--- Variable Arguments (*args) ---")
    
    def sum_all(*numbers):
        """Sum any number of arguments"""
        total = 0
        for num in numbers:
            total += num
        return total
    
    print("Function: sum_all(*numbers)")
    print(f"sum_all(1, 2, 3) → {sum_all(1, 2, 3)}")
    print(f"sum_all(1, 2, 3, 4, 5) → {sum_all(1, 2, 3, 4, 5)}")
    
    print("\n--- Keyword Arguments (**kwargs) ---")
    
    def create_profile(**info):
        """Create a profile from keyword arguments"""
        profile = "Profile:\n"
        for key, value in info.items():
            profile += f"  {key}: {value}\n"
        return profile
    
    print("Function: create_profile(**info)")
    result = create_profile(name="Eve", age=28, profession="Engineer", city="Seattle")
    print(result)


def demonstrate_lambda():
    """Demonstrate lambda functions"""
    print("\n--- Lambda Functions (Anonymous Functions) ---")
    
    square = lambda x: x ** 2
    print("Lambda: square = lambda x: x ** 2")
    print(f"square(4) → {square(4)}")
    
    print("\n--- Lambda with Built-in Functions ---")
    numbers = [1, 2, 3, 4, 5]
    
    squared_numbers = list(map(lambda x: x**2, numbers))
    print(f"map(lambda x: x**2, {numbers}) → {squared_numbers}")
    
    even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
    print(f"filter(lambda x: x % 2 == 0, {numbers}) → {even_numbers}")


def demonstrate_scope():
    """Demonstrate variable scope"""
    print("\n--- Variable Scope ---")
    
    global_var = "I'm global"
    
    def scope_demo():
        local_var = "I'm local"
        print(f"  Inside function - global: {global_var}")
        print(f"  Inside function - local: {local_var}")
    
    print("Calling scope_demo():")
    scope_demo()
    print(f"Outside function - global: {global_var}")
    print("(local_var is not accessible outside the function)")


def demonstrate_recursion():
    """Demonstrate recursive functions"""
    print("\n--- Recursive Functions ---")
    
    def factorial(n):
        """Calculate factorial recursively"""
        if n == 0 or n == 1:
            return 1
        else:
            return n * factorial(n - 1)
    
    print("Function: factorial(n)")
    print("Recursion: A function calling itself")
    for i in range(6):
        print(f"  factorial({i}) → {factorial(i)}")


def demonstrate_higher_order():
    """Demonstrate functions as first-class objects"""
    print("\n--- Higher-Order Functions ---")
    print("Functions can be passed as arguments to other functions")
    
    def multiply(x, y):
        return x * y
    
    def apply_operation(func, a, b):
        """Apply a function to two arguments"""
        return func(a, b)
    
    result = apply_operation(multiply, 4, 5)
    print(f"apply_operation(multiply, 4, 5) → {result}")


def exercise_create_function():
    """Interactive exercise: Create your own function"""
    print("\n--- Exercise: Create Your Own Function ---")
    print("Let's create a function that calculates the area of a rectangle")
    
    choice = input("\nWould you like to (1) See solution or (2) Try yourself? Enter 1 or 2: ")
    
    if choice == "1":
        print("\nSolution:")
        print("```python")
        print("def calculate_area(width, height):")
        print("    '''Calculate area of a rectangle'''")
        print("    return width * height")
        print("```")
        
        def calculate_area(width, height):
            return width * height
        
        print(f"\nTest: calculate_area(5, 10) → {calculate_area(5, 10)}")
    else:
        print("\nGreat! Try creating the function yourself.")
        print("Hint: def calculate_area(width, height):")
        print("Hint: Return width * height")


def exercise_average_function():
    """Interactive exercise: Create average function"""
    print("\n--- Exercise: Calculate Average ---")
    print("Create a function that takes a list of numbers and returns the average")
    
    choice = input("\nShow solution? (yes/no): ").lower()
    
    if choice == "yes":
        print("\nSolution:")
        print("```python")
        print("def calculate_average(numbers):")
        print("    if len(numbers) == 0:")
        print("        return 0")
        print("    return sum(numbers) / len(numbers)")
        print("```")
        
        def calculate_average(numbers):
            if len(numbers) == 0:
                return 0
            return sum(numbers) / len(numbers)
        
        test_numbers = [85, 92, 78, 90, 88]
        print(f"\nTest: calculate_average({test_numbers})")
        print(f"Result: {calculate_average(test_numbers):.2f}")
    else:
        print("\nHints:")
        print("  - Use sum() function to add all numbers")
        print("  - Use len() to get count of numbers")
        print("  - Don't forget to handle empty list!")


def exercise_prime_checker():
    """Interactive exercise: Prime number checker"""
    print("\n--- Exercise: Prime Number Checker ---")
    print("Create a function that checks if a number is prime")
    
    choice = input("\nShow solution? (yes/no): ").lower()
    
    if choice == "yes":
        print("\nSolution:")
        print("```python")
        print("def is_prime(n):")
        print("    if n < 2:")
        print("        return False")
        print("    for i in range(2, int(n**0.5) + 1):")
        print("        if n % i == 0:")
        print("            return False")
        print("    return True")
        print("```")
        
        def is_prime(n):
            if n < 2:
                return False
            for i in range(2, int(n**0.5) + 1):
                if n % i == 0:
                    return False
            return True
        
        print("\nTest cases:")
        test_nums = [2, 3, 4, 7, 10, 13, 15, 17]
        for num in test_nums:
            print(f"  is_prime({num}) → {is_prime(num)}")
    else:
        print("\nHints:")
        print("  - Numbers less than 2 are not prime")
        print("  - Check divisibility from 2 to √n")
        print("  - If any number divides evenly, it's not prime")


def exercise_fibonacci():
    """Interactive exercise: Fibonacci sequence"""
    print("\n--- Exercise: Fibonacci Sequence ---")
    print("Create a recursive function to calculate Fibonacci numbers")
    print("Fibonacci: 0, 1, 1, 2, 3, 5, 8, 13, 21, ...")
    
    choice = input("\nShow solution? (yes/no): ").lower()
    
    if choice == "yes":
        print("\nSolution:")
        print("```python")
        print("def fibonacci(n):")
        print("    if n <= 0:")
        print("        return 0")
        print("    elif n == 1:")
        print("        return 1")
        print("    else:")
        print("        return fibonacci(n-1) + fibonacci(n-2)")
        print("```")
        
        def fibonacci(n):
            if n <= 0:
                return 0
            elif n == 1:
                return 1
            else:
                return fibonacci(n-1) + fibonacci(n-2)
        
        print("\nFirst 10 Fibonacci numbers:")
        for i in range(10):
            print(f"  fibonacci({i}) → {fibonacci(i)}")
    else:
        print("\nHints:")
        print("  - Base case: fib(0)=0, fib(1)=1")
        print("  - Recursive case: fib(n) = fib(n-1) + fib(n-2)")


def quiz_mode():
    """Interactive quiz to test understanding"""
    print("\n--- Functions Quiz ---")
    score = 0
    
    # Question 1
    print("\nQ1: What does the 'return' statement do?")
    print("1. Prints a value")
    print("2. Sends a value back to the caller")
    print("3. Stops the program")
    answer = input("Your answer (1-3): ")
    if answer == "2":
        print("✓ Correct!")
        score += 1
    else:
        print("✗ Incorrect. 'return' sends a value back to the caller.")
    
    # Question 2
    print("\nQ2: What is a lambda function?")
    print("1. A function with no name")
    print("2. An anonymous one-line function")
    print("3. A function that returns multiple values")
    answer = input("Your answer (1-3): ")
    if answer == "2":
        print("✓ Correct!")
        score += 1
    else:
        print("✗ Incorrect. Lambda is an anonymous one-line function.")
    
    # Question 3
    print("\nQ3: What does *args allow?")
    print("1. Keyword arguments")
    print("2. Variable number of positional arguments")
    print("3. Default parameter values")
    answer = input("Your answer (1-3): ")
    if answer == "2":
        print("✓ Correct!")
        score += 1
    else:
        print("✗ Incorrect. *args allows variable number of positional arguments.")
    
    # Question 4
    print("\nQ4: What is recursion?")
    print("1. A function calling another function")
    print("2. A function calling itself")
    print("3. A function with multiple returns")
    answer = input("Your answer (1-3): ")
    if answer == "2":
        print("✓ Correct!")
        score += 1
    else:
        print("✗ Incorrect. Recursion is when a function calls itself.")
    
    print(f"\n{'='*40}")
    print(f"Your score: {score}/4")
    if score == 4:
        print("Excellent! You mastered functions!")
    elif score >= 3:
        print("Great job! Review the topics you missed.")
    else:
        print("Keep practicing! Review the demonstrations.")
    print(f"{'='*40}")


### Main Menu to Run Sections ###
def main():
    """Main function with interactive menu"""
    while True:
        clear_screen()
        print("\n" + "="*60)
        print("      Python Basics: Functions - Learning Menu")
        print("="*60)
        print("\nDemonstrations:")
        print("  1. Basic Functions")
        print("  2. Function Parameters")
        print("  3. Return Values")
        print("  4. *args and **kwargs")
        print("  5. Lambda Functions")
        print("  6. Variable Scope")
        print("  7. Recursion")
        print("  8. Higher-Order Functions")
        print("\nVisual Learning Aids:")
        print("  14. 📊 Function Call Mechanism")
        print("  15. 📊 Parameters vs Arguments")
        print("  16. 📊 Variable Scope (LEGB Rule)")
        print("  17. 📊 Recursion Stack Visualization")
        print("  18. 📊 Lambda Functions Explained")
        print("\nInteractive Practice:")
        print("  9. Create Your Own Function")
        print("  10. Calculate Average Exercise")
        print("  11. Prime Number Checker")
        print("  12. Fibonacci Sequence")
        print("  19. 🚀 TRY IT NOW - Functions Playground")
        print("\nAssessment:")
        print("  13. Take Quiz")
        print("\n  0. Exit")
        print("="*60)
        
        choice = input("Enter your choice (0-19): ")
        
        if choice == "1":
            demonstrate_basic_functions()
        elif choice == "2":
            demonstrate_parameters()
        elif choice == "3":
            demonstrate_return_values()
        elif choice == "4":
            demonstrate_args_kwargs()
        elif choice == "5":
            demonstrate_lambda()
        elif choice == "6":
            demonstrate_scope()
        elif choice == "7":
            demonstrate_recursion()
        elif choice == "8":
            demonstrate_higher_order()
        elif choice == "9":
            exercise_create_function()
        elif choice == "10":
            exercise_average_function()
        elif choice == "11":
            exercise_prime_checker()
        elif choice == "12":
            exercise_fibonacci()
        elif choice == "13":
            quiz_mode()
        elif choice == "14":
            visualize_function_call()
        elif choice == "15":
            visualize_parameters()
        elif choice == "16":
            visualize_scope()
        elif choice == "17":
            visualize_recursion()
        elif choice == "18":
            visualize_lambda()
        elif choice == "19":
            try_it_now_functions()
        elif choice == "0":
            print("\n" + "="*60)
            print("Excellent work! Keep practicing with functions!")
            print("="*60)
            break
        else:
            print("\n⚠ Invalid choice. Please enter a number between 0-19.")


if __name__ == "__main__":
    main()
