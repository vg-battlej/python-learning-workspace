"""
Python Challenges Library
=========================

Progressive coding challenges from beginner to advanced.
Each challenge includes difficulty level, description, test cases, and solution.
"""

import time
import os
import platform

def clear_screen():
    """Clear the terminal screen for better readability"""
    if platform.system() == "Windows":
        os.system('cls')
    else:
        os.system('clear')


class Challenge:
    """Base class for coding challenges"""
    def __init__(self, name, difficulty, description, examples):
        self.name = name
        self.difficulty = difficulty
        self.description = description
        self.examples = examples
    
    def display(self):
        """Display challenge information"""
        print("\n" + "="*70)
        print(f"🎯 CHALLENGE: {self.name}")
        print(f"📊 Difficulty: {self.difficulty}")
        print("="*70)
        print(f"\n{self.description}")
        print("\nExamples:")
        for example in self.examples:
            print(f"  {example}")
        print()


# ==================== BEGINNER CHALLENGES ====================

def challenge_1_reverse_string():
    """Challenge 1: Reverse a String"""
    challenge = Challenge(
        name="Reverse a String",
        difficulty="⭐ Beginner",
        description="Write a function that takes a string and returns it reversed.",
        examples=[
            "reverse_string('hello') → 'olleh'",
            "reverse_string('Python') → 'nohtyP'",
            "reverse_string('12345') → '54321'"
        ]
    )
    challenge.display()
    
    choice = input("Would you like to (1) Try yourself or (2) See solution? ")
    
    if choice == "2":
        print("\n✅ SOLUTION:")
        print("""
def reverse_string(text):
    return text[::-1]

# Alternative methods:
# Method 1: Using slicing (most Pythonic)
def reverse_v1(text):
    return text[::-1]

# Method 2: Using reversed() and join()
def reverse_v2(text):
    return ''.join(reversed(text))

# Method 3: Manual loop
def reverse_v3(text):
    result = ''
    for char in text:
        result = char + result
    return result
""")
        
        print("\n🔬 Testing the solution:")
        def reverse_string(text):
            return text[::-1]
        
        tests = ['hello', 'Python', '12345']
        for test in tests:
            result = reverse_string(test)
            print(f"  reverse_string('{test}') → '{result}'")
    else:
        print("\n💡 Hints:")
        print("  - Try using string slicing with [::-1]")
        print("  - Or use reversed() function with join()")
        print("  - Or build result character by character")


def challenge_2_palindrome():
    """Challenge 2: Check if Palindrome"""
    challenge = Challenge(
        name="Palindrome Checker",
        difficulty="⭐ Beginner",
        description="Write a function that checks if a string is a palindrome (reads same forwards and backwards).",
        examples=[
            "is_palindrome('racecar') → True",
            "is_palindrome('hello') → False",
            "is_palindrome('A man a plan a canal Panama') → True (ignore spaces/case)"
        ]
    )
    challenge.display()
    
    choice = input("Would you like to (1) Try yourself or (2) See solution? ")
    
    if choice == "2":
        print("\n✅ SOLUTION:")
        print("""
def is_palindrome(text):
    # Remove spaces and convert to lowercase
    cleaned = text.replace(' ', '').lower()
    # Check if string equals its reverse
    return cleaned == cleaned[::-1]

# Step-by-step version:
def is_palindrome_verbose(text):
    cleaned = text.replace(' ', '').lower()
    reversed_text = cleaned[::-1]
    if cleaned == reversed_text:
        return True
    else:
        return False
""")
        
        print("\n🔬 Testing the solution:")
        def is_palindrome(text):
            cleaned = text.replace(' ', '').lower()
            return cleaned == cleaned[::-1]
        
        tests = ['racecar', 'hello', 'A man a plan a canal Panama', 'Madam']
        for test in tests:
            result = is_palindrome(test)
            print(f"  is_palindrome('{test}') → {result}")
    else:
        print("\n💡 Hints:")
        print("  - Clean the string: remove spaces, convert to lowercase")
        print("  - Compare string with its reverse")
        print("  - Use replace() to remove spaces")


