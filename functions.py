"""Backward-compatible imports for the original project layout."""
from equation_solver.core import *
from equation_solver.service import record_linear_solution, record_quadratic_solution


def print_linear_solution(a, b):
    equation, result = record_linear_solution(a, b)
    print(f"{equation} -> {result}")


def print_quadratic_solution(a, b, c):
    equation, result = record_quadratic_solution(a, b, c)
    print(f"{equation} -> {result}")
