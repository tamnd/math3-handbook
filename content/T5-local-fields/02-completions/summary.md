---
title: Summary
---

- A completion of a field with a nonarchimedean absolute value has the same value group and the same residue field (@prop:lcmp-invariants). An embedding in a complete field that keeps the absolute value extends in one way (@prop:lcmp-extension), so a complete field with a dense subfield is its completion (@cor:lcmp-recognize).
- In a complete field with a nonarchimedean absolute value a series converges exactly when its terms go to 0. The order of the terms does not matter (@prop:lcmp-series), and a double series can be added by rows or by columns if for each $\varepsilon > 0$ only finitely many terms are larger than $\varepsilon$ (@lem:lcmp-double-series).
- Each element of a complete field with a discrete valuation is a series $\sum s_i\pi^i$ with digits $s_i$ from a set of representatives, in exactly one way (@thm:lcmp-expansion). The ring $\mathcal{O}_K$ is the inverse limit of the rings $\mathcal{O}_K/\pi^n$ (@prop:lcmp-limit).
- $k((t))$ is the completion of $k(t)$ at $t$ (@prop:lcmp-laurent-field). A series is a rational function exactly when its coefficients satisfy a linear recursion from some place on, and for finite $k$ exactly when they are periodic from some place on (@prop:lcmp-rational).
- A field with a nontrivial nonarchimedean absolute value is locally compact exactly when it is complete with a discrete valuation and a finite residue field (@thm:lcmp-locally-compact). These are the local fields. In them a system of equations has an integral solution if it has one modulo each $\pi^n$ (@cor:lcmp-congruences).
- $K^\times \cong \mathbb{Z} \times U_K$, and for a local field $U_K$ is compact and open (@prop:lcmp-units). Closed subgroups of finite index are open (@lem:lcmp-open-subgroups).
- For an extension of degree $n$ we have $ef \leq n$ (@lem:lcmp-ef-bound). The completions of a global field at its nonarchimedean places are local fields (@prop:lcmp-global).
- The step $w \mapsto w(2 - uw)$ doubles the number of correct digits of $u^{-1}$ (@alg:lcmp-inverse).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\hat K$ | the completion of the field $K$ | @sec:lcmp-completion |
| $K_v$ | the completion of $K$ at the place $v$ | @sec:lcmp-completion |
| $\lvert K^\times \rvert$ | the value group of $K$, a group of positive real numbers | @sec:lcmp-completion |
| $\sum_{i \geq m} s_i\pi^i$ | the expansion in a uniformizer with digits from a set of representatives | @sec:lcmp-expansion |
| $k((t))$ | the field of formal Laurent series over $k$ | @sec:lcmp-laurent |
| $\lvert x \rvert_K$ | the normalized absolute value of the local field $K$ | @sec:lcmp-local-fields |
| $U_K$ | the group of units of the ring of integers of $K$ | @sec:lcmp-units |
| $U_K^{(n)}$ | the group of the units that are 1 modulo the $n$-th power of a uniformizer | @sec:lcmp-units |