def challenge_3_count_vowels():
    """Challenge 3: Count Vowels"""
    challenge = Challenge(
        name="Count Vowels",
        difficulty="⭐ Beginner",
        description="Write a function that counts the number of vowels (a, e, i, o, u) in a string.",
        examples=[
            "count_vowels('hello') → 2",
            "count_vowels('Python') → 1",
            "count_vowels('aeiou') → 5"
        ]
    )
    challenge.display()
    
    choice = input("Would you like to (1) Try yourself or (2) See solution? ")
    
    if choice == "2":
        print("\n✅ SOLUTION:")
        print("""
def count_vowels(text):
    vowels = 'aeiouAEIOU'
    count = 0
    for char in text:
        if char in vowels:
            count += 1
    return count

# Using list comprehension (more Pythonic):
def count_vowels_v2(text):
    vowels = 'aeiouAEIOU'
    return sum(1 for char in text if char in vowels)
""")
        
        print("\n🔬 Testing the solution:")
        def count_vowels(text):
            vowels = 'aeiouAEIOU'
            return sum(1 for char in text if char in vowels)
        
        tests = ['hello', 'Python', 'aeiou', 'xyz']
        for test in tests:
            result = count_vowels(test)
            print(f"  count_vowels('{test}') → {result}")
    else:
        print("\n💡 Hints:")
        print("  - Define vowels as a string: 'aeiouAEIOU'")
        print("  - Loop through each character")
        print("  - Check if character is in vowels")


# ==================== INTERMEDIATE CHALLENGES ====================

def challenge_4_fibonacci():
    """Challenge 4: Fibonacci Sequence"""
    challenge = Challenge(
        name="Fibonacci Sequence",
        difficulty="⭐⭐ Intermediate",
        description="Generate the first n numbers in the Fibonacci sequence.",
        examples=[
            "fibonacci(5) → [0, 1, 1, 2, 3]",
            "fibonacci(8) → [0, 1, 1, 2, 3, 5, 8, 13]",
            "fibonacci(1) → [0]"
        ]
    )
    challenge.display()
    
    choice = input("Would you like to (1) Try yourself or (2) See solution? ")
    
    if choice == "2":
        print("\n✅ SOLUTION:")
        print("""
def fibonacci(n):
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]
    
    fib = [0, 1]
    for i in range(2, n):
        fib.append(fib[i-1] + fib[i-2])
    return fib

# Recursive version (less efficient):
def fibonacci_recursive(n):
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    else:
        fib = fibonacci_recursive(n - 1)
        if len(fib) >= 2:
            fib.append(fib[-1] + fib[-2])
        else:
            fib.append(1)
        return fib
""")
        
        print("\n🔬 Testing the solution:")
        def fibonacci(n):
            if n <= 0:
                return []
            elif n == 1:
                return [0]
            elif n == 2:
                return [0, 1]
            fib = [0, 1]
            for i in range(2, n):
                fib.append(fib[i-1] + fib[i-2])
            return fib
        
        tests = [5, 8, 10]
        for test in tests:
            result = fibonacci(test)
            print(f"  fibonacci({test}) → {result}")
    else:
        print("\n💡 Hints:")
        print("  - Start with [0, 1]")
        print("  - Each new number is sum of previous two")
        print("  - Use a loop to generate remaining numbers")


