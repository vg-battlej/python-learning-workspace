"""
Intermediate Python: Decorators
===============================

This module covers function decorators, class decorators, and built-in decorators.
"""

import time
import functools

# Basic decorator
def my_decorator(func):
    """A simple decorator that prints before and after function execution"""
    def wrapper():
        print("Before function execution")
        func()
        print("After function execution")
    return wrapper

@my_decorator
def say_hello():
    print("Hello!")

print("--- Basic Decorator ---")
say_hello()

# Decorator with arguments
def timing_decorator(func):
    """Decorator that measures execution time"""
    @functools.wraps(func)  # Preserves original function metadata
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"{func.__name__} took {end_time - start_time:.4f} seconds")
        return result
    return wrapper

@timing_decorator
def slow_function():
    """A function that takes some time"""
    time.sleep(0.1)
    return "Done!"

print("\n--- Timing Decorator ---")
result = slow_function()
print(f"Result: {result}")

# Decorator with parameters
def repeat(times):
    """Decorator factory that repeats function execution"""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for _ in range(times):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator

@repeat(3)
def greet(name):
    print(f"Hello, {name}!")

print("\n--- Parameterized Decorator ---")
greet("Alice")

# Multiple decorators
def bold(func):
    """Add bold formatting"""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return f"**{result}**"
    return wrapper

def italic(func):
    """Add italic formatting"""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return f"*{result}*"
    return wrapper

@bold
@italic
def format_text(text):
    return text

print("\n--- Multiple Decorators ---")
formatted = format_text("Important message")
print(formatted)

# Class-based decorator
class CountCalls:
    """Decorator class that counts function calls"""
    
    def __init__(self, func):
        self.func = func
        self.count = 0
    
    def __call__(self, *args, **kwargs):
        self.count += 1
        print(f"{self.func.__name__} has been called {self.count} times")
        return self.func(*args, **kwargs)

@CountCalls
def add_numbers(a, b):
    return a + b

print("\n--- Class-based Decorator ---")
print(f"5 + 3 = {add_numbers(5, 3)}")
print(f"10 + 20 = {add_numbers(10, 20)}")

# Built-in decorators demonstration
class Calculator:
    """Calculator class demonstrating built-in decorators"""
    
    def __init__(self, name):
        self.name = name
    
    @staticmethod
    def add(a, b):
        """Static method - doesn't need instance"""
        return a + b
    
    @classmethod
    def create_default(cls):
        """Class method - creates instance with default values"""
        return cls("Default Calculator")
    
    @property
    def description(self):
        """Property - computed attribute"""
        return f"This is {self.name}"
    
    @description.setter
    def description(self, value):
        """Property setter"""
        self.name = value.replace("This is ", "")

print("\n--- Built-in Decorators ---")
calc = Calculator("Scientific Calculator")
print(f"Static method: 5 + 3 = {Calculator.add(5, 3)}")
print(f"Property: {calc.description}")

default_calc = Calculator.create_default()
print(f"Class method result: {default_calc.description}")

# Practical decorator examples
def cache(func):
    """Simple caching decorator"""
    cached_results = {}
    
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        # Create a key from arguments
        key = str(args) + str(sorted(kwargs.items()))
        
        if key in cached_results:
            print(f"Cache hit for {func.__name__}")
            return cached_results[key]
        
        print(f"Computing {func.__name__}")
        result = func(*args, **kwargs)
        cached_results[key] = result
        return result
    
    return wrapper

@cache
def fibonacci(n):
    """Calculate Fibonacci number (inefficient without caching)"""
    if n < 2:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

print("\n--- Caching Decorator ---")
print(f"Fibonacci(10) = {fibonacci(10)}")
print(f"Fibonacci(10) = {fibonacci(10)}")  # Should hit cache

# Authentication decorator example
def require_auth(func):
    """Decorator that checks authentication"""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        # In real app, this would check actual authentication
        authenticated = True  # Simulate authentication
        
        if not authenticated:
            return "Access denied: Authentication required"
        
        return func(*args, **kwargs)
    return wrapper

@require_auth
def sensitive_operation():
    return "Performing sensitive operation..."

print("\n--- Authentication Decorator ---")
print(sensitive_operation())

# Decorator for input validation
def validate_types(*types):
    """Decorator that validates argument types"""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for i, (arg, expected_type) in enumerate(zip(args, types)):
                if not isinstance(arg, expected_type):
                    raise TypeError(f"Argument {i+1} must be of type {expected_type.__name__}")
            return func(*args, **kwargs)
        return wrapper
    return decorator

@validate_types(str, int)
def create_user(name, age):
    return f"User: {name}, Age: {age}"

print("\n--- Validation Decorator ---")
try:
    print(create_user("Alice", 25))
    print(create_user("Bob", "thirty"))  # This will raise an error
except TypeError as e:
    print(f"Error: {e}")

print("\n--- Exercises ---")
# TODO: Create a decorator that logs function calls with arguments
# TODO: Write a decorator that retries a function on failure
# TODO: Implement a rate-limiting decorator