---
title: Exercises
---

::: exercise exr:ajac-torus-matrix {level=1}
1. Let $\Lambda = \mathbb{Z}\omega_1 + \mathbb{Z}\omega_2$ with $\operatorname{Im}(\omega_2/\omega_1) > 0$. Find a canonical homology basis, the normalized differential and the period matrix of $\mathbb{C}/\Lambda$.
2. Let $a, b$ be the canonical basis of the square torus $\mathbb{C}/(\mathbb{Z} + i\mathbb{Z})$. Find the period matrix for the basis $a' = a + b$, $b' = b$.
:::

::: exercise exr:ajac-torus-intersection {level=1}
Let $a, b$ be the canonical basis of the square torus.

1. Show that $(pa + qb) \cdot (ra + sb) = ps - qr$.
2. Find a class $d$ with $(3a + 5b) \cdot d = 1$.
3. Show that $pa + qb$ is an element of a basis of $H_1(X, \mathbb{Z})$ if and only if $\gcd(p, q) = 1$.
:::

::: exercise exr:ajac-sphere {level=1}
1. Find $\operatorname{Jac} \mathbb{P}^1$ and the Abel-Jacobi map of $\mathbb{P}^1$.
2. For $D = 2 \cdot [0] + [1] - 3 \cdot [i]$ write down the function of @thm:ajac-abel.
3. Which step of the proof of @thm:ajac-embedding fails for $\mathbb{P}^1$?
:::

::: exercise exr:ajac-bilinear-check {level=1}
On $\mathbb{C}/(\mathbb{Z} + \tau\mathbb{Z})$ let $\theta = p \, dz + q \, d\bar z$ and $\eta = r \, dz + s \, d\bar z$ with constants $p, q, r, s$. Compute both sides of @eq:ajac-bilinear.
:::

::: exercise exr:ajac-symmetric {level=2}
Let $\mathcal{A}$ and $\mathcal{B}$ be the period matrices of any basis of $\Omega(X)$.

1. Show that $\mathcal{A}^{\mathsf T} \mathcal{B}$ is symmetric. Deduce that $\mathcal{B} \mathcal{A}^{-1}$ is symmetric.
2. Show that $a'_k = b_k$, $b'_k = -a_k$ is a canonical homology basis, and that its period matrix is $-Z^{-1}$.
:::

::: exercise exr:ajac-torus-inverse {level=2}
Let $X$ have genus $1$, let $\psi \colon \mathbb{C}/\Lambda \to X$ be biholomorphic with $\psi(0) = p_0$, and let $\omega$ be the differential with $\psi^* \omega = dz$.

1. Show that $\Lambda$ is the period lattice of $\omega$ and that the Abel-Jacobi map is $\psi^{-1}$.
2. On $y^2 = 4x^3 - ax - b$ with distinct roots and $p_0 = \infty$, let $p, q, r$ be the points of a line $y = mx + c$, repeated with their multiplicities. Show that $A(p) + A(q) + A(r) = 0$.
:::

::: exercise exr:ajac-sym-sphere {level=2}
1. Show that $\{ (a : b), (c : d) \} \mapsto (ac : ad + bc : bd)$ is a biholomorphic map $\operatorname{Sym}^2 \mathbb{P}^1 \to \mathbb{P}^2$.
2. Which curve in $\mathbb{P}^2$ is the image of the diagonal? Which set is the image of the pairs that contain a given point?
:::

::: exercise exr:ajac-theta-heat {level=2}
1. Show that $\theta(z, \tau)$ is holomorphic in $\tau$ on the upper half-plane for each $z \in \mathbb{C}$.
2. Show that $4 \pi i \, \partial \theta/\partial \tau = \partial^2 \theta/\partial z^2$.
:::

::: exercise exr:ajac-involution {level=2}
Let $h$ have degree $2g + 2$ and distinct roots, $g \geq 1$. Let $X$ be the compact surface $y^2 = h(x)$ with the two points $\infty_1, \infty_2$ over $\infty$ and the involution $\sigma(x, y) = (x, -y)$.

