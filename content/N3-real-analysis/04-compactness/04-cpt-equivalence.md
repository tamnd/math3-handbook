---
title: Three forms of compactness are one
---

We now have three properties of a set $K$ of a metric space: compact, sequentially compact, and complete and totally bounded. This section proves that they are the same. One more tool bridges covers and sequences, a number that measures how much room an open cover leaves.

::: definition def:cpt-lebesgue-number (Lebesgue number)
Let $\mathcal{U}$ be an open cover of a set $K$ of a metric space. A number $\delta > 0$ is a **Lebesgue number** of $\mathcal{U}$ when for each $x \in K$ the ball $B(x, \delta)$ lies inside some member of $\mathcal{U}$.
:::

::: lean def:cpt-lebesgue-number
:::

Each smaller positive number is again a Lebesgue number. A cover need not have one. The cover of $(0, 1]$ by the intervals $(1/n, 2)$ has none: the ball $B(x, \delta)$ about a point $x < \delta$ contains points near $0$ and lies in no $U_n$.

::: theorem thm:cpt-lebesgue-number (Lebesgue number lemma)
Let $K$ be a sequentially compact set of a metric space $X$. Then each open cover of $K$ has a Lebesgue number.
:::

::: proof
Let $\mathcal{U}$ be an open cover of $K$ without a Lebesgue number. Then for each $n$ the number $1/n$ fails, so some point $x_n \in K$ has a ball $B(x_n, 1/n)$ that lies in no member of $\mathcal{U}$. A subsequence $(x_{n_k})$ converges to a point $x \in K$. Choose a member $U$ of $\mathcal{U}$ with $x \in U$, and $r > 0$ with $B(x, r) \subseteq U$.

Choose $k$ with $d(x_{n_k}, x) < r/2$ and $1/n_k < r/2$. For $y \in B(x_{n_k}, 1/n_k)$, the triangle inequality gives $d(y, x) < 1/n_k + r/2 < r$. So $B(x_{n_k}, 1/n_k) \subseteq B(x, r) \subseteq U$, which contradicts the choice of $x_{n_k}$.
:::

::: lean thm:cpt-lebesgue-number
:::

@fig:cpt-lebesgue-number shows a Lebesgue number of a cover of a rectangle. The program that draws it computes, for each point $x$ of a fine grid of $K$, the number $\max_i (r_i - |x - c_i|)$, where $U_i$ is the disc about $c_i$ of radius $r_i$. The ball of this radius about $x$ lies inside the best disc. The least of these numbers over $K$ is the largest Lebesgue number, and it is about $0.14$.

::: figure fig:cpt-lebesgue-number {fig=n3-cpt-lebesgue-number width=0.75}
A rectangle $K$ covered by four open discs $U_1, \dots, U_4$. The largest Lebesgue number $\delta$ of this cover is the least value over $K$ of the depth of a point inside the disc that contains it best. The small circle is the ball $B(x, \delta)$ about the point $x$ where this depth is least. It lies inside $U_2$, drawn in colour, and touches its boundary.
:::

## The main theorem

::: theorem thm:cpt-sequential-equivalence (Three forms of compactness)
For a subset $K$ of a metric space $X$, the following are equivalent.

1. $K$ is compact.
2. $K$ is sequentially compact.
3. $K$ is complete with the subspace metric and totally bounded.
:::

::: proof
*(1) implies (2).* Let $(x_n)$ be a sequence in $K$, and suppose that no subsequence converges to a point of $K$. By @lem:cpt-cluster, each $y \in K$ has a ball $B(y, r_y)$ that contains $x_n$ for only finitely many $n$. These balls form an open cover of $K$. A finite subcover by balls $B(y_1, r_1), \dots, B(y_m, r_m)$ contains $x_n$ for only finitely many $n$ in total. But each $x_n$ lies in $K$, so in one of these balls, and there are infinitely many indices $n$. This is a contradiction.

*(2) implies (3).* By @prop:cpt-sequential-complete, $K$ is complete. Suppose that $K$ is not totally bounded. By @prop:cpt-net-inside, for some $\varepsilon > 0$ no finite set of points of $K$ is an $\varepsilon$-net of $K$. The greedy choice at the end of @sec:cpt-totally-bounded then gives a sequence in $K$ whose terms have pairwise distances at least $\varepsilon$. No subsequence of it is a Cauchy sequence, so no subsequence converges. This contradicts (2).

