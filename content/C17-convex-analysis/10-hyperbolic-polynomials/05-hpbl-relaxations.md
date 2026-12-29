---
title: Derivative cones
---

By @prop:hpbl-derivative, each polynomial $p^{(k)} = D_e^k p$ is hyperbolic in the direction $e$. The cones $\Lambda_+(p^{(k)}, e)$ are the **derivative cones** of $p$, and interlacing makes them larger. For $x_1 x_2 x_3$ the cones are $\mathbb{R}^3_+$, the cone of $e_2$ and the half-space of $e_1$. @fig:hpbl-elementary cuts them by the plane $x_1 + x_2 + x_3 = 1$.

::: proposition prop:hpbl-nested (Nested derivative cones) {lean="none: Mathlib has no hyperbolic polynomials"}
Let $p$ be hyperbolic in the direction $e$, of degree $m \ge 1$. Then
$$ \Lambda_+(p) \subseteq \Lambda_+(p') \subseteq \dots \subseteq \Lambda_+(p^{(m-1)}) = \{ x : \lambda_1(x) + \dots + \lambda_m(x) \ge 0 \} , $$
and the last set is a closed half-space. The same holds for the cones $\Lambda_{++}$, with a strict inequality at the end.
:::

::: proof
All cones are taken in the direction $e$. By @prop:hpbl-derivative the smallest eigenvalue of $x$ for $p'$ is at least $\lambda_m(x)$. So $\lambda_m(x) \ge 0$ implies that $x \in \Lambda_+(p')$, and the same with $> 0$. Repeat for $p', p'', \dots$. By @eq:hpbl-derivatives and @lem:hpbl-scaling,
$$ p^{(m-1)}(x - t e) = (m-1)! \, p(e) \Big( \sum_{i=1}^m \lambda_i(x) - m t \Big) , $$
so the only eigenvalue of $x$ for $p^{(m-1)}$ is the mean of the $\lambda_i(x)$. The function $\sum_i \lambda_i$ is linear and equals $m$ at $e$, so $\{ \sum_i \lambda_i \ge 0 \}$ is a closed half-space.
:::

The same two formulas show more: $p^{(k)}(x - t e) = k! \, p(e) \, E_{m-k}(\lambda(x) - t \mathbf{1})$. So *the eigenvalues of $x$ for $p^{(k)}$ are the eigenvalues of the point $\lambda(x) \in \mathbb{R}^m$ for $e_{m-k}$ in the direction $\mathbf{1}$.* The derivative cones of any $p$ are pulled back from those of $x_1 \cdots x_m$.

## Multiplicity

For $x \in \mathbb{R}^n$ let $\operatorname{mult}_p(x)$ be the number of $j$ with $\lambda_j(x) = 0$, that is, the multiplicity of $0$ as a root of $t \mapsto p(x - t e)$. For $x \in \Lambda_+$, $\operatorname{mult}_p(x) = 0$ exactly when $x \in \Lambda_{++}$.

::: lemma lem:hpbl-multiplicity (Multiplicity drops by one) {lean="none: Mathlib has no hyperbolic polynomials"}
Let $p$ be hyperbolic in the direction $e$, of degree $m \ge 1$, let $x \in \Lambda_+(p)$ and $r = \operatorname{mult}_p(x)$. Then for $0 \le k \le m - 1$, $x \in \Lambda_+(p^{(k)})$ and $\operatorname{mult}_{p^{(k)}}(x) = \max(r - k, 0)$.
:::

