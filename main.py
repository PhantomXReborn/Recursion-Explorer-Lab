#!/usr/bin/env python3
"""
Recursion Explorer Lab - Waterloo Style Recursion Project
Master recursion through Fibonacci, factorial, towers of hanoi, and more.
"""

import sys
import time
from functools import lru_cache

# ==================== MISSING SEGMENT 1 ====================
def factorial(n):
    """
    Calculate n! (n factorial) using recursion
    Factorial rule: n! = n * (n-1)!, and 0! = 1
    """
    # MISSING: Base case (if n == 0 or n == 1)
    # MISSING: Recursive case (n * factorial(n-1))
    # YOUR CODE HERE (3-4 lines)
    pass

# ==================== MISSING SEGMENT 2 ====================
def fibonacci(n):
    """
    Calculate the nth Fibonacci number using recursion
    Fibonacci: F(0)=0, F(1)=1, F(n)=F(n-1)+F(n-2)
    """
    # MISSING: Base cases (n == 0 and n == 1)
    # MISSING: Recursive case (fibonacci(n-1) + fibonacci(n-2))
    # YOUR CODE HERE (4-5 lines)
    pass

# ==================== MISSING SEGMENT 3 ====================
def fibonacci_memoized(n, memo=None):
    """
    Calculate Fibonacci with memoization for efficiency
    Stores results to avoid redundant calculations
    """
    if memo is None:
        memo = {}
    
    # MISSING: Check if n already in memo (return it)
    # MISSING: Base cases (n == 0 or n == 1)
    # MISSING: Store result in memo before returning
    # YOUR CODE HERE (6-7 lines)
    pass

# ==================== MISSING SEGMENT 4 ====================
def towers_of_hanoi(n, source, target, auxiliary):
    """
    Solve Towers of Hanoi puzzle recursively
    Move n disks from source to target using auxiliary peg
    Print each move
    """
    if n == 1:
        print(f"Move disk 1 from {source} to {target}")
        return
    
    # MISSING: Move n-1 disks from source to auxiliary
    # MISSING: Move nth disk from source to target
    # MISSING: Move n-1 disks from auxiliary to target
    # YOUR CODE HERE (3 lines)
    pass

def towers_of_hanoi_count_moves(n):
    """
    Count how many moves Towers of Hanoi requires
    Formula: moves = 2^n - 1
    """
    # MISSING: Base case (n == 1 returns 1)
    # MISSING: Recursive case: 2 * towers_of_hanoi_count_moves(n-1) + 1
    # YOUR CODE HERE (3-4 lines)
    pass

# ==================== MISSING SEGMENT 5 ====================
def sum_digits(n):
    """
    Sum all digits in a number using recursion
    Example: sum_digits(123) = 1+2+3 = 6
    """
    # Convert to absolute value to handle negatives
    n = abs(n)
    
    # MISSING: Base case (n < 10 returns n)
    # MISSING: Recursive case (last digit + sum of remaining digits)
    # Hint: last digit = n % 10, remaining = n // 10
    # YOUR CODE HERE (3-4 lines)
    pass

# ==================== MISSING SEGMENT 6 ====================
def reverse_string(s):
    """
    Reverse a string using recursion
    Example: reverse_string("hello") = "olleh"
    """
    # MISSING: Base case (empty string or single char)
    # MISSING: Recursive case (last char + reverse of rest)
    # YOUR CODE HERE (3-4 lines)
    pass

# ==================== MISSING SEGMENT 7 ====================
def is_palindrome(s):
    """
    Check if string is palindrome using recursion
    Palindrome reads same forward/backward (racecar, level)
    """
    # Remove spaces and convert to lowercase
    s = s.replace(" ", "").lower()
    
    # MISSING: Base case (length <= 1 returns True)
    # MISSING: Check first and last characters
    # MISSING: Recursive call on substring (without first and last)
    # YOUR CODE HERE (4-5 lines)
    pass

# ==================== MISSING SEGMENT 8 ====================
def power(base, exponent):
    """
    Calculate base^exponent using recursion
    Handle negative exponents (return 1/power(base, -exponent))
    """
    # MISSING: Base case (exponent == 0 returns 1)
    # MISSING: Handle negative exponents
    # MISSING: Recursive case (base * power(base, exponent-1))
    # YOUR CODE HERE (5-6 lines)
    pass