def challenge_5_anagram():
    """Challenge 5: Anagram Checker"""
    challenge = Challenge(
        name="Anagram Checker",
        difficulty="⭐⭐ Intermediate",
        description="Check if two strings are anagrams (contain same letters in different order).",
        examples=[
            "is_anagram('listen', 'silent') → True",
            "is_anagram('hello', 'world') → False",
            "is_anagram('Dormitory', 'Dirty room') → True (ignore spaces/case)"
        ]
    )
    challenge.display()
    
    choice = input("Would you like to (1) Try yourself or (2) See solution? ")
    
    if choice == "2":
        print("\n✅ SOLUTION:")
        print("""
def is_anagram(str1, str2):
    # Clean strings: remove spaces and convert to lowercase
    clean1 = str1.replace(' ', '').lower()
    clean2 = str2.replace(' ', '').lower()
    
    # Sort characters and compare
    return sorted(clean1) == sorted(clean2)

# Alternative using Counter:
from collections import Counter

def is_anagram_v2(str1, str2):
    clean1 = str1.replace(' ', '').lower()
    clean2 = str2.replace(' ', '').lower()
    return Counter(clean1) == Counter(clean2)
""")
        
        print("\n🔬 Testing the solution:")
        def is_anagram(str1, str2):
            clean1 = str1.replace(' ', '').lower()
            clean2 = str2.replace(' ', '').lower()
            return sorted(clean1) == sorted(clean2)
        
        tests = [
            ('listen', 'silent'),
            ('hello', 'world'),
            ('Dormitory', 'Dirty room')
        ]
        for str1, str2 in tests:
            result = is_anagram(str1, str2)
            print(f"  is_anagram('{str1}', '{str2}') → {result}")
    else:
        print("\n💡 Hints:")
        print("  - Clean both strings (remove spaces, lowercase)")
        print("  - Sort both strings and compare")
        print("  - Or use Counter from collections")


def challenge_6_prime_numbers():
    """Challenge 6: Find Prime Numbers"""
    challenge = Challenge(
        name="Find Prime Numbers",
        difficulty="⭐⭐ Intermediate",
        description="Return a list of all prime numbers up to n.",
        examples=[
            "find_primes(10) → [2, 3, 5, 7]",
            "find_primes(20) → [2, 3, 5, 7, 11, 13, 17, 19]",
            "find_primes(5) → [2, 3, 5]"
        ]
    )
    challenge.display()
    
    choice = input("Would you like to (1) Try yourself or (2) See solution? ")
    
    if choice == "2":
        print("\n✅ SOLUTION:")
        print("""
def find_primes(n):
    if n < 2:
        return []
    
    primes = []
    for num in range(2, n + 1):
        is_prime = True
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            primes.append(num)
    return primes

# Using list comprehension with helper function:
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def find_primes_v2(n):
    return [num for num in range(2, n + 1) if is_prime(num)]
""")
        
        print("\n🔬 Testing the solution:")
        def is_prime(n):
            if n < 2:
                return False
            for i in range(2, int(n ** 0.5) + 1):
                if n % i == 0:
                    return False
            return True
        
        def find_primes(n):
            return [num for num in range(2, n + 1) if is_prime(num)]
        
        tests = [10, 20, 30]
        for test in tests:
            result = find_primes(test)
            print(f"  find_primes({test}) → {result}")
    else:
        print("\n💡 Hints:")
        print("  - A prime number is only divisible by 1 and itself")
        print("  - Check divisibility from 2 to √n")
        print("  - Use a helper function to check if number is prime")


# ==================== ADVANCED CHALLENGES ====================

def challenge_7_two_sum():
    """Challenge 7: Two Sum Problem"""
    challenge = Challenge(
        name="Two Sum",
        difficulty="⭐⭐⭐ Advanced",
        description="Find two numbers in a list that add up to a target sum. Return their indices.",
        examples=[
            "two_sum([2, 7, 11, 15], 9) → [0, 1]  (2 + 7 = 9)",
            "two_sum([3, 2, 4], 6) → [1, 2]  (2 + 4 = 6)",
            "two_sum([1, 5, 3, 7], 10) → [1, 3]  (5 + 7 = 12... wait, that's 12, not 10)"
        ]
    )
    challenge.display()
    
    choice = input("Would you like to (1) Try yourself or (2) See solution? ")
    
    if choice == "2":
        print("\n✅ SOLUTION:")
        print("""
def two_sum(nums, target):
    # Use hash map for O(n) solution
    seen = {}
    
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    
    return []  # No solution found

# Brute force O(n²) approach:
def two_sum_brute(nums, target):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]
    return []
""")
        
        print("\n🔬 Testing the solution:")
        def two_sum(nums, target):
            seen = {}
            for i, num in enumerate(nums):
                complement = target - num
                if complement in seen:
                    return [seen[complement], i]
                seen[num] = i
            return []
        
        tests = [
            ([2, 7, 11, 15], 9),
            ([3, 2, 4], 6),
            ([1, 5, 3, 7], 10)
        ]
        for nums, target in tests:
            result = two_sum(nums, target)
            print(f"  two_sum({nums}, {target}) → {result}")
    else:
        print("\n💡 Hints:")
        print("  - For each number, calculate what you need to reach target")
        print("  - Use a dictionary to store numbers you've seen")
        print("  - Check if complement exists in dictionary")


