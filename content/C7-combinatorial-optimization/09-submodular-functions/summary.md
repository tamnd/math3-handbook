---
title: Summary
---

- A function on sets is submodular if the extra value of an element does not grow when the set grows (@def:subm-submodular, @prop:subm-diminishing). Cuts, coverage, ranks and entropy are examples (@ex:subm-families).
- The greedy algorithm finds the largest $wx$ over the base polytope. Its corners come from the orders of the elements, and they are integer if $f$ is (@thm:subm-greedy).
- The Lovász extension is convex exactly if $f$ is submodular, and it has the same smallest value on the cube as $f$ on the sets (@thm:subm-convex).
- The smallest $f(S)$ is the largest $x^-(E)$ over the base polytope. So a point $x$ proves that a set is a smallest one (@thm:subm-min-max). A smallest set can be found in polynomial time, by a theorem that is stated with its source (@prop:subm-polynomial).
- The signs of the entries of the minimum norm point give the smallest and the largest one of the smallest sets (@thm:subm-minimum-norm).
- From a point near it, the sorted entries give a set whose value is at most $\sqrt{n \varepsilon / 2}$ above the minimum (@prop:subm-rounding). With integers this gives an exact method (@alg:subm-minimum-norm).
- For two submodular functions the largest common sum is the smallest $f_1(S) + f_2(E \setminus S)$ (@thm:subm-polymatroid-intersection).
- Between a submodular function and a smaller supermodular one lies a modular function, and it is integer if both are (@thm:subm-discrete-separation).
- The largest value with at most $k$ elements is hard to find (@prop:subm-coverage-hard). For a monotone $f$ the greedy choice reaches $1 - 1/e$ of it (@thm:subm-greedy-max).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $P(f)$ | the vectors $x$ with $x(S) \le f(S)$ for all $S$ | @sec:subm-base |
| $B(f)$ | the base polytope of $f$: the $x$ in $P(f)$ with $x(E) = f(E)$ | @sec:subm-base |
| $E_i$ | the set of the first $i$ elements of an order of $E$ | @sec:subm-base |
| $\hat f$ | the Lovász extension of $f$ | @sec:subm-lovasz-extension |
| $x^-(S)$ | the sum of the negative $x_e$ with $e \in S$ | @sec:subm-minimization |
| $x^*$ | the minimum norm point of $B(f)$ | @sec:subm-minimum-norm |
| $\varepsilon$ | the duality gap of a point of $B(f)$ | @sec:subm-minimum-norm |
| $\operatorname{opt}$ | the largest $f(S)$ with at most $k$ elements in $S$ | @sec:subm-maximization |
