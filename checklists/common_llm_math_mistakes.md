# Common LLM math mistakes worth spot-checking

Even with the verification workflow in place, these are the failure modes that
show up most often — worth a quick manual glance even when SymPy was used,
because the mistake is usually in *how the problem was set up*, not in SymPy's
arithmetic (SymPy itself is reliable; garbage in, garbage out still applies).

- **Sign errors on dropped/added terms** — especially after integration by
  parts or when combining multiple fractions over a common denominator.
- **Constants lost during simplification** — e.g. forgetting a factor that
  cancels "conveniently" (real cancellations do happen, but double-check the
  model didn't just assume one).
- **Wrong branch/domain assumptions** — e.g. treating a quantity as always
  positive, or picking the wrong root of a quadratic, without checking whether
  the physical setup actually guarantees that.
- **Silently swapping which variable is being differentiated/integrated with
  respect to** — common in multivariable setups; always check the `var_str`
  in the SymPy call actually matches what you meant.
- **ODE boundary/initial conditions applied incorrectly** — `dsolve` gives the
  general solution with free constants; verify the constant-fixing step
  separately, since that's a step the model often does "by eye" even after
  correctly calling `dsolve`.
- **Confusing an identity that holds under one convention with one that holds
  under another** — e.g. Fourier transform conventions, factor-of-2π
  placement, real vs. complex normalization. SymPy will happily verify an
  identity that's only true under the convention it was implicitly given;
  the mistake is in translating your actual problem into that convention.

**Rule of thumb:** if a result "worked" but you don't understand *why* it
worked, that's exactly the case worth re-deriving one step by hand — not
because the tool is untrustworthy, but because that's usually where a wrong
problem setup is hiding.
