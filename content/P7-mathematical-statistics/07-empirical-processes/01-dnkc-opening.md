---
title: The largest distance between two samples
---

Suppose that both samples in @fig:dnkc-two-samples come from one continuous law. Then all $100$ values are different with the chance $1$, and the largest distance depends only on their order. Each of the $\binom{100}{50}$ ways to give $50$ of the ordered places to the first sample has the same chance. So the law of the largest distance is the same for every continuous law, and it is a matter of counting. Section 7.5 counts: the chance of a distance of at least $14/50$ is $0.0392$. This is rare, but no proof of a difference.

A limit law gives $0.0397$, almost the same number. For the distance $k/n$ of two samples of the size $n$ it uses only $x = \frac kn \sqrt{n/2}$, here $x = 1.4$. It also works for samples of different sizes and for one sample against a given law.

Where does this limit law come from? At one point $t$ the central limit theorem applies to $\sqrt n \, (F_n(t) - F(t))$, and at finitely many points the theorem for vectors does. But the largest distance needs infinitely many points. Two questions remain:

1. When do the means $P_n f$ converge to $P f$ uniformly over an infinite class of functions $f$? One example is the class of the $\mathbf{1}_{(-\infty, t]}$.
2. When does the whole function $f \mapsto \sqrt n \, (P_n f - P f)$ converge in law, so that its largest value converges too?

Sections 7.2 to 7.4 answer them for classes with small covering numbers.

::: check chk:dnkc-opening
1. Two samples of the size $2$ from one continuous law have six equally likely orders. For how many of them is the largest distance $1$?
2. Why does the argument with the order fail for a law with jumps?
3. Which $x$ belongs to $n = 200$ and the distance $28/200$?
:::
