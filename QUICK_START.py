"""
🐍 PYTHON LEARNING WORKSPACE - Interactive Edition
=================================================

Progressive Python learning from basics to advanced topics.
Run this file to access all learning modules, practice exercises, and documentation.
"""

import os
import platform
import sys

def clear_screen():
    """Clear the terminal screen for better readability"""
    if platform.system() == "Windows":
        os.system('cls')
    else:
        os.system('clear')

# Import all the learning modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '01_python_basics'))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'exercises'))

def launch_variables_module():
    """Launch Variables & Data Types module"""
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "variables_module", 
        "01_python_basics/01_variables_and_data_types.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.main()

def launch_control_flow_module():
    """Launch Control Flow module"""
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "control_flow_module", 
        "01_python_basics/02_control_flow.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.main()

def launch_functions_module():
    """Launch Functions module"""
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "functions_module", 
        "01_python_basics/03_functions.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.main()

def launch_classes_module():
    """Launch Classes & Objects module"""
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "classes_module", 
        "01_python_basics/04_classes_and_objects.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.main()

def launch_debugging_exercises():
    """Launch Debugging Exercises"""
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "debugging_module", 
        "exercises/debugging_exercises.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.main()

def launch_challenges_library():
    """Launch Challenges Library"""
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "challenges_module", 
        "exercises/challenges_library.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.main()


# ==================== MENU 1: LEARNING MODULES ====================

def show_learning_modules():
    """Submenu: Launch Python learning modules with concepts and explanations"""
    while True:
        clear_screen()
        print("\n" + "="*70)
        print("         📚 LEARNING MODULES - Concepts & Best Practices")
        print("="*70)
        print("\nCore Python Concepts:")
        print("  1. Variables & Data Types")
        print("     → Learn types, memory, naming conventions")
        print("  2. Control Flow (if/while/for)")
        print("     → Master conditionals, loops, flow control")
        print("  3. Functions")
        print("     → Understand parameters, scope, recursion")
        print("  4. Classes & Objects (OOP)")
        print("     → Grasp inheritance, encapsulation, polymorphism")
        print("\n💡 Each module includes:")
        print("   • Detailed explanations of WHY and WHY NOT")
        print("   • Best practice guidelines")
        print("   • Visual learning aids (ASCII diagrams)")
        print("   • Interactive 'Try It Now' playgrounds")
        print("   • Knowledge check quizzes")
        print("\n  0. Return to Main Menu")
        print("="*70)
        
        choice = input("\nEnter your choice (0-4): ")
        
        if choice == "1":
            launch_variables_module()
        elif choice == "2":
            launch_control_flow_module()
        elif choice == "3":
            launch_functions_module()
        elif choice == "4":
            launch_classes_module()
        elif choice == "0":
            break
        else:
            print("\n⚠ Invalid choice. Please enter 0-4.")
            input("\nPress Enter to continue...")


# ==================== MENU 2: PRACTICE ZONE ====================

def show_practice_zone():
    """Submenu: Practice exercises and challenges"""
    while True:
        clear_screen()
        print("\n" + "="*70)
        print("         💪 PRACTICE ZONE - Debug & Challenge Yourself")
        print("="*70)
        print("\nPractice Options:")
        print("  1. 🐛 Debugging Exercises (15 exercises)")
        print("     → Find and fix common Python errors")
        print("     → Covers syntax, logic, functions, and OOP bugs")
        print("\n  2. 🏆 Challenges Library (15 challenges)")
        print("     → Progressive coding challenges")
        print("     → Beginner ⭐ → Intermediate ⭐⭐ → Advanced ⭐⭐⭐")
        print("     → Recursion, data structures, algorithms")
        print("\n💡 Practice makes perfect!")
        print("   • Try before viewing solutions")
        print("   • Learn from multiple solution approaches")
        print("   • Track your progress")
        print("\n  0. Return to Main Menu")
        print("="*70)
        
        choice = input("\nEnter your choice (0-2): ")
        
        if choice == "1":
            launch_debugging_exercises()
        elif choice == "2":
            launch_challenges_library()
        elif choice == "0":
            break
        else:
            print("\n⚠ Invalid choice. Please enter 0-2.")
            input("\nPress Enter to continue...")


# ==================== MENU 3: DOCUMENTATION ====================

