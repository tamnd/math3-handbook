---
title: Summary
---

- An open cover of a set is a family of open sets whose union contains it, and a set is compact when each open cover has a finite subcover (@def:cpt-compact). Finite sets are compact, and $(0, 1]$ and $\mathbb{N}$ with the discrete metric are not. A compact set is closed and bounded (@prop:cpt-closed-bounded), a closed subset of a compact set is compact (@prop:cpt-closed-subset), and compactness does not depend on the space around the set (@prop:cpt-intrinsic).
- A set is sequentially compact when each sequence in it has a subsequence that converges in it (@def:cpt-sequentially-compact). Closed bounded subsets of $\mathbb{R}^m$ have this property (@prop:cpt-rm-sequential), and each sequentially compact space is complete (@prop:cpt-sequential-complete).
- A set is totally bounded when it has a finite $\varepsilon$-net for each $\varepsilon > 0$ (@def:cpt-totally-bounded). Bounded sets of $\mathbb{R}^m$ are totally bounded, and the closed unit ball of $\ell^2$ is not (@ex:cpt-l2-ball-not-tb). The greedy method @alg:cpt-greedy-net finds an $\varepsilon$-net of a finite set with at most $N(A, \varepsilon/2)$ points (@prop:cpt-greedy-net).
- Each open cover of a sequentially compact set has a Lebesgue number (@thm:cpt-lebesgue-number). With it, a set of a metric space is compact exactly when it is sequentially compact, and exactly when it is complete and totally bounded (@thm:cpt-sequential-equivalence). In a complete space, the compact sets are the closed totally bounded sets (@cor:cpt-closed-totally-bounded), and each compact space is separable (@prop:cpt-separable).
- A subset of $\mathbb{R}^m$ is compact exactly when it is closed and bounded (@thm:cpt-heine-borel), with a second proof by bisection. In $\ell^2$ the closed unit ball is closed, bounded and not compact (@prop:cpt-l2-ball), while the Hilbert cube is compact (@prop:cpt-hilbert-cube) because its tails are small for all its points at once.
- A metric space is compact exactly when each family of closed sets with the finite intersection property has a nonempty intersection (@prop:cpt-fip). So nested nonempty compact sets have a common point (@cor:cpt-nested-compact). The product of two compact spaces is compact (@prop:cpt-product-two). The diagonal argument shows that a countable product of compact spaces with the metric @eq:cpt-product-metric is compact (@thm:cpt-countable-product).
- The Cantor set $C$ is what remains of $[0, 1]$ when we remove the open middle thirds again and again (@def:cpt-cantor-set). Its points are the numbers with ternary digits 0 and 2 (@prop:cpt-cantor-digits). It is compact, has no isolated points, contains no interval and is uncountable (@thm:cpt-cantor-set). Its box-counting dimension is $\log 2 / \log 3$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $N(A, \varepsilon)$ | the covering number, the least size of an $\varepsilon$-net of $A$ with points of $A$ | @sec:cpt-totally-bounded |
| $H$ | the Hilbert cube, the sequences $x$ with $0 \le x_n \le 1/n$, with the metric of $\ell^2$ | @sec:cpt-heine-borel |
| $C$ | the Cantor set, the points of [0, 1] with ternary digits 0 and 2 | @sec:cpt-cantor-set |