def challenge_8_longest_substring():
    """Challenge 8: Longest Substring Without Repeating Characters"""
    challenge = Challenge(
        name="Longest Unique Substring",
        difficulty="⭐⭐⭐ Advanced",
        description="Find the length of the longest substring without repeating characters.",
        examples=[
            "longest_unique('abcabcbb') → 3  ('abc')",
            "longest_unique('bbbbb') → 1  ('b')",
            "longest_unique('pwwkew') → 3  ('wke')"
        ]
    )
    challenge.display()
    
    choice = input("Would you like to (1) Try yourself or (2) See solution? ")
    
    if choice == "2":
        print("\n✅ SOLUTION:")
        print("""
def longest_unique(s):
    char_set = set()
    left = 0
    max_length = 0
    
    for right in range(len(s)):
        # Remove characters until no duplicates
        while s[right] in char_set:
            char_set.remove(s[left])
            left += 1
        
        char_set.add(s[right])
        max_length = max(max_length, right - left + 1)
    
    return max_length
""")
        
        print("\n🔬 Testing the solution:")
        def longest_unique(s):
            char_set = set()
            left = 0
            max_length = 0
            
            for right in range(len(s)):
                while s[right] in char_set:
                    char_set.remove(s[left])
                    left += 1
                char_set.add(s[right])
                max_length = max(max_length, right - left + 1)
            
            return max_length
        
        tests = ['abcabcbb', 'bbbbb', 'pwwkew', 'dvdf']
        for test in tests:
            result = longest_unique(test)
            print(f"  longest_unique('{test}') → {result}")
    else:
        print("\n💡 Hints:")
        print("  - Use sliding window technique")
        print("  - Use a set to track unique characters")
        print("  - Move left pointer when duplicate found")


# ==================== RECURSION CHALLENGES ====================

def challenge_9_factorial_recursion():
    """Challenge 9: Factorial Using Recursion"""
    challenge = Challenge(
        name="Factorial (Recursion)",
        difficulty="⭐⭐ Intermediate",
        description="Write a recursive function to calculate factorial of a number.",
        examples=[
            "factorial(5) → 120  (5 × 4 × 3 × 2 × 1)",
            "factorial(3) → 6    (3 × 2 × 1)",
            "factorial(0) → 1    (base case)"
        ]
    )
    challenge.display()
    
    choice = input("Would you like to (1) Try yourself or (2) See solution? ")
    
    if choice == "2":
        print("\n✅ SOLUTION:")
        print("""
def factorial(n):
    # Base case
    if n == 0 or n == 1:
        return 1
    
    # Recursive case
    return n * factorial(n - 1)

# Explanation:
# factorial(5) = 5 × factorial(4)
#              = 5 × 4 × factorial(3)
#              = 5 × 4 × 3 × factorial(2)
#              = 5 × 4 × 3 × 2 × factorial(1)
#              = 5 × 4 × 3 × 2 × 1
#              = 120
""")
        
        print("\n🔬 Testing the solution:")
        def factorial(n):
            if n == 0 or n == 1:
                return 1
            return n * factorial(n - 1)
        
        tests = [0, 1, 3, 5, 7]
        for test in tests:
            result = factorial(test)
            print(f"  factorial({test}) → {result}")
    else:
        print("\n💡 Hints:")
        print("  - Base case: factorial(0) = factorial(1) = 1")
        print("  - Recursive case: n! = n × (n-1)!")
        print("  - Make sure to handle the base case first")


