"""Number-games utility functions.

Functions:
    1. Happy Number
    2. Perfect Number
    3. Harshad Number
    4. Automorphic Number
    5. Kaprekar Number
    6. Disarium Number
    7. Evil Number
    8. Duck Number
    9. Smith Number
    10. Abundant Number
    11. Deficient Number
    12. Palindrome Number
"""

import sys
from typing import Iterable


def _to_nonneg_int(n) -> int:
    """Convert input to non-negative int (raises if impossible)."""
    return abs(int(n))


"""Happy Number Function
A happy number is defined by the following process:
Starting with any positive integer, replace the number by the sum of the squares of its digits.
If the process results in 1, the number is happy. If it loops endlessly in a cycle that does not include 1, it is unhappy.

happy number:
n=abcd...
next n = a^2 + b^2 + c^2 + d^2 + ...
If we reach 1, then n is a happy number.

Example:
is_happy_number(19)  # True
is_happy_number(2)   # False    
"""


def is_happy_number(n: int) -> bool:
    """Return True if n is happy number."""
    n = _to_nonneg_int(n)
    seen = set()
    while n != 1 and n not in seen:
        seen.add(n)
        n = sum(int(d) ** 2 for d in str(n))
    return n == 1


"""Perfect Number Function
A perfect number is a positive integer that is equal to the sum of its proper positive divisors, 
excluding itself.

Example:
is_perfect_number(6)  # True
n = 6
Divisors: 1, 2, 3
Sum: 1 + 2 + 3 = 6
is_perfect_number(8)  # False
n = 8
Divisors: 1, 2, 4
Sum: 1 + 2 + 4 = 7
"""


