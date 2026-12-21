"""Optional Streamlit interface. Install requirements-streamlit.txt first."""
import streamlit as st
from equation_solver.service import record_linear_solution, record_quadratic_solution
from equation_solver.storage import clear_history, fetch_history, init_db

init_db()
st.set_page_config(page_title="Equation Solver", page_icon="🧮", layout="centered")
st.title("🧮 Equation Solver")
st.caption("Solve linear and quadratic equations. Your calculation history stays on this device.")
mode = st.radio("Equation type", ["Linear", "Quadratic"], horizontal=True)
with st.form("solver"):
    cols = st.columns(3 if mode == "Quadratic" else 2)
    a = cols[0].number_input("a", value=1.0)
    b = cols[1].number_input("b", value=10.0)
    c = cols[2].number_input("c", value=72.0) if mode == "Quadratic" else 0.0
    submitted = st.form_submit_button("Solve equation", type="primary")
if submitted:
    equation, result = (record_linear_solution(a, b) if mode == "Linear"
                        else record_quadratic_solution(a, b, c))
    st.markdown(f"**Equation:** `{equation}`")
    if result.startswith(("x =", "Two ", "One ", "Degenerate")):
        st.success(result)
    else:
        st.info(result)
st.divider()
left, right = st.columns([4, 1])
left.subheader("Calculation history")
if right.button("Clear", use_container_width=True):
    clear_history()
    st.rerun()
rows = fetch_history(100)
if rows:
    st.dataframe([{"Time": r["display_time"], "Type": r["kind"].title(),
                   "Equation": r["equation"], "Result": r["result"]} for r in rows],
                 use_container_width=True, hide_index=True)
else:
    st.caption("No calculations saved yet.")
