"""
Python Basics: Object-Oriented Programming
==========================================

This module covers classes, objects, inheritance, and OOP principles.
Includes interactive exercises to master object-oriented programming.
"""

import random
import os
import platform

def clear_screen():
    """Clear the terminal screen for better readability"""
    if platform.system() == "Windows":
        os.system('cls')
    else:
        os.system('clear')


def visualize_class_and_object():
    """Visual demonstration of classes vs objects"""
    print("\n--- Visual Learning: Classes vs Objects ---")
    print("""
Understanding Classes and Objects:

CLASS = Blueprint/Template
OBJECT = Actual Instance

Analogy: Cookie Cutter vs Cookies
    ┌──────────────────┐
    │   Cookie Cutter  │  ← CLASS (template)
    │   (Person class) │
    └──────────────────┘
           │  Creates
           ▼
    ┌──────┐  ┌──────┐  ┌──────┐
    │Cookie│  │Cookie│  │Cookie│  ← OBJECTS (instances)
    │Alice │  │ Bob  │  │ Eve  │
    └──────┘  └──────┘  └──────┘

Code Example:
    class Person:              ← CLASS DEFINITION (blueprint)
        def __init__(self, name, age):
            self.name = name
            self.age = age
    
    alice = Person("Alice", 25)  ← OBJECT (instance)
    bob = Person("Bob", 30)      ← ANOTHER OBJECT

Memory Layout:
    ┌─────────────────────────────┐
    │ Person CLASS                │
    │ - __init__() method         │
    │ - introduce() method        │
    │ - species (class variable)  │
    └─────────────────────────────┘
            │           │
         Creates     Creates
            │           │
            ▼           ▼
    ┌──────────┐  ┌──────────┐
    │  alice   │  │   bob    │
    ├──────────┤  ├──────────┤
    │name="Ali"│  │name="Bob"│
    │age=25    │  │age=30    │
    └──────────┘  └──────────┘

Class vs Instance Variables:
    class Dog:
        species = "Canis familiaris"  ← CLASS VARIABLE (shared)
        
        def __init__(self, name):
            self.name = name  ← INSTANCE VARIABLE (unique)
    
    buddy = Dog("Buddy")
    max = Dog("Max")
    
    buddy.species  → "Canis familiaris" (same)
    max.species    → "Canis familiaris" (same)
    buddy.name     → "Buddy" (different)
    max.name       → "Max" (different)
""")
    input("Press Enter to continue...")


def visualize_inheritance():
    """Visual demonstration of inheritance"""
    print("\n--- Visual Learning: Inheritance ---")
    print("""
Inheritance: Child class inherits from Parent class

Class Hierarchy:
          ┌──────────┐
          │  Person  │  ← Parent/Base/Super class
          │          │
          │ name     │
          │ age      │
          │ walk()   │
          └─────┬────┘
                │ inherits
       ┌────────┴────────┐
       │                 │
       ▼                 ▼
  ┌─────────┐      ┌─────────┐
  │ Student │      │ Teacher │  ← Child/Derived/Sub classes
  │         │      │         │
  │ name    │      │ name    │  ← Inherited
  │ age     │      │ age     │  ← Inherited
  │ walk()  │      │ walk()  │  ← Inherited
  ├─────────┤      ├─────────┤
  │student_id│      │subject  │  ← New attributes
  │study()  │      │teach()  │  ← New methods
  └─────────┘      └─────────┘

Method Resolution Order (MRO):
When you call student.walk():
    1. Check Student class  → Not found
    2. Check Person class   → Found! ✓
    3. Execute Person.walk()

Code Example:
    class Person:
        def __init__(self, name):
            self.name = name
        
        def introduce(self):
            return f"I'm {self.name}"
    
    class Student(Person):  ← Inherits from Person
        def __init__(self, name, student_id):
            super().__init__(name)  ← Call parent constructor
            self.student_id = student_id
        
        def introduce(self):  ← Override parent method
            return f"I'm {self.name}, ID: {self.student_id}"

Memory visualization:
    ┌─────────────────┐
    │ Student object  │
    ├─────────────────┤
    │ name = "Alice"  │ ← From Person
    │ student_id="S1" │ ← From Student
    ├─────────────────┤
    │ Methods:        │
    │ introduce() ───►│ Student version (overridden)
    │ walk() ────────►│ Person version (inherited)
    └─────────────────┘

super() Explanation:
    super().__init__(name)
    └──┬──┘
       │
    Calls parent class method
    
Benefits of Inheritance:
✓ Code reuse
✓ Logical hierarchy
✓ Polymorphism
✓ Maintainability
""")
    input("Press Enter to continue...")