::: proof
It is enough to prove the case $k = 1$ and repeat it, since $x \in \Lambda_+(p')$ by @prop:hpbl-nested. Let $f(t) = p(x - t e)$. All roots of $f$ are $\ge 0$. If $r \ge 1$, then $0$ is the smallest root of $f$, and by the proof of @prop:hpbl-derivative it is a root of $f'$ of multiplicity exactly $r - 1$. If $r = 0$, all roots of $f$ are $> 0$, and by interlacing so are all roots of $f'$. As $p'(x - t e) = -f'(t)$, this is the claim.
:::

For $\mathbb{R}^3_+$, the point $x = (1, 0, 0)$ has multiplicity $2$. So it lies on the boundary of the cones of $e_3$ and of $e_2$, and inside the half-space of $e_1$. Indeed its eigenvalues are $\frac23, 0$ for $e_2$ and $\frac13$ for $e_1$, as computed in @sec:hpbl-definition. The point $(1, 1, 0)$ has multiplicity $1$, and it is inside the cone of $e_2$: $e_2(x - t \mathbf{1}) = 3 t^2 - 4 t + 1$, with the roots $1$ and $\frac13$.

## All faces are exposed

Faces and exposed faces are as in Chapter 8. A face of $\Lambda_+$ is a convex set $F \subseteq \Lambda_+$ such that, when a point of an open segment between $y, z \in \Lambda_+$ lies in $F$, both $y$ and $z$ lie in $F$. It is exposed if $F = \Lambda_+ \cap \{ x : \langle a, x \rangle = \beta \}$ for some $a$ and $\beta$ with $\langle a, x \rangle \le \beta$ on $\Lambda_+$. A nonempty face $F$ of a convex cone $K$ is a cone: for $z \in F$ and $s > 0$, $s \ne 1$,
$$ z = \frac{1}{1 + s} (s z) + \frac{s}{1 + s} \Big( \frac{z}{s} \Big) , $$
with both points in $K$, so $s z \in F$; and $z = \frac12 \cdot 0 + \frac12 (2 z)$ gives $0 \in F$.

::: theorem thm:hpbl-exposed (Faces of hyperbolicity cones) {lean="none: Mathlib has no hyperbolic polynomials"}
Let $p$ be hyperbolic in the direction $e$, of degree $m \ge 1$. Then every face of $\Lambda = \Lambda_+(p, e)$ is exposed [@renegar2006].
:::

::: proof
The faces $\emptyset$ and $\Lambda$ are exposed, with $a = 0$ and $\beta = 1$ or $\beta = 0$. If a face $F$ contains a point $x \in \Lambda_{++}$, then $F = \Lambda$: for $y \in \Lambda$ and a small $\varepsilon > 0$ the point $w = x - \varepsilon (y - x)$ lies in $\Lambda$, and $x$ lies in the open segment between $w$ and $y$.

So let $F \ne \emptyset$ be a face with $F \cap \Lambda_{++} = \emptyset$. Every point of $F$ has multiplicity $\ge 1$. Choose $\bar x \in F$ of the smallest multiplicity $r$, and let $q = p^{(r-1)}$, of degree $m - r + 1 \ge 1$. All cones and eigenvalues of $q$ are taken in the direction $e$. By @lem:hpbl-multiplicity, $\operatorname{mult}_q(\bar x) = 1$, so $q(\bar x) = 0$, and $\operatorname{mult}_q(z) \ge 1$ for every $z \in \Lambda$ with $\operatorname{mult}_p(z) \ge r$. Let $g = \nabla q(\bar x)$.

*The face $G$.* By Euler's identity (@prop:euler-homogeneous), $\langle g, \bar x \rangle = (m - r + 1) \, q(\bar x) = 0$. Let $y \in \Lambda$. Then $y \in \Lambda_+(q)$ by @prop:hpbl-nested, so $\bar x + s y \in \Lambda_+(q)$ for $s \ge 0$, and $q(\bar x + s y) \ge 0$ by @thm:hpbl-root-concave. As $q(\bar x) = 0$, the derivative at $s = 0$ is $\langle g, y \rangle \ge 0$. So $G = \Lambda \cap \{ x : \langle -g, x \rangle = 0 \}$ is an exposed face, and $\bar x \in G$.

*$F \subseteq G$.* Let $y \in F$. The segment $[\bar x, y]$ lies in $F$, so its points have multiplicity $\ge r$ for $p$, and $q$ vanishes on it. The derivative of $q(\bar x + s (y - \bar x))$ at $s = 0$ is $\langle g, y - \bar x \rangle = 0$, so $\langle g, y \rangle = 0$.

*$G \subseteq F$.* Let $y \in G$, and let $h(s)$ be the smallest eigenvalue of $\bar x + s y$ for $q$. By @thm:hpbl-garding, part 4, for $q$, $h$ is concave, and $h(0) = 0$. Suppose $h(s_0) > 0$ for some $s_0 > 0$. Then $h(s) \ge c s$ on $[0, s_0]$, with $c = h(s_0)/s_0$. The other eigenvalues of $\bar x$ for $q$ are positive, so by continuity they are at least some $\delta > 0$ for small $s \ge 0$. By @eq:hpbl-factor for $q$, $q(\bar x + s y) \ge q(e) \, c s \, \delta^{m-r}$ for small $s > 0$. But $q(\bar x + s y) = q(\bar x) + s \langle g, y \rangle + O(s^2) = O(s^2)$, a contradiction. So $h(s) \le 0$ for $s \ge 0$. Also $\bar x + s y \in \Lambda$, so $h(s) = 0$, $\operatorname{mult}_q(\bar x + s y) \ge 1$, and by @lem:hpbl-multiplicity, $\operatorname{mult}_p(\bar x + s y) \ge r$ for all $s \ge 0$.

So $t^r$ divides $p(\bar x + s y - t e)$ for $s \ge 0$: the coefficients of $1, t, \dots, t^{r-1}$ vanish. They are polynomials in $s$, so they vanish for all real $s$. Hence $\bar x - \varepsilon y$ has at least $r$ zero eigenvalues for every $\varepsilon$. If $r = m$, all its eigenvalues are $0$. If $r < m$, then $\lambda_{m-r}(\bar x) > 0$, and by continuity $\lambda_{m-r}(\bar x - \varepsilon y) > 0$ for small $\varepsilon > 0$; so the $r$ zero eigenvalues are the last $r$. In both cases $\bar x - \varepsilon y \in \Lambda$. Now
$$ \bar x = \tfrac12 \cdot 2 (\bar x - \varepsilon y) + \tfrac12 \cdot 2 \varepsilon y , $$
with both points in $\Lambda$. If the two points are equal, then $2 \varepsilon y = \bar x \in F$. Otherwise $\bar x$ lies in the open segment between them, so $2 \varepsilon y \in F$. Since $F$ is a cone, $y \in F$.
:::

For spectrahedra the same fact is proved in @sec:cprg-spectrahedra. Spectrahedral cones are hyperbolicity cones (@sec:hpbl-lax), so for cones the theorem contains that case.

::: check chk:hpbl-relaxations
(a) Find the eigenvalues of $(2, 1, 0)$ for $e_2$ in the direction $\mathbf{1}$. Is the point inside the cone? (b) For $p = x_1 x_2 x_3 x_4$ and $x = (1, 1, 0, 0)$, for which $k$ is $x$ inside $\Lambda_{++}(p^{(k)})$?
:::
