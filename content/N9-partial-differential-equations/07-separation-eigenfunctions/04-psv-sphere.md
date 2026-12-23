---
title: The sphere and the ball
---

## Harmonic polynomials on the sphere

Let $S$ be the unit sphere in $\mathbb{R}^3$ and $r = |x|$. In the plane the functions $r^m \cos m\theta$ and $r^m \sin m\theta$ are homogeneous harmonic polynomials. We look for their relatives in space. Let $\mathcal{P}_l$ be the space of the homogeneous polynomials of degree $l$ in $x_1, x_2, x_3$, with $0$ included, and let $\mathcal{H}_l$ be the subspace of the harmonic ones.

::: definition def:psv-spherical-harmonic (Spherical harmonic)
A **spherical harmonic** of degree $l$ is the restriction to $S$ of a polynomial $p \in \mathcal{H}_l$.
:::

::: lean def:psv-spherical-harmonic
:::

Since $p(x) = r^l p(x/r)$, the polynomial and its restriction determine each other. For $l = 2$ there are five independent ones (@ex:plp-degree-two).

::: proposition prop:psv-dimension (Dimension, eigenvalue, orthogonality) {lean="none: Mathlib has no spaces of spherical harmonics with their dimension and the eigenvalue of the Laplacian on the sphere"}
Let $l \ge 0$ be an integer, and let $\mathcal{P}_{-1} = \mathcal{P}_{-2} = 0$.

1. Each $p \in \mathcal{P}_l$ has exactly one form $p = q + r^2 s$ with $q \in \mathcal{H}_l$ and $s \in \mathcal{P}_{l-2}$. The dimension of $\mathcal{H}_l$ is $2l + 1$.
2. Let $p \in \mathcal{H}_l$. The function $Y(x) = p(x/r)$, which is constant on rays, satisfies $-\Delta Y = l(l+1) \, Y$ on $S$.
3. Spherical harmonics of different degrees are orthogonal in $L^2(S)$.
:::

@exr:psv-dimension asks for the proof.

::: theorem thm:psv-spherical-harmonics (Completeness on the sphere) {lean="none: Mathlib has no completeness of spherical harmonics in L2 of the sphere"}
1. For each continuous $g$ on $S$ and each $\varepsilon > 0$ there is a finite sum $Y$ of spherical harmonics with $|g - Y| < \varepsilon$ on $S$.
2. Choose an orthonormal basis of the spherical harmonics of each degree $l = 0, 1, 2, \dots$. All these functions together form a complete orthonormal system of $L^2(S)$.
:::

::: proof
*Part 1.* By @cor:sw-several-variables, which comes from the Stone-Weierstrass theorem, there is a polynomial $p$ with $|g - p| < \varepsilon$ on $S$. Split $p$ into homogeneous parts. Part 1 of @prop:psv-dimension, used again and again, writes a part of degree $l$ as $q_l + r^2 q_{l-2} + r^4 q_{l-4} + \cdots$ with $q_i \in \mathcal{H}_i$. On $S$ we have $r = 1$, so there the part is $q_l + q_{l-2} + \cdots$, a sum of spherical harmonics.

*Part 2.* The system is orthonormal by part 3 of @prop:psv-dimension. By part 1 it is complete if the continuous functions are dense in $L^2(S)$. Let $f \in L^2(S)$ and $F(x) = f(x/r)$ on the shell $1 < r < 2$. Then $F$ is square integrable. By @thm:lsp-dense there is a continuous $h$ with
$$ \varepsilon > \int_{1 < r < 2} |F - h|^2 \, dx = \int_1^2 r^2 \int_S |f(\omega) - h(r\omega)|^2 \, dS(\omega) \, dr . $$
So for some $r \in (1, 2)$ the inner integral is less than $\varepsilon$, and $h(r\omega)$ is a continuous function near $f$.
:::

## Legendre's equation from the ball