def visualize_encapsulation():
    """Visual demonstration of encapsulation"""
    print("\n--- Visual Learning: Encapsulation ---")
    print("""
Encapsulation: Hiding internal details, providing interface

Access Levels in Python:
    class BankAccount:
        public_var = "everyone can see"         ← Public
        _protected_var = "use with caution"     ← Protected (convention)
        __private_var = "class internal only"   ← Private (name mangling)

Visualization:
    ┌─────────────────────────────────────┐
    │       BankAccount Object            │
    ├─────────────────────────────────────┤
    │ PUBLIC:                             │
    │  ✓ account_holder                   │ ← Anyone can access
    │  ✓ deposit()                        │
    │  ✓ withdraw()                       │
    ├─────────────────────────────────────┤
    │ PROTECTED: (_balance)               │
    │  ⚠ Accessible but "use carefully"   │ ← Convention only
    ├─────────────────────────────────────┤
    │ PRIVATE: (__account_number)         │
    │  🔒 Name mangled to                 │ ← Python renames it
    │     _BankAccount__account_number    │
    └─────────────────────────────────────┘

Why Encapsulation?
    WITHOUT Encapsulation:
    account.balance = -1000  ← Oops! Invalid state
    
    WITH Encapsulation:
    account._balance = -1000  ← Works but discouraged
    account.deposit(-1000)    ← Method checks: "Amount must be positive"

Example:
    class BankAccount:
        def __init__(self, balance):
            self.__balance = balance  ← Private
        
        def deposit(self, amount):
            if amount > 0:  ← Validation!
                self.__balance += amount
            else:
                print("Amount must be positive")
        
        def get_balance(self):  ← Controlled access
            return self.__balance

Property Decorator:
Makes methods look like attributes

    class Circle:
        def __init__(self, radius):
            self._radius = radius
        
        @property
        def area(self):  ← No () needed when calling!
            return 3.14 * self._radius ** 2
        
        @property
        def radius(self):
            return self._radius
        
        @radius.setter  ← Validation on assignment
        def radius(self, value):
            if value > 0:
                self._radius = value
    
    circle = Circle(5)
    print(circle.area)     ← Looks like attribute!
    circle.radius = 10     ← Setter called
    circle.radius = -5     ← Validation prevents this

    Behind the scenes:
    circle.area  →  circle.area()  (method call)
    circle.radius = 10  →  circle.set_radius(10)
""")
    input("Press Enter to continue...")


