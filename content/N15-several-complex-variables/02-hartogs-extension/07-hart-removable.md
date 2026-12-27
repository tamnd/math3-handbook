---
title: Removable sets
---

The zero set of a holomorphic function is a hole that reaches the boundary. The function $\frac1z$ shows that such a set cannot always be removed. But a bounded function extends over it, as in one variable.

## Zero sets

::: theorem thm:hart-riemann (Riemann's theorem on removable singularities) {lean="none: Mathlib has only the case of one variable"}
Let $n \ge 1$, let $\Omega \subseteq \mathbb{C}^n$ be a domain, let $g \in \mathcal{O}(\Omega)$ be not 0 everywhere, and $Z = \{ z \in \Omega : g(z) = 0 \}$. Let $f \in \mathcal{O}(\Omega \setminus Z)$, and suppose that each point of $Z$ has a neighborhood $W \subseteq \Omega$ such that $f$ is bounded on $W \setminus Z$. Then $f$ has exactly one extension in $\mathcal{O}(\Omega)$.
:::

The set $Z$ may be empty, and then there is nothing to do.

::: proof
By @thm:hsev-identity $Z$ contains no open set except the empty one. So $\Omega \setminus Z$ is dense in $\Omega$, and there is at most one continuous extension. This is true for each open part of $\Omega$ too. So it is enough to extend $f$ to a neighborhood of each $a \in Z$: where two of these neighborhoods meet, the extensions agree.

*The coordinates.* Let $a \in Z$. In a ball around $a$ in $\Omega$ there is a point $b$ with $g(b) \ne 0$. Choose affine coordinates with $a = 0$ such that $b$ lies on the last axis, and write $z = (z', w)$. Then $g(0, w)$ is a holomorphic function of $w$ near 0 that is not 0 everywhere. By @prop:cif-zeros-isolated there is $c > 0$ with
$$ g(0, w) \ne 0 \qquad \text{for } 0 < \lvert w \rvert \le c . $$

*The circle.* The function $g$ is continuous and has no zero on the compact set $z' = 0$, $\lvert w \rvert = c$. So there is $\delta > 0$ with $g(z', w) \ne 0$ for $\lvert z' \rvert < \delta$ and $\lvert w \rvert = c$. We take $c$ and $\delta$ so small that the set $\lvert z' \rvert < \delta$, $\lvert w \rvert \le c$ lies in a neighborhood $W$ of $a$ on which $f$ is bounded outside $Z$. @fig:hart-riemann shows this set. Put
$$ F(z', w) = \frac{1}{2\pi i} \int_{\lvert \zeta \rvert = c} \frac{f(z', \zeta)}{\zeta - w} \, d\zeta \qquad \text{for } \lvert z' \rvert < \delta , \ \lvert w \rvert < c . $$
As in the proof of @thm:hart-figure, $F$ is holomorphic. For $n = 1$ there is no $z'$, and $F$ depends on $w$ only.

