---
title: The lemma of Dolbeault and Grothendieck
---

The condition $\bar\partial f = 0$ is necessary for a solution of $\bar\partial u = f$. On which sets is it sufficient? This section gives the answer for polydiscs, and for forms of all types.

::: theorem thm:hart-dolbeault (Dolbeault-Grothendieck lemma) {lean="none: not in Mathlib"}
Let $n \ge 1$, let $D_1, \ldots, D_n$ be bounded open sets in the plane, and $D = D_1 \times \cdots \times D_n$. Let $0 \le p \le n$ and $q \ge 0$, and let $f$ be a smooth form of type $(p, q + 1)$ on an open set that contains $\overline D$, with $\bar\partial f = 0$. Then there is a smooth form $u$ of type $(p, q)$ on an open set that contains $\overline D$, with $\bar\partial u = f$ there.
:::

This is the **Dolbeault-Grothendieck lemma**. For $q + 1 > n$ the only form is $f = 0$, and $u = 0$ is a solution.

The plan of the proof has four steps. @fig:hart-induction shows them for $n = 3$.

1. Sort the terms of $f$ by the differentials $d\bar z_1, \ldots, d\bar z_n$, and let $d\bar z_k$ be the last one that occurs.
2. Because $\bar\partial f = 0$, the coefficients next to $d\bar z_k$ are holomorphic in the later variables $z_{k+1}, \ldots, z_n$.
3. Solve one equation in the variable $z_k$ by the transform. The later variables are only parameters, so the solution stays holomorphic in them.
4. Subtract. The rest contains only $d\bar z_1, \ldots, d\bar z_{k-1}$. Repeat on a smaller open set.

::: figure fig:hart-induction {fig=n15-hart-induction width=0.9}
The steps for $n = 3$ and a form of type $(0, 1)$. Each step removes the last differential and makes the open set smaller, but it always contains $\overline D$. The function $u_j$ solves the equation in the variable $z_j$. A filled box is a coefficient that may be different from 0. The text at the side says in which variables all coefficients are holomorphic.
:::

::: proof
For $0 \le k \le n$ let $S_k$ be the statement of the theorem for forms $f$ that contain only $d\bar z_1, \ldots, d\bar z_k$ and none of $d\bar z_{k+1}, \ldots, d\bar z_n$. We prove $S_k$ by induction on $k$. The theorem is $S_n$.

*The start.* A form of type $(p, q + 1)$ contains at least one $d\bar z_j$ in each term. So for $k = 0$ we have $f = 0$, and $u = 0$ is a solution.

