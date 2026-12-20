"""Numerical solving and display helpers for real linear/quadratic equations."""
from __future__ import annotations

import math

TOL = 1e-12


def _finite(*values: float) -> None:
    if not all(math.isfinite(value) for value in values):
        raise ValueError("Coefficients must be finite numbers.")


def solve_linear_equation(a: float, b: float) -> float | None:
    """Return the unique real root of ax + b = 0, or None if not unique."""
    _finite(a, b)
    if math.isclose(a, 0.0, abs_tol=TOL):
        return None
    return -b / a


def format_linear_equation(a: float, b: float) -> str:
    _finite(a, b)
    if math.isclose(a, 1.0, abs_tol=TOL):
        coeff = ""
    elif math.isclose(a, -1.0, abs_tol=TOL):
        coeff = "-"
    else:
        coeff = f"{a:g}"
    if math.isclose(b, 0.0, abs_tol=TOL):
        return f"{coeff}x = 0"
    return f"{coeff}x {'-' if b < 0 else '+'} {abs(b):g} = 0"


def evaluate_linear_solution(a: float, b: float) -> tuple[str, str]:
    equation = format_linear_equation(a, b)
    if math.isclose(a, 0.0, abs_tol=TOL):
        return equation, ("Infinitely many solutions." if math.isclose(b, 0.0, abs_tol=TOL)
                          else "No solution.")
    return equation, f"x = {solve_linear_equation(a, b):.6g}"


def solve_quadratic_equation(a: float, b: float, c: float) -> tuple[float, ...] | None:
    """Return real roots, None when there are no real roots.

    If a is zero, the equation is treated as linear. The q-formula reduces
    cancellation error for roots with very different magnitudes.
    """
    _finite(a, b, c)
    if math.isclose(a, 0.0, abs_tol=TOL):
        root = solve_linear_equation(b, c)
        return None if root is None else (root,)
    delta = b * b - 4.0 * a * c
    if delta < -TOL:
        return None
    if math.isclose(delta, 0.0, abs_tol=TOL):
        return (-b / (2.0 * a),)
    sqrt_delta = math.sqrt(max(0.0, delta))
    q = -0.5 * (b + math.copysign(sqrt_delta, b))
    if math.isclose(q, 0.0, abs_tol=TOL):
        roots = ((-b + sqrt_delta) / (2.0 * a), (-b - sqrt_delta) / (2.0 * a))
    else:
        roots = (q / a, c / q)
    return tuple(sorted(roots))


def format_quadratic_equation(a: float, b: float, c: float) -> str:
    _finite(a, b, c)
    parts: list[str] = []
    if not math.isclose(a, 0.0, abs_tol=TOL):
        ca = "" if math.isclose(a, 1.0, abs_tol=TOL) else "-" if math.isclose(a, -1.0, abs_tol=TOL) else f"{abs(a):g}"
        parts.append(("-" if a < 0 and ca != "-" else "") + f"{ca}x²")
    if not math.isclose(b, 0.0, abs_tol=TOL):
        cb = "" if math.isclose(abs(b), 1.0, abs_tol=TOL) else f"{abs(b):g}"
        term = f"{cb}x"
        parts.append((term if b > 0 else f"-{term}") if not parts else f"{'+' if b > 0 else '-'} {term}")
    if not math.isclose(c, 0.0, abs_tol=TOL):
        parts.append((f"{c:g}" if not parts else f"{'+' if c > 0 else '-'} {abs(c):g}"))
    return (" ".join(parts) if parts else "0") + " = 0"


def evaluate_quadratic_solution(a: float, b: float, c: float) -> tuple[str, str]:
    equation = format_quadratic_equation(a, b, c)
    if math.isclose(a, 0.0, abs_tol=TOL):
        _, result = evaluate_linear_solution(b, c)
        return equation, f"Degenerate to linear — {result}" if result.startswith("x = ") else result
    roots = solve_quadratic_equation(a, b, c)
    if roots is None:
        return equation, "No real solutions."
    if len(roots) == 1:
        return equation, f"One repeated solution: x = {roots[0]:.6g}"
    return equation, f"Two solutions: x = {roots[0]:.6g} and x = {roots[1]:.6g}"
