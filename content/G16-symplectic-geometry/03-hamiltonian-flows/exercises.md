---
title: Exercises
---

::: exercise exr:hflw-three-fields {level=1}
Which of the fields $(1 + \cos 2\pi y)\,\partial_x$, $\sin(2\pi x)\,\partial_y$ and $\sin(2\pi y)\,\partial_y$ on $T^2$ are symplectic, and which are Hamiltonian? Find the functions and the classes.
:::

::: exercise exr:hflw-linear-bracket {level=1}
For $a \in \mathbb{R}^{2n}$ let $f_a(z) = a \cdot z$. Show that $\{f_a, f_b\} = \omega_0(a, b)$. Show that the functions $f_a + c$ with $c \in \mathbb{R}$ form a Lie algebra. Which of its elements have the bracket $0$ with all the others?
:::

::: exercise exr:hflw-rotation-center {level=1}
Find a function on $\mathbb{R}^2$ whose flow at the time $1$ is the counterclockwise rotation by the angle $\alpha$ around the point $c$.
:::

::: exercise exr:hflw-sphere-linear {level=1}
On $S^2$ with its area form let $F(u) = n \cdot u$ and $G(u) = m \cdot u$. Find $X_F$ and $\{F, G\}$.
:::

::: exercise exr:hflw-normalization {level=2}
1. Show that two functions $H_t$ and $K_t$ have the same flow exactly if $H_t - K_t$ is locally constant for each $t$.
2. Let $M$ be connected. Which condition selects exactly one function for each Hamiltonian flow if $M$ is closed, and which if $M$ is not compact?
:::

::: exercise exr:hflw-simply-connected {level=2}
Let $M$ be closed and simply connected. Show that each isotopy through symplectomorphisms is a Hamiltonian flow, and that $\operatorname{Symp}_0(M) = \operatorname{Ham}(M)$.
:::

::: exercise exr:hflw-casimir-symplectic {level=2}
Let $f$ be a function on a symplectic manifold with $\{f, g\} = 0$ for all $g$. Show that $f$ is locally constant. Is it enough to test functions $g$ with compact support?
:::

::: exercise exr:hflw-double-speed {level=2}
Let $H$ have compact support. Which function has the flow $\varphi_H^{2t}$ for $0 \le t \le \frac12$? Find a function on $[0, 1] \times M$ with the last map $\varphi_H \circ \varphi_H$, first for $H$ that does not depend on $t$ and then for all $H$.
:::

::: exercise exr:hflw-dehn-twist {level=2}
Let $D(x, y) = (x + y, y)$ on $T^2$.

1. Show that $D$ is a symplectomorphism and not isotopic to the identity. So it has no flux.
2. Show that the same formula on $\mathbb{R}/\mathbb{Z} \times \mathbb{R}$ is the last map of a flow. Why does this flow not descend to $T^2$?
:::

::: exercise exr:hflw-half-disc {level=2}
Let $C \subset S^2$ be a smooth closed curve that bounds a closed disc of area $2\pi$. Show that $\varphi(C) \cap C \ne \emptyset$ for each symplectomorphism $\varphi$ of $S^2$. Show that a rotation moves the cap $h \ge h_0$ with $h_0 > 0$ away from itself.
:::

::: exercise exr:hflw-affine-group {level=2}
The Lie algebra of the group of the maps $x \mapsto ux + v$ with $u > 0$ has a basis $A, B$ with $[A, B] = B$. Let $a, b$ be the linear functions that $A, B$ define on $\mathfrak{g}^*$. Find the Lie-Poisson bracket, the rank at each point, the symplectic form for $b > 0$, and all Casimir functions.
:::

::: exercise exr:hflw-so3-casimir {level=2}
Show that the Casimir functions of the bracket @eq:hflw-so3 are the smooth functions that depend only on $|\eta|$.
:::

::: exercise exr:hflw-conjugate {level=3}
Let $df_x \ne 0$ at a point $x$ of a symplectic manifold. Show that there is a function $g$ near $x$ with $\{f, g\} = 1$. Show that $f = p$ on $\mathbb{R}/\mathbb{Z} \times \mathbb{R}$ has no such $g$ on the whole cylinder.
:::

::: exercise exr:hflw-annulus {level=3}
On $M = \mathbb{R}/\mathbb{Z} \times \mathbb{R}$ with $\omega = dq \wedge dp$ let $\varphi_t(q, p) = (q + tf(p), p)$, where $f$ has compact support. Show that $\varphi_1 \in \operatorname{Ham}(M)$ implies $\int f\,dp = 0$. For this, compute the area that the arc $q = 0$, $|p| \le R$ sweeps in an isotopy, and show that it depends only on the last map.
:::

::: exercise exr:hflw-torus-pairs {level=3}
1. Show that for $x_1 \ne x_2$ and $y_1 \ne y_2$ in $T^2$ there is a $\varphi \in \operatorname{Ham}(T^2)$ with $\varphi(x_i) = y_i$.
2. Let $\tau$ be a translation of $T^2$ and $F$ a finite set. Show that some $\varphi \in \operatorname{Ham}(T^2)$ agrees with $\tau$ near $F$. Why does this not contradict @thm:hflw-torus-translation?
:::

::: exercise exr:hflw-small-period {level=4 source=busenbergfishermartelli1986}
1. Let $X$ be a field on $\mathbb{R}^m$ with $|X(x) - X(y)| \le L|x - y|$. Show that each closed orbit that is not a point has a period $T \ge 2\pi/L$. For a periodic function with mean $0$, prove first $\int_0^T |y|^2\,dt \le \bigl( \frac{T}{2\pi} \bigr)^2 \int_0^T |y'|^2\,dt$.
2. On $\mathbb{R}^4$ let $H = \pi\bigl( \frac{|z_1|^2}{a_1} + \frac{|z_2|^2}{a_2} \bigr)$ with $0 < a_1 \le a_2$. Show that the level $H = 1$ has no closed orbit with a period below $a_1$, and that $a_1$ is a period.
3. Let $a_1/a_2$ be irrational. How many closed orbits has this level?
:::

::: exercise exr:hflw-rigid-orbits {level=2 compute=true}
The implicit midpoint rule replaces $\eta' = X(\eta)$ by $\eta_{k+1} - \eta_k = \delta\,X\bigl( \frac12(\eta_k + \eta_{k+1}) \bigr)$. Show that for the rigid body it keeps $|\eta|^2$ and $H$. Write a program for the moments $1, 2, 3$, and check both integrals up to $10^{-10}$ over $20000$ steps. Find the period of the orbit through $(\varepsilon, \sqrt{1 - \varepsilon^2}, 0)$ for $\varepsilon = 0.1, 0.01, 0.001$.
:::

::: exercise exr:hflw-lean-jacobi {level=2 lean=true}
On $\mathbb{R}^3$ the linear functions $x, y, z$ have the bracket $\{x, y\}(\eta) = \eta \cdot (x \times y)$. Prove Jacobi's identity for them.

```lean
example (η x y z : Fin 3 → ℝ) :
    η ⬝ᵥ (x ⨯₃ (y ⨯₃ z) + y ⨯₃ (z ⨯₃ x) + z ⨯₃ (x ⨯₃ y)) = 0 := by
  sorry
```
:::
