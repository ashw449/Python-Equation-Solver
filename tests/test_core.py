import unittest
from equation_solver.core import (
    evaluate_linear_solution, evaluate_quadratic_solution,
    solve_linear_equation, solve_quadratic_equation,
)


class EquationTests(unittest.TestCase):
    def test_linear_root(self):
        self.assertEqual(solve_linear_equation(2, -8), 4)
    def test_linear_no_unique_root(self):
        self.assertIsNone(solve_linear_equation(0, 5))
    def test_linear_identity(self):
        self.assertIn("Infinitely", evaluate_linear_solution(0, 0)[1])
    def test_quadratic_two_roots(self):
        roots = solve_quadratic_equation(1, -3, 2)
        self.assertAlmostEqual(roots[0], 1)
        self.assertAlmostEqual(roots[1], 2)
    def test_quadratic_repeated_root(self):
        self.assertEqual(solve_quadratic_equation(1, 2, 1), (-1.0,))
    def test_quadratic_no_real_roots(self):
        self.assertIsNone(solve_quadratic_equation(1, 0, 1))
    def test_degenerate_quadratic(self):
        self.assertIn("Degenerate", evaluate_quadratic_solution(0, 2, -6)[1])
    def test_reject_infinity(self):
        with self.assertRaises(ValueError):
            solve_linear_equation(float("inf"), 1)


if __name__ == "__main__":
    unittest.main()