def visualize_polymorphism():
    """Visual demonstration of polymorphism"""
    print("\n--- Visual Learning: Polymorphism ---")
    print("""
Polymorphism: Same interface, different implementations

"Many forms" - Same method name, different behavior

Example:
    class Dog:
        def speak(self):
            return "Woof!"
    
    class Cat:
        def speak(self):
            return "Meow!"
    
    class Duck:
        def speak(self):
            return "Quack!"

Using polymorphism:
    animals = [Dog(), Cat(), Duck()]
    
    for animal in animals:
        print(animal.speak())  ← Same method, different results!
    
    Output:
    Woof!   ← Dog version
    Meow!   ← Cat version
    Quack!  ← Duck version

Visualization:
    ┌────────┐       ┌─────────┐
    │  Dog   │       │  speak()│ → "Woof!"
    └────────┘       └─────────┘
    
    ┌────────┐       ┌─────────┐
    │  Cat   │       │  speak()│ → "Meow!"
    └────────┘       └─────────┘
    
    ┌────────┐       ┌─────────┐
    │  Duck  │       │  speak()│ → "Quack!"
    └────────┘       └─────────┘
         │               │
         └───────┬───────┘
                 ▼
         Same interface name!

Method Overriding (in inheritance):
    class Shape:
        def area(self):
            pass  ← Generic implementation
    
    class Circle(Shape):
        def area(self):
            return 3.14 * self.radius ** 2  ← Specific!
    
    class Rectangle(Shape):
        def area(self):
            return self.width * self.height  ← Different!

Duck Typing:
"If it walks like a duck and quacks like a duck, it's a duck"

    def make_it_speak(animal):
        print(animal.speak())  ← Don't care what type!
    
    make_it_speak(Dog())   ← Works!
    make_it_speak(Cat())   ← Works!
    make_it_speak(Duck())  ← Works!
    
    Python doesn't check the type,
    just that the method exists!

Benefits:
✓ Flexible code
✓ Easy to extend
✓ Follows interface contract
✓ Cleaner, more maintainable
""")
    input("Press Enter to continue...")


def visualize_magic_methods():
    """Visual demonstration of magic/dunder methods"""
    print("\n--- Visual Learning: Magic Methods (Dunder) ---")
    print("""
Magic Methods: Special methods with double underscores

Common Magic Methods:
    __init__    → Constructor
    __str__     → String representation (user-friendly)
    __repr__    → Official representation (developer-friendly)
    __len__     → Length of object
    __eq__      → Equality comparison (==)
    __lt__      → Less than (<)
    __add__     → Addition (+)
    __getitem__ → Index access ([])
    __call__    → Make object callable like function

Example:
    class Book:
        def __init__(self, title, pages):
            self.title = title
            self.pages = pages
        
        def __str__(self):
            return f"'{self.title}'"
        
        def __len__(self):
            return self.pages
        
        def __eq__(self, other):
            return self.title == other.title
        
        def __add__(self, other):
            combined = f"{self.title} & {other.title}"
            total_pages = self.pages + other.pages
            return Book(combined, total_pages)

Usage Magic:
    book1 = Book("Python Basics", 200)
    book2 = Book("Python Basics", 200)
    book3 = Book("Advanced Python", 300)
    
    print(book1)       → Calls __str__
    Output: 'Python Basics'
    
    len(book1)         → Calls __len__
    Output: 200
    
    book1 == book2     → Calls __eq__
    Output: True
    
    combo = book1 + book3  → Calls __add__
    combo.title → "Python Basics & Advanced Python"
    combo.pages → 500

Behind the Scenes:
    Python Expression  →  Magic Method Called
    ────────────────────────────────────────
    str(obj)          →  obj.__str__()
    len(obj)          →  obj.__len__()
    obj1 == obj2      →  obj1.__eq__(obj2)
    obj1 + obj2       →  obj1.__add__(obj2)
    obj1 < obj2       →  obj1.__lt__(obj2)
    obj[key]          →  obj.__getitem__(key)
    obj()             →  obj.__call__()

Container Example:
    class Playlist:
        def __init__(self):
            self.songs = []
        
        def __len__(self):
            return len(self.songs)
        
        def __getitem__(self, index):
            return self.songs[index]
        
        def __add__(self, song):
            self.songs.append(song)
            return self
    
    playlist = Playlist()
    playlist + "Song1"  + "Song2"  ← Uses __add__
    len(playlist)                   ← Uses __len__ → 2
    playlist[0]                     ← Uses __getitem__ → "Song1"
""")
    input("Press Enter to continue...")


