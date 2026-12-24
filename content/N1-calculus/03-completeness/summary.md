---
title: Summary
---

- A monotone sequence converges exactly when it is bounded. An increasing sequence that is bounded above tends to the supremum of its terms (@thm:monotone-convergence), and one that is not bounded above tends to $\infty$.
- For a recursion $a_{n+1} = f(a_n)$, prove a bound and monotonicity first, then find the limit from $L = f(L)$. The equation by itself proves nothing.
- Heron's iteration $x_{n+1} = \tfrac12 (x_n + c/x_n)$ decreases to $\sqrt{c}$ from the second step on, and each step squares the error up to a factor. Its terms are rational and its limit need not be.
- $(1 + 1/n)^n$ increases, $(1 + 1/n)^{n+1}$ decreases, and both tend to Euler's number $e \approx 2.71828$ (@prop:e-limit-exists, @def:euler-number). Every $n$ gives the bounds $e_n < e < f_n$.
- A subsequence keeps the order and uses each term once. Subsequences of a convergent sequence have its limit, so two subsequences with different limits prove divergence.
- Every bounded sequence has a convergent subsequence (@thm:bolzano-weierstrass), by halving intervals or by a monotone subsequence through peaks.
- A sequence of reals converges if and only if it is a Cauchy sequence (@thm:cauchy-criterion). The test needs no limit. Steps bounded by $C r^n$ with $r < 1$ give a Cauchy sequence, but steps that only tend to 0 do not. In $\mathbb{Q}$ the criterion fails.
- The limit superior and the limit inferior are the limits of the suprema and the infima of the tails. They are the largest and the smallest limits of subsequences, and a bounded sequence converges exactly when they are equal.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $e$ | Euler's number, the limit of $(1 + 1/n)^n$, about 2.71828 | @sec:cpl-number-e |
| $\limsup a_n$ | the limit superior of a sequence, the limit of the suprema of its tails | @sec:cpl-limsup |
| $\liminf a_n$ | the limit inferior of a sequence, the limit of the infima of its tails | @sec:cpl-limsup |
