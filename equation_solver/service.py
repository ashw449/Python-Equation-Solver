"""Application service layer combining calculations and history storage."""
from __future__ import annotations
from os import PathLike
from .core import evaluate_linear_solution, evaluate_quadratic_solution
from .storage import save_equation


def record_linear_solution(a: float, b: float, db_path: str | PathLike[str] | None = None):
    equation, result = evaluate_linear_solution(a, b)
    save_equation(kind="linear", a=a, b=b, c=None, equation=equation, result=result, db_path=db_path)
    return equation, result


def record_quadratic_solution(a: float, b: float, c: float, db_path: str | PathLike[str] | None = None):
    equation, result = evaluate_quadratic_solution(a, b, c)
    save_equation(kind="quadratic", a=a, b=b, c=c, equation=equation, result=result, db_path=db_path)
    return equation, result