# ==================== VISUALIZATION TOOL ====================
def visualize_fibonacci(n, depth=0):
    """
    Show recursive tree for Fibonacci (for learning)
    Indent to show recursion depth
    """
    indent = "  " * depth
    print(f"{indent}fibonacci({n}) called")
    
    if n <= 1:
        print(f"{indent}Return {n}")
        return n
    
    print(f"{indent}Need fibonacci({n-1}) + fibonacci({n-2})")
    left = visualize_fibonacci(n-1, depth+1)
    right = visualize_fibonacci(n-2, depth+1)
    result = left + right
    print(f"{indent}Return {result}")
    return result

# ==================== USER INTERFACE ====================
def show_menu():
    """Display main menu"""
    print("\n" + "="*60)
    print("🔄 RECURSION EXPLORER LAB - Think Recursively 🔄")
    print("="*60)
    print("\n1. Factorial calculator")
    print("2. Fibonacci (slow recursive)")
    print("3. Fibonacci (fast memoized)")
    print("4. Visualize Fibonacci recursion tree")
    print("5. Towers of Hanoi")
    print("6. Sum of digits")
    print("7. Reverse string")
    print("8. Palindrome checker")
    print("9. Power function (exponentiation)")
    print("10. Compare recursion speeds")
    print("11. View hints")
    print("12. View questionnaire")
    print("13. Exit")
    return input("\nChoice: ")

def factorial_menu():
    """Factorial interface"""
    print("\n--- FACTORIAL (n!) ---")
    n = int(input("Enter n: "))
    
    if n < 0:
        print("Factorial undefined for negative numbers")
        return
    
    result = factorial(n)
    print(f"{n}! = {result}")

def fibonacci_menu():
    """Fibonacci interface"""
    print("\n--- FIBONACCI (SLOW RECURSIVE) ---")
    n = int(input("Enter n (0-35, higher will be slow): "))
    
    if n < 0:
        print("Fibonacci undefined for negative numbers")
        return
    
    print("Calculating...")
    start = time.time()
    result = fibonacci(n)
    elapsed = time.time() - start
    
    print(f"F({n}) = {result}")
    print(f"Time: {elapsed:.4f} seconds")

def fibonacci_memoized_menu():
    """Memoized Fibonacci interface"""
    print("\n--- FIBONACCI (FAST MEMOIZED) ---")
    n = int(input("Enter n (can go much higher): "))
    
    if n < 0:
        print("Fibonacci undefined for negative numbers")
        return
    
    print("Calculating...")
    start = time.time()
    result = fibonacci_memoized(n)
    elapsed = time.time() - start
    
    print(f"F({n}) = {result}")
    print(f"Time: {elapsed:.4f} seconds")

def visualize_menu():
    """Visualization interface"""
    print("\n--- VISUALIZE RECURSION TREE ---")
    n = int(input("Enter n (1-6 recommended, gets big quickly): "))
    
    if n > 6:
        print("Warning: n>6 will produce massive output!")
        confirm = input("Continue? (y/n): ")
        if confirm.lower() != 'y':
            return
    
    print("\n" + "="*50)
    visualize_fibonacci(n)
    print("="*50)

def towers_menu():
    """Towers of Hanoi interface"""
    print("\n--- TOWERS OF HANOI ---")
    n = int(input("Enter number of disks: "))
    
    print(f"\nSolving Towers of Hanoi with {n} disks:")
    print("-"*40)
    towers_of_hanoi(n, 'A', 'C', 'B')
    print("-"*40)
    
    moves = towers_of_hanoi_count_moves(n)
    print(f"Total moves needed: {moves}")
    print(f"Formula 2^{n} - 1 = {2**n - 1}")

def digits_menu():
    """Sum digits interface"""
    print("\n--- SUM OF DIGITS ---")
    n = int(input("Enter a number: "))
    result = sum_digits(n)
    print(f"Sum of digits in {n} = {result}")

def reverse_menu():
    """Reverse string interface"""
    print("\n--- REVERSE STRING ---")
    s = input("Enter a string: ")
    result = reverse_string(s)
    print(f"Original: {s}")
    print(f"Reversed: {result}")

def palindrome_menu():
    """Palindrome checker interface"""
    print("\n--- PALINDROME CHECKER ---")
    s = input("Enter a string: ")
    result = is_palindrome(s)
    
    if result:
        print(f"✓ '{s}' IS a palindrome!")
    else:
        print(f"✗ '{s}' is NOT a palindrome")

