---
title: Signed measures
---

Let $f(x) = \pi \cos \pi x + \frac12$ on $X = [0, 3]$, as in @fig:radn-opening, and put $\nu(A) = \int_A f \, dm$ for each Borel set $A \subseteq X$. The function $f$ is continuous, so it is integrable, and $\nu([0, x]) = F(x) = \sin \pi x + \frac{x}{2}$. Some values are positive and some are negative:
$$ \nu([0, 3]) = \tfrac32 , \qquad \nu([0, x_0]) = \sin \pi x_0 + \tfrac{x_0}{2} \approx 1.263 , \qquad \nu([x_0, 2 - x_0]) = 1 - x_0 - 2 \sin \pi x_0 \approx -1.525 , $$
where $x_0 = \frac1\pi \arccos(-\frac{1}{2\pi}) \approx 0.551$ is the first zero of $f$. If $A_1, A_2, \dots$ are disjoint with union $A$, then $\sum_k \int |f| \mathbf{1}_{A_k} \, dm = \int_A |f| \, dm < \infty$, so @cor:mct-series-signed gives $\nu(A) = \sum_k \nu(A_k)$. So $\nu$ is countably additive, as a measure is, but it takes both signs.

::: definition def:radn-signed (Signed measure)
Let $(X, \mathcal{A})$ be a measurable space. A **signed measure** on $\mathcal{A}$ is a map $\nu : \mathcal{A} \to \mathbb{R}$ with $\nu(\emptyset) = 0$ such that for every sequence of disjoint sets $A_1, A_2, \dots \in \mathcal{A}$ the series $\sum_k \nu(A_k)$ converges and
$$ \nu\Big( \bigcup_{k=1}^{\infty} A_k \Big) = \sum_{k=1}^{\infty} \nu(A_k) . $$
:::

In this chapter a signed measure takes only real values, so it is finite. Some books also allow signed measures that take one of the values $+\infty$ and $-\infty$, but not both. The theorems of Hahn and Jordan hold for them too, with small changes in the proofs [@folland1999, Section 3.1]. A union does not depend on the order of the sets, so the series above converges in every order. By Riemann's theorem on rearrangements it then converges absolutely.

::: example ex:radn-signed-kinds (Two kinds of signed measures)
1. If $\mu_1$ and $\mu_2$ are finite measures on $\mathcal{A}$, then $\nu = \mu_1 - \mu_2$ is a signed measure. For instance $\delta_0 - \delta_1$ on $\mathcal{B}(\mathbb{R})$ gives $+1$ to the sets that contain $0$ but not $1$.
2. If $\mu$ is a measure and $f$ is integrable for $\mu$, then $\nu(A) = \int_A f \, d\mu$ is a signed measure, by the argument above. We write $\nu = f \cdot \mu$, as for a density $f \ge 0$ in @prop:mct-density-measure.
:::

The two kinds are the same. @thm:radn-jordan writes every signed measure as a difference of two finite measures. It also gives $\nu = (\mathbf{1}_P - \mathbf{1}_N) \cdot |\nu|$ for a Hahn decomposition $(P, N)$, so $\nu$ has a density with respect to $|\nu|$. For a σ-finite $\mu$, @thm:radn-radon-nikodym shows that $\nu = f \cdot \mu$ for an integrable $f$ exactly when $|\nu| \ll \mu$.

A signed measure keeps the rules that come from additivity. If $A \subseteq B$, then $\nu(B \setminus A) = \nu(B) - \nu(A)$. The proof of @thm:salg-continuity uses only additivity and finite values, so it applies to $\nu$: if $A_n$ increase to $A$ or decrease to $A$, then $\nu(A_n) \to \nu(A)$. But $\nu$ is not monotone. In the example, $[0, x_0] \subseteq [0, 2 - x_0]$, and $\nu([0, x_0]) > 0 > \nu([0, 2 - x_0]) \approx -0.263$.

::: definition def:radn-positive-set (Positive, negative and null sets)
Let $\nu$ be a signed measure on $\mathcal{A}$. A set $P \in \mathcal{A}$ is a **positive set** for $\nu$ if $\nu(E) \ge 0$ for every $E \in \mathcal{A}$ with $E \subseteq P$. A set $N \in \mathcal{A}$ is a **negative set** if $\nu(E) \le 0$ for every such $E \subseteq N$. A set is null for $\nu$ if it is both positive and negative.
:::

The condition is on all the measurable subsets. A set with $\nu(A) > 0$ need not be positive, and a set with $\nu(A) = 0$ need not be null: $\delta_0 - \delta_1$ gives $0$ to $\{0, 1\}$. For $\nu = f \cdot \mu$ the set $\{f \ge 0\}$ is positive and $\{f \le 0\}$ is negative, since $\int_E f \, d\mu$ has the sign of $f$ on $E$. In the example the positive set $\{f \ge 0\}$ is $[0, x_0] \cup [2 - x_0, 2 + x_0]$.

A measurable subset of a positive set is positive. A countable union of positive sets $P_1, P_2, \dots$ is positive. For $E \subseteq \bigcup_k P_k$, the sets $E_k = E \cap P_k \setminus (P_1 \cup \dots \cup P_{k-1})$ are disjoint with union $E$, and $E_k \subseteq P_k$, so $\nu(E) = \sum_k \nu(E_k) \ge 0$. The same holds for negative sets.

::: check chk:radn-signed
1. For $\nu = \delta_0 - \delta_1$ on $\mathcal{B}(\mathbb{R})$, find a positive set and a negative set whose union is $\mathbb{R}$.
2. Let $\nu = f \cdot m$ with $f(x) = \pi \cos \pi x + \frac12$ on $[0, 3]$. Find $\nu([2, 3])$. Is $[2, 3]$ a positive set?
3. Show that a signed measure is finitely additive.
:::
