---
title: Radial reduction
---

A potential $V(x) = v(|x|)$ in $\mathbb{R}^3$ is unchanged by rotations, and so is $-\Delta + V$. On each piece of $L^2(\mathbb{R}^3)$ that rotations preserve, $-\Delta + V$ becomes an operator on the half-line. Write $x = r\omega$ with $r = |x|$ and $\omega \in S^2$, and let $\sigma$ be the surface measure of polar coordinates (@thm:cvar-polar), so that $\int_{\mathbb{R}^3} f \, dx = \int_0^\infty \int_{S^2} f(r\omega) \, d\sigma(\omega) \, r^2 \, dr$.

Let $P_\ell$ be the space of homogeneous polynomials of degree $\ell$ in $x_1, x_2, x_3$ with complex coefficients, with $P_{-1} = P_{-2} = 0$, and $h_\ell = \{ p \in P_\ell : \Delta p = 0 \}$. The space $\mathcal{H}_\ell$ of spherical harmonics of degree $\ell$ consists of the restrictions $Y = p|_{S^2}$ with $p \in h_\ell$; then $p(x) = r^\ell Y(\omega)$. Counting monomials, $\dim P_\ell = \binom{\ell + 2}{2}$. For $p \in h_\ell$ and $g \in C^2(0, \infty)$, Euler's relation $x \cdot \nabla p = \ell p$, $\nabla g(r) = g'(r) x/r$ and $\Delta g(r) = g'' + 2g'/r$ give, on $\mathbb{R}^3 \setminus \{0\}$,
$$ \Delta \big( g(r) p(x) \big) = (\Delta g) p + 2 \nabla g \cdot \nabla p + g \Delta p = \Big( g'' + \frac{2\ell + 2}{r} g' \Big) p . $$ {#eq:schr-product}

::: theorem thm:schr-spherical-harmonics (Spherical harmonics)
1. $P_\ell = h_\ell \oplus |x|^2 P_{\ell - 2}$, and $\dim \mathcal{H}_\ell = 2\ell + 1$.
2. $\mathcal{H}_\ell$ and $\mathcal{H}_m$ are orthogonal in $L^2(S^2)$ for $\ell \ne m$.
3. $L^2(S^2)$ is the orthogonal sum of the $\mathcal{H}_\ell$, $\ell \ge 0$.
:::

::: proof
*Part 1.* For $p \in P_\ell$ let $\bar p(\partial)$ be the operator obtained by replacing $x_j$ by $\partial_j$ and the coefficients by their conjugates, and let $[p, q] = \bar p(\partial) q$ for $p, q \in P_\ell$, a number. For monomials, $\partial^\alpha x^\beta = \alpha! \, \delta_{\alpha\beta}$ when $|\alpha| = |\beta|$, so $[\cdot, \cdot]$ is an inner product on $P_\ell$. For $p \in P_{\ell - 2}$ and $q \in P_\ell$, $[|x|^2 p, q] = \bar p(\partial) \Delta q = [p, \Delta q]$. So the orthogonal complement of $|x|^2 P_{\ell - 2}$ in $P_\ell$ is the kernel of $\Delta : P_\ell \to P_{\ell - 2}$, which is $h_\ell$. Hence $\dim h_\ell = \binom{\ell + 2}{2} - \binom{\ell}{2} = 2\ell + 1$. Restriction to $S^2$ is injective on $P_\ell$, as $p(x) = r^\ell p(\omega)$.

*Part 2.* Let $p \in h_\ell$, $q \in h_m$, and let $\chi \in C_c^\infty(0, \infty)$ be real and not $0$. The functions $f = \chi(r) p$ and $g = \chi(r) q$ lie in $C_c^\infty(\mathbb{R}^3 \setminus \{0\})$, and two integrations by parts give $\int (\Delta f) \bar g \, dx = \int f \Delta \bar g \, dx$. Also $\bar q \in h_m$. Let $D_\ell \chi = \chi'' + (2\ell + 2) \chi'/r$ and $I = \int_{S^2} p \bar q \, d\sigma$. By @eq:schr-product and polar coordinates, since $p(r\omega) \overline{q(r\omega)} = r^{\ell + m} p(\omega) \overline{q(\omega)}$,
$$ I \int_0^\infty (D_\ell \chi) \chi \, r^{\ell + m + 2} \, dr = I \int_0^\infty \chi (D_m \chi) \, r^{\ell + m + 2} \, dr . $$
The difference of the two integrals is
$$ (2\ell - 2m) \int_0^\infty \chi \chi' r^{\ell + m + 1} \, dr = -(\ell - m)(\ell + m + 1) \int_0^\infty \chi^2 r^{\ell + m} \, dr , $$
by an integration by parts of $(\chi^2)'$. For $\ell \ne m$ it is not $0$, so $I = 0$.

*Part 3.* By part 1 applied again and again, $P_\ell = h_\ell \oplus |x|^2 h_{\ell - 2} \oplus |x|^4 h_{\ell - 4} \oplus \cdots$. Since $|x| = 1$ on $S^2$, the restriction of every polynomial lies in a finite sum of the $\mathcal{H}_\ell$. These restrictions form an algebra of continuous functions on $S^2$ that contains the constants, separates points and is closed under conjugation. By @thm:sw-stone-weierstrass it is dense in $C(S^2)$ for the supremum norm, and so for the norm of $L^2(S^2)$. Finally $C(S^2)$ is dense in $L^2(S^2)$. For $g \in L^2(S^2)$, let $G(x) = g(x/|x|)$ for $1 < |x| < 2$ and $G = 0$ elsewhere. By @prop:ftr-schwartz-dense there are $F_k \in C_c^\infty(\mathbb{R}^3)$ with $F_k \to G$ in $L^2(\mathbb{R}^3)$, and by polar coordinates $\int_1^2 \lVert F_k(r \cdot) - g \rVert_{L^2(S^2)}^2 r^2 \, dr \to 0$. So for some $r_k$ the continuous functions $F_k(r_k \cdot)$ tend to $g$. With part 2, the $\mathcal{H}_\ell$ are orthogonal and their sum is dense.
:::

For example $h_1$ is spanned by $x_1, x_2, x_3$, and $h_2$ by $x_1 x_2, x_1 x_3, x_2 x_3, x_1^2 - x_2^2, x_1^2 + x_2^2 - 2x_3^2$ (@fig:schr-harmonics). Part 1 also explains @ex:schr-degeneracy-three: by @eq:schr-hermite the oscillator eigenvectors in $\mathbb{R}^3$ for $2N + 3$ are $p \, e^{-|x|^2/2}$, the top homogeneous part of $p$ running over $P_N$, and $P_N = h_N \oplus |x|^2 h_{N-2} \oplus \cdots$ splits the multiplicity: $\binom{N+2}{2} = (2N + 1) + (2N - 3) + \cdots$.

::: figure fig:schr-harmonics {fig=n12-schr-harmonics width=0.95}
Real spherical harmonics on the unit sphere, positive where shaded dark and negative where light, with the nodal lines where they vanish. (a) Degree $0$: the constant. (b) Degree $1$: $x_3$, with the equator as nodal line. (c) Degree $2$: $x_1^2 + x_2^2 - 2x_3^2$, with two circles of latitude. (d) Degree $2$: $x_1 x_2$, with two great circles through the poles.
:::

::: proposition prop:schr-radial-reduction (Radial reduction)
For each $\ell$ let $Y_{\ell m}$, $-\ell \le m \le \ell$, be an orthonormal basis of $\mathcal{H}_\ell$, and let $v : (0, \infty) \to \mathbb{R}$ be continuous, with $V(x) = v(|x|)$.

1. The map $W$ that sends a family $(u_{\ell m})$ in $\bigoplus_{\ell, m} L^2(0, \infty)$ to $\sum_{\ell, m} r^{-1} u_{\ell m}(r) Y_{\ell m}(\omega)$ is unitary onto $L^2(\mathbb{R}^3)$. Its inverse sends $\psi$ to
$$ u_{\ell m}(r) = r \int_{S^2} \overline{Y_{\ell m}(\omega)} \, \psi(r\omega) \, d\sigma(\omega) . $$ {#eq:schr-radial-coefficient}
2. If $u \in C^2(0, \infty)$ and $Y \in \mathcal{H}_\ell$, then $f(x) = r^{-1} u(r) Y(\omega)$ is $C^2$ on $\mathbb{R}^3 \setminus \{0\}$, and there
$$ (-\Delta + V) f = r^{-1} (\tau_\ell u)(r) \, Y(\omega) , \qquad \tau_\ell = -\frac{d^2}{dr^2} + \frac{\ell(\ell + 1)}{r^2} + v(r) . $$ {#eq:schr-radial}

So on the functions $W(u_{\ell m})$ with finitely many $u_{\ell m} \ne 0$, all in $C_c^\infty(0, \infty)$, $-\Delta + V$ acts as the orthogonal sum of the $\tau_\ell$, each $2\ell + 1$ times.
:::

::: proof
*Part 1.* For a finite family, polar coordinates and the orthonormality of the $Y_{\ell m}$ give $\lVert \sum r^{-1} u_{\ell m} Y_{\ell m} \rVert^2 = \int_0^\infty \int_{S^2} |\sum u_{\ell m}(r) Y_{\ell m}(\omega)|^2 \, d\sigma \, dr = \sum \lVert u_{\ell m} \rVert^2$. So $W$ extends to an isometry. Let $\psi \in L^2(\mathbb{R}^3)$. By polar coordinates and Fubini's theorem, $\psi(r \cdot) \in L^2(S^2)$ for almost every $r$, and by part 3 of @thm:schr-spherical-harmonics it is $\sum_{\ell, m} r^{-1} u_{\ell m}(r) Y_{\ell m}$ in $L^2(S^2)$, with $u_{\ell m}$ as in @eq:schr-radial-coefficient and $\int_{S^2} |\psi(r\omega)|^2 \, d\sigma = r^{-2} \sum |u_{\ell m}(r)|^2$. Integrating against $r^2 \, dr$ gives $\sum \lVert u_{\ell m} \rVert^2 = \lVert \psi \rVert^2$ and $\psi = W(u_{\ell m})$. So $W$ is onto.

*Part 2.* Write $Y(\omega) = r^{-\ell} p(x)$ with $p \in h_\ell$, so $f = g(r) p(x)$ with $g = u \, r^{-\ell - 1}$, which is $C^2$ away from $0$. From $g' = u' r^{-\ell - 1} - (\ell + 1) u r^{-\ell - 2}$ and $g'' = u'' r^{-\ell - 1} - 2(\ell + 1) u' r^{-\ell - 2} + (\ell + 1)(\ell + 2) u r^{-\ell - 3}$,
$$ g'' + \frac{2\ell + 2}{r} g' = u'' r^{-\ell - 1} - \ell(\ell + 1) u \, r^{-\ell - 3} . $$
By @eq:schr-product, $\Delta f = r^{-1} \big( u'' - \ell(\ell + 1) u / r^2 \big) Y$, and adding $V f = r^{-1} v u Y$ gives @eq:schr-radial.
:::

The radial function is $u = r f$, and angular motion costs the centrifugal term $\ell(\ell + 1)/r^2$. For hydrogen, $v(r) = -1/r$, and the effective potential $-1/r + \ell(\ell + 1)/r^2$ pushes the particle away from $0$ as $\ell$ grows (@fig:schr-radial).

::: figure fig:schr-radial {fig=n12-schr-radial width=0.95}
(a) The effective potentials $-\frac1r + \frac{\ell(\ell + 1)}{r^2}$ for $\ell = 0, 1, 2$, with the levels $-1/(4n^2)$ for $n = 1, 2, 3$ dashed; the level $n$ belongs to the potentials with $\ell < n$. The minimum for $\ell \ge 1$ is $-1/(4\ell(\ell + 1))$ at $r = 2\ell(\ell + 1)$. (b) The levels $-1/(4n^2)$ for $n \le 4$, sorted by $\ell$: the level $n$ appears for $\ell = 0, \ldots, n - 1$, each $2\ell + 1$ times.
:::

::: check chk:schr-radial
1. Show that $(x_1 + i x_2)^\ell$ lies in $h_\ell$.
2. Let $u(r) = r e^{-r/2}$ and $v(r) = -1/r$. Compute $\tau_0 u$, and deduce $(-\Delta - 1/|x|) e^{-|x|/2} = -\frac14 e^{-|x|/2}$ on $\mathbb{R}^3 \setminus \{0\}$.
:::