def power_menu():
    """Power function interface"""
    print("\n--- POWER FUNCTION ---")
    base = float(input("Enter base: "))
    exponent = int(input("Enter exponent: "))
    
    result = power(base, exponent)
    print(f"{base}^{exponent} = {result}")

def compare_speed_menu():
    """Compare slow vs fast Fibonacci"""
    print("\n--- SPEED COMPARISON ---")
    n = int(input("Enter n to compare (20-30 recommended): "))
    
    print(f"\nCalculating F({n}) with different methods...\n")
    
    # Slow recursive
    print("Slow recursive (no memoization):")
    start = time.time()
    slow_result = fibonacci(n)
    slow_time = time.time() - start
    print(f"  Result: {slow_result}")
    print(f"  Time: {slow_time:.4f} seconds")
    
    # Fast memoized
    print("\nFast memoized recursion:")
    start = time.time()
    fast_result = fibonacci_memoized(n)
    fast_time = time.time() - start
    print(f"  Result: {fast_result}")
    print(f"  Result: {fast_result}")
    print(f"  Time: {fast_time:.4f} seconds")
    
    if slow_time > 0:
        print(f"\nMemoized is {slow_time/fast_time:.1f}x faster!")

def load_hints():
    """Load hints from missing_segments.txt"""
    try:
        with open("missing_segments.txt", "r") as f:
            print("\n" + "="*60)
            print("📚 HINTS FOR MISSING SEGMENTS")
            print("="*60)
            print(f.read())
    except FileNotFoundError:
        print("\nQuick hints:")
        print("- Factorial: if n <= 1: return 1 else: return n * factorial(n-1)")
        print("- Fibonacci: if n <= 1: return n else: return fib(n-1)+fib(n-2)")
        print("- Always start with BASE CASE!")
        print("- Then make recursive call moving toward base case")

def show_questionnaire():
    """Display questionnaire"""
    try:
        with open("questions.txt", "r") as f:
            print("\n" + "="*60)
            print("📝 RECURSION QUESTIONNAIRE")
            print("="*60)
            print(f.read())
        print("\nEdit 'questions.txt' directly with your answers.")
    except FileNotFoundError:
        print("Creating questions.txt template...")
        template = """Recursion Explorer Lab Questionnaire
Student Name: _______________

1. What are the two essential parts of any recursive function?

Answer: 

2. Why does slow Fibonacci take so long for n=40?

Answer: 

3. How does memoization improve recursion performance?

Answer: 

4. What's the base case for factorial? Why is it important?

Answer: 

5. Could any recursive function be written iteratively (with loops)?

Answer: 

6. What causes a RecursionError in Python?

Answer: 

7. How many moves for Towers of Hanoi with 64 disks?

Answer: 

8. Explain palindrome checking recursion in your own words.

Answer: 

9. What real-world problems are naturally recursive?

Answer: 

10. What's the difference between recursion and iteration?

Answer: 
"""
        with open("questions.txt", "w") as f:
            f.write(template)
        print("Created questions.txt - please fill it out!")

# ==================== MAIN PROGRAM ====================
def main():
    """Main program loop"""
    print("\n🔄 WELCOME TO RECURSION EXPLORER LAB 🔄")
    print("\"To understand recursion, you must first understand recursion\"")
    print("\nComplete all MISSING segments marked in the code\n")
    
    sys.setrecursionlimit(3000)  # Allow deeper recursion
    
    while True:
        choice = show_menu()
        
        if choice == "1":
            factorial_menu()
        elif choice == "2":
            fibonacci_menu()
        elif choice == "3":
            fibonacci_memoized_menu()
        elif choice == "4":
            visualize_menu()
        elif choice == "5":
            towers_menu()
        elif choice == "6":
            digits_menu()
        elif choice == "7":
            reverse_menu()
        elif choice == "8":
            palindrome_menu()
        elif choice == "9":
            power_menu()
        elif choice == "10":
            compare_speed_menu()
        elif choice == "11":
            load_hints()
        elif choice == "12":
            show_questionnaire()
        elif choice == "13":
            print("\nGoodbye! Keep thinking recursively! 🔄")
            break
        else:
            print("Invalid choice. Try again.")

# ==================== ENTRY POINT ====================
if __name__ == "__main__":
    main()