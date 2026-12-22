---
title: Infinite measure
---

In this section $\mu$ is a σ-finite measure (@def:salg-measure), possibly with $\mu(X) = \infty$, and $T \colon X \to X$ is measurable with $\mu(T^{-1}A) = \mu(A)$ for each $A \in \mathcal{B}$. For $x \mapsto x + 1$ on the line no point returns to $[0, 1)$: infinitely many disjoint sets of the same measure do fit into the space.

::: definition def:prc-wandering (Wandering set and conservative map)
A **wandering set** is a set $W \in \mathcal{B}$ for which $W, T^{-1}W, T^{-2}W, \dots$ are pairwise disjoint. The map $T$ is a **conservative map** if each wandering set is a null set.
:::

If $\mu(X) = 1$, each map that keeps $\mu$ is conservative. If $T$ is conservative, the proof of @thm:prc-poincare works without a change, because the set $B$ in it is wandering. The next theorem cuts a general system into a part where this is so and a part that is made of wandering sets.

::: theorem thm:prc-hopf (Hopf)
Let $T$ keep the σ-finite measure $\mu$. Then $X$ is the disjoint union of two sets $C$ and $D$ such that $D$ is a countable union of wandering sets, and $C$ contains no wandering set of positive measure. They are unique up to null sets, and:

1. $T^{-1}C = C$ and $T^{-1}D = D$ up to null sets.
2. For each $A \in \mathcal{B}$ almost every point of $A \cap C$ returns to $A$ infinitely often.
3. If $T$ is invertible, there is one wandering set $W$ for which $D$ is the disjoint union of the sets $T^n W$, $n \in \mathbb{Z}$, up to a null set.
:::

This is the **Hopf decomposition** of $T$ into the conservative part $C$ and the dissipative part $D$. Only part 3 needs an inverse, and @exr:prc-conservative proves it. The proof takes a largest union of wandering sets. Since $\mu(D)$ may be infinite, we measure it with a finite measure.

::: proof
*The set $D$.* Let $X$ be the disjoint union of sets $X_1, X_2, \dots$ of finite measure. Then $\nu(E) = \sum_j 2^{-j} \frac{\mu(E \cap X_j)}{1 + \mu(X_j)}$ is a finite measure with the same null sets as $\mu$. Let $s$ be the supremum of $\nu(E)$ over all countable unions $E$ of wandering sets, and choose such unions $D_i$ with $\nu(D_i) \to s$. Then $D = \bigcup_i D_i$ is such a union with $\nu(D) = s$. If $C = X \setminus D$ contained a wandering set $W$ of positive measure, we would have $\nu(D \cup W) > s$.

*Uniqueness.* Let $C', D'$ be another such pair. A subset of a wandering set is wandering, so $C \cap D'$ is a countable union of wandering subsets of $C$, a null set. In the same way $C' \cap D$ is a null set.

*Part 1.* If $W$ is wandering, then $T^{-1}W$ is wandering. So $T^{-1}D \subseteq D$ up to a null set. It is left to show that $D \cap T^{-1}C$ is a null set. Let $A \subseteq C$ have finite measure, and let $F = D \cap T^{-1}A$. Up to a null set, a point $x \in T^{-n}F$ has $T^j x \in D$ for $0 \le j \le n$, and $T^{n+1}x \in A \subseteq C$. So $x \in E_{n+1}$ in the notation of @eq:prc-entry-sets, and $\mu(F) = \mu(T^{-n}F) \le \mu(E_{n+1})$. By @eq:prc-entry-sum for the whole set $A$, $\mu(E_{n+1}) = \mu(A \cap \{ r_A > n + 1 \})$, and this tends to $\mu( A \cap \{ r_A = \infty \} )$. The last set is a wandering subset of $C$, so $\mu(F) = 0$. Since $C$ is a countable union of such sets $A$, the claim follows.
*Part 2.* Let $A' = A \cap C$ and $B = A' \setminus \bigcup_{n \ge 1} T^{-n}A'$. This is a wandering subset of $C$, so $\mu(B) = 0$. A point of $A'$ that returns to $A'$ only finitely often is in $\bigcup_{n \ge 0} T^{-n}B$, a null set.

:::

For $x \mapsto x + 1$ we can take $W = [0, 1)$, and $C = \emptyset$. A map that keeps an infinite measure can also be conservative.

::: example ex:prc-boole (Boole's map)
Let $Tx = x - \frac1x$ for $x \ne 0$, and $T0 = 0$. The two solutions of $x - \frac1x = y$ are the roots of $x^2 - yx - 1 = 0$. One is negative, one is positive, both grow with $y$, and their sum is $y$. So the preimage of $[a, b]$ consists of two intervals with the total length $b - a$, up to the point $0$. Hence $T$ keeps the Lebesgue measure $m$, first of intervals and then of all Borel sets (@prop:salg-sigma-finite-uniqueness).

Let $A = [-1, 1]$. If $x > 1$, then $0 < Tx < x$. The orbit cannot stay above $1$, since its limit $L \ge 1$ would satisfy $L = L - \frac1L$. So it enters $A$. The same holds for $x < -1$ by symmetry, so *each* orbit visits $A$ infinitely often. Now let $W$ be wandering. For each $N$
$$ \int_W \sum_{n=0}^{N} 1_A(T^n x) \, dm = \sum_{n=0}^N m(W \cap T^{-n}A) = \sum_{n=0}^N m( T^{-(N-n)}W \cap T^{-N}A ) \le m(T^{-N}A) = 2 , $$
because the sets $T^{-(N-n)}W$ are disjoint. For $N \to \infty$ the sum on the left goes to $\infty$ at each point. So $m(W) = 0$, and $T$ is conservative.
:::

::: figure fig:prc-hopf {fig=n16-prc-hopf width=0.95}
Two maps of the line that keep the length. (a) $x \mapsto x + 1$: the set $W = [0, 1)$ is wandering, and an orbit goes away from it. (b) Boole's map: an orbit of $55$ steps from $x = 3$. It visits the strip $[-1, 1]$ ten times.
:::

::: pitfall pit:prc-infinite (Return without a mean time)
In a conservative system almost every point of $A$ returns, but the mean return time can be infinite. For Boole's map and $A = [-1, 1]$ the proof of @thm:prc-kac holds, since $\mu(E_n) \to 0$ by @eq:prc-entry-sum. It gives $\int_A r_A \, dm = m(\mathbb{R}) = \infty$.
:::

::: check chk:prc-infinite
1. Find $C$ and $D$ for the map $T(x, y) = (x + y, y)$ of $\mathbb{R}^2$ with Lebesgue measure.
2. Is a set that meets none of its preimages $T^{-1}W, T^{-2}W, \dots$ always wandering?
:::
