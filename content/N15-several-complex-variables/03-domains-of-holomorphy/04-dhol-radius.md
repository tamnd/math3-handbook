---
title: Extension from the hull
---

At a point $a$ of the hull each derivative of each function is bounded by its values on $K$. Cauchy's estimates bound these values. The result is a Taylor series at $a$ that converges on a polydisc whose size depends on $K$ and not on $a$.

## The size of a polydisc in the domain

Fix radii $r = (r_1, \ldots, r_n)$ with all $r_j > 0$. For $t > 0$ let $tr = (t r_1, \ldots, t r_n)$, and let $P(z, \infty r) = \mathbb{C}^n$. For an open set $\Omega$ and $z \in \Omega$ let
$$ \delta_r(z) = \sup \{ t > 0 : P(z, tr) \subseteq \Omega \} , \qquad \delta_r(M) = \inf_{z \in M} \delta_r(z) \quad (M \subseteq \Omega) . $$ {#eq:dhol-delta}
For $\Omega = \mathbb{C}^n$ we have $\delta_r = \infty$, and we put $\delta_r(\emptyset) = \infty$. With the norm $\lVert z \rVert_r = \max_j \frac{\lvert z_j \rvert}{r_j}$ the polydisc $P(z, tr)$ is the ball $\lVert \zeta - z \rVert_r < t$. So for $\Omega \ne \mathbb{C}^n$ the number $\delta_r(z)$ is the distance from $z$ to the complement of $\Omega$ in this norm. It follows that $P(z, \delta_r(z) r) \subseteq \Omega$, and that
$$ \lvert \delta_r(z) - \delta_r(w) \rvert \le \lVert z - w \rVert_r . $$
So $\delta_r$ is continuous and positive on $\Omega$, and $\delta_r(K) > 0$ for each compact $K \subset \Omega$.

## All functions extend together

::: lemma lem:dhol-radius (Taylor series at a point of the hull) {lean="none: not in Mathlib"}
Let $\Omega \subseteq \mathbb{C}^n$ be open and $K \subset \Omega$ compact. Let $h \in \mathcal{O}(\Omega)$ satisfy $\lvert h \rvert \le \delta_r$ on $K$, and let $a \in \hat K_\Omega$ with $h(a) \ne 0$. Then for each $f \in \mathcal{O}(\Omega)$ the Taylor series of $f$ at $a$ converges normally on each compact subset of the polydisc $P(a, \lvert h(a) \rvert r)$.
:::

For a constant function $h$ this says: if $0 < t < \infty$ and $t \le \delta_r(K)$, then the Taylor series at each point $a$ of the hull converges on $P(a, tr)$. @fig:dhol-radius shows this case. With a function $h$ the lemma is stronger, and the proof is the same. It then compares $\delta_r$ on the hull with the modulus of any holomorphic function, and not only with constants.

::: figure fig:dhol-radius {fig=n15-dhol-radius width=0.95 panels=2}
The Hartogs figure with $a = 0.4$ and $b = 0.6$, in the plane of $\lvert z \rvert$ and $\lvert w \rvert$. The compact set $K$ is the circle $z = 0.7$, $\lvert w \rvert = 0.8$. Left: around each point of $K$ there is a bidisc of radius 0.2 in $H$. Right: a point of the hull with $\lvert w \rvert = 0.65$, close to the boundary. All Taylor series at this point converge on the bidisc of the same radius 0.2, which leaves $H$.
:::

::: proof
Fix $f \in \mathcal{O}(\Omega)$ and a number $q$ with $0 < q < 1$. The set
$$ S = \{ \zeta : \text{there is } z \in K \text{ with } \lvert \zeta_j - z_j \rvert \le q \lvert h(z) \rvert r_j \text{ for all } j \} $$ {#eq:dhol-enlarged}
is the image of $K \times \overline{\Delta}^n$ under the continuous map $(z, \omega) \mapsto (z_j + q \lvert h(z) \rvert r_j \omega_j)_j$. So it is compact. It lies in $\Omega$, because $q \lvert h(z) \rvert < \delta_r(z)$ for $z \in K$. Let $M = \max_S \lvert f \rvert$.

Let $\nu$ be a multi-index and let $z \in K$. If $h(z) \ne 0$, then $\lvert f \rvert \le M$ on $P(z, q \lvert h(z) \rvert r)$, and @prop:hsev-estimates gives
$$ \bigl\lvert h(z)^{\lvert \nu \rvert} \, \partial^\nu f(z) \bigr\rvert \le \frac{\nu! \, M}{q^{\lvert \nu \rvert} r^\nu} . $$ {#eq:dhol-transfer}
If $h(z) = 0$, then the left side is 0 for $\nu \ne 0$, and it is $\lvert f(z) \rvert \le M$ for $\nu = 0$. So @eq:dhol-transfer is true for all $z \in K$.

The function $h^{\lvert \nu \rvert} \partial^\nu f$ is holomorphic on $\Omega$. By the definition of the hull the bound @eq:dhol-transfer holds at $z = a$ too. This is the step where the hull is used.

Now let $\zeta \in P(a, q^2 \lvert h(a) \rvert r)$. The term of the Taylor series with the index $\nu$ satisfies
$$ \Bigl\lvert \frac{\partial^\nu f(a)}{\nu!} (\zeta - a)^\nu \Bigr\rvert \le \frac{M}{q^{\lvert \nu \rvert} \lvert h(a) \rvert^{\lvert \nu \rvert} r^\nu} \cdot q^{2 \lvert \nu \rvert} \lvert h(a) \rvert^{\lvert \nu \rvert} r^\nu = M q^{\lvert \nu \rvert} . $$
The sum of the right sides is $\frac{M}{(1 - q)^n}$ by @eq:hsev-geometric. So the series converges normally on $P(a, q^2 \lvert h(a) \rvert r)$. Each compact subset of $P(a, \lvert h(a) \rvert r)$ lies in such a polydisc, if $q$ is close to 1.
:::

The set $S$ depends on $q$, and the bound $M$ depends on $q$ and $f$. The polydisc does not depend on $f$. This is the reason why all functions extend together.

::: corollary cor:dhol-radius (Distance of the hull to the boundary) {lean="none: not in Mathlib"}
Let $\Omega \subseteq \mathbb{C}^n$ be a domain of holomorphy and $K \subset \Omega$ compact.

1. If $h \in \mathcal{O}(\Omega)$ and $\lvert h \rvert \le \delta_r$ on $K$, then $\lvert h \rvert \le \delta_r$ on $\hat K_\Omega$.
2. We have $\delta_r(\hat K_\Omega) = \delta_r(K)$.
:::

::: proof
*Part 1.* Let $a \in \hat K_\Omega$ and suppose that $\lvert h(a) \rvert > \delta_r(a)$. Then $\delta_r(a)$ is finite. Let $V = P(a, \lvert h(a) \rvert r)$ and $W = P(a, \delta_r(a) r) \subseteq \Omega$. By the definition of $\delta_r(a)$ the polydisc $V$ is not a subset of $\Omega$. Let $f \in \mathcal{O}(\Omega)$. By @lem:dhol-radius and @thm:hsev-weierstrass the sum $g$ of its Taylor series at $a$ is holomorphic on $V$. By @thm:hsev-taylor $g = f$ on $W$. So $\Omega$ is not a domain of holomorphy, a contradiction.

*Part 2.* For $K = \emptyset$ and for $\Omega = \mathbb{C}^n$ both sides are $\infty$. In the other cases $t = \delta_r(K)$ is finite. Part 1 for the constant $h = t$ gives $\delta_r(\hat K_\Omega) \ge t$. The other inequality is true since $K \subseteq \hat K_\Omega$.
:::

::: remark rem:dhol-coordinates (Other coordinates)
Let $A \colon \mathbb{C}^n \to \mathbb{C}^n$ be linear and bijective. Then $\Omega$ is a domain of holomorphy exactly if $A(\Omega)$ is, and the hull of $A(K)$ in $A(\Omega)$ is $A(\hat K_\Omega)$. To see this, compose all functions with $A$ or $A^{-1}$. So the corollary holds as well for polydiscs in other coordinates, for example after a unitary map. The polydiscs then have other directions, and one can make them long in one direction and thin in all others.
:::

The Hartogs figure with $a = 0.4$ and $b = 0.6$ does not satisfy the corollary. For $r = (1, 1)$ the circle $K$ in @fig:dhol-radius has $\delta_r(K) = 0.2$. The hull contains points with $\lvert w \rvert$ arbitrarily close to 0.6, so $\delta_r(\hat K_H) = 0$. In this way one hull proves that $H$ is not a domain of holomorphy.

::: check chk:dhol-radius
1. Let $\Omega = \Delta^2$ and $r = (1, 2)$. What is $\delta_r(0, 0)$, and what is $\delta_r(0, \frac12)$?
2. Where does the proof of @lem:dhol-radius use that $h$ is holomorphic? Does the proof work for each continuous $h$?
3. Let $\Omega$ be a domain of holomorphy and $K \subset \Omega$ compact with $\delta_r(K) = 1$ for $r = (1, \ldots, 1)$. Can $\hat K_\Omega$ have a point whose distance to the boundary is $\frac12$ in the norm $\max_j \lvert z_j \rvert$?
:::