Which spherical harmonics depend only on the height? Let $c = x_3/r$ be the cosine of the angle with the axis. We have $\Delta r = \frac2r$, $|\nabla c|^2 = \frac{1 - c^2}{r^2}$, $\Delta c = -\frac{2c}{r^2}$ and $\nabla r \cdot \nabla c = 0$. So for a function of $r$ and $c$
$$ \Delta u = u_{rr} + \frac2r u_r + \frac{1}{r^2} \big( (1 - c^2) u_c \big)_c . $$ {#eq:psv-axial}
The product $u = r^l P(c)$ is harmonic if and only if $\big( (1 - c^2) P' \big)' + l(l+1) P = 0$. This is Legendre's equation @eq:frob-legendre with $\lambda = l(l+1)$. Its polynomial solution with the value $1$ at $c = 1$ is the Legendre polynomial $P_l$ (@def:frob-legendre-poly).

::: lemma lem:psv-legendre (Expansion of the potential) {lean="none: Mathlib has no Legendre polynomials as coefficients of the generating function of the potential"}
Let $y \in S$, $0 < r = |x| < 1$ and $c = \frac{x \cdot y}{r}$. Then $|P_l(c)| \le 1$ for all $l$, and
$$ \frac{1}{|x - y|} = \sum_{l=0}^\infty r^l P_l(c) , \qquad \frac{1 - r^2}{|x - y|^3} = \sum_{l=0}^\infty (2l + 1) \, r^l P_l(c) . $$ {#eq:psv-generating}
For fixed $y$ the function $r^l P_l(c)$ of $x$ is a polynomial in $\mathcal{H}_l$.
:::

::: proof
We have $|x - y|^{-1} = \big( 1 - (2 x \cdot y - r^2) \big)^{-1/2}$. For $|x| < \sqrt2 - 1$ the binomial series converges absolutely, also after all products are multiplied out. Collect the terms of the same degree in $x$. The part of degree $l$ is a polynomial $p_l(x) = r^l Q_l(c)$ with a polynomial $Q_l$, since it contains only products $(2x \cdot y)^i r^{2j}$ with $i + 2j = l$. The function $|x - y|^{-1}$ is harmonic for $x \ne y$. A power series may be differentiated term by term, and $\Delta p_l$ is homogeneous of degree $l - 2$. So $\Delta p_l = 0$ for each $l$. By @eq:psv-axial, with $y$ as the axis, $Q_l$ solves Legendre's equation. For $x = ry$ the series is $\frac{1}{1 - r} = \sum r^l$, so $Q_l(1) = 1$, and $Q_l = P_l$.

For the bound put $c = \cos\varphi$. Then $|x - y|^2 = (1 - r e^{i\varphi})(1 - r e^{-i\varphi})$. The series $(1 - z)^{-1/2} = \sum \alpha_j z^j$ has positive coefficients and converges for $|z| < 1$. Multiply the two series:
$$ \frac{1}{|x - y|} = \sum_{l=0}^\infty r^l \sum_{j + k = l} \alpha_j \alpha_k \cos (j - k)\varphi \qquad (r < 1) . $$
So the inner sum is $P_l(\cos\varphi)$. Its absolute value is largest for $\varphi = 0$, where it is $P_l(1) = 1$. This proves the bound, and the first series for all $r < 1$. For the second one apply $1 + 2r \frac{\partial}{\partial r}$ to both sides. With $w = 1 - 2rc + r^2$ the left side becomes $w^{-1/2} + 2r(c - r) w^{-3/2} = (1 - r^2) w^{-3/2}$.
:::

The full set of $2l + 1$ harmonics is $r^{l-m} P_l^{(m)}(c)$ times the real or the imaginary part of $(x_1 + i x_2)^m$, for $0 \le m \le l$. To check that these are harmonic, differentiate Legendre's equation $m$ times. @fig:psv-harmonics shows them for $l \le 3$.

::: figure fig:psv-harmonics {fig=n9-psv-harmonics width=0.85}
The spherical harmonics $P_l^{(m)}(x_3) \, \mathrm{Re} \, (x_1 + i x_2)^m$ for $l = 0, 1, 2, 3$ (rows) and $m = 0, \dots, l$ (columns). Dark parts are positive, light parts negative. The nodal set has $l - m$ circles of constant height and $m$ circles through the poles.
:::

## Laplace's series

::: proposition prop:psv-laplace-series (Laplace's series) {lean="none: needs the completeness of spherical harmonics on the sphere, which Mathlib does not have"}
Let $g$ be bounded and measurable on $S$, and let $u$ be its Poisson integral @eq:pgn-poisson-general on the unit ball. Then
$$ u(r\omega) = \sum_{l=0}^\infty r^l Y_l(\omega) , \qquad Y_l(\omega) = \frac{2l+1}{4\pi} \int_S P_l(\omega \cdot y) \, g(y) \, dS(y) \qquad (\omega \in S, \ r < 1) , $$ {#eq:psv-laplace-series}
and the convergence is uniform for $r \le \rho$, for each $\rho < 1$. Here $Y_l$ is the orthogonal projection of $g$ to the spherical harmonics of degree $l$. If $g(y) = G(y_3)$ depends only on the height, then $Y_l(\omega) = a_l P_l(\omega_3)$ with $a_l = \frac{2l+1}{2} \int_{-1}^1 G P_l \, dt$.
:::

::: proof
The kernel is $\frac{1}{4\pi}$ times the second series in @eq:psv-generating. Its terms are at most $(2l+1) \rho^l$, so it may be integrated term by term, and the convergence is uniform. By the lemma, $r^l Y_l(\omega)$ is an integral of polynomials in $\mathcal{H}_l$ whose coefficients are continuous in $y$. So it is in $\mathcal{H}_l$, and $Y_l$ is a spherical harmonic of degree $l$.

Now let $g$ be a spherical harmonic of degree $k$ that comes from $p \in \mathcal{H}_k$. By @thm:pgn-dirichlet-ball its Poisson integral is $p$, so $r^k g(\omega) = \sum_l r^l Y_l(\omega)$ for all $r < 1$. Hence $Y_k = g$ and $Y_l = 0$ for $l \ne k$. For general $g$ and a harmonic $Z$ of degree $l$ the kernel $P_l(\omega \cdot y)$ is symmetric, so $\int_S Y_l Z \, dS = \int_S g Z \, dS$. Thus $g - Y_l$ is orthogonal to all harmonics of degree $l$.

If $g$ depends only on the height, then so does $Y_l$, since the kernel does not change when $\omega$ and $y$ turn about the axis. Let $r^l Y_l$ come from $p \in \mathcal{H}_l$. Then $Y_l = Q(c)$ with $Q(c) = p(\sqrt{1 - c^2}, 0, c)$. A half turn does not change $p$, so only even powers of the root occur, and $Q$ is a polynomial. By @eq:psv-axial it is a multiple $a_l P_l$. A strip of $S$ between the heights $t$ and $t + dt$ has the area $2\pi \, dt$. So the projection gives $\int_{-1}^1 G P_l \, dt = a_l \int_{-1}^1 P_l^2 \, dt = \frac{2 a_l}{2l+1}$ by @eq:frob-legendre-norm.
:::

::: example ex:psv-hemisphere (The hot upper half as a series)
Let $g = 1$ on the upper half of $S$ and $0$ on the lower half. Then $a_l = \frac{2l+1}{2} \int_0^1 P_l \, dt$, and
$$ u = \frac12 + \frac34 \, r P_1(c) - \frac{7}{16} \, r^3 P_3(c) + \frac{11}{32} \, r^5 P_5(c) - \frac{75}{256} \, r^7 P_7(c) + \cdots . $$ {#eq:psv-hemisphere}
On the axis at the height $\frac12$ all $P_l$ are $1$. The partial sums are $0.5$, $0.875$, $0.8203$, $0.8311$, $0.8288$, and the exact value of @ex:pgn-hemisphere is $0.8292$. On the sphere itself there is no factor $r^l$, and @fig:psv-laplace-series shows that the sums still oscillate there. They converge to $g$ in $L^2(S)$, but not uniformly, since $g$ has a jump.
:::

::: figure fig:psv-laplace-series {fig=n9-psv-laplace-series width=0.9}
Partial sums of @eq:psv-hemisphere up to the degrees $l = 1$, $3$ and $15$ against the angle $\varphi$ with the axis, $0 \le \varphi \le \pi$. (a) On the sphere, $r = 1$, with the data $g$. (b) At $r = \frac12$, where the sums for $l = 3$ and $l = 15$ almost agree.
:::

::: check chk:psv-sphere
1. How many independent spherical harmonics have a degree of at most $3$?
2. Write $x_3^2$ on $S$ as a sum of spherical harmonics.
3. The temperature on the unit sphere is $x_1 x_2$. Find it at a point $x$ of the ball.
4. Why does @eq:psv-hemisphere contain no $P_l$ with even $l \ge 2$?
:::