def try_it_now_oop():
    """Interactive playground for OOP"""
    print("\n" + "="*60)
    print("      🚀 TRY IT NOW - OOP Playground")
    print("="*60)
    print("\nExperiment with classes, objects, and inheritance!")
    print("\nType 'exit' to return to main menu")
    print("Type 'help' for examples")
    print("="*60)
    
    user_namespace = {'random': random}
    
    while True:
        try:
            code = input("\n>>> ")
            
            if code.lower() == 'exit':
                print("Exiting playground...")
                break
            elif code.lower() == 'help':
                print("\n📚 Example commands to try:")
                print("\nDefine a Class:")
                print("  class Dog:")
                print("      def __init__(self, name): self.name = name")
                print("      def bark(self): return f'{self.name} says Woof!'")
                print("\nCreate Objects:")
                print("  buddy = Dog('Buddy')")
                print("  buddy.bark()")
                print("\nInheritance:")
                print("  class Puppy(Dog):")
                print("      def bark(self): return f'{self.name} says Yip!'")
                print("\nMagic Methods:")
                print("  class Point:")
                print("      def __init__(self, x, y): self.x, self.y = x, y")
                print("      def __add__(self, other): return Point(self.x+other.x, self.y+other.y)")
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


def demonstrate_basic_class():
    """Demonstrate basic class definition and usage"""
    print("\n--- Basic Class Definition ---")
    
    class Person:
        """A simple Person class"""
        
        # Class variable (shared by all instances)
        species = "Homo sapiens"
        
        def __init__(self, name, age):
            """Constructor method"""
            self.name = name  # Instance variable
            self.age = age    # Instance variable
        
        def introduce(self):
            """Instance method"""
            return f"Hi, I'm {self.name} and I'm {self.age} years old"
        
        def have_birthday(self):
            """Method that modifies instance state"""
            self.age += 1
            return f"Happy birthday {self.name}! Now {self.age} years old."
    
    # Creating objects (instances)
    person1 = Person("Alice", 25)
    person2 = Person("Bob", 30)
    
    print("Creating two Person objects:")
    print(f"  person1 = Person('Alice', 25)")
    print(f"  person2 = Person('Bob', 30)")
    print(f"\n{person1.introduce()}")
    print(f"{person2.introduce()}")
    
    print(f"\nClass variable - Species: {Person.species}")
    print(f"person1.have_birthday() → {person1.have_birthday()}")


def demonstrate_encapsulation():
    """Demonstrate encapsulation with public/private attributes"""
    print("\n--- Encapsulation (Public/Private Attributes) ---")
    
    class BankAccount:
        """A bank account class with encapsulation"""
        
        def __init__(self, account_holder, initial_balance=0):
            self.account_holder = account_holder
            self._balance = initial_balance  # Protected attribute (convention)
            self.__account_number = self._generate_account_number()  # Private attribute
        
        def _generate_account_number(self):
            """Protected method"""
            return random.randint(100000, 999999)
        
        def deposit(self, amount):
            """Public method to deposit money"""
            if amount > 0:
                self._balance += amount
                return f"Deposited ${amount}. New balance: ${self._balance}"
            else:
                return "Deposit amount must be positive"
        
        def withdraw(self, amount):
            """Public method to withdraw money"""
            if amount > 0 and amount <= self._balance:
                self._balance -= amount
                return f"Withdrew ${amount}. New balance: ${self._balance}"
            else:
                return "Invalid withdrawal amount"
        
        def get_balance(self):
            """Getter method for balance"""
            return self._balance
        
        def get_account_info(self):
            """Get account information"""
            return f"Account: {self.account_holder}, #: {self.__account_number}, Balance: ${self._balance}"
    
    account = BankAccount("Charlie", 1000)
    print(account.get_account_info())
    print(account.deposit(500))
    print(account.withdraw(200))
    print("\nNote: _balance is 'protected', __account_number is 'private'")


