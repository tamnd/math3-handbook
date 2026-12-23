---
title: Measures on quotients
---

Rotations move the sphere $S^2$, and motions move the lines of the plane. Both are spaces $G/H$. When does $G/H$ have a measure that $G$ preserves, and how does it fit with $\mu_G$ and $\mu_H$?

Let $H$ be a closed subgroup of $G$ and $\pi \colon G \to G/H$ the map to the [[coset|cosets]]. By @thm:gsub-quotient $G/H$ is a manifold. A Radon measure $\lambda$ on $G/H$ is $G$-invariant if $\lambda(gA) = \lambda(A)$ for all $g \in G$ and all Borel sets $A$. Let $C_c(M)$ be the space of the continuous real functions with compact support on $M$.

## Integrals over the cosets

For $f \in C_c(G)$ we integrate over the coset $gH$:
$$ f^H(gH) = \int_H f(gh) \, d\mu_H(h) . $$ {#eq:lhaa-fiber}
Another element $gh'$ of the coset gives the same value, because $\mu_H$ is left-invariant.

::: lemma lem:lhaa-fiber (Integrals over cosets) {lean="none: the proof is long and is left to a later pass"}
The map $f \mapsto f^H$ is a linear map from $C_c(G)$ onto $C_c(G/H)$. Each $F \ge 0$ in $C_c(G/H)$ is $f^H$ for some $f \ge 0$.
:::

::: proof
Let $S$ be the support of $f$. If $g$ stays in a compact set $C$, then $f(gh) \ne 0$ only for $h$ in the compact set $C^{-1}S \cap H$. On $C$ the function $f(gh)$ is continuous in $g$, uniformly for $h$ in this compact set. So $g \mapsto f^H(gH)$ is continuous on $G$, and hence $f^H$ is continuous on $G/H$. Its support is in $\pi(S)$.

Let $F \in C_c(G/H)$ with the support $L$. The images under $\pi$ of the open sets of $G$ with compact closure cover $L$, and finitely many of them are enough. So there is a compact set $C \subseteq G$ with $\pi(C) \supseteq L$. By @thm:rmk-urysohn-lch there is a function $u \ge 0$ in $C_c(G)$ with $u = 1$ on $C$. Then $u^H > 0$ on $L$. Let $f(g) = u(g)F(gH)/u^H(gH)$ where $u^H(gH) > 0$, and $f(g) = 0$ elsewhere. This is continuous, because the open sets $\{u^H \circ \pi > 0\}$ and $G \setminus \pi^{-1}(L)$ cover $G$. Its support is in the support of $u$. The factor $F/u^H$ is constant on cosets, so $f^H = Fu^H/u^H = F$. If $F \ge 0$, then $f \ge 0$.
:::

## The theorem

::: theorem thm:lhaa-quotient-measure (Invariant measures on quotients) {lean="none: the proof is long and is left to a later pass"}
Let $H$ be a closed subgroup of a Lie group $G$. A $G$-invariant Radon measure $\lambda \ne 0$ on $G/H$ exists if and only if
$$ \Delta_G(h) = \Delta_H(h) \qquad \text{for all } h \in H . $$ {#eq:lhaa-quotient-condition}
It is then unique up to a positive factor. With a suitable factor, for all $f \in C_c(G)$ and all Borel functions $f \ge 0$ on $G$,
$$ \int_G f \, d\mu_G = \int_{G/H} \Big( \int_H f(gh) \, d\mu_H(h) \Big) d\lambda(gH) . $$ {#eq:lhaa-weil}
:::

@eq:lhaa-weil is **Weil's integration formula**: we integrate first over the fibers $gH$ and then over $G/H$ (@fig:lhaa-fibres).

::: proof
*The condition is necessary.* Let $\lambda \ne 0$ be invariant. The functional $\Lambda(f) = \int f^H \, d\lambda$ on $C_c(G)$ is positive. It is not $0$ by @lem:lhaa-fiber. It does not change if $f$ is moved by a left translation. By @thm:rmk-riesz it is the integral of a Radon measure, which is a left Haar measure. So we can multiply $\lambda$ by a positive factor such that $\Lambda(f) = \int f \, d\mu_G$. This is @eq:lhaa-weil for $f \in C_c(G)$. It gives the value of $\int F \, d\lambda$ for all $F \in C_c(G/H)$, since $F = f^H$ for some $f$. So $\lambda$ is unique up to a factor.

Fix $k \in H$ and $f \in C_c(G)$ with $\int f \, d\mu_G \ne 0$, and let $f_1(g) = f(gk^{-1})$. By @eq:lhaa-right-translate in $G$ and in $H$ we have $\int f_1 \, d\mu_G = \Delta_G(k)\int f \, d\mu_G$ and $f_1^H = \Delta_H(k)f^H$. Now @eq:lhaa-weil for $f$ and $f_1$ gives $\Delta_G(k) = \Delta_H(k)$.

*The condition is sufficient.* We want to define $\int f^H \, d\lambda$ as $\int f \, d\mu_G$. For this we must show that $f^H = 0$ implies $\int f \, d\mu_G = 0$. Let $f^H = 0$ and $\varphi \in C_c(G)$. The function $\varphi(g)f(gh)$ on $G \times H$ is continuous with compact support, and the two measures are σ-finite. So we can exchange the integrals (@thm:fub-fubini):
$$ 0 = \int_G \varphi(g)f^H(gH) \, dg = \int_H\!\int_G \varphi(g)f(gh) \, dg \, dh = \int_H \Delta_G(h)^{-1} \int_G \varphi(gh^{-1})f(g) \, dg \, dh . $$
The last step is @eq:lhaa-right-translate. We exchange again. By the condition we can write $\Delta_H$ for $\Delta_G$, and $\int_H \varphi(gh^{-1})\Delta_H(h)^{-1} \, dh = \varphi^H(gH)$ by @eq:lhaa-inversion for $H$. So $0 = \int_G f(g)\varphi^H(gH) \, dg$ for all $\varphi$. By @thm:rmk-urysohn-lch and @lem:lhaa-fiber there is a $\varphi$ with $\varphi^H = 1$ on the compact set $\pi(\operatorname{supp} f)$. Hence $\int f \, d\mu_G = 0$.

So $f^H \mapsto \int f \, d\mu_G$ is a linear functional on $C_c(G/H)$. It is positive by @lem:lhaa-fiber, and $G$ preserves it. The measure $\lambda$ of @thm:rmk-riesz is invariant by the uniqueness there, and @eq:lhaa-weil holds for $f \in C_c(G)$.

*Borel functions.* Let $A \subseteq G$ be a Borel set. By @thm:fub-tonelli on $G \times H$ the function $g \mapsto \int_H 1_A(gh) \, dh$ is Borel. It is constant on cosets, and $\pi$ has smooth local sections by @thm:gsub-bundle, so it is a Borel function on $G/H$. Hence the right side of @eq:lhaa-weil with $f = 1_A$ is a measure in $A$. For compact $A$ it is finite, since $1_A \le f$ for some $f \in C_c(G)$. So it is a Radon measure (@thm:rmk-regular) with the same integrals on $C_c(G)$ as $\mu_G$, and it is $\mu_G$. This gives the formula for sums of indicator functions with factors $\ge 0$, and by monotone limits for all Borel $f \ge 0$.
:::

::: figure fig:lhaa-fibres {fig=g12-lhaa-fibres width=1.0}
Weil's formula for the maps $ax + b$ and the subgroup $H$ of the translations $x \mapsto x + b$. (a) The level curves of a function $f$ on $G$ with compact support. The horizontal lines are fibers $gH$. (b) Its integral $f^H$ over the fibers, a function of $a$. The integral of $f^H$ by $da/a$ is the integral of $f$ by $da \, db/a^2$.
:::

The condition holds if $H$ is compact, because then both sides are $1$ on $H$. It holds if $G$ and $H$ are unimodular.

::: example ex:lhaa-quotients (Two quotients of matrix groups)
**A sphere.** $O(n)$ acts on $S^{n-1} = O(n)/O(n - 1)$, and the surface measure $\sigma$ is invariant. So it is the only invariant measure up to a factor. @eq:lhaa-weil for $f = F \circ \pi$ is $\int_{O(n)} F(g\mathbf{e}_1) \, dg = \int F \, d\lambda$. So if $g$ is random in $O(n)$ with the law $\mu_{O(n)}$, its first column $g\mathbf{e}_1$ is a uniform point on the sphere.

**A line without a measure.** $SL(2, \mathbb{R})$ acts on the projective line, the set of the lines through $0$ in $\mathbb{R}^2$. The stabilizer $H$ of $\mathbb{R}\mathbf{e}_1$ consists of the matrices $h = \begin{pmatrix} a & b \\ 0 & 1/a \end{pmatrix}$ with $a \ne 0$. On $\mathfrak{h}$ with the basis $\begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$, $\begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ the map $\operatorname{Ad}(h)$ has the determinant $a^2$. So $\Delta_H(h) = a^{-2}$, but $\Delta_G = 1$ by @prop:lhaa-unimodular. There is no invariant Radon measure except $0$ on the projective line.
:::

::: example ex:lhaa-lines (Random lines)
Let $M$ be the group of the motions $x \mapsto Ax + v$ of the plane with $A \in SO(2)$. A line is given by a unit normal $(\cos\varphi, \sin\varphi)$ with $0 \le \varphi < \pi$ and a number $p \in \mathbb{R}$:
$$ \ell(p, \varphi) = \{ (x_1, x_2) : x_1\cos\varphi + x_2\sin\varphi = p \} . $$ {#eq:lhaa-line}
The group $M$ acts transitively on the set of the lines. The measure $dp \, d\varphi$ is invariant. A turn about $0$ by $\alpha$ adds $\alpha$ to $\varphi$. If $\varphi$ then leaves $[0, \pi)$, we replace $(p, \varphi)$ by $(-p, \varphi - \pi)$, and this preserves the measure. A translation by $v$ adds $v_1\cos\varphi + v_2\sin\varphi$ to $p$ and does not change $\varphi$. So it preserves the measure on each line $\varphi = \text{const}$.

The lines that meet a disk of radius $r$ about $0$ are those with $|p| \le r$. They have the measure $2r \cdot \pi$, which is the length of the circle. For a convex set with a smooth boundary curve the measure of the lines that meet it is the length of the curve, by @exr:lhaa-crofton. So a line that is random among the lines that meet the disk also meets a convex set $B$ in the disk with the probability $L(\partial B)/(2\pi r)$ (@fig:lhaa-lines).
:::

::: figure fig:lhaa-lines {fig=g12-lhaa-lines width=0.6}
Sixty random lines that meet the disk of radius $1$. The angle $\varphi$ is uniform on $[0, \pi)$ and $p$ is uniform on $[-1, 1]$. The ellipse has the half-axes $0.7$ and $0.4$ and the length $3.52$. So a line meets it with the probability $3.52/(2\pi) \approx 0.560$. Here $36$ of the $60$ lines meet it.
:::

::: check chk:lhaa-quotients
1. Let $G = \mathbb{R}^2$ and $H = \mathbb{Z}^2$. What is $\lambda$ on the torus $G/H$, and what does @eq:lhaa-weil say?
2. Let $H$ be a closed normal subgroup of $G$. Show that $G/H$ has an invariant measure, so $\Delta_G = \Delta_H$ on $H$.
3. Choose two uniform and independent points on the circle of radius $r$ and join them by a line. Is this the law of @ex:lhaa-lines?
:::
