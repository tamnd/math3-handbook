---
title: Spheres with one class
---

The energy of a $J$-sphere is known from its class. In good cases we can find all spheres of one class. This section has two examples in which exactly one of them goes through a given point or a given pair of points. They are models for the general theory, where we know that such spheres exist but cannot write them down.

## Lines in projective space

A *complex line* in $\mathbb{C}P^n$ is the set of the points $[z]$ with $z$ in a fixed complex subspace of $\mathbb{C}^{n + 1}$ of the complex dimension $2$.

::: proposition prop:jhol-lines (One line through two points) {lean="none: planned for the Lean file of this chapter"}
Let $n \ge 1$. Through two different points of $\mathbb{C}P^n$ goes exactly one complex line. It is the image of an injective holomorphic sphere with the energy $\pi$ and with $c_1 = n + 1$.
:::

::: proof
Let $[a] \ne [b]$. Then $a$ and $b$ are independent over $\mathbb{C}$, so exactly one complex subspace of dimension $2$ contains both. This subspace is their span.

The sphere is $u(\zeta) = [\zeta a + b]$ with $u(\infty) = [a]$. It is holomorphic, and it is injective, because $[\zeta a + b]$ determines the quotient $\zeta$ of the two coefficients. Its image is the line. A unitary matrix maps the span of $a$ and $b$ to that of the first two basis vectors. It keeps $\omega_{\mathrm{FS}}$ and $J$, so it keeps the energy and $c_1$. The new sphere is the line of the first two coordinates up to a Möbius map. A Möbius map changes neither number, since it can be joined to the identity. That line has the area $\pi$ (@prop:darb-fubini-study) and $c_1 = n + 1$ (@ex:jhol-chern-numbers).
:::

A conic in $\mathbb{C}P^2$ has more freedom. The sphere $u(\zeta) = [\zeta^2 : 1 : \zeta]$ lies on the curve $xy = z^2$. To find its energy we use the closed form $\omega_{\mathrm{FS}}$ and a homotopy. The maps $[\zeta^2 : 1 : \lambda\zeta]$ with $0 \le \lambda \le 1$ join $u$ to a line that $\zeta \mapsto \zeta^2$ covers twice. By @ex:jhol-rational the energy of this map is $2\pi$, and so $E(u) = 2\pi$. In the same way $c_1(u)$ is twice the number of the line, that is, $6$.

## Spheres in a product

Let $n \ge 1$. Let $\sigma$ be an area form on $S^2$ that is positive for the orientation of $S^2 = \mathbb{C} \cup \{\infty\}$, with $\int\sigma = a$. Let $T$ be a torus $\mathbb{R}^{2n - 2}/L\mathbb{Z}^{2n - 2}$ with $L > 0$ and the form $\omega_T$ that $\omega_0$ induces. For $n = 1$ the torus is a point. The product $S^2 \times T$ has the symplectic form $\sigma \oplus \omega_T$.

Let $J_T$ be any structure on $T$ that is compatible with $\omega_T$, and let $J = j \oplus J_T$. The maps $\zeta \mapsto (\zeta, c)$ are $J$-spheres. Their class is $A = [S^2 \times \{c\}]$, and it does not depend on $c$, because the torus is connected.

::: proposition prop:jhol-product-spheres (The spheres are the fibers) {lean="none: Mathlib has no almost complex structures on manifolds"}
Let $J = j \oplus J_T$ as above, and let $u \colon S^2 \to S^2 \times T$ be a $J$-holomorphic sphere with $[u] = A$. Then $u(\zeta) = (\varphi(\zeta), c)$ with a point $c \in T$ and a holomorphic diffeomorphism $\varphi$ of $S^2$. So through each point of $S^2 \times T$ goes exactly one such sphere, up to the parametrization.
:::

::: proof
Write $u = (\varphi, v)$. Both parts are holomorphic, $\varphi$ for $j$ and $v$ for $J_T$. Pull back the closed forms $\omega_T$ and $\sigma$ from the two factors. Since $[u] = A$, we get $\int v^*\omega_T = 0$ and $\int\varphi^*\sigma = \int\sigma$. The first equation and @cor:jhol-constant show that $v$ is a constant $c$. The second shows that $\varphi$ has the degree $1$.

By @lem:jhol-power-series, in charts around $p$ and $\varphi(p)$ the map $\varphi$ is $\psi^k$ with $\psi'(p) \ne 0$ and some $k \ge 1$. The determinant of $d\varphi$ is positive where $d\varphi \ne 0$. So by @prop:drc-degree-count the degree is the number of the preimages of a regular value. If $k \ge 2$ at some point $p$, then regular values close to $\varphi(p)$ have $k$ preimages near $p$, against the degree $1$. So $k = 1$ everywhere, and $\varphi$ is a local diffeomorphism. If $\varphi(p) = \varphi(q)$ with $p \ne q$, then the points near this value have a preimage near $p$ and one near $q$, again a contradiction. The image of $\varphi$ is open and compact, so it is $S^2$. Hence $\varphi$ is a diffeomorphism.
:::

@fig:jhol-fibers shows the result. The energy of each fiber is $a$, the area of $S^2$. The structure $J_T$ was arbitrary, but the product form of $J$ was used in the first line of the proof. For a general compatible $J$ on $S^2 \times T$ the two parts of $u$ do not satisfy separate equations. @sec:jhol-moduli says what remains.

::: figure fig:jhol-fibers {fig=g16-jhol-fibers width=0.85}
The product of a sphere with a torus. The torus of dimension $2$ is drawn as a parallelogram whose opposite sides are glued. Through each point $c$ goes one sphere of the class $A$, the fiber over $c$. Different fibers do not meet.
:::

## Counting intersections

In a manifold of dimension $4$ two surfaces in general position meet in points. For closed oriented surfaces a count of these points with signs depends only on the two classes. It is the product of the intersection form (@def:pdual-intersection-form). For holomorphic curves the signs are positive.

*Positivity of intersections, stated.* Let $(M, J)$ be an almost complex manifold of dimension $4$. Let $u$ and $v$ be nonconstant $J$-holomorphic curves with $u(p) = v(q)$, and suppose that this intersection is isolated. Then its contribution to the count is at least $1$, and it is $1$ exactly if the two curves are transversal there [@wendl2010, Theorem 2.123].

So if two closed curves meet only in isolated points, the product of their classes is at least the number of these points. If it is $0$, the curves do not meet. For instance, two fibers in $S^2 \times T^2$ have the product $0$, since they are homotopic to disjoint ones.

In $\mathbb{C}P^2$ let $h$ be the class of a line. Two different lines meet in one point, and there they are transversal, so $h \cdot h = 1$. The conic has the class $2h$. So a line that is not part of the conic meets it in at most two points, and exactly once if it is a tangent. This agrees with the quadratic equation that one gets from the line.

::: check chk:jhol-spheres
1. Find the point where the lines $x = 0$ and $y = z$ in $\mathbb{C}P^2$ meet. Is there always a complex line through three given points?
2. What are the $J$-spheres in the class $2A$ in @prop:jhol-product-spheres?
3. Replace the torus $T$ by a closed connected symplectic manifold $N$ with a compatible structure $J_N$. Does the proof of @prop:jhol-product-spheres still work?
:::
