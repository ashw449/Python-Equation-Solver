"""Command-line interface for Equation Solver."""
from __future__ import annotations
import argparse
from equation_solver.service import record_linear_solution, record_quadratic_solution
from equation_solver.storage import clear_history, fetch_history, init_db


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Solve linear and quadratic equations.")
    commands = parser.add_subparsers(dest="command", required=True)
    linear = commands.add_parser("linear", help="Solve ax + b = 0")
    linear.add_argument("a", type=float); linear.add_argument("b", type=float)
    quadratic = commands.add_parser("quadratic", help="Solve ax² + bx + c = 0")
    quadratic.add_argument("a", type=float); quadratic.add_argument("b", type=float); quadratic.add_argument("c", type=float)
    history = commands.add_parser("history", help="View or clear saved calculations")
    history.add_argument("--limit", type=int, default=20)
    history.add_argument("--clear", action="store_true")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    init_db()
    if args.command == "linear":
        equation, result = record_linear_solution(args.a, args.b)
        print(f"{equation} → {result}")
    elif args.command == "quadratic":
        equation, result = record_quadratic_solution(args.a, args.b, args.c)
        print(f"{equation} → {result}")
    elif args.command == "history":
        if args.clear:
            print(f"Deleted {clear_history()} record(s).")
        else:
            rows = fetch_history(args.limit)
            if not rows:
                print("No saved calculations.")
            for row in rows:
                print(f"[{row['id']}] {row['display_time']} | {row['kind']} | {row['equation']} → {row['result']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
