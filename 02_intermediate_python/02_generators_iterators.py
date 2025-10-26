"""
Intermediate Python: Generators and Iterators
=============================================

This module covers generators, iterators, and lazy evaluation in Python.
"""

# Basic generator function
def count_up_to(max_count):
    """Generator that yields numbers from 1 to max_count"""
    count = 1
    while count <= max_count:
        yield count
        count += 1

print("--- Basic Generator ---")
counter = count_up_to(5)
print(f"Generator object: {counter}")

for num in counter:
    print(f"Generated: {num}")

# Generator expressions (similar to list comprehensions)
print("\n--- Generator Expressions ---")
squares_gen = (x**2 for x in range(1, 6))
print(f"Generator expression: {squares_gen}")

for square in squares_gen:
    print(f"Square: {square}")

# Comparison: List vs Generator memory usage
import sys

print("\n--- Memory Comparison ---")
list_comp = [x**2 for x in range(1000)]
gen_exp = (x**2 for x in range(1000))

print(f"List comprehension size: {sys.getsizeof(list_comp)} bytes")
print(f"Generator expression size: {sys.getsizeof(gen_exp)} bytes")

# Fibonacci generator
def fibonacci_generator():
    """Generate Fibonacci sequence indefinitely"""
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

print("\n--- Fibonacci Generator ---")
fib = fibonacci_generator()
for i, num in enumerate(fib):
    if i >= 10:  # Stop after 10 numbers
        break
    print(f"Fib({i}): {num}")

# Generator with send() method
def echo_generator():
    """Generator that echoes sent values"""
    value = None
    while True:
        value = yield f"Received: {value}"

print("\n--- Generator with send() ---")
echo = echo_generator()
next(echo)  # Prime the generator
print(echo.send("Hello"))
print(echo.send("World"))
print(echo.send(42))

# Generator for file processing (memory efficient)
def read_large_file(filename):
    """Generator to read large files line by line"""
    try:
        with open(filename, 'r') as file:
            for line in file:
                yield line.strip()
    except FileNotFoundError:
        yield "File not found - this is a demo"

print("\n--- File Processing Generator ---")
file_reader = read_large_file("nonexistent_file.txt")
for line in file_reader:
    print(f"Line: {line}")
    break  # Just show first line

# Custom iterator class
class CountDown:
    """Custom iterator that counts down from a number"""
    
    def __init__(self, start):
        self.start = start
    
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.start <= 0:
            raise StopIteration
        self.start -= 1
        return self.start + 1

print("\n--- Custom Iterator ---")
countdown = CountDown(5)
for num in countdown:
    print(f"Countdown: {num}")

# Iterator protocol with __iter__ and __next__
class Range:
    """Custom range iterator"""
    
    def __init__(self, start, end, step=1):
        self.current = start
        self.end = end
        self.step = step
    
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.current >= self.end:
            raise StopIteration
        else:
            current = self.current
            self.current += self.step
            return current

print("\n--- Custom Range Iterator ---")
my_range = Range(0, 10, 2)
for num in my_range:
    print(f"Custom range: {num}")

# Generator delegation with yield from
def gen1():
    """First generator"""
    for i in range(3):
        yield f"gen1: {i}"

def gen2():
    """Second generator"""
    for i in range(3, 6):
        yield f"gen2: {i}"

def combined_generator():
    """Combine multiple generators using yield from"""
    yield from gen1()
    yield from gen2()
    yield "All done!"

print("\n--- Generator Delegation ---")
for item in combined_generator():
    print(item)

# Practical example: Processing data pipeline
def read_data():
    """Simulate reading data"""
    data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    for item in data:
        yield item

def filter_even(numbers):
    """Filter even numbers"""
    for num in numbers:
        if num % 2 == 0:
            yield num

def square_numbers(numbers):
    """Square the numbers"""
    for num in numbers:
        yield num ** 2

def process_data():
    """Data processing pipeline using generators"""
    data = read_data()
    even_data = filter_even(data)
    squared_data = square_numbers(even_data)
    return squared_data

print("\n--- Data Processing Pipeline ---")
processed = process_data()
for result in processed:
    print(f"Processed: {result}")

# Generator for infinite sequences
def cycle(items):
    """Cycle through items infinitely"""
    while True:
        for item in items:
            yield item

print("\n--- Infinite Generator ---")
colors = cycle(['red', 'green', 'blue'])
for i, color in enumerate(colors):
    if i >= 8:  # Stop after 8 items
        break
    print(f"Color {i+1}: {color}")

# Working with built-in functions and generators
import itertools

print("\n--- Built-in Functions with Generators ---")

# Using map with generator
numbers = (x for x in range(1, 6))
doubled = map(lambda x: x * 2, numbers)
print(f"Doubled: {list(doubled)}")

# Using filter with generator
numbers = (x for x in range(1, 11))
even_nums = filter(lambda x: x % 2 == 0, numbers)
print(f"Even numbers: {list(even_nums)}")

# Using itertools with generators
def number_generator():
    """Generate numbers 1-5"""
    for i in range(1, 6):
        yield i

# Chain multiple generators
gen1 = number_generator()
gen2 = (x * 10 for x in range(1, 4))
chained = itertools.chain(gen1, gen2)
print(f"Chained: {list(chained)}")

# Take first n items from infinite generator
infinite_nums = itertools.count(1)  # 1, 2, 3, 4, ...
first_ten = itertools.islice(infinite_nums, 10)
print(f"First 10 from infinite: {list(first_ten)}")

print("\n--- Exercises ---")
# TODO: Create a generator that yields prime numbers
# TODO: Write a generator that reads CSV files line by line
# TODO: Implement a generator that flattens nested lists