def is_perfect_number(n: int) -> bool:
    """Return True if n is a perfect number (sum proper divisors == n)."""
    n = _to_nonneg_int(n)
    if n <= 1:
        return False
    s = sum(i for i in range(1, n // 2 + 1) if n % i == 0)
    return s == n


"""Harshad Number Function
A Harshad number (or Niven number) is an integer that is divisible by the sum of its digits.
Example:
is_harshad_number(18)  # True
n = 18
Sum of digits: 1 + 8 = 9   
is_harshad_number(33)  # False
n = 33 
Sum of digits: 3 + 3 = 6
"""


def is_harshad_number(n: int) -> bool:
    """Return True if n is a Harshad (Niven) number."""
    n = _to_nonneg_int(n)
    total = sum(int(d) for d in str(n))
    return total != 0 and n % total == 0


"""Automorphic Number Function
An automorphic number is a number whose square ends with the same digits as the number itself.
Example:
is_automorphic_number(5)   # True
n = 5
Square: 5^2 = 25
is_automorphic_number(76)  # True
n = 76
Square: 76^2 = 5776
is_automorphic_number(77)   # False
n = 77
Square: 77^2 = 5929
"""


def is_automorphic_number(n: int) -> bool:
    """Return True if n is automorphic (square ends with n)."""
    n = _to_nonneg_int(n)
    sq = str(n * n)
    return sq.endswith(str(n))


"""Kaprekar Number Function
A Kaprekar number is a non-negative integer n such that if you square n and split the result into two parts,
the sum of those two parts equals n. The right part must have the same number of digits as n, and the left part can have any number of digits (including zero).
The right part can not be all zeros, so 100 is not a valid split for n=10.

Example:
is_kaprekar_number(45)  # True
n = 45
Square: 45^2 = 2025
Split: 20 | 25
Sum: 20 + 25 = 45

is_kaprekar_number(297)   # True
n = 297
Square: 297^2 = 88209
Split: 88 | 209
Sum: 88 + 209 = 297

is_kaprekar_number(10)  # False
n = 10
Square: 10^2 = 100
Split: 1 | 00 (invalid since right part is all zeros)
Sum: 1 + 0 = 1
Split: 10 | 0 (invalid since right part is all zeros)
Sum: 10 + 0 = 10 (it's valid but doesn't match the required split)
"""


def is_kaprekar_number(n: int) -> bool:
    """Return True if n is a Kaprekar number.

    Implementation follows the usual rule: let d = number of digits of n.
    Compute n^2, split its decimal representation into a right part having d digits
    and the left part the remaining leading digits (possibly empty). Then if
    left + right == n and right is not all zeros -> Kaprekar.
    Note: 1 is a Kaprekar number.
    """
    if n == 1:
        return True
    n = _to_nonneg_int(n)
    sq = str(n * n)
    d = len(str(n))
    # right should be the last d digits
    if len(sq) < d:
        return False
    left = sq[:-d] or "0"
    right = sq[-d:]
    # right cannot be all zeros
    if set(right) == {"0"}:
        return False
    return int(left) + int(right) == n


"""Disarium Number Function
A Disarium number is a number in which the sum of its digits powered with their respective positions equals the number itself.
Example:
is_disarium_number(135)  # True
n = 135
Digit: 1, Position: 1, Contribution: 1^1 = 1
Digit: 3, Position: 2, Contribution: 3^2 = 9
Digit: 5, Position: 3, Contribution: 5^3 = 125
Sum: 1 + 9 + 125 = 135

is_disarium_number(89)   # True
n = 89
Digit: 8, Position: 1, Contribution: 8^1 = 8
Digit: 9, Position: 2, Contribution: 9^2 = 81
Sum: 8 + 81 = 89

is_disarium_number(123)  # False
n = 123
Digit: 1, Position: 1, Contribution: 1^1 = 1
Digit: 2, Position: 2, Contribution: 2^2 = 4
Digit: 3, Position: 3, Contribution: 3^3 = 27
Sum: 1 + 4 + 27 = 32
"""


def is_disarium_number(n: int) -> bool:
    """Return True if n is a Disarium number."""
    n = _to_nonneg_int(n)
    return sum(int(d) ** (i + 1) for i, d in enumerate(str(n))) == n


"""Evil Number Function
An evil number is a non-negative integer that has an even number of 1s in its binary representation.
Example:
is_evil_number(3)   # True
n = 3
Binary: 11 (two 1s - even)
is_evil_number(5)   # True
n = 5
Binary: 101 (two 1s - even)
is_evil_number(7)   # False
n = 7
Binary: 111 (three 1s - odd)
"""


def is_evil_number(n: int) -> bool:
    """Return True if n is an Evil number (even number of 1s in binary)."""
    n = _to_nonneg_int(n)
    return bin(n).count("1") % 2 == 0


"""Duck Number Function
A duck number is a positive integer that has at least one zero in it, but no leading zeros.
Example:
is_duck_number(203)   # True
is_duck_number(1203)  # True
is_duck_number(0230)  # False (leading zero)
"""


def is_duck_number(n: int) -> bool:
    """Return True if n is a Duck number (contains at least one zero digit,
    but does not start with zero).
    """
    n = _to_nonneg_int(n)
    s = str(n)
    return s[0] != "0" and "0" in s


"""Smith Number Function
A Smith number is a composite number for which the sum of its digits is equal to the sum of the digits in its prime factorization.
Example:
is_smith_number(4)    # True
n = 4
Digit: 4, Contribution: 4
Sum: 4

is_smith_number(22)   # True
n = 22
Digit: 2, Contribution: 2
Digit: 2, Contribution: 2
Sum: 2 + 2 = 4
"""


def prime_factors(x: int) -> Iterable[int]:
    """Yield prime factors (with multiplicity) of x (x should be >= 2)."""
    x = int(x)
    i = 2
    while i * i <= x:
        while x % i == 0:
            yield i
            x //= i
        i += 1
    if x > 1:
        yield x


def digit_sum(x):
    """This function is used "is_smith_number" function"""
    return sum(int(d) for d in str(abs(int(x))))


def is_smith_number(n: int) -> bool:
    """Return True if n is a Smith number: composite and digit_sum(n) ==
    sum(digit_sum(p) for p in prime_factors(n))
    """
    n = _to_nonneg_int(n)
    # prime check: smith only for composite
    if n < 4:
        return False
    factors = list(prime_factors(n))
    if len(factors) <= 1:
        return False
    return digit_sum(n) == sum(digit_sum(f) for f in factors)


"""Abundant Number Function
An abundant number is a number for which the sum of its proper divisors is greater than the
number itself.
Example:
is_abundant_number(12)  # True
n = 12
Divisors: 1, 2, 3, 4, 6
Sum: 1 + 2 + 3 + 4 + 6 = 16
Sum > 12

is_abundant_number(15)  # False
n = 15
Divisors: 1, 3, 5
Sum: 1 + 3 + 5 = 9
Sum < 15
"""


def is_abundant_number(n: int) -> bool:
    """Return True if n is abundant (sum proper divisors > n)."""
    n = _to_nonneg_int(n)
    if n <= 1:
        return False
    s = sum(i for i in range(1, n // 2 + 1) if n % i == 0)
    return s > n


"""Deficient Number Function
A deficient number is a number for which the sum of its proper divisors is less than the
number itself.
Example:
is_deficient_number(8)   # True
n = 8
Divisors: 1, 2, 4
Sum: 1 + 2 + 4 = 7
Sum < 8

is_deficient_number(12)  # False
n = 12
Divisors: 1, 2, 3, 4, 6
Sum: 1 + 2 + 3 + 4 + 6 = 16
Sum > 12
"""


def is_deficient_number(n: int) -> bool:
    """Return True if n is deficient (sum proper divisors < n)."""
    n = _to_nonneg_int(n)
    if n <= 1:
        return True
    s = sum(i for i in range(1, n // 2 + 1) if n % i == 0)
    return s < n


"""Palindrome Number Function
A palindrome number is a number that remains the same when its digits are reversed.
Example:
is_palindrome_number(121)   # True
is_palindrome_number(78987)  # True
is_palindrome_number(123)    # False
"""


def is_palindrome_number(n: int) -> bool:
    """Return True if n is a palindrome in base-10."""
    n = _to_nonneg_int(n)
    s = str(n)
    return s == s[::-1]


if __name__ == "__main__":
    """Run a simple console-based test interface for the number games."""

    FUNCTIONS = {
        "Happy Number": is_happy_number,
        "Perfect Number": is_perfect_number,
        "Harshad Number": is_harshad_number,
        "Automorphic Number": is_automorphic_number,
        "Kaprekar Number": is_kaprekar_number,
        "Disarium Number": is_disarium_number,
        "Evil Number": is_evil_number,
        "Duck Number": is_duck_number,
        "Smith Number": is_smith_number,
        "Abundant Number": is_abundant_number,
        "Deficient Number": is_deficient_number,
        "Palindrome Number": is_palindrome_number,
    }

    print("\n🎯 Welcome to Mathematical Number Games!\n")

    while True:
        print("Select a number type to test:\n")
        for idx, name in enumerate(FUNCTIONS.keys(), start=1):
            print(f" {idx:>2}. {name}")
        print("  0. Exit")

        try:
            choice = int(input("\nEnter the game number (0-12): ").strip())
        except ValueError:
            print("❌ Please enter a valid number.\n")
            continue

        if choice == 0:
            print("\n👋 Thanks for playing! Goodbye!\n")
            sys.exit(0)

        if choice < 1 or choice > len(FUNCTIONS):
            print("❌ Invalid choice. Try again.\n")
            continue

        selected_name = list(FUNCTIONS.keys())[choice - 1]
        selected_func = FUNCTIONS[selected_name]

        print(f"\n🎮 You selected: {selected_name}\n")

        while True:
            try:
                num = int(
                    input(f"Enter a number to test for '{selected_name}': ").strip()
                )
            except ValueError:
                print("❌ Please enter a valid integer number.\n")
                continue

            print("\n⏳ Checking...\n")
            result = selected_func(num)

            if result:
                print(f"✅ {num} IS a {selected_name}!\n")
            else:
                print(f"❌ {num} is NOT a {selected_name}.\n")

            again = (
                input("Do you want to test another number for this game? (y/n): ")
                .strip()
                .lower()
            )
            if again != "y":
                break

        again_menu = (
            input("\nDo you want to choose another game? (y/n): ").strip().lower()
        )
        if again_menu != "y":
            print("\n👋 Thanks for playing! See you next time!\n")
            break
