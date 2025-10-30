# tests/test_games.py
"""Unit tests for number games functions."""
import sys
from pathlib import Path
import pytest
sys.path.append(str(Path(__file__).parent.parent / "src"))
from games import (
    is_happy_number, is_perfect_number, is_harshad_number, is_automorphic_number,
    is_kaprekar_number, is_disarium_number, is_evil_number, is_duck_number,
    is_smith_number, is_abundant_number, is_deficient_number, is_palindrome_number
)


@pytest.mark.parametrize("n,exp", [
    (19, True), (2, False), (1, True)
])
def test_happy(n, exp):
    assert is_happy_number(n) is exp


@pytest.mark.parametrize("n,exp", [(6, True), (28, True), (8, False)])
def test_perfect(n, exp):
    assert is_perfect_number(n) is exp


@pytest.mark.parametrize("n,exp", [(18, True), (21, True), (1729, True), (19, False)])
def test_harshad(n, exp):
    assert is_harshad_number(n) is exp


@pytest.mark.parametrize("n,exp", [(5, True), (6, True), (25, True), (76, True)])
def test_automorphic(n, exp):
    assert is_automorphic_number(n) is exp


@pytest.mark.parametrize("n,exp", [(9, True), (45, True), (10, False), (297, True)])
def test_kaprekar(n, exp):
    assert is_kaprekar_number(n) is exp


@pytest.mark.parametrize("n,exp", [(135, True), (89, True), (123, False)])
def test_disarium(n, exp):
    assert is_disarium_number(n) is exp


@pytest.mark.parametrize("n,exp", [(3, True), (5, True), (7, False), (9, True)])
def test_evil(n, exp):
    assert is_evil_number(n) is exp


@pytest.mark.parametrize("n,exp", [(203, True), (1203, True), (100, True), (11, False)])
def test_duck(n, exp):
    # Note: 100 has zeros and does not start with zero -> True
    assert is_duck_number(n) is exp


@pytest.mark.parametrize("n,exp", [(4, True), (22, True), (27, True), (58, True), (13, False)])
def test_smith(n, exp):
    assert is_smith_number(n) is exp


@pytest.mark.parametrize("n,exp", [(12, True), (18, True), (20, True), (15, False)])
def test_abundant(n, exp):
    assert is_abundant_number(n) is exp


@pytest.mark.parametrize("n,exp", [(8, True), (14, True), (15, True), (12, False)])
def test_deficient(n, exp):
    assert is_deficient_number(n) is exp


@pytest.mark.parametrize("n,exp", [(121, True), (1221, True), (123, False)])
def test_palindrome(n, exp):
    assert is_palindrome_number(n) is exp
