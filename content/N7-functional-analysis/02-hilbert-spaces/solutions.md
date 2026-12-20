---
title: Solutions
---

## Check yourself

::: answer chk:hilb-examples
1. $\lVert x \rVert^2 = \sum_{k \ge 1} 4^{-k} = \frac13$, so $\lVert x \rVert = \frac{1}{\sqrt3}$. And $\langle x, y \rangle = \overline{x_1} \cdot 1 = \frac12$.
2. $f' = 1$ on $(0, \frac12)$ and $f' = -1$ on $(\frac12, 1)$, so $\lVert f \rVert^2 = 1$. The bound gives $|f(\frac12)| \le \sqrt{\frac14} \cdot 1 = \frac12$, and $f(\frac12) = \frac12$, so equality holds. In fact $f = 2 G_{1/2}$ with $G_{1/2}$ of @ex:hilb-green.
3. $f(1) = 1 \ne 0$.
:::

::: answer chk:hilb-parallelogram
1. $x + y = (4, 1)$ and $x - y = (-2, 3)$, so the left side is $17 + 13 = 30$. The right side is $2 (5 + 10) = 30$.
2. $\langle x, y \rangle = \frac14 (25 - 9) = 4$.
3. No, its unit sphere is a square. The pair $e_1, e_2$ gives $1 + 1$ against $2 + 2$ in the law, so by @thm:hilb-jordan-von-neumann the norm comes from no inner product.
:::

::: answer chk:hilb-projection
1. The mean of the coordinates is $\frac13$, so $P x = (\frac23, -\frac13, -\frac13)$ and $x - P x = (\frac13, \frac13, \frac13)$. The distance is $\frac{1}{\sqrt3}$.
2. $P f = \mathbf{1}_{(1/2, 1]}$, and the distance is $\lVert \mathbf{1}_{[0, 1/2]} \rVert = \frac{1}{\sqrt2}$.
3. No. By @prop:hilb-perp-perp, $M$ is dense, but it need not be closed. The subspace $D$ of @ex:hilb-l2-hyperplanes has $D^\perp = \{0\}$ and $D \ne \ell^2$. If $M$ is closed, then $M = \overline M = H$.
:::

::: answer chk:hilb-riesz
1. $y = (2, -1, 2)$ and $\lVert f \rVert = \lVert y \rVert = 3$.
2. $y = (1, 1 - i)$, since $\langle y, z \rangle = z_1 + \overline{(1 - i)} z_2$. And $\lVert f \rVert = \sqrt{1 + 2} = \sqrt3$.
3. $\lVert \delta_{1/3} \rVert = \sqrt{\frac13 \cdot \frac23} = \frac{\sqrt2}{3} \approx 0.471$. By the equality case of Cauchy-Schwarz, the best $f$ is $G_{1/3} / \lVert G_{1/3} \rVert = \frac{3}{\sqrt2} G_{1/3}$, with $f(\frac13) = \frac{\sqrt2}{3}$.
:::

::: answer chk:hilb-orthonormal
1. The first one converges, since $\sum 1/k^2 < \infty$ (@lem:hilb-series). The second one does not, since $\sum 1/k = \infty$.
2. $a_1 = \frac32 \int_{-1}^{1} x e^x \, dx = \frac32 \cdot \frac2e = \frac3e \approx 1.104$.
3. $\lVert x - y \rVert^2 = \sum_k |c_k - d_k|^2$, by Parseval's identity for $x - y$.
:::

::: answer chk:hilb-fourier
1. $c_0 = \frac12$, and for $n \ne 0$, $c_n = \frac{1}{2\pi} \int_0^\pi e^{-i n x} \, dx = \frac{1 - (-1)^n}{2 \pi i n}$. This is $0$ for even $n$ and $\frac{1}{\pi i n}$ for odd $n$. Parseval gives $\frac12 = \frac14 + 2 \sum_{n \text{ odd}, \, n > 0} \frac{1}{\pi^2 n^2}$, so the sum is $\frac{\pi^2}{8}$.
2. $\langle 1, f \rangle = \frac14$, $\langle \psi_{0,0}, f \rangle = \frac14$, $\langle \psi_{1,0}, f \rangle = \sqrt2 \cdot \frac14$, and all other coefficients are $0$, since $f$ lies in $V_2$. Parseval: $\frac{1}{16} + \frac{1}{16} + \frac{2}{16} = \frac14 = \lVert f \rVert^2$.
3. Convergence in $L^2$ does not see a single point, which has measure $0$. It gives no information on $S_N(\pi)$.
:::