def challenge_10_power_recursion():
    """Challenge 10: Calculate Power Using Recursion"""
    challenge = Challenge(
        name="Power Function (Recursion)",
        difficulty="⭐⭐ Intermediate",
        description="Write a recursive function to calculate base^exponent.",
        examples=[
            "power(2, 3) → 8   (2³)",
            "power(5, 2) → 25  (5²)",
            "power(3, 0) → 1   (3⁰)"
        ]
    )
    challenge.display()
    
    choice = input("Would you like to (1) Try yourself or (2) See solution? ")
    
    if choice == "2":
        print("\n✅ SOLUTION:")
        print("""
def power(base, exp):
    # Base case
    if exp == 0:
        return 1
    
    # Recursive case
    return base * power(base, exp - 1)

# Optimized version (divide and conquer):
def power_optimized(base, exp):
    if exp == 0:
        return 1
    if exp % 2 == 0:
        half = power_optimized(base, exp // 2)
        return half * half
    else:
        return base * power_optimized(base, exp - 1)
""")
        
        print("\n🔬 Testing the solution:")
        def power(base, exp):
            if exp == 0:
                return 1
            return base * power(base, exp - 1)
        
        tests = [(2, 3), (5, 2), (3, 0), (2, 10)]
        for base, exp in tests:
            result = power(base, exp)
            print(f"  power({base}, {exp}) → {result}")
    else:
        print("\n💡 Hints:")
        print("  - Base case: any number to power 0 is 1")
        print("  - Recursive case: base^exp = base × base^(exp-1)")
        print("  - Think about breaking down the problem")