def show_features_overview():
    """Display feature overview"""
    while True:
        clear_screen()
        print("="*70)
        print("       🎉 ENHANCED PYTHON LEARNING WORKSPACE - FEATURES")
        print("="*70)
        
        print("\n✨ WHAT'S NEW:\n")
        
        print("1️⃣  INTERACTIVE CODE PLAYGROUNDS - 'Try It Now'")
        print("   • Write and execute Python code in real-time")
        print("   • Available in all 4 learning modules")
        print("   • Safe environment to experiment")
        
        print("\n2️⃣  VISUAL LEARNING AIDS")
        print("   • ASCII diagrams showing how Python works")
        print("   • Memory visualization, data flow, execution")
        print("   • Available in all modules")
        
        print("\n3️⃣  DEBUGGING EXERCISES")
        print("   • 15 hands-on debugging scenarios")
        print("   • Basic Python → Functions → OOP bugs")
        print("   • Learn to identify and fix common errors")
        
        print("\n4️⃣  CODING CHALLENGES")
        print("   • 15 progressive challenges")
        print("   • String manipulation, recursion, data structures")
        print("   • Multiple solution approaches shown")
        
        print("\n5️⃣  BEST PRACTICES GUIDANCE")
        print("   • Why and Why Not explanations")
        print("   • Python conventions and patterns")
        print("   • Real-world application examples")
        
        print("\n" + "="*70)
        print("Total Enhancement: 4 learning modules + 30 practice exercises!")
        print("="*70)
        
        choice = input("\nPress 0 to return: ")
        if choice == "0":
            break


def show_file_locations():
    """Submenu: Show file locations"""
    while True:
        clear_screen()
        print("\n" + "="*70)
        print("📁 FILE LOCATIONS & WORKSPACE STRUCTURE")
        print("="*70)
        print("""
Enhanced Learning Modules:
  📂 01_python_basics/
     ├── 01_variables_and_data_types.py ✨
     ├── 02_control_flow.py ✨
     ├── 03_functions.py ✨
     └── 04_classes_and_objects.py ✨

Practice Modules:
  📂 exercises/
     ├── debugging_exercises.py 🆕 (15 exercises)
     └── challenges_library.py 🆕 (15 challenges)

Documentation:
  📄 NEW_FEATURES.md - Complete feature guide
  📄 README.md - Workspace overview
  📄 QUICK_START.py - This launcher file!

Datasets (for ML/OCR modules):
  📂 datasets/
     ├── customer_segments.csv
     ├── daily_sales.csv
     ├── house_prices.csv
     └── [more datasets...]
""")
        
        choice = input("\nPress 0 to return to main menu: ")
        if choice == "0":
            break


def show_learning_tips():
    """Submenu: Show learning tips"""
    while True:
        clear_screen()
        print("\n" + "="*70)
        print("💡 LEARNING TIPS & BEST PRACTICES")
        print("="*70)
        print("""
1. Always view visual aids BEFORE coding
   → They build mental models and clarify abstract concepts

2. Use TRY IT NOW frequently
   → Experimentation accelerates learning
   → Test your understanding in real-time

3. Don't skip debugging exercises
   → Learning to debug IS learning to code
   → Errors are your best teachers

4. Attempt challenges before viewing solutions
   → Struggle is part of learning
   → Compare your approach with provided solutions

5. Take all quizzes
   → They reveal knowledge gaps
   → Reinforce what you've learned

6. Review visual aids when stuck
   → They clarify confusing concepts
   → Help you visualize how Python works

7. Follow the progressive path
   → Variables → Control Flow → Functions → Classes
   → Each builds on previous concepts

8. Practice daily
   → Consistency beats intensity
   → 30 minutes daily > 3 hours weekly
""")
        
        choice = input("\nPress 0 to return to main menu: ")
        if choice == "0":
            break


def show_documentation():
    """Submenu: Documentation and resources"""
    while True:
        clear_screen()
        print("\n" + "="*70)
        print("         📖 DOCUMENTATION & RESOURCES")
        print("="*70)
        print("\n1. 📋 What's New - Feature Overview")
        print("2. 📁 File Locations & Structure")
        print("3. 💡 Learning Tips & Best Practices")
        print("\n  0. Return to Main Menu")
        print("="*70)
        
        choice = input("\nEnter your choice (0-3): ")
        
        if choice == "1":
            show_features_overview()
        elif choice == "2":
            show_file_locations()
        elif choice == "3":
            show_learning_tips()
        elif choice == "0":
            break
        else:
            print("\n⚠ Invalid choice. Please enter 0-3.")
            input("\nPress Enter to continue...")


# ==================== MAIN MENU ====================

def main():
    """Main quick start menu"""
    while True:
        clear_screen()
        print("\n" + "="*70)
        print("    🐍 PYTHON LEARNING WORKSPACE - Interactive Edition")
        print("="*70)
        print("\n1. 📚 Learning Modules")
        print("     → Master Python concepts with visual aids & explanations")
        print("\n2. 💪 Practice Zone")
        print("     → Debug exercises & coding challenges")
        print("\n3. 📖 Documentation")
        print("     → Features, tips, and file locations")
        print("\n0. Exit")
        print("="*70)
        
        choice = input("\nEnter your choice (0-3): ")
        
        if choice == "1":
            show_learning_modules()
        elif choice == "2":
            show_practice_zone()
        elif choice == "3":
            show_documentation()
        elif choice == "0":
            print("\n" + "="*70)
            print("🎉 Happy Learning! Practice makes perfect!")
            print("="*70)
            print()
            break
        else:
            print("\n⚠ Invalid choice. Please enter 0-3.")
            input("\nPress Enter to continue...")


if __name__ == "__main__":
    # Launch directly into the interactive menu
    main()