::: answer chk:hilb-lax-milgram
1. $a(u, u) = \lVert u \rVert^2 + 2 \int u' u + \int u^2 = \lVert u \rVert^2 + \int u^2$, since $\int u' u = 0$. So it is coercive with $\alpha = 1$, and it is bounded with $C = 1 + \frac{2}{\sqrt6} + \frac16$. It is not symmetric: for $u = \sin \pi x$ and $v = \sin 2 \pi x$, $a(u, v) - a(v, u) = 2 \int (u' v - v' u) = \frac{16}{3}$.
2. $\int_0^1 u' v' = \int_0^1 v$ for all $v \in H_0^1$. The form is the inner product, so $\alpha = C = 1$. The weak solution is $u = \frac12 x (1 - x)$ of @sec:hilb-riesz.
3. With $h = \frac12$, $a(\varphi_1, \varphi_1) = 4$ and $\ell(\varphi_1) = \frac12$, so $c_1 = \frac18$. This is $u(\frac12) = \frac18$ exactly.
:::

## Exercises

::: solution exr:hilb-dist-x2
1. The constants are the multiples of $1$, and $\lVert 1 \rVert = 1$. So the projection is $\langle 1, x^2 \rangle = \frac13$. The squared distance is $\lVert x^2 \rVert^2 - \frac19 = \frac15 - \frac19 = \frac{4}{45}$, so the distance is $\frac{2}{3 \sqrt 5} \approx 0.298$.
2. The Gram matrix of $1, x$ on $[0, 1]$ is $\begin{pmatrix} 1 & 1/2 \\ 1/2 & 1/3 \end{pmatrix}$, and $b = (\int x^2, \int x^3) = (\frac13, \frac14)$. The equations $a + \frac12 b = \frac13$ and $\frac12 a + \frac13 b = \frac14$ give $b = 1$ and $a = -\frac16$. So the projection is $x - \frac16$. The error is $\int x^4 - \langle x - \frac16, x^2 \rangle = \frac15 - (\frac14 - \frac{1}{18}) = \frac{1}{180}$, so the distance is $\frac{1}{\sqrt{180}} \approx 0.0745$. So the lines cut the squared error from $\frac{4}{45}$ to $\frac{1}{180}$.
:::

::: solution exr:hilb-exp-line
Here $b = (\int e^x, \int x e^x) = (e - 1, 1)$. The equations $a + \frac12 b = e - 1$ and $\frac12 a + \frac13 b = 1$ give $b = 18 - 6 e$ and $a = 4 e - 10$. So $p = (4 e - 10) + (18 - 6 e) x \approx 0.8731 + 1.6903 x$. The error is
$$ \lVert e^x - p \rVert^2 = \int_0^1 e^{2x} - a (e - 1) - b = \frac{e^2 - 1}{2} - (4 e^2 - 20 e + 28) \approx 0.00394 , $$
so $\lVert e^x - p \rVert \approx 0.0628$. For the Taylor polynomial, $\int_0^1 (e^x - 1 - x)^2 = \frac{e^2 - 1}{2} - 2 e + \frac73 \approx 0.0913$, so the error is about $0.302$, almost five times larger. The Taylor polynomial is good near $0$ and poor near $1$.
:::

::: solution exr:hilb-riesz-x
1. Let $g(x) = x$. Then $g \in L^2[0, 1]$ and $\ell(f) = \int_0^1 \overline{g} f = \langle g, f \rangle$, since $g$ is real. By the uniqueness in @thm:hilb-riesz-frechet, $g$ is the vector of $\ell$, and $\lVert \ell \rVert = \lVert g \rVert = \big( \int_0^1 x^2 \, dx \big)^{1/2} = \frac{1}{\sqrt 3} \approx 0.577$.
2. Let $u = \frac16 (x - x^3)$. Then $u(0) = u(1) = 0$ and $u'' = -x$. For $v \in H_0^1$, integration by parts gives $\langle u, v \rangle = \int u' v' = -\int u'' v = \int x v = \ell(v)$. So $u$ is the vector of $\ell$, and
$$ \lVert \ell \rVert^2 = \int_0^1 \frac{(1 - 3x^2)^2}{36} \, dx = \frac{1}{36} \Big( 1 - 2 + \frac95 \Big) = \frac{1}{45} , $$
so $\lVert \ell \rVert = \frac{1}{\sqrt{45}} \approx 0.149$. And $\int_0^1 (\min(x, t) - x t) t \, dt = \frac{x^3}{3} + \frac{x (1 - x^2)}{2} - \frac{x}{3} = \frac{x - x^3}{6}$.
:::

