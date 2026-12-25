---
title: Summary
---

- If $T$ keeps a finite measure, almost every point of $A$ returns to $A$ infinitely often (@thm:prc-poincare). In a compact metric space almost every point is recurrent (@cor:prc-recurrent-points).
- The induced transformation $T_A$ keeps $\mu_A$ (@prop:prc-induced). The integral of $r_A$ over $A$ is the measure of the set of the points that ever enter $A$, so in an ergodic system the mean return time is $1/\mu(A)$ (@thm:prc-kac).
- An ergodic system without atoms has a Rokhlin tower of each height, up to a small set (@thm:prc-rokhlin).
- $A$ meets some $T^{-n}A$ in positive measure for an $n \le 1/\mu(A)$ (@prop:prc-soon), and the set of all $n$ with $\mu(A \cap T^{-n}A) > 0$ is syndetic (@thm:prc-difference).
- A continuous map of a compact metric space has points that are near their start at the times $n, 2n, \dots, kn$ (@thm:prc-multiple-recurrence). This gives van der Waerden's theorem (@thm:prc-vdw).
- A map that keeps a σ-finite measure splits into a conservative and a dissipative part (@thm:prc-hopf).
- The law of a return time and the numbers $W(r, k)$ can be computed (@alg:prc-returns, @alg:prc-vdw).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $r_A$ | the return time to the set $A$ | @sec:prc-return |
| $T_A$ | the induced transformation of $T$ on $A$ | @sec:prc-return |
| $\mu_A$ | the measure $\mu$ on $A$, divided by $\mu(A)$ | @sec:prc-return |
| $R_A$ | the set of the times at which a part of $A$ of positive measure is back in $A$ | @sec:prc-return-bounds |
| $W(r, k)$ | the van der Waerden number for $r$ colors and $k$ terms | @sec:prc-vdw |
