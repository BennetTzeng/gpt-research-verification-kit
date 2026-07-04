# Setting up a Custom GPT for research work

Takes about 10 minutes. Requires ChatGPT Plus/Team (you already have a GPT
subscription, so you're set).

## Steps

1. Go to **chatgpt.com → Explore GPTs → Create a GPT**.
2. Skip the conversational builder (top tabs → **Configure**) — it's faster to
   fill the fields directly.
3. **Name:** something like "Research Assistant (Verified Math)".
4. **Instructions:** paste the full contents of
   [`templates/custom_gpt_instructions.md`](templates/custom_gpt_instructions.md)
   into this field, as-is.
5. **Capabilities:** make sure **Code Interpreter & Data Analysis** is switched ON.
   This is the actual SymPy-capable Python sandbox — without it, the instructions
   in step 4 have nothing to run against and get silently ignored.
6. **Knowledge (optional but useful):** upload the 2-3 papers you're currently
   working from. This turns "hey what does this paper say" into a much better
   answer than pasting excerpts every session, and keeps the model from mixing
   up which paper a claim came from.
7. Save as **Only me** (top right) unless you actually want to share it —
   there's no reason to make it public.

## Using it day to day

- For "summarize this paper" / "help me write a simulation" tasks: works exactly
  like you're used to, no change needed.
- For anything involving a derivative, integral, ODE, or algebraic simplification:
  the instructions force it to run the check in Python before answering. You'll
  see a code block with actual SymPy calls, then the answer. If you ever see a
  derivation with **no visible SymPy check**, that's your cue to ask "did you
  verify that symbolically?" — the instructions are a strong nudge, not a hard
  guarantee, and it's worth building the habit of noticing when the check is
  missing.

## If you want a second opinion tool

Claude Code (which you're already trying out) can run actual Python/SymPy too,
not just describe it — same idea applies if you ask it to verify a derivation
step, it can and should execute the check rather than eyeball it.
