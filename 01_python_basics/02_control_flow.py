"""
Python Basics: Control Flow
===========================

This module covers if statements, loops, and control flow in Python.
Includes interactive exercises to practice control flow concepts.
"""

import os
import platform

def clear_screen():
    """Clear the terminal screen for better readability"""
    if platform.system() == "Windows":
        os.system('cls')
    else:
        os.system('clear')


def visualize_if_statement():
    """Visual demonstration of if/elif/else flow"""
    print("\n--- Visual Learning: If Statement Flow ---")
    print("""
How if/elif/else works (Decision Tree):

           ┌─────────────┐
           │  age = 18   │
           └──────┬──────┘
                  │
           ┌──────▼──────┐
           │ age >= 18?  │
           └──┬──────┬───┘
         YES │      │ NO
             ▼      │
      "You are an  │
       adult"      │
                   │
            ┌──────▼──────┐
            │ age >= 13?  │
            └──┬──────┬───┘
          YES  │      │ NO
               ▼      │
        "You are a   │
        teenager"    │
                     ▼
              "You are a child"

Execution Example with age = 18:
    Step 1: Check age >= 18? → YES ✓
    Step 2: Print "You are an adult"
    Step 3: Skip elif and else (condition met)
    """)
    input("Press Enter to continue...")


def visualize_for_loop():
    """Visual demonstration of for loop execution"""
    print("\n--- Visual Learning: For Loop Execution ---")
    print("""
How a for loop works:

fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

Execution Flow:
┌──────────────────┐
│ Start Loop       │
└────────┬─────────┘
         │
    ┌────▼─────┐
    │Iteration 1│ fruit = "apple"   → print("apple")
    ├──────────┤
    │Iteration 2│ fruit = "banana"  → print("banana")
    ├──────────┤
    │Iteration 3│ fruit = "cherry"  → print("cherry")
    └────┬─────┘
         │
    ┌────▼─────┐
    │ End Loop │
    └──────────┘

Memory Visualization:
    fruits list:  ["apple", "banana", "cherry"]
                     ↑         ↑         ↑
    Loop variable:   fruit (points to each element)
    """)
    
    print("\n🔬 Live Demonstration:")
    fruits = ["apple", "banana", "cherry"]
    for i, fruit in enumerate(fruits, 1):
        print(f"  Iteration {i}: fruit = '{fruit}'")
    
    input("\nPress Enter to continue...")


def visualize_while_loop():
    """Visual demonstration of while loop"""
    print("\n--- Visual Learning: While Loop Flow ---")
    print("""
How a while loop works:

count = 0
while count < 3:
    print(count)
    count += 1

Flow Diagram:
         ┌──────────────┐
         │  count = 0   │
         └──────┬───────┘
                │
         ┌──────▼───────┐
    ┌───│ count < 3?   │◄───┐
    │   └──┬───────────┘    │
    │ YES  │                │
    │      ▼                │
    │   ┌──────────────┐    │
    │   │ print(count) │    │
    │   └──────┬───────┘    │
    │          │             │
    │   ┌──────▼───────┐    │
    │   │ count += 1   │    │
    │   └──────┬───────┘    │
    │          │             │
    │          └─────────────┘
    │ NO
    ▼
┌────────────┐
│  End Loop  │
└────────────┘

Execution Trace:
    Iteration 1: count=0, check 0<3? YES → print(0) → count=1
    Iteration 2: count=1, check 1<3? YES → print(1) → count=2
    Iteration 3: count=2, check 2<3? YES → print(2) → count=3
    Iteration 4: count=3, check 3<3? NO  → Exit loop
    """)
    input("Press Enter to continue...")


