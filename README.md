# GPT Research Verification Kit

A small setup guide + toolkit for using ChatGPT (or Claude) as a research assistant
for communications/signal-processing-style work — **without** getting burned by the
one thing these models are still bad at: unaided symbolic math.

## The problem this solves

GPT (and every other current LLM) is genuinely strong at:
- Summarizing papers and pulling out key points
- Writing and explaining simulation code

It is **not** reliably strong at:
- Doing algebra/calculus "in its head" — differentiating, integrating, solving ODEs,
  simplifying expressions — without a computational tool checking the work
- Catching its own sign errors, dropped constants, or misapplied identities

The fix isn't a smarter prompt. It's forcing every derivation through an actual
symbolic math engine (SymPy) before it's allowed to appear in the final answer,
so the model's job shifts from "compute the math" to "set up the problem and
narrate the verified result."

## Quick start

1. Read [`01-custom-gpt-setup.md`](01-custom-gpt-setup.md) — 10 minutes, sets up a
   Custom GPT with Code Interpreter always on and math-verification rules baked in.
2. Paste [`templates/custom_gpt_instructions.md`](templates/custom_gpt_instructions.md)
   into the Custom GPT's instructions field. Don't skip this — it's the part that
   actually changes the model's behavior, not just "having Code Interpreter available."
3. Skim [`checklists/common_llm_math_mistakes.md`](checklists/common_llm_math_mistakes.md)
   once, so you know what to spot-check even when the model *did* use SymPy.
4. Optional, if ChatGPT's built-in interpreter ever feels too limited:
   [`02-verified-math-workflow.md`](02-verified-math-workflow.md) covers a local
   VS Code + Jupyter + SymPy fallback.

## Why this works

Every math claim the assistant makes gets run through SymPy in the same
conversation, and the instructions require it to show the exact SymPy call and
its output — not just assert "I verified this." That gives you, the human, a
five-second sanity check (does the SymPy *input* actually match the problem you
asked?) instead of having to re-derive everything yourself to catch an error.