::: solution exr:hilb-legendre-p3
Since $\langle 1, x^3 \rangle = 0$ and $\langle v_2, x^3 \rangle = 0$ (odd integrands), only $v_1$ counts: $v_3 = x^3 - \frac{\langle x, x^3 \rangle}{\langle x, x \rangle} x = x^3 - \frac{2/5}{2/3} x = x^3 - \frac35 x$. Then $\lVert v_3 \rVert^2 = \frac27 - \frac65 \cdot \frac25 + \frac{9}{25} \cdot \frac23 = \frac{8}{175}$. Since $v_3(1) = \frac25$, $P_3 = \frac12 (5 x^3 - 3 x)$.
:::

::: solution exr:hilb-dense-perp
1. The polynomials are dense in $L^2[0, 1]$, by the proof of @prop:hilb-legendre on $[0, 1]$. Let $g \in L^2[0, 1]$ be orthogonal to $x^n$ for each $n \ge 1$. Then $x g \in L^2[0, 1]$ is orthogonal to $x^m$ for each $m \ge 0$, so to all polynomials. By @prop:hilb-perp-perp, $x g = 0$ almost everywhere, so $g = 0$ almost everywhere. By @prop:hilb-perp-perp again, the polynomials with $p(0) = 0$ are dense.
2. For each such $p$, $\lVert 1 - p \rVert_\infty \ge |1 - p(0)| = 1$. So the constant $1$ is not in their closure in $C[0, 1]$.
:::

::: solution exr:hilb-basel-four
For $n \ne 0$, two integrations by parts give $\int_{-\pi}^{\pi} x^2 e^{-i n x} \, dx = \frac{2}{i n} \int_{-\pi}^{\pi} x e^{-i n x} \, dx = \frac{4 \pi (-1)^n}{n^2}$, since the boundary terms cancel. So $c_n = \frac{2 (-1)^n}{n^2}$, and $c_0 = \frac{1}{2\pi} \int x^2 = \frac{\pi^2}{3}$. Parseval's identity with $\lVert x^2 \rVert^2 = \frac{1}{2\pi} \int x^4 = \frac{\pi^4}{5}$ gives
$$ \frac{\pi^4}{5} = \frac{\pi^4}{9} + 8 \sum_{n \ge 1} \frac{1}{n^4} , \qquad \text{so} \qquad \sum_{n \ge 1} \frac{1}{n^4} = \frac{\pi^4}{8} \Big( \frac15 - \frac19 \Big) = \frac{\pi^4}{90} . $$
:::

::: solution exr:hilb-even-odd
1. Let $R f(x) = f(-x)$. Then $R$ is linear and keeps norms, so it is continuous, and $E = \{ f : R f = f \}$ is closed. For $f \in E$ and $g \in O$, $\overline f g$ is odd, so $\langle f, g \rangle = 0$, and $O \subseteq E^\perp$. Conversely, let $g \in E^\perp$, and write $g = e + o$ with $e = \frac12 (g + R g) \in E$ and $o = \frac12 (g - R g) \in O$. Then $0 = \langle e, g \rangle = \lVert e \rVert^2$, so $g = o \in O$.
2. $f = \frac12 (f + R f) + \frac12 (f - R f)$ with the first part in $E$ and the second in $O = E^\perp$. By @thm:hilb-decomposition, $P_E f = \frac12 (f + R f)$.
3. $P_E e^x = \cosh x$, so the distance is $\lVert \sinh \rVert = \big( \int_{-1}^1 \sinh^2 x \, dx \big)^{1/2} = \big( \frac{\sinh 2}{2} - 1 \big)^{1/2} \approx 0.902$.
:::

::: solution exr:hilb-weak-minus
1. Let $u = \frac12 x (1 - x)$. Then $u \in H_0^1$ and $u' = \frac12 - x$. For $v \in H_0^1$, integration by parts gives $\int_0^1 u' v' = \big[ (\tfrac12 - x) v \big]_0^1 + \int_0^1 v = \int_0^1 v$, since $v(0) = v(1) = 0$. By uniqueness, $u$ is the weak solution, and $u(\frac12) = \frac18$.
2. By @sec:hilb-riesz, $u = K f$, so $u(x) = \int_0^{1/2} (\min(x, t) - x t) \, dt$. For $x \le \frac12$ this is $\frac{x^2}{2} + x (\frac12 - x) - \frac{x}{8} = -\frac{x^2}{2} + \frac{3x}{8}$, and for $x \ge \frac12$ it is $\frac18 - \frac{x}{8} = \frac{1 - x}{8}$. So $u(\frac12) = \frac{1}{16}$. A direct check: $u' = \frac38 - x$ on $(0, \frac12)$ and $u' = -\frac18$ on $(\frac12, 1)$. Integration by parts on each half gives
$$ \int_0^1 u' v' = \Big( -\frac18 v(\tfrac12) + \int_0^{1/2} v \Big) + \frac18 v(\tfrac12) = \int_0^1 f v . $$
The derivative $u'$ is continuous, with the value $-\frac18$ at $\frac12$, but $u''$ is $-1$ on the left and $0$ on the right. So $u$ has no second derivative at $\frac12$, and the problem has no solution with two continuous derivatives.
:::