def demonstrate_inheritance():
    """Demonstrate class inheritance"""
    print("\n--- Inheritance ---")
    
    class Person:
        """Base Person class"""
        species = "Homo sapiens"
        
        def __init__(self, name, age):
            self.name = name
            self.age = age
        
        def introduce(self):
            return f"Hi, I'm {self.name} and I'm {self.age} years old"
    
    class Student(Person):
        """Student class inheriting from Person"""
        
        def __init__(self, name, age, student_id, major):
            super().__init__(name, age)  # Call parent constructor
            self.student_id = student_id
            self.major = major
            self.grades = []
        
        def add_grade(self, grade):
            """Add a grade to the student's record"""
            self.grades.append(grade)
        
        def get_average(self):
            """Calculate average grade"""
            if self.grades:
                return sum(self.grades) / len(self.grades)
            return 0
        
        def introduce(self):
            """Override parent method"""
            base_intro = super().introduce()
            return f"{base_intro}. I'm studying {self.major} (ID: {self.student_id})"
    
    student = Student("Diana", 20, "S12345", "Computer Science")
    print(student.introduce())
    student.add_grade(85)
    student.add_grade(92)
    student.add_grade(78)
    print(f"Average grade: {student.get_average():.1f}")
    print("\nStudent inherits from Person and adds new functionality!")


def demonstrate_multiple_inheritance():
    """Demonstrate multiple inheritance"""
    print("\n--- Multiple Inheritance ---")
    
    class Person:
        def __init__(self, name, age):
            self.name = name
            self.age = age
        
        def introduce(self):
            return f"Hi, I'm {self.name}"
    
    class Student(Person):
        def __init__(self, name, age, student_id, major):
            super().__init__(name, age)
            self.student_id = student_id
            self.major = major
    
    class Teacher(Person):
        def __init__(self, name, age, subject):
            super().__init__(name, age)
            self.subject = subject
        
        def teach(self):
            return f"{self.name} is teaching {self.subject}"
    
    class TeachingAssistant(Student, Teacher):
        """TA inherits from both Student and Teacher"""
        
        def __init__(self, name, age, student_id, major, subject):
            Student.__init__(self, name, age, student_id, major)
            Teacher.__init__(self, name, age, subject)
        
        def introduce(self):
            return f"I'm {self.name}, a TA for {self.subject} while studying {self.major}"
    
    ta = TeachingAssistant("Eve", 22, "T67890", "Mathematics", "Calculus")
    print(ta.introduce())
    print(ta.teach())
    print("\nTA inherits from both Student and Teacher classes!")


def demonstrate_class_static_methods():
    """Demonstrate class methods and static methods"""
    print("\n--- Class Methods and Static Methods ---")
    
    class MathUtils:
        """Utility class with class and static methods"""
        
        pi = 3.14159
        
        @classmethod
        def circle_area(cls, radius):
            """Class method - can access class variables"""
            return cls.pi * radius ** 2
        
        @staticmethod
        def add(a, b):
            """Static method - doesn't need class or instance"""
            return a + b
    
    print(f"Circle area (radius=5): {MathUtils.circle_area(5):.2f}")
    print(f"Addition (10 + 20): {MathUtils.add(10, 20)}")
    print("\n@classmethod can access class variables")
    print("@staticmethod is independent of class/instance")


def demonstrate_properties():
    """Demonstrate property decorators"""
    print("\n--- Property Decorators ---")
    
    class Rectangle:
        """Rectangle class with properties"""
        
        def __init__(self, width, height):
            self._width = width
            self._height = height
        
        @property
        def area(self):
            """Calculate area as a property"""
            return self._width * self._height
        
        @property
        def width(self):
            return self._width
        
        @width.setter
        def width(self, value):
            if value > 0:
                self._width = value
            else:
                raise ValueError("Width must be positive")
        
        def __str__(self):
            return f"Rectangle({self._width}x{self._height})"
    
    rect = Rectangle(10, 5)
    print(f"Rectangle created: {rect}")
    print(f"Area (as property): {rect.area}")
    rect.width = 15
    print(f"After changing width to 15: {rect}")
    print(f"New area: {rect.area}")
    print("\nProperties allow computed attributes with getter/setter control")


