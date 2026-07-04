"""
Copy-paste snippets for verifying common derivations inside ChatGPT's Code
Interpreter (or any Python + SymPy environment). Each function takes plain
SymPy expressions and returns something you can eyeball against what the
model claimed.

Usage in a chat: ask the model to adapt one of these to the specific
expression it just produced, run it, and show you the output.
"""

import sympy as sp


def check_derivative(expr_str, var_str, claimed_result_str):
    """Differentiate expr w.r.t. var and compare against a claimed result.

    Returns (actual_derivative, matches_claim: bool).
    """
    var = sp.symbols(var_str)
    expr = sp.sympify(expr_str)
    claimed = sp.sympify(claimed_result_str)
    actual = sp.diff(expr, var)
    matches = sp.simplify(actual - claimed) == 0
    return actual, matches


def check_algebraic_identity(lhs_str, rhs_str):
    """Check whether two expressions are identically equal (not just equal
    for one numeric value)."""
    lhs = sp.sympify(lhs_str)
    rhs = sp.sympify(rhs_str)
    diff = sp.simplify(lhs - rhs)
    return diff == 0, diff


def solve_ode_and_show(ode_str, func_str, var_str):
    """Solve an ODE symbolically and return the general solution.

    Example: ode_str = "f(x).diff(x) - f(x)", func_str = "f", var_str = "x"
    represents f'(x) = f(x).
    """
    x = sp.symbols(var_str)
    f = sp.Function(func_str)
    ode = sp.sympify(ode_str, locals={func_str: f, var_str: x})
    return sp.dsolve(ode, f(x))


def numeric_spot_check(expr_str, var_str, value, expected):
    """Plug in a specific number as a sanity check — cheap and catches a lot
    of sign/constant errors even without a full symbolic proof."""
    var = sp.symbols(var_str)
    expr = sp.sympify(expr_str)
    actual = expr.subs(var, value)
    return actual, sp.simplify(actual - expected) == 0


if __name__ == "__main__":
    # Example: verify d/dx [x^2 * sin(x)] = 2x sin(x) + x^2 cos(x)
    actual, ok = check_derivative("x**2 * sin(x)", "x", "2*x*sin(x) + x**2*cos(x)")
    print("derivative:", actual, "| matches claim:", ok)