1. Show that $A(p) + A(\sigma(p))$ is the same for all $p \in X$.
2. Take a ramification point as base point. Show that $A$ maps the $2g + 2$ ramification points to different points $x$ with $2x = 0$, and that the sum of these points is $0$.
:::

::: exercise exr:ajac-fibres {level=2}
Let $X$ be the compact surface $y^2 = h(x)$, where $h$ has degree $5$ and distinct roots, with $p_0 = \infty$.

1. Show that $A_2(p + q) = 0$ if and only if $q = \sigma(p)$.
2. Show that each $x \neq 0$ in $\operatorname{Jac} X$ is $A_2(D)$ for exactly one $D \in \operatorname{Sym}^2 X$. If $x$ has the divisor $p + q$, find the divisor of $-x$.
:::

::: exercise exr:ajac-cut-open {level=3}
Suppose that a canonical homology basis of $X$ consists of closed curves $a_1, \dots, b_g$. Suppose also that there are a convex polygon $P$ with $4g$ sides and a smooth map $\kappa$ from a neighbourhood of $P$ to $X$ with these properties. The interior of $P$ goes diffeomorphically and with its orientation onto the complement of the curves. The sides, read counterclockwise, go to the curves $a_1, b_1, a_1^{-1}, b_1^{-1}, \dots, b_g^{-1}$. Let $\theta$ and $\eta$ be closed forms on $X$.

1. Show that $\kappa^* \theta = dF$ on $P$ and $\int_X \theta \wedge \eta = \int_{\partial P} F \, \kappa^* \eta$.
2. Compute the integral over the four sides $a_i, b_i, a_i^{-1}, b_i^{-1}$, and deduce @eq:ajac-bilinear.
:::

::: exercise exr:ajac-reciprocity {level=3}
Take the situation of @exr:ajac-cut-open and the normalized basis $\omega_1, \dots, \omega_g$ of $\Omega(X)$. All points and paths below lie in the image of the interior of $P$.

1. Let $p \neq q$. Show that there is exactly one differential of the third kind $\theta_{pq}$ with simple poles at $p$ and $q$, the residues $1$ and $-1$, no other pole, and integral $0$ along each curve $a_i$.
2. Show the reciprocity formula $\int_{b_i} \theta_{pq} = 2 \pi i \int_q^p \omega_i$.
3. Let $D = \sum_k (p_k - q_k)$ with $p_k \neq q_k$ and $A(D) = 0$. Correct $\sum_k \theta_{p_k q_k}$ by a holomorphic differential so that all its periods are in $2 \pi i \mathbb{Z}$. Deduce the sufficiency in @thm:ajac-abel.
:::

::: exercise exr:ajac-necessity {level=3}
This is a second proof of the necessity in @thm:ajac-abel. Let $f$ be a nonconstant meromorphic function with $\operatorname{div} f = \sum_k (p_k - q_k)$, let $\gamma_k$ be paths from $q_k$ to $p_k$, and let $\psi$ be the product of the functions of @lem:ajac-weak-solution for these paths.

1. Show that $u = f/\psi$ extends to a smooth function without zeros, and that $du/u$ is a closed form with all periods in $2 \pi i \mathbb{Z}$.
2. Show that $\int_X \frac{du}{u} \wedge \omega = - 2 \pi i \sum_k \int_{\gamma_k} \omega$ for $\omega \in \Omega(X)$.
3. Show that there is a class $c \in H_1(X, \mathbb{Z})$ with $\int_X \frac{du}{u} \wedge \omega = 2 \pi i \int_c \omega$ for all $\omega \in \Omega(X)$. Conclude.
:::

