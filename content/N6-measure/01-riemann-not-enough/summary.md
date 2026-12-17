---
title: Summary
---

- The Riemann integral loses limits. Monotone limits (@thm:riem-limit-not-integrable), $d_1$-Cauchy sequences (@thm:riem-not-complete) and bounded derivatives (@rem:riem-volterra) can have no Riemann integral.
- Countable sets have measure zero (@prop:riem-rationals-null, @alg:riem-rationals). The integral of Riesz of N3 integrates the limits, but gives no size to sets and works only on intervals.
- Lebesgue sums slice the range: $\sum y_{k-1} |E_k|$ with $E_k = \{y_{k-1} \le f < y_k\}$ (@def:riem-lebesgue-sum, @alg:riem-lebesgue-sum). They bracket the integral of a step function (@prop:riem-slicing-step) and rearrange into slabs (@eq:riem-layer-cake).
- For a continuous $f$ the sets $\{f > t\}$ are countable unions of open intervals (@prop:riem-level-sets-open); for limits they can be as bad as $\mathbb{Q} \cap [0, 1]$ (@eq:riem-union-of-slices).
- A length should extend length on intervals, be translation invariant and be countably additive (@def:riem-translation-invariant). These rules make countable sets null and lengths continuous along increasing unions (@prop:riem-wish-consequences).
- A Vitali set (@def:riem-vitali-set) shows that no length satisfies the three rules on all subsets (@thm:riem-vitali).
- Paradoxical sets, such as the free group (@def:riem-paradoxical) and by Banach and Tarski the ball in $\mathbb{R}^3$ (@thm:riem-banach-tarski), have no finitely additive invariant size (@prop:riem-paradox-no-measure, @cor:riem-no-volume-on-all-sets).
- The volume measures only the sets of a $\sigma$-algebra, and its main line ends with Lebesgue's differentiation theorem (@rem:riem-milestone).