*(3) implies (2).* Let $(x_n)$ be a sequence in $K$. Finitely many balls of radius $1$ cover $K$, so one of them, $B_1$, contains $x_n$ for all $n$ in an infinite set $N_1$ of indices. Finitely many balls of radius $\tfrac12$ cover $K$. So one of them, $B_2$, contains $x_n$ for all $n$ in an infinite set $N_2 \subseteq N_1$. Going on, we find balls $B_k$ of radius $1/k$ and infinite sets $N_1 \supseteq N_2 \supseteq \cdots$ with $x_n \in B_k$ for $n \in N_k$. Choose $n_1 < n_2 < \cdots$ with $n_k \in N_k$. For $j, k \ge m$, both $n_j$ and $n_k$ lie in $N_m$, so $x_{n_j}$ and $x_{n_k}$ lie in $B_m$ and $d(x_{n_j}, x_{n_k}) < 2/m$. So $(x_{n_k})$ is a Cauchy sequence of $K$, and it converges in $K$ since $K$ is complete.

*(2) implies (1).* Let $\mathcal{U}$ be an open cover of $K$. By @thm:cpt-lebesgue-number it has a Lebesgue number $\delta$. By the part already proved and @prop:cpt-net-inside, $K$ has a finite $\delta$-net $\{ s_1, \dots, s_m \}$ of points of $K$. Each ball $B(s_j, \delta)$ lies inside some member $U_j$ of $\mathcal{U}$. Since the balls cover $K$, so do $U_1, \dots, U_m$.
:::

::: lean thm:cpt-sequential-equivalence
:::

The proof of (3) implies (2) is the bisection of N1 in a new form. There, an interval was halved, and the half with infinitely many terms was kept. Here, a ball of radius $1/k$ with infinitely many terms is kept. The completeness of $K$ replaces the completeness of $\mathbb{R}$.

In a complete space $X$, a subset is complete exactly when it is closed, by @thm:cmpl-closed-subspace. This gives a form of the theorem that is often the easiest to check.

::: corollary cor:cpt-closed-totally-bounded (Compact sets of a complete space)
In a complete metric space, a set is compact exactly when it is closed and totally bounded.
:::

::: lean cor:cpt-closed-totally-bounded
:::

So in a complete space, compactness and closed bounded sets differ only in the gap between bounded and totally bounded. @sec:cpt-heine-borel uses this in $\mathbb{R}^m$ and in $\ell^2$.

## Consequences

The equivalence lets us pass freely between covers and sequences. Here are three consequences. Each is easy with one of the forms and harder with the others.

::: proposition prop:cpt-separable (Compact spaces are separable)
Each compact metric space $K$ is separable.
:::

::: proof
By the theorem, $K$ is totally bounded. For each $n \ge 1$ choose a finite $(1/n)$-net $S_n$ of points of $K$, by @prop:cpt-net-inside. The union $D = \bigcup_n S_n$ is countable. Each ball $B(x, r)$ of $K$ contains a point of $S_n$ for $1/n < r$, so $D$ is dense in $K$.
:::

::: lean prop:cpt-separable
:::

So a space that is not separable, such as $\ell^\infty$ by @thm:mtop-linf-not-separable, is not compact. A second consequence is a form of Cantor's intersection theorem without the diameters, proved in @sec:cpt-products.

The third consequence is about distances. A nonempty compact set $K$ has two points at distance $\operatorname{diam} K$. Choose $x_n, y_n \in K$ with $d(x_n, y_n) \to \operatorname{diam} K$, which is finite since $K$ is bounded. Pass to a subsequence along which $x_n \to x$, and then to a further subsequence along which $y_n \to y$. By the triangle inequality, $|d(x_n, y_n) - d(x, y)| \le d(x_n, x) + d(y_n, y)$, so $d(x, y) = \operatorname{diam} K$. In the same way, for a nonempty compact set $K$ and a point $p$ there is a point of $K$ nearest to $p$. Chapter 5 derives both facts from a theorem on continuous functions on compact sets.

::: check chk:cpt-equivalence
1. Which step of the proof of (1) implies (2) fails for the sequence $x_n = n$ in $\mathbb{R}$? Find the open cover that the proof builds.
2. Find a Lebesgue number of the cover of $[0, 1]$ by the two intervals $[0, \tfrac23)$ and $(\tfrac13, 1]$, which are open in $[0, 1]$.
3. Give a metric space that is complete and bounded but not compact, and one that is totally bounded but not compact.
:::