::: solution exr:hilb-projection-char
1. If $y = Q z$, then $Q y = Q^2 z = y$. So $M = \{ y : Q y = y \}$, the kernel of the continuous map $I - Q$, and $M$ is closed. For $x \in H$, write $x = Q x + (x - Q x)$. Here $Q x \in M$, and for $m \in M$,
$$ \langle m, x - Q x \rangle = \langle Q m, x - Q x \rangle = \langle m, Q x - Q^2 x \rangle = 0 . $$
So $x - Q x \in M^\perp$, and $Q x = P_M x$ by the uniqueness in @thm:hilb-decomposition.
2. $Q^2 (a, b) = Q(a + b, 0) = (a + b, 0)$. By Cauchy-Schwarz, $|a + b| \le \sqrt2 \, \lVert (a, b) \rVert$, with equality for $a = b$, so the norm of $Q$ is $\sqrt2$. An orthogonal projection has norm $1$ by @prop:hilb-projection-operator. Also $\langle Q e_2, e_1 \rangle = 1$ and $\langle e_2, Q e_1 \rangle = 0$. So $Q^2 = Q$ is not enough.
:::

::: solution exr:hilb-perp-perp
Each $u \in M$ is orthogonal to each vector of $M^\perp$, so $M \subseteq (M^\perp)^\perp$. The right side is closed, so $\overline M \subseteq (M^\perp)^\perp$. The closure $N = \overline M$ is a closed subspace, and $N^\perp = M^\perp$, since $z \mapsto \langle z, x \rangle$ is continuous. Let $x \in (M^\perp)^\perp$, and write $x = P_N x + z$ with $z \in N^\perp = M^\perp$. Then $\langle z, x \rangle = 0$ and $\langle z, P_N x \rangle = 0$, so $\lVert z \rVert^2 = \langle z, x - P_N x \rangle = 0$. So $x = P_N x \in N$.

If $M$ is dense, then $\overline M = H$, and $M^\perp = H^\perp = \{0\}$. If $M^\perp = \{0\}$, then $\overline M = \{0\}^\perp = H$.
:::

::: solution exr:hilb-galerkin-two
With $h = \frac13$, $d = 6 + \frac29 = \frac{56}{9}$ and $e = -3 + \frac{1}{18} = -\frac{53}{18}$, and $b_1 = b_2 = \frac13$. By symmetry $c_1 = c_2 = c$, and $(d + e) c = \frac13$ gives $\frac{59}{18} c = \frac13$, so $c = \frac{6}{59} \approx 0.101695$. The error at the nodes is about $8.6 \cdot 10^{-4}$, against $2.2 \cdot 10^{-3}$ at $\frac12$ for one hat.
:::

::: solution exr:hilb-cosine
1. $\int_0^1 2 \cos n \pi x \cos m \pi x \, dx = \int_0^1 (\cos (n - m) \pi x + \cos (n + m) \pi x) \, dx$, which is $1$ for $n = m \ge 1$ and $0$ for $n \ne m$. And $\int_0^1 \sqrt2 \cos n \pi x \, dx = 0$. So the system is orthonormal. Let $f$ be orthogonal to all its functions, and let $F$ be the even extension of $f$ to $[-1, 1]$. Then $\int_{-1}^1 F \cos n \pi x = 2 \int_0^1 f \cos n \pi x = 0$ for $n \ge 0$, and $\int_{-1}^1 F \sin n \pi x = 0$, since the integrand is odd. Let $G(t) = F(t / \pi)$ on $[-\pi, \pi]$. Then $G$ is orthogonal to $\cos n t$ and $\sin n t$, so to each $e^{i n t}$. By @thm:hilb-trig-complete, $G = 0$ almost everywhere, so $f = 0$.
2. Orthonormality is the same computation with $\cos (n - m) \pi x - \cos (n + m) \pi x$. For completeness, use the odd extension of $f$: it is orthogonal to the sines by the assumption, and to the cosines and constants since the integrands are odd.
:::