def challenge_11_sum_digits_recursion():
    """Challenge 11: Sum of Digits Using Recursion"""
    challenge = Challenge(
        name="Sum of Digits (Recursion)",
        difficulty="⭐⭐ Intermediate",
        description="Write a recursive function to sum all digits of a number.",
        examples=[
            "sum_digits(123) → 6   (1 + 2 + 3)",
            "sum_digits(456) → 15  (4 + 5 + 6)",
            "sum_digits(9) → 9     (single digit)"
        ]
    )
    challenge.display()
    
    choice = input("Would you like to (1) Try yourself or (2) See solution? ")
    
    if choice == "2":
        print("\n✅ SOLUTION:")
        print("""
def sum_digits(n):
    # Base case: single digit
    if n < 10:
        return n
    
    # Recursive case: last digit + sum of rest
    return (n % 10) + sum_digits(n // 10)

# Example: sum_digits(123)
# = 3 + sum_digits(12)
# = 3 + (2 + sum_digits(1))
# = 3 + 2 + 1
# = 6
""")
        
        print("\n🔬 Testing the solution:")
        def sum_digits(n):
            if n < 10:
                return n
            return (n % 10) + sum_digits(n // 10)
        
        tests = [9, 123, 456, 9876]
        for test in tests:
            result = sum_digits(test)
            print(f"  sum_digits({test}) → {result}")
    else:
        print("\n💡 Hints:")
        print("  - Base case: if n < 10, return n")
        print("  - Use n % 10 to get last digit")
        print("  - Use n // 10 to get remaining digits")


# ==================== DATA STRUCTURE CHALLENGES ====================

def challenge_12_merge_sorted_lists():
    """Challenge 12: Merge Two Sorted Lists"""
    challenge = Challenge(
        name="Merge Sorted Lists",
        difficulty="⭐⭐⭐ Advanced",
        description="Merge two sorted lists into one sorted list.",
        examples=[
            "merge([1, 3, 5], [2, 4, 6]) → [1, 2, 3, 4, 5, 6]",
            "merge([1, 2], [3, 4]) → [1, 2, 3, 4]",
            "merge([], [1, 2]) → [1, 2]"
        ]
    )
    challenge.display()
    
    choice = input("Would you like to (1) Try yourself or (2) See solution? ")
    
    if choice == "2":
        print("\n✅ SOLUTION:")
        print("""
def merge_sorted_lists(list1, list2):
    result = []
    i, j = 0, 0
    
    # Compare elements from both lists
    while i < len(list1) and j < len(list2):
        if list1[i] <= list2[j]:
            result.append(list1[i])
            i += 1
        else:
            result.append(list2[j])
            j += 1
    
    # Add remaining elements
    result.extend(list1[i:])
    result.extend(list2[j:])
    
    return result
""")
        
        print("\n🔬 Testing the solution:")
        def merge_sorted_lists(list1, list2):
            result = []
            i, j = 0, 0
            while i < len(list1) and j < len(list2):
                if list1[i] <= list2[j]:
                    result.append(list1[i])
                    i += 1
                else:
                    result.append(list2[j])
                    j += 1
            result.extend(list1[i:])
            result.extend(list2[j:])
            return result
        
        tests = [
            ([1, 3, 5], [2, 4, 6]),
            ([1, 2], [3, 4]),
            ([], [1, 2]),
            ([1], [])
        ]
        for list1, list2 in tests:
            result = merge_sorted_lists(list1, list2)
            print(f"  merge({list1}, {list2}) → {result}")
    else:
        print("\n💡 Hints:")
        print("  - Use two pointers, one for each list")
        print("  - Compare elements and add smaller one to result")
        print("  - Don't forget remaining elements after one list ends")


def challenge_13_remove_duplicates():
    """Challenge 13: Remove Duplicates from List"""
    challenge = Challenge(
        name="Remove Duplicates (Preserve Order)",
        difficulty="⭐⭐ Intermediate",
        description="Remove duplicates from a list while preserving original order.",
        examples=[
            "remove_duplicates([1, 2, 2, 3, 1]) → [1, 2, 3]",
            "remove_duplicates([4, 5, 4, 6]) → [4, 5, 6]",
            "remove_duplicates([1, 1, 1]) → [1]"
        ]
    )
    challenge.display()
    
    choice = input("Would you like to (1) Try yourself or (2) See solution? ")
    
    if choice == "2":
        print("\n✅ SOLUTION:")
        print("""
def remove_duplicates(lst):
    seen = set()
    result = []
    
    for item in lst:
        if item not in seen:
            seen.add(item)
            result.append(item)
    
    return result

# Alternative: Using dict (Python 3.7+ maintains insertion order)
def remove_duplicates_v2(lst):
    return list(dict.fromkeys(lst))
""")
        
        print("\n🔬 Testing the solution:")
        def remove_duplicates(lst):
            seen = set()
            result = []
            for item in lst:
                if item not in seen:
                    seen.add(item)
                    result.append(item)
            return result
        
        tests = [
            [1, 2, 2, 3, 1],
            [4, 5, 4, 6],
            [1, 1, 1],
            ['a', 'b', 'a', 'c']
        ]
        for test in tests:
            result = remove_duplicates(test)
            print(f"  remove_duplicates({test}) → {result}")
    else:
        print("\n💡 Hints:")
        print("  - Use a set to track seen elements")
        print("  - Build a new list with only first occurrences")
        print("  - Sets have O(1) lookup time")


def challenge_14_find_missing_number():
    """Challenge 14: Find Missing Number in Sequence"""
    challenge = Challenge(
        name="Find Missing Number",
        difficulty="⭐⭐⭐ Advanced",
        description="Find the missing number in a sequence from 1 to n.",
        examples=[
            "find_missing([1, 2, 4, 5]) → 3",
            "find_missing([3, 1, 4, 5, 6, 2, 8, 9]) → 7",
            "find_missing([2, 3, 4, 5]) → 1"
        ]
    )
    challenge.display()
    
    choice = input("Would you like to (1) Try yourself or (2) See solution? ")
    
    if choice == "2":
        print("\n✅ SOLUTION:")
        print("""
def find_missing(nums):
    n = len(nums) + 1  # Total should be n numbers
    expected_sum = n * (n + 1) // 2  # Sum formula: 1+2+...+n
    actual_sum = sum(nums)
    return expected_sum - actual_sum

# Alternative: Using XOR (bitwise)
def find_missing_xor(nums):
    n = len(nums) + 1
    xor_all = 0
    
    # XOR all numbers from 1 to n
    for i in range(1, n + 1):
        xor_all ^= i
    
    # XOR all numbers in array
    for num in nums:
        xor_all ^= num
    
    return xor_all  # Missing number remains
""")
        
        print("\n🔬 Testing the solution:")
        def find_missing(nums):
            n = len(nums) + 1
            expected_sum = n * (n + 1) // 2
            actual_sum = sum(nums)
            return expected_sum - actual_sum
        
        tests = [
            [1, 2, 4, 5],
            [3, 1, 4, 5, 6, 2, 8, 9],
            [2, 3, 4, 5]
        ]
        for test in tests:
            result = find_missing(test)
            print(f"  find_missing({test}) → {result}")
    else:
        print("\n💡 Hints:")
        print("  - Calculate expected sum using formula: n(n+1)/2")
        print("  - Subtract actual sum from expected sum")
        print("  - Or use XOR properties (a ^ a = 0, a ^ 0 = a)")


def challenge_15_rotate_list():
    """Challenge 15: Rotate List"""
    challenge = Challenge(
        name="Rotate List",
        difficulty="⭐⭐ Intermediate",
        description="Rotate a list to the right by k positions.",
        examples=[
            "rotate([1, 2, 3, 4, 5], 2) → [4, 5, 1, 2, 3]",
            "rotate([1, 2, 3], 1) → [3, 1, 2]",
            "rotate([1, 2, 3, 4], 4) → [1, 2, 3, 4]"
        ]
    )
    challenge.display()
    
    choice = input("Would you like to (1) Try yourself or (2) See solution? ")
    
    if choice == "2":
        print("\n✅ SOLUTION:")
        print("""
def rotate_list(lst, k):
    if not lst:
        return lst
    
    # Handle k larger than list length
    k = k % len(lst)
    
    # Rotate: last k elements + first elements
    return lst[-k:] + lst[:-k]

# Alternative: Using deque
from collections import deque

def rotate_with_deque(lst, k):
    d = deque(lst)
    d.rotate(k)
    return list(d)
""")
        
        print("\n🔬 Testing the solution:")
        def rotate_list(lst, k):
            if not lst:
                return lst
            k = k % len(lst)
            return lst[-k:] + lst[:-k]
        
        tests = [
            ([1, 2, 3, 4, 5], 2),
            ([1, 2, 3], 1),
            ([1, 2, 3, 4], 4),
            ([1, 2], 3)
        ]
        for lst, k in tests:
            result = rotate_list(lst, k)
            print(f"  rotate({lst}, {k}) → {result}")
    else:
        print("\n💡 Hints:")
        print("  - Use list slicing: lst[-k:] + lst[:-k]")
        print("  - Handle k > len(lst) using modulo")
        print("  - Or use collections.deque.rotate()")


def timed_challenge():
    """Timed coding challenge"""
    print("\n" + "="*70)
    print("⏱️  TIMED CHALLENGE - FizzBuzz Variant")
    print("="*70)
    print("""
Write a function that prints numbers 1 to 50, but:
- Print 'Fizz' for multiples of 3
- Print 'Buzz' for multiples of 5
- Print 'Bang' for multiples of 7
- Print 'FizzBuzz' for multiples of both 3 and 5
- Print 'FizzBang' for multiples of both 3 and 7
- Print 'BuzzBang' for multiples of both 5 and 7
- Print 'FizzBuzzBang' for multiples of 3, 5, and 7

You have 5 minutes! Ready?
""")
    
    input("Press Enter to start the timer...")
    start_time = time.time()
    
    input("\nPress Enter when finished (or to see solution)...")
    elapsed = time.time() - start_time
    
    print(f"\n⏱️  Time taken: {elapsed:.1f} seconds")
    
    print("\n✅ SOLUTION:")
    print("""
def fizzbuzzbang():
    for i in range(1, 51):
        output = ''
        if i % 3 == 0:
            output += 'Fizz'
        if i % 5 == 0:
            output += 'Buzz'
        if i % 7 == 0:
            output += 'Bang'
        print(output if output else i)

fizzbuzzbang()
""")


def challenge_tracker():
    """Track completed challenges"""
    print("\n" + "="*70)
    print("📊 CHALLENGE STATISTICS")
    print("="*70)
    print("""
Available Challenges:

Beginner (⭐):
  ✓ Reverse a String
  ✓ Palindrome Checker
  ✓ Count Vowels

Intermediate (⭐⭐):
  ✓ Fibonacci Sequence
  ✓ Anagram Checker
  ✓ Find Prime Numbers

Advanced (⭐⭐⭐):
  ✓ Two Sum Problem
  ✓ Longest Unique Substring

Total: 8 challenges
Completion: Keep practicing!
""")


def main():
    """Main menu for challenges"""
    while True:
        clear_screen()
        print("\n" + "="*70)
        print("         🏆 PYTHON CHALLENGES LIBRARY")
        print("="*70)
        print("\nBeginner Challenges (⭐):")
        print("  1. Reverse a String")
        print("  2. Palindrome Checker")
        print("  3. Count Vowels")
        print("\nIntermediate Challenges (⭐⭐):")
        print("  4. Fibonacci Sequence")
        print("  5. Anagram Checker")
        print("  6. Find Prime Numbers")
        print("\nAdvanced Challenges (⭐⭐⭐):")
        print("  7. Two Sum Problem")
        print("  8. Longest Unique Substring")
        print("\nRecursion Challenges (⭐⭐):")
        print("  9. Factorial (Recursion)")
        print("  10. Power Function (Recursion)")
        print("  11. Sum of Digits (Recursion)")
        print("\nData Structure Challenges:")
        print("  12. Merge Sorted Lists (⭐⭐⭐)")
        print("  13. Remove Duplicates (⭐⭐)")
        print("  14. Find Missing Number (⭐⭐⭐)")
        print("  15. Rotate List (⭐⭐)")
        print("\nSpecial:")
        print("  16. ⏱️  Timed Challenge (FizzBuzzBang)")
        print("  17. 📊 View Challenge Statistics")
        print("\n  0. Exit")
        print("="*70)
        
        choice = input("Enter your choice (0-17): ")
        
        if choice == "1":
            challenge_1_reverse_string()
        elif choice == "2":
            challenge_2_palindrome()
        elif choice == "3":
            challenge_3_count_vowels()
        elif choice == "4":
            challenge_4_fibonacci()
        elif choice == "5":
            challenge_5_anagram()
        elif choice == "6":
            challenge_6_prime_numbers()
        elif choice == "7":
            challenge_7_two_sum()
        elif choice == "8":
            challenge_8_longest_substring()
        elif choice == "9":
            challenge_9_factorial_recursion()
        elif choice == "10":
            challenge_10_power_recursion()
        elif choice == "11":
            challenge_11_sum_digits_recursion()
        elif choice == "12":
            challenge_12_merge_sorted_lists()
        elif choice == "13":
            challenge_13_remove_duplicates()
        elif choice == "14":
            challenge_14_find_missing_number()
        elif choice == "15":
            challenge_15_rotate_list()
        elif choice == "16":
            timed_challenge()
        elif choice == "17":
            challenge_tracker()
        elif choice == "0":
            print("\n" + "="*70)
            print("🏆 Keep challenging yourself! Practice makes perfect!")
            print("="*70)
            break
        else:
            print("\n⚠ Invalid choice. Please enter a number between 0-17.")


if __name__ == "__main__":
    main()
