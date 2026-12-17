---
title: Summary
---

- The Riemann integral loses limits. The functions $f_n$ that are $1$ at $n$ rationals have integral $0$, and their limit, the Dirichlet function, has no Riemann integral (@thm:riem-limit-not-integrable). Continuous functions can form a Cauchy sequence for $d_1$ with no Riemann integrable limit (@thm:riem-not-complete). Volterra's function has a bounded derivative with no Riemann integral (@rem:riem-volterra).
- Countable sets have measure zero (@prop:riem-rationals-null, @alg:riem-rationals). The integral of Riesz of N3 integrates the limits, but gives no size to sets and works only on intervals.
- Lebesgue sums slice the range: $\sum y_{k-1} |E_k|$ with $E_k = \{y_{k-1} \le f < y_k\}$ (@def:riem-lebesgue-sum, @alg:riem-lebesgue-sum). For a step function they bracket the integral (@prop:riem-slicing-step), and they can be rearranged into slabs over the sets $\{f \ge y_j\}$ (@eq:riem-layer-cake).
- For a continuous $f$ the sets $\{f > t\}$ are countable unions of open intervals (@prop:riem-level-sets-open); for limits they can be as bad as $\mathbb{Q} \cap [0, 1]$ (@eq:riem-union-of-slices).
- A length should extend length on intervals, be translation invariant and be countably additive (@def:riem-translation-invariant). These rules make countable sets null and lengths continuous along increasing unions (@prop:riem-wish-consequences).
- A Vitali set picks one point from each class of $[0, 1)$ modulo $\mathbb{Q}$ (@def:riem-vitali-set). Its rational translates give $1 \le \sum m(V) \le 3$, so no length satisfies the three rules on all subsets (@thm:riem-vitali).
- The free group on two letters is cut in four pieces that form two copies of it (@def:riem-paradoxical). Paradoxical sets have no finitely additive invariant size (@prop:riem-paradox-no-measure), and by Banach and Tarski the ball in $\mathbb{R}^3$ is one (@thm:riem-banach-tarski, @cor:riem-no-volume-on-all-sets).
- The volume measures only the sets of a $\sigma$-algebra, and its main line ends with Lebesgue's differentiation theorem (@rem:riem-milestone).