::: exercise exr:ajac-inversion-two {level=3}
Let $X$ be the surface of @exr:ajac-fibres and $H = A_2(\operatorname{Sym}^2 X)$. Prove $H = \operatorname{Jac} X$ without the Riemann-Roch theorem.

1. Show that $H$ contains a nonempty open set and that $-H = H$.
2. Let $p_1, \dots, p_4$ be points with different finite values of $x$. Use a function $y - u(x)$ with a polynomial $u$ to show that $A(p_1) + \dots + A(p_4) \in H$.
3. Show that $H$ is a subgroup, and conclude.
:::

::: exercise exr:ajac-jacobi {level=4 source=jacobi1835}
Let $X$ be the compact surface $y^2 = h(x)$, where $h$ has degree $5$ and distinct roots, with $\omega_1 = dx/y$ and $\omega_2 = x \, dx/y$.

1. Let $v_1, v_2, v_3 \in \mathbb{C}$ be linearly independent over $\mathbb{Q}$. Show that a meromorphic function on $\mathbb{C}$ with the periods $v_1, v_2, v_3$ is constant.
2. Show that the periods of $dx/y$ on $y^2 = x^5 - 1$ are dense in $\mathbb{C}$.
3. Let $U \subset \mathbb{C}^2$ be the set of the points whose class in $\operatorname{Jac} X$ is not in $A(X)$, with $p_0 = \infty$. For $(u, v) \in U$ let $p_1 + p_2$ be the divisor with $A(p_1) + A(p_2) = (u, v) \bmod \Lambda$. Show that $x(p_1) + x(p_2)$ and $x(p_1) \, x(p_2)$ are holomorphic functions on $U$ that are invariant under $\Lambda$.
:::

::: exercise exr:ajac-riemann-zeros {level=4 source=mumford1983}
Take the situation of @exr:ajac-cut-open with $g \geq 1$ and the normalized basis. Let $\kappa^* \omega_j = dF_j$ on $P$ and $F = (F_1, \dots, F_g)$. For $e \in \mathbb{C}^g$ let $\Theta(w) = \theta(F(w) - e, Z)$ on $P$, and suppose that $\Theta$ has no zero on $\partial P$.

1. Compare the values of $\Theta$ and of $d\Theta/\Theta$ at two points of $\partial P$ that $\kappa$ maps to the same point.
2. Show that $\Theta$ has exactly $g$ zeros in $P$, counted with multiplicity.
3. Let $w_1, \dots, w_g$ be the zeros. Show that $\sum_k F(w_k) = e + \kappa_0 \bmod \Lambda$, where $\kappa_0 \in \mathbb{C}^g$ does not depend on $e$.
:::

::: exercise exr:ajac-compute {level=2 compute=true}
Let $X$ be the surface $y^2 = x^5 - x$, with the roots in the order $-1, -i, 0, i, 1$.

1. Compute $Z$ with the package `periodmatrix`, check that it is symmetric and that $\operatorname{Im} Z$ is positive definite, and guess the exact entries.
2. How does the error depend on the number $n$ of nodes for $n = 8, 16, 24, 32$?
3. Compute $\theta(z, Z)$ at the $16$ points $z = \frac{1}{2}(p + Zq)$ with $p, q \in \{0, 1\}^2$. How many of the values are $0$?
:::

::: exercise exr:ajac-lean {level=2 lean=true}
In @ex:ajac-cubic the coordinates $x = \wp(z)$ and $y = \wp'(z)$ satisfy the equation of the cubic. Prove this in Lean with `PeriodPair.deriv_weierstrassP` and `PeriodPair.derivWeierstrassP_sq`.

```lean
import Mathlib.Analysis.SpecialFunctions.Elliptic.Weierstrass

example (L : PeriodPair) (z : ℂ) (hz : z ∉ L.lattice) :
    deriv L.weierstrassP z ^ 2 =
      4 * L.weierstrassP z ^ 3 - L.g₂ * L.weierstrassP z - L.g₃ := by
  sorry
```
:::
