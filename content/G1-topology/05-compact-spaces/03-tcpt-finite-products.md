---
title: Finite products
---

N3 proved that a product of two compact metric spaces is compact with sequences (@prop:cpt-product-two). In a topological space we use covers, and the tool is the tube lemma. In a product $X \times Y$, a tube about a slice $\{ x \} \times Y$ is a set $W \times Y$ with $W$ open in $X$ and $x \in W$.

::: theorem thm:tcpt-tube (Tube lemma)
Let $X$ be a topological space, let $Y$ be compact, and let $x \in X$. Then each open set $N$ of $X \times Y$ that contains the slice $\{ x \} \times Y$ contains a tube $W \times Y$ about it.
:::

::: lean thm:tcpt-tube
:::

The idea of the proof is in @fig:tcpt-tube: cover the slice by finitely many basic open sets inside $N$, and take $W$ as the intersection of their first factors. @exr:tcpt-tube-proof asks for the details.

::: figure fig:tcpt-tube {fig=g1-tcpt-tube width=0.85}
Left: an open set $N$ of $X \times Y$ about the slice $\{ x \} \times Y$, with finitely many boxes $U_i \times V_i$ inside $N$ that cover the slice. The intersection $W$ of the sets $U_i$ gives the tube $W \times Y$. Right: the open set $\{ (x, y) : |x y| < 1 \}$ of $\mathbb{R} \times \mathbb{R}$ contains the slice $\{ 0 \} \times \mathbb{R}$ and no tube about it.
:::

The right part of the figure shows that the lemma needs $Y$ compact. Each tube $(-\varepsilon, \varepsilon) \times \mathbb{R}$ holds the point $(\varepsilon/2, 2/\varepsilon)$, where $|x y| = 1$.

::: theorem thm:tcpt-finite-product (Finite products)
A product of finitely many compact spaces is compact.
:::

::: proof
It is enough to treat two spaces $X$ and $Y$, by induction. Let $\mathcal{U}$ be an open cover of $X \times Y$. For each $x \in X$ the slice $\{ x \} \times Y$ is homeomorphic to $Y$, so it is compact, and finitely many sets of $\mathcal{U}$ cover it. Let $N_x$ be their union. By @thm:tcpt-tube, $N_x$ contains a tube $W_x \times Y$. The open sets $W_x$ cover $X$, so finitely many of them, $W_{x_1}, \dots, W_{x_m}$, cover $X$. Then the tubes $W_{x_j} \times Y$ cover $X \times Y$. Finitely many sets of $\mathcal{U}$ cover each tube, so finitely many sets of $\mathcal{U}$ cover $X \times Y$.
:::

::: lean thm:tcpt-finite-product
:::

With this theorem we get the Heine-Borel theorem again. A box $[a_1, b_1] \times \dots \times [a_n, b_n]$ is compact as a product of compact intervals. A closed bounded subset of $\mathbb{R}^n$ lies in such a box, so it is compact by @thm:tcpt-closed-subset. Conversely, a compact subset of $\mathbb{R}^n$ is closed by @thm:tcpt-compact-closed, and it is bounded, since the open balls of radius $k$ about $0$ cover it.

The theorem also has a converse. If $X \times Y$ is compact and not empty, then $X$ and $Y$ are compact, as images of the projections (@thm:tcpt-image). Chapter 9 proves that each product of compact spaces is compact, with any number of factors. The tube lemma does not give this, since it adds one factor at a time.

::: check chk:tcpt-products
1. Show that the torus $S^1 \times S^1$ and the cylinder $S^1 \times [0, 1]$ are compact.
2. Is $[0, 1] \times \mathbb{R}$ compact? Is the set $\{ (x, y) : x^2 + y^4 \le 1 \}$ of the plane compact?
3. Let $X$ be compact. Show that the projection $X \times Y \to Y$ is a closed map. (Use the tube lemma on the complement of a closed set.)
:::