def demonstrate_magic_methods():
    """Demonstrate magic/dunder methods"""
    print("\n--- Magic Methods (Dunder Methods) ---")
    
    class Book:
        def __init__(self, title, author, pages):
            self.title = title
            self.author = author
            self.pages = pages
        
        def __str__(self):
            """String representation for users"""
            return f"'{self.title}' by {self.author}"
        
        def __repr__(self):
            """String representation for developers"""
            return f"Book('{self.title}', '{self.author}', {self.pages})"
        
        def __len__(self):
            """Length of the book"""
            return self.pages
        
        def __eq__(self, other):
            """Equality comparison"""
            return self.title == other.title and self.author == other.author
    
    book1 = Book("1984", "George Orwell", 328)
    book2 = Book("1984", "George Orwell", 328)
    
    print(f"str(book1): {str(book1)}")
    print(f"repr(book1): {repr(book1)}")
    print(f"len(book1): {len(book1)} pages")
    print(f"book1 == book2: {book1 == book2}")
    print("\nMagic methods customize object behavior!")


def exercise_create_class():
    """Interactive exercise: Create your own class"""
    print("\n--- Exercise: Create a Vehicle Class ---")
    print("Create a class with attributes: make, model, year")
    
    choice = input("\nShow solution? (yes/no): ").lower()
    
    if choice == "yes":
        print("\nSolution:")
        print("```python")
        print("class Vehicle:")
        print("    def __init__(self, make, model, year):")
        print("        self.make = make")
        print("        self.model = model")
        print("        self.year = year")
        print("    ")
        print("    def describe(self):")
        print("        return f'{self.year} {self.make} {self.model}'")
        print("```")
        
        class Vehicle:
            def __init__(self, make, model, year):
                self.make = make
                self.model = model
                self.year = year
            
            def describe(self):
                return f"{self.year} {self.make} {self.model}"
        
        car = Vehicle("Toyota", "Camry", 2020)
        print(f"\nTest: {car.describe()}")
    else:
        print("\nHints:")
        print("  - Use __init__ for the constructor")
        print("  - Store make, model, year as self.attribute")
        print("  - Create a describe() method that returns a string")


def exercise_inheritance():
    """Interactive exercise: Create Car and Motorcycle classes"""
    print("\n--- Exercise: Vehicle Inheritance ---")
    print("Create Car and Motorcycle classes that inherit from Vehicle")
    print("Add specific methods for each type")
    
    choice = input("\nShow solution? (yes/no): ").lower()
    
    if choice == "yes":
        print("\nSolution:")
        print("```python")
        print("class Vehicle:")
        print("    def __init__(self, make, model, year):")
        print("        self.make = make")
        print("        self.model = model")
        print("        self.year = year")
        print("")
        print("class Car(Vehicle):")
        print("    def __init__(self, make, model, year, doors):")
        print("        super().__init__(make, model, year)")
        print("        self.doors = doors")
        print("    ")
        print("    def honk(self):")
        print("        return 'Beep beep!'")
        print("")
        print("class Motorcycle(Vehicle):")
        print("    def __init__(self, make, model, year, engine_cc):")
        print("        super().__init__(make, model, year)")
        print("        self.engine_cc = engine_cc")
        print("    ")
        print("    def rev(self):")
        print("        return 'Vroom vroom!'")
        print("```")
        
        class Vehicle:
            def __init__(self, make, model, year):
                self.make = make
                self.model = model
                self.year = year
        
        class Car(Vehicle):
            def __init__(self, make, model, year, doors):
                super().__init__(make, model, year)
                self.doors = doors
            
            def honk(self):
                return "Beep beep!"
        
        class Motorcycle(Vehicle):
            def __init__(self, make, model, year, engine_cc):
                super().__init__(make, model, year)
                self.engine_cc = engine_cc
            
            def rev(self):
                return "Vroom vroom!"
        
        car = Car("Honda", "Civic", 2021, 4)
        bike = Motorcycle("Harley", "Sportster", 2020, 883)
        
        print(f"\nTest Car: {car.year} {car.make} {car.model}")
        print(f"  {car.honk()}")
        print(f"\nTest Motorcycle: {bike.year} {bike.make} {bike.model}")
        print(f"  {bike.rev()}")
    else:
        print("\nHints:")
        print("  - Use super().__init__() to call parent constructor")
        print("  - Add unique attributes (doors, engine_cc)")
        print("  - Create unique methods (honk, rev)")