::: solution exr:hilb-separable-converse
1. Two vectors of an orthonormal family have the distance $\sqrt2$. So the open balls of the radius $\frac{\sqrt2}{2}$ about them are disjoint. A countable dense set $D$ meets each ball. Choosing one point of $D$ in each ball gives a one to one map from the family into $D$, so the family is countable.
2. $s_n' = \sqrt2 \cos n \pi x$, so $\langle s_n, s_m \rangle = \int_0^1 2 \cos n \pi x \cos m \pi x = \delta_{nm}$ by @exr:hilb-cosine. Let $f \in H_0^1$ with $\langle s_n, f \rangle = 0$ for all $n$. Then $f'$ is orthogonal to $\cos n \pi x$ for $n \ge 1$, and $\int_0^1 f' = f(1) - f(0) = 0$. So $f'$ is orthogonal to the complete system of @exr:hilb-cosine, and $f' = 0$. Then $f(x) = \int_0^x f' = 0$.
:::

::: solution exr:hilb-lax-milgram-second
1. Let $u \in H_0^1$ and $c_n = \langle s_n, u \rangle$. By @thm:hilb-parseval, $u = \sum c_n s_n$ in $H_0^1$ and $\lVert u \rVert^2 = \sum c_n^2$. By part 2 of @prop:hilb-h01 the series also converges in $L^2$. In $L^2$ the $s_n$ are orthogonal, with $\int s_n^2 = \frac{1}{n^2 \pi^2}$. So
$$ \int_0^1 u^2 = \sum_n \frac{c_n^2}{n^2 \pi^2} \le \frac{1}{\pi^2} \sum_n c_n^2 = \frac{\lVert u \rVert^2}{\pi^2} , $$
with equality if and only if $c_n = 0$ for $n \ge 2$, as for $u = \sin \pi x$.
2. By part 1, $|\int u v| \le \pi^{-2} \lVert u \rVert \lVert v \rVert$, so $a_c$ is bounded with $C = 1 + |c| / \pi^2$. For $0 \le c < \pi^2$, $a_c(u, u) = \lVert u \rVert^2 - c \int u^2 \ge (1 - c / \pi^2) \lVert u \rVert^2$. For $c < 0$, $a_c(u, u) \ge \lVert u \rVert^2$. So $a_c$ is coercive. The functional $v \mapsto \int f v$ is bounded, as in @ex:hilb-lax-milgram-one, and @thm:hilb-lax-milgram gives exactly one weak solution.
:::

::: solution exr:hilb-lax-milgram-proof
Step 1. For fixed $u$, the map $v \mapsto a(u, v)$ is linear and bounded, with norm at most $C \lVert u \rVert$. By @thm:hilb-riesz-frechet there is exactly one vector $A u \in H$ with $a(u, v) = \langle A u, v \rangle$ for all $v$, and $\lVert A u \rVert \le C \lVert u \rVert$. By uniqueness, $A$ is linear. In the same way, let $w$ be the vector of $\ell$, so $\ell(v) = \langle w, v \rangle$ and $\lVert w \rVert = \lVert \ell \rVert$. The equation $a(u, v) = \ell(v)$ for all $v$ says $A u = w$.

Step 2. Fix $\rho > 0$, and let $T u = u - \rho (A u - w)$. Then $T u = u$ if and only if $A u = w$.

Step 3. Let $u, u' \in H$ and $z = u - u'$. Then $T u - T u' = z - \rho A z$, and
$$ \lVert z - \rho A z \rVert^2 = \lVert z \rVert^2 - 2 \rho \, a(z, z) + \rho^2 \lVert A z \rVert^2 \le (1 - 2 \rho \alpha + \rho^2 C^2) \lVert z \rVert^2 . $$
Take $\rho = \alpha / C^2$. Then the factor is $1 - \alpha^2 / C^2$, which lies in $[0, 1)$, since $\alpha \le C$ by $\alpha \lVert u \rVert^2 \le a(u, u) \le C \lVert u \rVert^2$. So $T$ is a contraction of the complete space $H$, and it has exactly one fixed point by @thm:cmap-banach.

For the bound, $\alpha \lVert u \rVert^2 \le a(u, u) = \ell(u) \le \lVert \ell \rVert \lVert u \rVert$.
:::

::: solution exr:hilb-separable
Suppose $H$ has a countable dense set $d_1, d_2, \ldots$. Remove each $d_k$ that is a combination of $d_1, \dots, d_{k-1}$. The rest is a finite or infinite sequence of linearly independent vectors, with the same span, so the span is dense. The Gram-Schmidt process turns it into a countable complete orthonormal system, as after @prop:hilb-zorn.