def visualize_loop_control():
    """Visual demonstration of break and continue"""
    print("\n--- Visual Learning: Break vs Continue ---")
    print("""
BREAK - Exits the loop completely:

for num in [1, 2, 3, 4, 5]:
    if num == 3:
        break
    print(num)

Flow:
    num = 1 → print(1) → continue
    num = 2 → print(2) → continue
    num = 3 → BREAK! → Exit loop
    num = 4 → (never reached)
    num = 5 → (never reached)

Output: 1, 2


CONTINUE - Skips current iteration:

for num in [1, 2, 3, 4, 5]:
    if num == 3:
        continue
    print(num)

Flow:
    num = 1 → print(1) → continue
    num = 2 → print(2) → continue
    num = 3 → SKIP! → go to next iteration
    num = 4 → print(4) → continue
    num = 5 → print(5) → end

Output: 1, 2, 4, 5
    """)
    
    print("\n🔬 Live Demonstration:")
    print("\nUsing BREAK:")
    for num in [1, 2, 3, 4, 5]:
        if num == 3:
            print(f"  Reached {num} → BREAK!")
            break
        print(f"  Print: {num}")
    
    print("\nUsing CONTINUE:")
    for num in [1, 2, 3, 4, 5]:
        if num == 3:
            print(f"  Reached {num} → SKIP (continue)")
            continue
        print(f"  Print: {num}")
    
    input("\nPress Enter to continue...")


def visualize_list_comprehension():
    """Visual demonstration of list comprehension"""
    print("\n--- Visual Learning: List Comprehension ---")
    print("""
List comprehension is a compact way to create lists:

Traditional way:                   List Comprehension:
squares = []                       squares = [x**2 for x in range(1,6)]
for x in range(1, 6):
    squares.append(x**2)

Breakdown: [x**2 for x in range(1, 6)]
           └─┬─┘     └──────┬──────┘
        Expression       Iteration

Process:
    x=1 → 1**2 → [1]
    x=2 → 2**2 → [1, 4]
    x=3 → 3**2 → [1, 4, 9]
    x=4 → 4**2 → [1, 4, 9, 16]
    x=5 → 5**2 → [1, 4, 9, 16, 25]

With Condition:
even_squares = [x**2 for x in range(1,11) if x % 2 == 0]
               └─┬─┘     └──────┬──────┘    └────┬────┘
            Expression    Iteration          Condition

Process:
    x=1 → odd  → skip
    x=2 → even → 2**2 → [4]
    x=3 → odd  → skip
    x=4 → even → 4**2 → [4, 16]
    x=5 → odd  → skip
    ...

Result: [4, 16, 36, 64, 100]
    """)
    input("Press Enter to continue...")


def try_it_now_control_flow():
    """Interactive playground for control flow"""
    print("\n" + "="*60)
    print("      🚀 TRY IT NOW - Control Flow Playground")
    print("="*60)
    print("\nExperiment with if statements, loops, and control flow!")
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
                print("\nIf Statements:")
                print("  age = 20")
                print("  if age >= 18: print('Adult')")
                print("\nFor Loops:")
                print("  for i in range(5): print(i)")
                print("  for item in ['a', 'b', 'c']: print(item)")
                print("\nWhile Loops:")
                print("  count = 0")
                print("  while count < 3: print(count); count += 1")
                print("\nList Comprehension:")
                print("  [x*2 for x in range(5)]")
                print("  [x for x in range(10) if x % 2 == 0]")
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


def demonstrate_if_statements():
    """Demonstrate if/elif/else statements with examples"""
    print("\n--- If Statements ---")
    print("Example: Checking age categories")
    
    age = 18
    print(f"Age: {age}")
    
    if age >= 18:
        print("Result: You are an adult")
    elif age >= 13:
        print("Result: You are a teenager")
    else:
        print("Result: You are a child")
    
    print("\n--- Multiple Conditions (and/or) ---")
    temperature = 25
    weather = "sunny"
    print(f"Temperature: {temperature}°C, Weather: {weather}")
    
    if temperature > 20 and weather == "sunny":
        print("Result: Perfect day for outdoor activities!")
    elif temperature > 20 or weather == "cloudy":
        print("Result: Decent day to go out")
    else:
        print("Result: Maybe stay indoors")


def demonstrate_for_loops():
    """Demonstrate for loops with various examples"""
    print("\n--- For Loops ---")
    
    # Loop through a list
    fruits = ["apple", "banana", "cherry", "date"]
    print("Looping through fruits list:")
    for fruit in fruits:
        print(f"  I like {fruit}")
    
    # Loop with range
    print("\nCounting from 1 to 5 using range:")
    for i in range(1, 6):
        print(f"  Count: {i}")
    
    # Loop with enumerate (get index and value)
    print("\nFruits with index using enumerate:")
    for index, fruit in enumerate(fruits):
        print(f"  {index}: {fruit}")


