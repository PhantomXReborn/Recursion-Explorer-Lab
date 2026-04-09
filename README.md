================================================================================
                         RECURSION EXPLORER LAB
                   Learn Recursion Through Hands-On Coding
================================================================================

PROJECT OVERVIEW
================================================================================
Master recursion by implementing classic recursive functions:
factorial, Fibonacci, Towers of Hanoi, palindromes, and more.

FILES INCLUDED
================================================================================
main.py              - Main recursion code (has MISSING segments)
questions.txt        - Student questionnaire (fill in answers)
missing_segments.txt - Hints and solutions
guidance.txt         - Step-by-step tutorial
README.txt           - This file

QUICK START (5 minutes)
================================================================================
1. Save all files in one folder
2. Run: python main.py
3. Select option 11 to see hints
4. Open main.py and find # MISSING comments
5. Complete all 8 missing segments
6. Test with options 1-10

MISSING SEGMENTS (8 total)
================================================================================
[ ] 1. factorial() - n! = n * (n-1)!
[ ] 2. fibonacci() - F(n) = F(n-1) + F(n-2)
[ ] 3. fibonacci_memoized() - Fast with caching
[ ] 4. towers_of_hanoi() - Move disks between pegs
[ ] 5. sum_digits() - Add digits of a number
[ ] 6. reverse_string() - Reverse text
[ ] 7. is_palindrome() - Check if reads same backward
[ ] 8. power() - Calculate exponents

TEST YOUR CODE
================================================================================
Test factorial:
factorial(5) → 120

Test fibonacci:
fibonacci(7) → 13

Test reverse_string:
reverse_string("hello") → "olleh"

Test is_palindrome:
is_palindrome("racecar") → True

Test power:
power(2, 5) → 32

EXPLORE THE TOOLS
================================================================================
Option 1 - Factorial calculator
Option 2 - Fibonacci (see how slow it gets!)
Option 3 - Fast Fibonacci with memoization
Option 4 - Visualize recursion tree (great for learning!)
Option 5 - Solve Towers of Hanoi
Option 6 - Sum digits of any number
Option 7 - Reverse any string
Option 8 - Check if word is palindrome
Option 9 - Calculate exponents
Option 10 - Compare slow vs fast Fibonacci speed

QUESTIONNAIRE TOPICS (10 questions)
================================================================================
- Two essential parts of recursion
- Why Fibonacci is slow without memoization
- How memoization works
- Base case importance
- RecursionError and limits
- Recursion vs iteration
- Real-world recursive problems
- Towers of Hanoi move count

FUN FACTS
================================================================================
- Fibonacci(40) makes ~1 BILLION recursive calls
- Memoized Fibonacci(40) makes only 40 calls!
- Towers of Hanoi(64) needs 18.4 quintillion moves
- Python recursion limit is 1000 by default
- Some languages (Haskell) use recursion for ALL loops

EXTENSION IDEAS
================================================================================
Easy: Countdown timer, recursive multiplication
Medium: Binary search, maze solver
Hard: Quicksort, Sudoku solver, fractal drawer

GRADING (100 points)
================================================================================
Code Completion (60 points) - 8 segments
Questionnaire (50 points) - 10 questions

COMMON ERRORS & SOLUTIONS
================================================================================
ERROR: RecursionError (maximum recursion depth)
FIX: Add base case or use memoization

ERROR: Wrong answer for factorial(0)
FIX: Base case should return 1, not 0

ERROR: String palindrome always False
FIX: Remove spaces and convert to lowercase first

ERROR: Power function wrong for negative exponents
FIX: Return 1 / power(base, -exponent)

RECURSION MNEMONIC
================================================================================
BASE CASE = STOP
RECURSIVE CASE = CALL MYSELF WITH SMALLER INPUT

"To eat an elephant, take one bite, then eat the rest"

================================================================================
              COMPLETE ALL MISSING SEGMENTS
              UNDERSTAND RECURSION
              THINK RECURSIVELY! 🔄
================================================================================