Conversely, let $(e_k)$ be a countable complete orthonormal system. Let $D$ be the set of the finite combinations $\sum_{k \le n} c_k e_k$ with $c_k$ in $\mathbb{Q}$, or in $\mathbb{Q} + i \mathbb{Q}$ for $\mathbb{K} = \mathbb{C}$. Then $D$ is countable. Let $x \in H$ and $\varepsilon > 0$. By @thm:hilb-parseval there is an $n$ with $\lVert x - \sum_{k \le n} \langle e_k, x \rangle e_k \rVert < \varepsilon$. Replace each $\langle e_k, x \rangle$ by a rational $c_k$ with $|c_k - \langle e_k, x \rangle| < \varepsilon / n$. This moves the sum by less than $\varepsilon$. So $D$ is dense.

For the last claim, let $n$ be the number of the $e_k$, finite or not. The map $x \mapsto (\langle e_k, x \rangle)_k$ is unitary from $H$ onto $\mathbb{K}^n$ or $\ell^2$, as we showed after @thm:hilb-parseval.
:::

::: solution exr:hilb-trig-complete
For $m \ne n$, $\langle e_m, e_n \rangle = \frac{1}{2\pi} \int_{-\pi}^{\pi} e^{i (n - m) x} \, dx = 0$, since $e^{i (n - m) x}$ has a primitive with period $2 \pi$. And $\langle e_n, e_n \rangle = 1$.

By @prop:hilb-perp-perp it is enough to show that the trigonometric polynomials $\sum_{|n| \le N} a_n e_n$ are dense. Let $f \in L^2[-\pi, \pi]$ and $\varepsilon > 0$.

1. Extend $f$ by $0$ to $\mathbb{R}$. By @thm:lsp-dense there is a continuous $g$ on $\mathbb{R}$ with compact support and $\lVert f - g \rVert < \varepsilon$ in $L^2[-\pi, \pi]$.
2. Let $0 < \delta < \pi$, and let $\varphi$ be the continuous function on $[-\pi, \pi]$ that is $1$ on $[-\pi + \delta, \pi - \delta]$, $0$ at $\pm \pi$ and linear between. Then $|g - \varphi g| \le \sup |g|$ on two intervals of length $\delta$, and $0$ elsewhere. So $\lVert g - \varphi g \rVert^2 \le \frac{\delta}{\pi} (\sup |g|)^2 < \varepsilon^2$ for a small $\delta$.
3. The function $h = \varphi g$ is continuous with $h(-\pi) = h(\pi) = 0$, so it extends to a continuous function on $\mathbb{R}$ with the period $2\pi$. By @cor:sw-trigonometric there is a trigonometric polynomial $T$ with $|h - T| < \varepsilon$ on $[-\pi, \pi]$, so $\lVert h - T \rVert \le \varepsilon$.

Together, $\lVert f - T \rVert < 3 \varepsilon$.
:::

::: solution exr:hilb-haar-complete
Write $I_m = [m 2^{-n}, (m + 1) 2^{-n})$ for $0 \le m < 2^n$. The space $V_n$ has the dimension $2^n$. The functions $1$ and $\psi_{j,k}$ with $j < n$ lie in $V_n$, they are orthonormal, and there are $1 + (1 + 2 + \dots + 2^{n - 1}) = 2^n$ of them. So they span $V_n$. Let $A f$ take the mean value of $f$ on each $I_m$. Then $A f \in V_n$, and $f - A f$ has the integral $0$ on each $I_m$, so it is orthogonal to $V_n$. By @thm:hilb-decomposition, $A f = P_{V_n} f$.

By @thm:lsp-dense, the step functions are dense in $L^2[0, 1]$. Each step function is a finite combination of indicators $\mathbf{1}_{[a, b)}$. Move $a$ and $b$ to the nearest points $m 2^{-n}$. The indicator changes on a set of measure at most $2^{-n}$, so its distance in $L^2$ to $V_n$ is at most $2^{-n/2}$. So the union of the $V_n$ is dense, and the Haar system is complete.
:::

