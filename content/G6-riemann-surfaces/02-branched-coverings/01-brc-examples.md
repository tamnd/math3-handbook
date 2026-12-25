---
title: Four maps
---

Each running surface of Chapter 1 comes with a map to $\mathbb{P}^1$. This section counts the preimages of a point under four such maps. In each case almost every point has the same number $n$ of preimages, and a few points have fewer.

## Powers on the sphere

Let $n \ge 1$ and let $f \colon \mathbb{P}^1 \to \mathbb{P}^1$ be $f(z) = z^n$, with $f(\infty) = \infty$. In the chart $u = 1/z$ at $\infty$ the map is again $u \mapsto u^n$, so $f$ is holomorphic. A point $w \ne 0, \infty$ has the $n$ preimages $a, a \zeta, \dots, a \zeta^{n-1}$, where $a^n = w$ and $\zeta = e^{2 \pi i / n}$. The points $0$ and $\infty$ have one preimage each. When $w = r e^{i t}$ runs once round the circle $|w| = r$, for $t$ from $0$ to $2 \pi$, the preimage $r^{1/n} e^{i t / n}$ runs from $r^{1/n}$ to $r^{1/n} \zeta$. So a loop round $0$ moves each preimage to the next, as in @fig:brc-opening for $n = 3$.

## The hyperelliptic surface of genus two

Let $X$ be the compact Riemann surface of $y^2 = x^5 - 1$ of Section 1.7. It is the affine curve of @prop:rsurf-hyperelliptic-chart with one more point $\infty_X$, the point $u = v = 0$ of the chart $v^2 = u - u^6$ of @eq:rsurf-second-chart, where $u = 1/x$ and $v = y/x^3$. The function $x$ is a holomorphic map $X \to \mathbb{P}^1$, with $x(\infty_X) = \infty$.

Let $\zeta = e^{2 \pi i / 5}$. A value $x_0 \in \mathbb{C}$ with $x_0^5 \ne 1$ has the two preimages $(x_0, \pm y_0)$, where $y_0^2 = x_0^5 - 1$ and $y_0 \ne 0$. Each of the five values $\zeta^k$ has one preimage $(\zeta^k, 0)$, and $\infty$ has the one preimage $\infty_X$. By @prop:rsurf-hyperelliptic-chart, $x$ has multiplicity $2$ at $(\zeta^k, 0)$. The same proposition for $v^2 = u - u^6$ gives multiplicity $2$ to $u$ at $\infty_X$, so $x = 1/u$ has a pole of order $2$ there. At each of the six points where the two preimages meet, the map $x$ looks like $z \mapsto z^2$.

## The Weierstrass function

Let $\Lambda = \mathbb{Z} \omega_1 + \mathbb{Z} \omega_2$ be a lattice (@def:ell-lattice), and let $\wp$ be its Weierstrass function (@def:ell-wp). It is elliptic, so it gives a function on the torus $\mathbb{C}/\Lambda$ (@def:ell-torus). Its only poles are the points of $\Lambda$, where it has the principal part $1/z^2$. So it is a holomorphic map $\wp \colon \mathbb{C}/\Lambda \to \mathbb{P}^1$, with $\wp(0) = \infty$.

::: proposition prop:brc-wp-degree (The function $\wp$ on the torus) {lean="none: Mathlib has no theorem that an elliptic function has as many zeros as poles"}
Each value $c \in \mathbb{P}^1$ is taken by $\wp$ at two points of $\mathbb{C}/\Lambda$, counted with multiplicity. The preimages of $\wp(z)$ are $z$ and $-z$. They coincide exactly at the four points with $2z \in \Lambda$, which are
$$ 0 , \quad \tfrac{1}{2} \omega_1 , \quad \tfrac{1}{2} \omega_2 , \quad \tfrac{1}{2} (\omega_1 + \omega_2) , $$ {#eq:brc-half-periods}
with the values $\infty$, $e_1$, $e_3$ and $e_2$ of @prop:ell-distinct-roots, each taken with multiplicity $2$.
:::

::: proof
The function $\wp$ is elliptic of order $2$, since its only pole in a fundamental parallelogram is the double pole at $0$. So it takes each value $c \in \mathbb{C}$ twice, counted with multiplicity (@thm:ell-zeros-poles). It takes $\infty$ only at $0$, with order $2$. Since $\wp$ is even, $\wp(-z) = \wp(z)$, so $z$ and $-z$ are preimages of $\wp(z)$. If they are distinct points of the torus, they are the two preimages, each with multiplicity $1$. They coincide when $-z \equiv z$, that is when $2z \in \Lambda$, which gives @eq:brc-half-periods. At $0$ the multiplicity is the order $2$ of the pole. At the three half periods, $\wp'$ has a simple zero (@prop:ell-distinct-roots), so $\wp - e_i$ has a zero of order $2$.
:::

So $\wp$ is two-to-one away from four points, and one-to-one at them (@fig:brc-wp). Section 2.7 reads $\mathbb{P}^1$ here as the quotient of the torus by $z \mapsto -z$.

::: figure fig:brc-wp {fig=g6-brc-wp width=0.8}
On the left, a fundamental parallelogram with the four points $2z \in \Lambda$ marked: $0$ at the corners and the three half periods. The points $z$ and $-z$ are drawn in the same colour. On the right, $\mathbb{P}^1$ with the four values $\infty$, $e_1$, $e_2$, $e_3$, each with one preimage.
:::

## The Fermat curves

Let $d \ge 2$ and let $C_d \subset \mathbb{P}^2$ be the Fermat curve $x^d + y^d = z^d$, which is smooth by @prop:rsurf-fermat-klein-smooth and connected by @exr:rsurf-fermat. Let $f \colon C_d \to \mathbb{P}^1$ be $f(x : y : z) = (x : z)$. It is defined at each point of $C_d$, since $x = z = 0$ forces $y^d = 0$. It is holomorphic: where $z \ne 0$ it is the function $x/z$, and where $x \ne 0$ it is $z/x$ in the chart at $\infty$.

The fibre over $(a : 1)$ consists of the points $(a : b : 1)$ with $b^d = 1 - a^d$. There are $d$ of them if $a^d \ne 1$, and one, $(a : 0 : 1)$, if $a^d = 1$. The fibre over $(1 : 0)$ consists of the points $(1 : \eta : 0)$ with $\eta^d = -1$, and there are $d$ of them. Near $(a : 0 : 1)$ with $a^d = 1$, the affine coordinate $y$ is a chart, since $\partial (x^d + y^d - 1) / \partial x = d a^{d-1} \ne 0$. From $x^d - 1 = -y^d$ we get $x - a = -y^d / g(x)$, where $g(x) = (x^d - 1)/(x - a)$ has $g(a) = d a^{d - 1} \ne 0$. So $x - a$ vanishes to order $d$ at this point. The map $f$ takes $d$ values once and all others $d$ times.

::: check chk:brc-examples
1. Find the preimages of $w = -8$ under $z \mapsto z^3$, and check that a half turn of $w$ round $0$ moves each of them by the angle $\pi / 3$.
2. Over which values of $x$ does the compact surface of $y^2 = x^5 - 1$ have one point? Why is $y$ not a chart at $\infty_X$?
3. For the Fermat cubic $x^3 + y^3 = z^3$, list the three points over $(1 : 0)$ and the three values with one preimage.
:::