def demonstrate_while_loops():
    """Demonstrate while loops"""
    print("\n--- While Loops ---")
    print("Counting while count < 3:")
    count = 0
    while count < 3:
        print(f"  Count is {count}")
        count += 1
    print("Loop finished!")


def demonstrate_loop_control():
    """Demonstrate break and continue statements"""
    print("\n--- Loop Control Statements ---")
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    
    print("Even numbers using 'continue' to skip odd numbers:")
    for num in numbers:
        if num % 2 != 0:  # Skip odd numbers
            continue
        print(f"  {num}")
    
    print("\nStopping at 6 using 'break':")
    for num in numbers:
        if num > 6:
            break
        print(f"  {num}")


def demonstrate_nested_loops():
    """Demonstrate nested loops with multiplication table"""
    print("\n--- Nested Loops ---")
    print("Multiplication table (3x3):")
    for i in range(1, 4):
        for j in range(1, 4):
            print(f"  {i} x {j} = {i * j}")
        print()  # Empty line after each row


def demonstrate_list_comprehensions():
    """Demonstrate list comprehensions (Pythonic way)"""
    print("\n--- List Comprehensions ---")
    print("List comprehension is a concise way to create lists\n")
    
    squares = [x**2 for x in range(1, 6)]
    print(f"Squares of 1-5: {squares}")
    print("Code: [x**2 for x in range(1, 6)]")
    
    even_squares = [x**2 for x in range(1, 11) if x % 2 == 0]
    print(f"\nEven squares (1-10): {even_squares}")
    print("Code: [x**2 for x in range(1, 11) if x % 2 == 0]")


def exercise_fizzbuzz():
    """Interactive FizzBuzz exercise"""
    print("\n--- Exercise: FizzBuzz ---")
    print("This exercise prints numbers 1-20, but:")
    print("  - 'Fizz' for multiples of 3")
    print("  - 'Buzz' for multiples of 5")
    print("  - 'FizzBuzz' for multiples of both 3 and 5")
    
    choice = input("\nWould you like to (1) See solution or (2) Try yourself? Enter 1 or 2: ")
    
    if choice == "1":
        print("\nSolution:")
        for i in range(1, 21):
            if i % 3 == 0 and i % 5 == 0:
                print(f"{i}: FizzBuzz")
            elif i % 3 == 0:
                print(f"{i}: Fizz")
            elif i % 5 == 0:
                print(f"{i}: Buzz")
            else:
                print(f"{i}: {i}")
    else:
        print("\nGreat! Try writing the code yourself.")
        print("Hint: Use modulo operator (%) to check divisibility")
        print("Hint: Check for both 3 AND 5 first, then individual checks")


def exercise_custom_loop():
    """Interactive exercise to create custom loops"""
    print("\n--- Exercise: Create Your Own Loop ---")
    
    try:
        start = int(input("Enter starting number: "))
        end = int(input("Enter ending number: "))
        
        print(f"\nYour range: {start} to {end}")
        print("Numbers in this range:")
        for i in range(start, end + 1):
            print(f"  {i}")
        
        print(f"\nPython code:")
        print(f"for i in range({start}, {end + 1}):")
        print(f"    print(i)")
        
    except ValueError:
        print("Please enter valid numbers!")


def exercise_list_comprehension():
    """Interactive list comprehension exercise"""
    print("\n--- Exercise: List Comprehension ---")
    print("Create a list of even numbers from 1 to 50 using list comprehension")
    
    choice = input("\nShow solution? (yes/no): ").lower()
    
    if choice == "yes":
        even_numbers = [x for x in range(1, 51) if x % 2 == 0]
        print(f"\nSolution: {even_numbers}")
        print("Code: [x for x in range(1, 51) if x % 2 == 0]")
        print(f"Total even numbers: {len(even_numbers)}")
    else:
        print("\nHint: Use 'x for x in range(1, 51) if x % 2 == 0'")