def exercise_bank_account():
    """Interactive exercise: Enhanced bank account"""
    print("\n--- Exercise: Enhanced Bank Account ---")
    print("Create a BankAccount class with:")
    print("  - deposit() and withdraw() methods")
    print("  - transaction history")
    print("  - balance inquiry")
    
    choice = input("\nShow solution? (yes/no): ").lower()
    
    if choice == "yes":
        print("\nSolution:")
        print("```python")
        print("class BankAccount:")
        print("    def __init__(self, owner, balance=0):")
        print("        self.owner = owner")
        print("        self._balance = balance")
        print("        self.transactions = []")
        print("    ")
        print("    def deposit(self, amount):")
        print("        self._balance += amount")
        print("        self.transactions.append(f'Deposit: +${amount}')")
        print("    ")
        print("    def withdraw(self, amount):")
        print("        if amount <= self._balance:")
        print("            self._balance -= amount")
        print("            self.transactions.append(f'Withdrawal: -${amount}')")
        print("        else:")
        print("            print('Insufficient funds')")
        print("    ")
        print("    def get_balance(self):")
        print("        return self._balance")
        print("```")
        
        class BankAccount:
            def __init__(self, owner, balance=0):
                self.owner = owner
                self._balance = balance
                self.transactions = []
            
            def deposit(self, amount):
                self._balance += amount
                self.transactions.append(f"Deposit: +${amount}")
            
            def withdraw(self, amount):
                if amount <= self._balance:
                    self._balance -= amount
                    self.transactions.append(f"Withdrawal: -${amount}")
                else:
                    print("Insufficient funds")
            
            def get_balance(self):
                return self._balance
            
            def show_transactions(self):
                return "\n".join(self.transactions)
        
        account = BankAccount("Alice", 1000)
        account.deposit(500)
        account.withdraw(200)
        print(f"\nTest Account for {account.owner}")
        print(f"Balance: ${account.get_balance()}")
        print(f"\nTransactions:\n{account.show_transactions()}")
    else:
        print("\nHints:")
        print("  - Use _balance for protected attribute")
        print("  - Keep a list of transactions")
        print("  - Check balance before withdrawal")