::: solution exr:hilb-haar-step
1. $P_{V_n} f$ takes the mean value of $f$ on each interval $I$ of length $h = 2^{-n}$. On an interval inside $[0, a)$ or inside $[a, 1]$ it equals $f$. At most one interval $I$ contains $a$ in its interior. If $f = 1$ on a part $t h$ of $I$, then $P_{V_n} f = t$ on $I$, and the error on $I$ is $h (t (1 - t)^2 + (1 - t) t^2) = h t (1 - t) \le \frac h4$.
2. If $a = m / 2^n$, then $f \in V_n$, which is orthogonal to the $\psi_{j,k}$ with $j \ge n$. If only finitely many coefficients are nonzero, then $f \in V_N$ for some $N$, so $f$ is constant on the intervals of level $N$, and $a$ is a point $m / 2^N$. For $a = \frac13$, only the interval of level $j$ that contains $\frac13$ gives a nonzero coefficient. The binary digits of $\frac13$ are $0.0101\ldots$, so $\frac13$ lies at the distance $\frac{h}{3}$ from one end of this interval, where $h = 2^{-j}$. The coefficient is $2^{j/2} \cdot \frac h3 = \frac{2^{-j/2}}{3}$ for each $j$. Parseval checks it: $\frac19 + \sum_j \frac{2^{-j}}{9} = \frac13 = \lVert f \rVert^2$.
:::

