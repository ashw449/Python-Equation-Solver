"""Tkinter desktop interface (Python standard library)."""
import tkinter as tk
from tkinter import messagebox, ttk
from equation_solver.service import record_linear_solution, record_quadratic_solution
from equation_solver.storage import clear_history, fetch_history, init_db


class EquationSolverApp(tk.Tk):
    def __init__(self):
        super().__init__()
        init_db()
        self.title("Equation Solver")
        self.minsize(620, 430)
        self.mode = tk.StringVar(value="linear")
        self.entries = {}
        outer = ttk.Frame(self, padding=18); outer.pack(fill="both", expand=True)
        ttk.Label(outer, text="Equation Solver", font=("TkDefaultFont", 18, "bold")).pack(anchor="w")
        modes = ttk.Frame(outer); modes.pack(fill="x", pady=12)
        ttk.Radiobutton(modes, text="Linear: ax + b = 0", variable=self.mode, value="linear",
                        command=self._toggle).pack(side="left", padx=(0, 16))
        ttk.Radiobutton(modes, text="Quadratic: ax² + bx + c = 0", variable=self.mode,
                        value="quadratic", command=self._toggle).pack(side="left")
        fields = ttk.LabelFrame(outer, text="Coefficients", padding=12); fields.pack(fill="x")
        for key, default in (("a", "1"), ("b", "10"), ("c", "72")):
            cell = ttk.Frame(fields); cell.pack(side="left", padx=(0, 18))
            ttk.Label(cell, text=key).pack(anchor="w")
            entry = ttk.Entry(cell, width=14); entry.insert(0, default); entry.pack()
            self.entries[key] = entry
        ttk.Button(outer, text="Solve and save", command=self._solve).pack(fill="x", pady=12)
        self.output = tk.StringVar(value="Enter coefficients to begin.")
        ttk.Label(outer, textvariable=self.output, wraplength=560).pack(anchor="w", pady=4)
        bar = ttk.Frame(outer); bar.pack(fill="x", pady=(18, 6))
        ttk.Label(bar, text="Recent calculations", font=("TkDefaultFont", 11, "bold")).pack(side="left")
        ttk.Button(bar, text="Clear history", command=self._clear).pack(side="right")
        self.tree = ttk.Treeview(outer, columns=("time", "type", "equation", "result"),
                                 show="headings", height=8)
        for key, title, width in (("time", "Time", 145), ("type", "Type", 80),
                                  ("equation", "Equation", 150), ("result", "Result", 200)):
            self.tree.heading(key, text=title); self.tree.column(key, width=width)
        self.tree.pack(fill="both", expand=True)
        self._toggle(); self._refresh()

    def _toggle(self):
        self.entries["c"].configure(state="normal" if self.mode.get() == "quadratic" else "disabled")

    def _solve(self):
        try:
            a, b = (float(self.entries[k].get()) for k in ("a", "b"))
            if self.mode.get() == "quadratic":
                c = float(self.entries["c"].get())
                equation, result = record_quadratic_solution(a, b, c)
            else:
                equation, result = record_linear_solution(a, b)
        except ValueError as exc:
            messagebox.showerror("Invalid input", str(exc) or "Enter valid numeric coefficients.")
            return
        self.output.set(f"{equation}  →  {result}")
        self._refresh()

    def _refresh(self):
        self.tree.delete(*self.tree.get_children())
        for row in fetch_history(50):
            self.tree.insert("", "end", values=(row["display_time"], row["kind"],
                                                 row["equation"], row["result"]))

    def _clear(self):
        if messagebox.askyesno("Clear history", "Delete all saved calculations?"):
            clear_history(); self._refresh()


if __name__ == "__main__":
    EquationSolverApp().mainloop()