def quiz_mode():
    """Interactive quiz to test understanding"""
    print("\n--- OOP Quiz ---")
    score = 0
    
    # Question 1
    print("\nQ1: What is __init__ used for?")
    print("1. To delete an object")
    print("2. To initialize object attributes (constructor)")
    print("3. To print an object")
    answer = input("Your answer (1-3): ")
    if answer == "2":
        print("✓ Correct!")
        score += 1
    else:
        print("✗ Incorrect. __init__ is the constructor method.")
    
    # Question 2
    print("\nQ2: What does 'self' represent?")
    print("1. The class itself")
    print("2. The current instance of the class")
    print("3. A static variable")
    answer = input("Your answer (1-3): ")
    if answer == "2":
        print("✓ Correct!")
        score += 1
    else:
        print("✗ Incorrect. 'self' represents the current instance.")
    
    # Question 3
    print("\nQ3: What is inheritance?")
    print("1. Creating multiple instances")
    print("2. A class deriving properties from another class")
    print("3. Hiding data in a class")
    answer = input("Your answer (1-3): ")
    if answer == "2":
        print("✓ Correct!")
        score += 1
    else:
        print("✗ Incorrect. Inheritance is deriving properties from a parent class.")
    
    # Question 4
    print("\nQ4: What does @property decorator do?")
    print("1. Makes a method private")
    print("2. Creates a class method")
    print("3. Allows method to be accessed like an attribute")
    answer = input("Your answer (1-3): ")
    if answer == "3":
        print("✓ Correct!")
        score += 1
    else:
        print("✗ Incorrect. @property allows method access like an attribute.")
    
    # Question 5
    print("\nQ5: What is encapsulation?")
    print("1. Hiding implementation details")
    print("2. Creating multiple classes")
    print("3. Inheriting from multiple parents")
    answer = input("Your answer (1-3): ")
    if answer == "1":
        print("✓ Correct!")
        score += 1
    else:
        print("✗ Incorrect. Encapsulation is hiding implementation details.")
    
    print(f"\n{'='*40}")
    print(f"Your score: {score}/5")
    if score == 5:
        print("Perfect! You've mastered OOP concepts!")
    elif score >= 4:
        print("Excellent! Review the topics you missed.")
    elif score >= 3:
        print("Good! Keep practicing OOP concepts.")
    else:
        print("Review the demonstrations to strengthen understanding.")
    print(f"{'='*40}")


### Main Menu to Run Sections ###
def main():
    """Main function with interactive menu"""
    while True:
        clear_screen()
        print("\n" + "="*65)
        print("  Python Basics: Object-Oriented Programming - Learning Menu")
        print("="*65)
        print("\nDemonstrations:")
        print("  1. Basic Classes and Objects")
        print("  2. Encapsulation (Public/Private)")
        print("  3. Inheritance")
        print("  4. Multiple Inheritance")
        print("  5. Class & Static Methods")
        print("  6. Properties (@property)")
        print("  7. Magic Methods (__str__, __len__, etc.)")
        print("\nVisual Learning Aids:")
        print("  12. 📊 Classes vs Objects Explained")
        print("  13. 📊 Inheritance Hierarchy")
        print("  14. 📊 Encapsulation (Access Levels)")
        print("  15. 📊 Polymorphism Visualization")
        print("  16. 📊 Magic Methods (Dunder)")
        print("\nInteractive Practice:")
        print("  8. Create a Vehicle Class")
        print("  9. Vehicle Inheritance (Car & Motorcycle)")
        print("  10. Enhanced Bank Account")
        print("  17. 🚀 TRY IT NOW - OOP Playground")
        print("\nAssessment:")
        print("  11. Take Quiz")
        print("\n  0. Exit")
        print("="*65)
        
        choice = input("Enter your choice (0-17): ")
        
        if choice == "1":
            demonstrate_basic_class()
        elif choice == "2":
            demonstrate_encapsulation()
        elif choice == "3":
            demonstrate_inheritance()
        elif choice == "4":
            demonstrate_multiple_inheritance()
        elif choice == "5":
            demonstrate_class_static_methods()
        elif choice == "6":
            demonstrate_properties()
        elif choice == "7":
            demonstrate_magic_methods()
        elif choice == "8":
            exercise_create_class()
        elif choice == "9":
            exercise_inheritance()
        elif choice == "10":
            exercise_bank_account()
        elif choice == "11":
            quiz_mode()
        elif choice == "12":
            visualize_class_and_object()
        elif choice == "13":
            visualize_inheritance()
        elif choice == "14":
            visualize_encapsulation()
        elif choice == "15":
            visualize_polymorphism()
        elif choice == "16":
            visualize_magic_methods()
        elif choice == "17":
            try_it_now_oop()
        elif choice == "0":
            print("\n" + "="*65)
            print("Outstanding! You've completed OOP fundamentals!")
            print("="*65)
            break
        else:
            print("\n⚠ Invalid choice. Please enter a number between 0-17.")


if __name__ == "__main__":
    main()