def quiz_mode():
    """Interactive quiz to test understanding"""
    print("\n--- Control Flow Quiz ---")
    score = 0
    
    # Question 1
    print("\nQ1: What does 'break' do in a loop?")
    print("1. Skips the current iteration")
    print("2. Exits the loop completely")
    print("3. Pauses the loop")
    answer = input("Your answer (1-3): ")
    if answer == "2":
        print("✓ Correct!")
        score += 1
    else:
        print("✗ Incorrect. 'break' exits the loop completely.")
    
    # Question 2
    print("\nQ2: What does 'continue' do in a loop?")
    print("1. Skips to the next iteration")
    print("2. Exits the loop")
    print("3. Restarts the loop")
    answer = input("Your answer (1-3): ")
    if answer == "1":
        print("✓ Correct!")
        score += 1
    else:
        print("✗ Incorrect. 'continue' skips to the next iteration.")
    
    # Question 3
    print("\nQ3: What does range(1, 5) produce?")
    print("1. [1, 2, 3, 4, 5]")
    print("2. [1, 2, 3, 4]")
    print("3. [0, 1, 2, 3, 4]")
    answer = input("Your answer (1-3): ")
    if answer == "2":
        print("✓ Correct!")
        score += 1
    else:
        print("✗ Incorrect. range(1, 5) produces [1, 2, 3, 4] (excludes end value).")
    
    print(f"\n{'='*40}")
    print(f"Your score: {score}/3")
    if score == 3:
        print("Perfect! You understand control flow well!")
    elif score >= 2:
        print("Good job! Review the concepts you missed.")
    else:
        print("Keep practicing! Review the demonstrations above.")
    print(f"{'='*40}")


### Main Menu to Run Sections ###
def main():
    """Main function with interactive menu"""
    while True:
        clear_screen()
        print("\n" + "="*60)
        print("    Python Basics: Control Flow - Learning Menu")
        print("="*60)
        print("\nDemonstrations:")
        print("  1. If Statements (if/elif/else)")
        print("  2. For Loops")
        print("  3. While Loops")
        print("  4. Loop Control (break/continue)")
        print("  5. Nested Loops")
        print("  6. List Comprehensions")
        print("\nVisual Learning Aids:")
        print("  11. 📊 If Statement Flow Visualization")
        print("  12. 📊 For Loop Execution Visualization")
        print("  13. 📊 While Loop Flow Visualization")
        print("  14. 📊 Break vs Continue Visualization")
        print("  15. 📊 List Comprehension Visualization")
        print("\nInteractive Practice:")
        print("  7. FizzBuzz Exercise")
        print("  8. Create Your Own Loop")
        print("  9. List Comprehension Exercise")
        print("  16. 🚀 TRY IT NOW - Control Flow Playground")
        print("\nAssessment:")
        print("  10. Take Quiz")
        print("\n  0. Exit")
        print("="*60)
        
        choice = input("Enter your choice (0-16): ")
        
        if choice == "1":
            demonstrate_if_statements()
        elif choice == "2":
            demonstrate_for_loops()
        elif choice == "3":
            demonstrate_while_loops()
        elif choice == "4":
            demonstrate_loop_control()
        elif choice == "5":
            demonstrate_nested_loops()
        elif choice == "6":
            demonstrate_list_comprehensions()
        elif choice == "7":
            exercise_fizzbuzz()
        elif choice == "8":
            exercise_custom_loop()
        elif choice == "9":
            exercise_list_comprehension()
        elif choice == "10":
            quiz_mode()
        elif choice == "11":
            visualize_if_statement()
        elif choice == "12":
            visualize_for_loop()
        elif choice == "13":
            visualize_while_loop()
        elif choice == "14":
            visualize_loop_control()
        elif choice == "15":
            visualize_list_comprehension()
        elif choice == "16":
            try_it_now_control_flow()
        elif choice == "0":
            print("\n" + "="*60)
            print("Great work! Keep practicing control flow concepts!")
            print("="*60)
            break
        else:
            print("\n⚠ Invalid choice. Please enter a number between 0-16.")


if __name__ == "__main__":
    main()