::: solution exr:hilb-hilbert-forms
1. Fix $j$ and $n$. Take $x = e_j$ and $y_k = b_{jk}$ for $k \le n$, $y_k = 0$ for $k > n$. The hypothesis gives $\sum_{k \le n} b_{jk}^2 \le M \big( \sum_{k \le n} b_{jk}^2 \big)^{1/2}$, so $\big( \sum_{k \le n} b_{jk}^2 \big)^{1/2} \le M$ for each $n$. The same argument works for the columns.
2. Let $B_n(x, y) = \sum_{j, k \le n} b_{jk} x_j y_k$. It is bilinear, and $|B_n(x, y)| \le M \lVert x \rVert \lVert y \rVert$. If $x$ and $y$ have finitely many nonzero entries, then $B_n(x, y)$ is constant for large $n$. In general, let $\varepsilon > 0$, and cut $x$ and $y$ to finite sequences $x'$ and $y'$ with $\lVert x - x' \rVert < \varepsilon$ and $\lVert y - y' \rVert < \varepsilon$. Then
$$ |B_n(x, y) - B_n(x', y')| \le |B_n(x - x', y)| + |B_n(x', y - y')| \le M \varepsilon (\lVert y \rVert + \lVert x \rVert) $$
for each $n$. So $(B_n(x, y))$ is a Cauchy sequence, and it has a limit $B(x, y)$. The limit is bilinear and keeps the bound.
3. For fixed $x$, the map $y \mapsto B(x, y)$ is a bounded linear functional with norm at most $M \lVert x \rVert$. By @thm:hilb-riesz-frechet there is exactly one vector $A x$ with $B(x, y) = \langle A x, y \rangle$, and $\lVert A x \rVert \le M \lVert x \rVert$. By uniqueness, $A$ is linear. Then $(A x)_k = \langle A x, e_k \rangle = B(x, e_k) = \lim_n \sum_{j \le n} b_{jk} x_j$, and this series converges, since the $k$-th column lies in $\ell^2$. Two such maps give the same $\langle A x, y \rangle$ for all $y$, so they are equal. Hilbert's own example is $b_{jk} = 1/(j + k - 1)$, for which $M = \pi$ works. This is harder to prove.
:::

::: solution exr:hilb-gram-determinants
1. Let $p = \sum c_i u_i$ be the projection of $x$ on the span, and $d = x - p$. Replacing $x$ by $d$ subtracts $\sum c_i$ times column $i$ from the last column of the Gram matrix, and $\sum \overline{c_i}$ times row $i$ from the last row. This does not change the determinant. The Gram matrix of $u_1, \dots, u_n, d$ has the block form $\begin{pmatrix} G & 0 \\ 0 & \lVert d \rVert^2 \end{pmatrix}$, since $d \perp u_i$. So $\Gamma(u_1, \dots, u_n, x) = \Gamma(u_1, \dots, u_n) \lVert d \rVert^2$.
2. $v_n = u_n - P u_n$, where $P$ projects on the span of $u_1, \dots, u_{n-1}$. So $\lVert v_n \rVert^2$ is the squared distance of part 1, with $u_n$ in place of $x$.
3. $\Gamma(1) = 2$, $\Gamma(1, x) = \det \begin{pmatrix} 2 & 0 \\ 0 & 2/3 \end{pmatrix} = \frac43$, and $\Gamma(1, x, x^2) = \frac23 \det \begin{pmatrix} 2 & 2/3 \\ 2/3 & 2/5 \end{pmatrix} = \frac23 \cdot \frac{16}{45} = \frac{32}{135}$. So $\lVert v_1 \rVert^2 = \frac{4/3}{2} = \frac23$ and $\lVert v_2 \rVert^2 = \frac{32/135}{4/3} = \frac{8}{45}$. Directly, $\int_{-1}^1 (x^2 - \frac13)^2 = \frac25 - \frac49 + \frac29 = \frac{8}{45}$.
4. Let $M_n = \operatorname{span}\{u_1, \dots, u_n\}$, and let $m > n$. Then $p_m - p_n \in M_m$ and $x - p_m \perp M_m$. So $x - p_n = (x - p_m) + (p_m - p_n)$ is a sum of two orthogonal vectors, and $d_n^2 = d_m^2 + \lVert p_m - p_n \rVert^2$. So $(d_n^2)$ decreases. It is bounded below by $0$, so it converges, and $(p_n)$ is a Cauchy sequence. Its limit $p$ lies in the closed subspace $M$. For each $k$, $\langle u_k, x - p_n \rangle = 0$ for $n \ge k$, and so $\langle u_k, x - p \rangle = 0$ by continuity. So $x - p$ is orthogonal to the span of the $u_k$, and by continuity to $M$. By the uniqueness in @thm:hilb-decomposition, $p = P_M x$. Then $d_n \to \lVert x - p \rVert = \operatorname{dist}(x, M)$, and part 1 gives the formula for $d_n^2$.
:::

::: solution exr:hilb-legendre-errors
1. `GramSchmidt(10)` and `Legendre(10)` in `examples/N7/hilbert` do this in exact fractions. They give
$$ P_{10}(x) = \frac{1}{256} \big( 46189 x^{10} - 109395 x^8 + 90090 x^6 - 30030 x^4 + 3465 x^2 - 63 \big) , $$
and the test checks the leading coefficient $\frac{46189}{256}$. The coefficients add up to $256$, so $P_{10}(1) = 1$. With $\langle x^i, x^8 \rangle = \frac{2}{i + 9}$ for even $i$, the sum $\frac{46189}{19} - \frac{109395}{17} + \frac{90090}{15} - \frac{30030}{13} + \frac{3465}{11} - \frac{63}{9}$ is $0$.
2. With `Legendre(n)` and `Inner`, the coefficient is $a_n = \frac{2n + 1}{2} \langle P_n, |x| \rangle$, where $\langle x^i, |x| \rangle$ is $\frac{2}{i + 2}$ for even $i$. The error is $\frac23 - \sum_{k \le n} a_k^2 \frac{2}{2k + 1}$. The same errors come from `Best(MonomialGram(n), AbsMoments(n))`, as $\frac23 - \sum_i b_i c_i$. The results are as follows.

| $n$ | $a_n$ | $\lVert \lvert x \rvert - p_n \rVert^2$ | $\lVert \lvert x \rvert - p_n \rVert$ | $n^{3/2}$ times the error |
|---|---|---|---|---|
| 0 | $1/2$ | $1/6$ | $0.4082$ | |
| 2 | $5/8$ | $1/96$ | $0.1021$ | $0.289$ |
| 4 | $-3/16$ | $1/384$ | $0.0510$ | $0.408$ |
| 6 | $13/128$ | $25/24576$ | $0.0319$ | $0.469$ |
| 8 | $-17/256$ | $49/98304$ | $0.0223$ | $0.505$ |
| 10 | $49/1024$ | $147/524288$ | $0.0167$ | $0.530$ |
| 12 | $-75/2048$ | $363/2097152$ | $0.0132$ | $0.547$ |
| 14 | $957/32768$ | $61347/536870912$ | $0.0107$ | $0.560$ |
| 16 | $-1573/65536$ | $511225/6442450944$ | $0.00891$ | $0.570$ |
| 18 | $5291/262144$ | $5909761/103079215104$ | $0.00757$ | $0.578$ |
| 20 | $-9061/524288$ | $17631601/412316860416$ | $0.00654$ | $0.585$ |

The error for $n = 10$ is the $\frac{147}{524288}$ of the test. The last column grows more and more slowly, so the error falls about like $n^{-3/2}$. This is slow: the corner of $|x|$ at $0$ makes the coefficients small only like $n^{-3/2}$.
:::

::: solution exr:hilb-lean
Mathlib states the law for a real inner product space as `parallelogram_law_with_norm`, with the field `ℝ` as an explicit argument.

```lean
import Mathlib.Analysis.InnerProductSpace.Basic

example {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] (x y : E) :
    ‖x + y‖ ^ 2 + ‖x - y‖ ^ 2 = 2 * (‖x‖ ^ 2 + ‖y‖ ^ 2) :=
  parallelogram_law_with_norm ℝ x y
```

The code was checked with Lean 4.36.0 and Mathlib.
:::