*The values.* Fix $z'$ with $\lvert z' \rvert < \delta$. The function $g(z', \cdot)$ is holomorphic near the closed disc $\lvert w \rvert \le c$ and has no zero on the circle. So it has only finitely many zeros in the disc. Outside them $f(z', \cdot)$ is holomorphic and bounded. By Riemann's theorem for one variable, @thm:laur-riemann-removable, it extends to a holomorphic function $h$ near the closed disc. Cauchy's formula gives $F(z', w) = h(w)$. So $F = f$ at all points outside $Z$.
:::

::: figure fig:hart-riemann {fig=n15-hart-riemann width=0.7}
The neighborhood of the point $a$ in the proof, drawn with real coordinates. The curve is the zero set $Z$. For each $z'$ near 0 the circle $\lvert w \rvert = c$, here two points, does not meet $Z$. The function may be bad on $Z$ inside, but the integral uses only its values on the circle.
:::

::: corollary cor:hart-connected (Zero sets do not separate) {lean="none: not in Mathlib"}
Let $n \ge 1$, let $\Omega \subseteq \mathbb{C}^n$ be a domain and let $g \in \mathcal{O}(\Omega)$ be not 0 everywhere, with zero set $Z$. Then $\Omega \setminus Z$ is connected, so it is a domain.
:::

::: proof
Let $\Omega \setminus Z = A \cup B$ with disjoint open sets $A$ and $B$. Let $f = 1$ on $A$ and $f = 0$ on $B$. This function is holomorphic and bounded on $\Omega \setminus Z$, so by @thm:hart-riemann it has an extension $F \in \mathcal{O}(\Omega)$. The function $F(F - 1)$ is 0 on the dense set $\Omega \setminus Z$, and so on $\Omega$. So the continuous function $F$ takes only the values 0 and 1 on the connected set $\Omega$. It is constant, and $A$ or $B$ is empty.
:::

A real line cuts the plane into two parts. The zero set of a holomorphic function has two real dimensions less than the space, and there is a way around it.

::: example ex:hart-bounds (How much growth is allowed)
Let $f$ be holomorphic on $\Delta^2$ without the line $z = 0$. If $f$ is bounded, it extends. If $\lvert z f \rvert$ is bounded, then $zf$ extends to a function $h$, and $f = \frac hz$ with $h \in \mathcal{O}(\Delta^2)$. So $f$ extends exactly if $h(0, w) = 0$ for all $w$. This happens if $\lvert f \rvert \le \lvert z \rvert^{-1/2}$, see @exr:hart-root-bound. The bound $\lvert f \rvert \le \lvert z \rvert^{-1}$ is not enough: $\frac1z$ satisfies it.
:::

## Two equations

A set with two equations is smaller, and no bound is needed.

::: proposition prop:hart-codim2 (Sets of codimension two) {lean="none: not in Mathlib"}
Let $n \ge 2$ and let $\Omega \subseteq \mathbb{C}^n$ be open.

1. Let $E = \{ z \in \Omega : z_1 = z_2 = 0 \}$. Each $f \in \mathcal{O}(\Omega \setminus E)$ has exactly one extension in $\mathcal{O}(\Omega)$.
2. Let $M \subset \Omega$ be closed in $\Omega$ and a complex submanifold of dimension at most $n - 2$. Each $f \in \mathcal{O}(\Omega \setminus M)$ has exactly one extension in $\mathcal{O}(\Omega)$.
:::

::: proof
The sets $\Omega \setminus E$ and $\Omega \setminus M$ are dense in $\Omega$. As in the proof of @thm:hart-riemann it is enough to extend $f$ near each point $a$ of the removed set.

*Part 1.* Let $a \in E$ and $P(a, (\delta, \ldots, \delta)) \subseteq \Omega$. Use $w = z_2$ as the special variable and $z' = (z_1, z_3, \ldots, z_n)$ as the others. Let $D$ be the polydisc of all $z'$ with $\lvert z_1 \rvert < \delta$ and $\lvert z_j - a_j \rvert < \delta$ for $j \ge 3$, and let $D_0$ be the part of $D$ with $z_1 \ne 0$. The set $H$ of @thm:hart-figure with $b = 0$ and $R = \delta$ consists of the points with $z_1 \ne 0$ or $w \ne 0$. This is the polydisc without $E$. So $f$ extends to the polydisc.

*Part 2.* By @def:hsev-submanifold there are holomorphic coordinates near $a \in M$ in which $M$ is given by $\zeta_{k+1} = \cdots = \zeta_n = 0$ with $k \le n - 2$. After a new numbering $M$ lies in the set $\zeta_1 = \zeta_2 = 0$. By part 1 the restriction of $f$ to the complement of this larger set extends to a neighborhood of $a$. The extension agrees with $f$ on a dense set, and both are continuous outside $M$. So they agree outside $M$.
:::

A point is the case $k = 0$, so this contains part 2 of @cor:hart-isolated. For one equation the proposition is false, by $\frac1z$.

::: check chk:hart-removable
1. Is $\{ (z, w) \in B_2 : z w \ne 0 \}$ connected?
2. Let $f$ be continuous on $\Omega$ and holomorphic outside $\{ g = 0 \}$, where $g$ is as in @thm:hart-riemann. Is $f$ holomorphic on $\Omega$?
3. The set of all $(z, w)$ with real $z$ has real dimension 3 in $\mathbb{C}^2$. Give a bounded holomorphic function on the complement that does not extend. Which step of the proof of @thm:hart-riemann fails?
:::
