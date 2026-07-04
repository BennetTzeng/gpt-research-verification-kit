# Optional: local fallback if ChatGPT's Code Interpreter feels limiting

The Custom GPT setup (`01-custom-gpt-setup.md`) covers 95% of cases. This is
only useful if you hit its limits — e.g. you want plots saved to files, longer
scripts, or version control on your verification snippets.

## Minimal setup

1. Install [VS Code](https://code.visualstudio.com/) and the Python extension.
2. `pip install sympy jupyter` (or `pip install sympy jupyterlab` if you
   prefer the standalone Jupyter UI).
3. Open `templates/sympy_verification_snippets.py` from this repo in VS Code,
   or copy individual functions into a Jupyter notebook cell.
4. Workflow: paste the model's claimed derivation into a notebook cell as a
   SymPy expression, run `check_derivative(...)` (or the relevant helper),
   and paste the result back to the model if it's wrong so it can retry.

This is strictly more setup than the Custom GPT approach — only reach for it
if you specifically need something Code Interpreter can't do (e.g. persistent
files across sessions, heavier numerical simulation, plotting libraries beyond
what ChatGPT's sandbox offers).