*Sorting.* Let $k \ge 1$, and let $S_{k-1}$ be proved. Let $f$ contain only $d\bar z_1, \ldots, d\bar z_k$. Write
$$ f = d\bar z_k \wedge g + h , \qquad g = \sum_{J, K} g_{JK} \, dz_J \wedge d\bar z_K , $$ {#eq:hart-sort}
where $g$ and $h$ contain only $d\bar z_1, \ldots, d\bar z_{k-1}$. Here $g$ has type $(p, q)$, $\lvert J \rvert = p$, $\lvert K \rvert = q$ and $K \subseteq \{1, \ldots, k-1\}$. Let $j > k$. In $\bar\partial f$ the terms that contain both $d\bar z_j$ and $d\bar z_k$ are
$$ \sum_{J, K} \bar\partial_j g_{JK} \, d\bar z_j \wedge d\bar z_k \wedge dz_J \wedge d\bar z_K , $$
because $\bar\partial h$ has no term with both. These products of differentials are linearly independent, so
$$ \bar\partial_j g_{JK} = 0 \qquad \text{for all } j > k . $$ {#eq:hart-later}

*One equation.* The compact set $\overline D = \overline{D_1} \times \cdots \times \overline{D_n}$ has a positive distance from the complement of the open set where $f$ is given. So there are bounded open sets $D_j'' \supset \overline{D_j}$ such that $f$ is given on an open set that contains $\overline{D''}$, where $D'' = D_1'' \times \cdots \times D_n''$. Choose open sets $D_j'$ with $\overline{D_j} \subset D_j'$ and $\overline{D_j'} \subset D_j''$, and by @prop:pou-cutoff a function $\psi \in C^\infty_c(D_k'')$ with $\psi = 1$ on $D_k'$. For $z \in D''$ put
$$ G_{JK}(z) = \frac1\pi \int_{D_k''} \frac{\psi(\zeta) \, g_{JK}(z_1, \ldots, z_{k-1}, \zeta, z_{k+1}, \ldots, z_n)}{z_k - \zeta} \, d\lambda(\zeta) . $$ {#eq:hart-step}
The function $\psi g_{JK}$ is smooth and 0 for $\zeta$ outside a compact subset of $D_k''$. By @prop:hart-transform, with the other variables as parameters, $G_{JK}$ is smooth on $D''$, and
$$ \bar\partial_k G_{JK} = \psi \, g_{JK} , \qquad \bar\partial_j G_{JK} = 0 \quad \text{for } j > k . $$
On $D' = D_1' \times \cdots \times D_n'$ the first right side is $g_{JK}$.

*Subtract.* Let $G = \sum_{J, K} G_{JK} \, dz_J \wedge d\bar z_K$. On $D'$
$$ \bar\partial G = \sum_{J, K} \sum_{j \le k} \bar\partial_j G_{JK} \, d\bar z_j \wedge dz_J \wedge d\bar z_K = d\bar z_k \wedge g + h_1 , $$
where $h_1$ collects the terms with $j < k$ and contains only $d\bar z_1, \ldots, d\bar z_{k-1}$. So $f - \bar\partial G = h - h_1$ on $D'$. This form contains only $d\bar z_1, \ldots, d\bar z_{k-1}$ and is $\bar\partial$-closed. The open set $D'$ contains $\overline D$. By $S_{k-1}$ there is a smooth form $v$ near $\overline D$ with $\bar\partial v = f - \bar\partial G$. Then $u = v + G$ satisfies $\bar\partial u = f$ near $\overline D$, and $S_k$ is proved.
:::

For $p = 0$, $q = 0$ and $n = 2$ the proof reads as follows. Let $f = f_1 \, d\bar z + f_2 \, d\bar w$. Before each transform we multiply by a cut-off function of the one variable in which we integrate. So the equations hold on a smaller product. Solve $\frac{\partial G}{\partial \bar w} = f_2$ by the transform in $w$. Then $f - \bar\partial G = h \, d\bar z$, and $h$ is holomorphic in $w$ because this form is closed. Solve $\frac{\partial v}{\partial \bar z} = h$ by the transform in $z$. It keeps $\frac{\partial v}{\partial \bar w} = 0$, so $u = G + v$.

## All of the polydisc

The solution of the lemma lives on a smaller set than $f$. On a polydisc nothing is lost.

::: corollary cor:hart-polydisc (The equation on a polydisc) {lean="none: not in Mathlib"}
Let $P = \{ z \in \mathbb{C}^n : \lvert z_j - a_j \rvert < r_j \text{ for all } j \}$ with $0 < r_j \le \infty$. In particular, $P = \mathbb{C}^n$ is allowed. Let $f$ be a smooth form of type $(p, q + 1)$ on $P$ with $q \ge 0$ and $\bar\partial f = 0$. Then there is a smooth form $u$ of type $(p, q)$ on $P$ with $\bar\partial u = f$.
:::

::: proof
Choose polydiscs $P_1, P_2, \ldots$ with center $a$ and finite radii such that $\overline{P_m} \subset P_{m+1}$ and the union of all $P_m$ is $P$.

By @thm:hart-dolbeault there is for each $m$ a smooth form $v_m$ near $\overline{P_m}$ with $\bar\partial v_m = f$. Multiply it by a cut-off function that is 1 on $P_m$ and has its support in the set where $v_m$ is given. So we may assume that $v_m$ is smooth on $P$ and $\bar\partial v_m = f$ on $P_m$. We build new forms $u_m$ with the same two properties that are close to each other. Start with $u_1 = v_1$ and $u_2 = v_2$. Let $m \ge 2$ and let $u_m$ be found. The form $v_{m+1} - u_m$ is $\bar\partial$-closed on $P_m$.

*The case $q \ge 1$.* By @thm:hart-dolbeault for $\overline{P_{m-1}} \subset P_m$ there is a smooth form $w$ of type $(p, q - 1)$ near $\overline{P_{m-1}}$ with $\bar\partial w = v_{m+1} - u_m$. With a cut-off function we get $w$ smooth on $P$, and the equation holds on $P_{m-1}$. Put $u_{m+1} = v_{m+1} - \bar\partial w$. Then $\bar\partial u_{m+1} = f$ on $P_{m+1}$ and $u_{m+1} = u_m$ on $P_{m-1}$. So on each $P_{m-1}$ the forms $u_m, u_{m+1}, \ldots$ are all equal. Let $u$ be this common form. It is smooth on $P$, and $\bar\partial u = f$.

*The case $q = 0$.* Now $v_{m+1} - u_m = \sum_J h_J \, dz_J$, and the $h_J$ are functions on $P$ that are holomorphic on $P_m$. By @thm:hsev-taylor the Taylor series of $h_J$ at $a$ converges uniformly on $\overline{P_{m-1}}$. So there are polynomials $p_J$ with $\lvert h_J - p_J \rvert \le 2^{-m}$ on $P_{m-1}$. Put $u_{m+1} = v_{m+1} - \sum_J p_J \, dz_J$. Polynomials are holomorphic, so $\bar\partial u_{m+1} = f$ on $P_{m+1}$, and the coefficients of $u_{m+1} - u_m$ are at most $2^{-m}$ on $P_{m-1}$. So the coefficients of $u_m$ converge uniformly on each $P_l$. Let $u$ be the limit.

Fix $l \ge 2$. For $m \ge l$ the coefficients of $u_m - u_l$ are holomorphic on $P_l$, since both forms solve $\bar\partial u = f$ there. They converge uniformly on $P_{l-1}$, so by @thm:hsev-weierstrass the coefficients of $u - u_l$ are holomorphic on $P_{l-1}$. So $u$ is smooth there, and $\bar\partial u = \bar\partial u_l = f$ on $P_{l-1}$. This holds for each $l$.
:::

The two cases are different. For $q \ge 1$ the difference of two solutions is itself of the form $\bar\partial w$, and we can remove it. For $q = 0$ it is holomorphic. It can only be made small, and for this one needs that a holomorphic function on $P_m$ is close to a function that is holomorphic on all of $P$. On other sets this can fail: on the annulus $1 < \lvert z \rvert < 2$ in the plane $\frac1z$ is not close to an entire function, by integration over a circle. Chapter 3 studies the sets where it holds.

Let $q \ge 1$. The $\bar\partial$-closed smooth forms of type $(p, q)$ on an open set, modulo the forms $\bar\partial u$ with $u$ smooth of type $(p, q - 1)$, are a vector space, a *Dolbeault group*. The corollary says that these spaces are 0 for a polydisc. Chapter 10 studies them for $p = 0$.

::: check chk:hart-dolbeault
1. Let $n = 1$. For which $p$ and $q$ can the form $f$ in @thm:hart-dolbeault be different from 0? Which formula solves the equation then?
2. Solve $\bar\partial u = \bar w \, d\bar z \wedge d\bar w$ on $\mathbb{C}^2$ with the steps of the proof.
3. In the proof of @cor:hart-polydisc, why can we not take the limit of the forms $v_m$?
:::
