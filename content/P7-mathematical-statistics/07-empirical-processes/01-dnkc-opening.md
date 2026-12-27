---
title: The largest distance between two samples
---

@fig:dnkc-two-samples shows two samples of the size $50$ and their [[empirical-distribution-function|empirical distribution functions]]. At the thick line the first function is $14/50$ above the second one, and nowhere is the distance larger. Can two samples from one law differ so much?

::: figure fig:dnkc-two-samples {fig=p7-dnkc-two-samples width=0.8}
Two simulated samples of $50$ values each, one from $N(0, 1)$ (solid) and one from $N(0.4, 1)$ (dashed). The steps are their empirical distribution functions. The thick vertical line marks the largest distance, $14/50 = 0.28$.
:::

Suppose that both samples come from one continuous law. Then all $100$ values are different with the chance $1$, and the distance depends only on their order. Each of the $\binom{100}{50}$ ways to give $50$ of the ordered places to the first sample has the same chance. So the law of the largest distance is the same for every continuous law, and it is a matter of counting. Section 7.5 counts: the chance of a distance of at least $14/50$ is $0.0392$. This is rare, but it is not proof of a difference.

A formula with a limit gives $0.0397$, almost the same number. For two samples of the size $n$ and a distance of $k/n$, it uses only $x = \frac kn \sqrt{n/2}$, here $x = 1.4$. For large samples it replaces the counts, and it also works for samples of different sizes and for one sample against a given law.

Where does a limit law for a largest distance come from? At one point $t$ the central limit theorem applies to $\sqrt n \, (F_n(t) - F(t))$, and at finitely many points the theorem for vectors does. But the largest distance is taken over infinitely many points. Two questions remain:

1. When do the means $P_n f$ converge to $P f$ uniformly over an infinite class of functions $f$? The half-lines $f = \mathbf{1}_{(-\infty, t]}$ are one such class.
2. When does the whole function $f \mapsto \sqrt n \, (P_n f - P f)$ converge in law, so that its largest value converges too?

Sections 7.2 to 7.4 answer them for classes with small covering numbers. The other sections use the answers: for Kolmogorov's law, for quantiles, and for the estimators of Chapter 5 with criteria that have no derivative.

::: check chk:dnkc-opening
1. Two samples of the size $2$ from one continuous law have six equally likely orders. For how many of them is the largest distance $1$?
2. Why does the argument with the order fail for a law with jumps?
3. Which $x$ belongs to $n = 200$ and the distance $28/200$?
:::
