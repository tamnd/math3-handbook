---
title: Homotopy
---

Many regions are not star-shaped, such as an annulus or a disc with a slit along a spiral. For them the right question is whether a closed curve can be moved inside the region until it becomes a point. The integral of a holomorphic function does not change under such a motion.

## Homotopic curves

We take all closed curves on $[0, 1]$, after a linear change of variable.

::: definition def:cint-homotopy (Homotopic closed curves)
Let $U \subseteq \mathbb{C}$ be open, and let $\gamma_0, \gamma_1 \colon [0, 1] \to U$ be continuous closed curves. A **homotopy of closed curves** from $\gamma_0$ to $\gamma_1$ in $U$ is a continuous map $H \colon [0, 1] \times [0, 1] \to U$ with
$$ H(s, 0) = \gamma_0(s) , \qquad H(s, 1) = \gamma_1(s) , \qquad H(0, t) = H(1, t) $$
for all $s, t \in [0, 1]$. If such a map exists, $\gamma_0$ and $\gamma_1$ are homotopic in $U$. A closed curve is null-homotopic in $U$ if it is homotopic in $U$ to a constant curve.
:::

::: lean def:cint-homotopy
:::

For each $t$ the curve $\gamma_t(s) = H(s, t)$ is closed. As $t$ runs from $0$ to $1$, these curves move from $\gamma_0$ to $\gamma_1$ inside $U$. They need only be continuous, so the proof below replaces them by polygons.

Homotopy is an equivalence relation on the closed curves in $U$. The map $H(s, t) = \gamma_0(s)$ gives reflexivity, and $H(s, 1 - t)$ goes back from $\gamma_1$ to $\gamma_0$. For a homotopy $K$ from $\gamma_1$ to $\gamma_2$, run $H(s, 2t)$ for $t \le \frac12$ and $K(s, 2t - 1)$ for $t \ge \frac12$.

::: example ex:cint-straight-homotopy (Straight homotopies)
Let $\gamma_0$ and $\gamma_1$ be closed curves in $U$, and suppose that $U$ contains the segment $[\gamma_0(s), \gamma_1(s)]$ for each $s$. Then
$$ H(s, t) = (1 - t) \, \gamma_0(s) + t \, \gamma_1(s) $$ {#eq:cint-straight-homotopy}
is a homotopy in $U$. For example, let $U = \mathbb{C} \setminus \{0\}$, let $\gamma_0$ be the ellipse $a \cos 2\pi s + i b \sin 2\pi s$ with $a, b > 0$, and let $\gamma_1 = C(0, 1)$. The point $H(s, t)$ has the real part $((1 - t) a + t) \cos 2\pi s$ and the imaginary part $((1 - t) b + t) \sin 2\pi s$. The two factors before the cosine and the sine are positive, so $H(s, t) \ne 0$.
:::

@fig:cint-homotopy shows a straight homotopy.

::: figure fig:cint-homotopy {fig=n5-cint-homotopy width=0.5}
A homotopy in $\mathbb{C} \setminus \{0\}$ from the curve $\gamma_0(s) = (1 + 0.4 \cos 6\pi s) e^{2\pi i s}$ to the circle $\gamma_1 = C(0, 0.6)$. The curves $\gamma_t$ for $t = 0.25$, $0.5$ and $0.75$ lie between them, and the thin segments are the paths $t \mapsto H(s, t)$ for $12$ values of $s$. All the curves stay at a distance at least $0.6$ from the point $0$.
:::

## Homotopic curves give the same integral

::: theorem thm:cint-homotopy (Cauchy's theorem for homotopic curves) {lean="none: Mathlib has no homotopy form of the theorem of Cauchy"}
Let $U$ be open and $f$ holomorphic on $U$. Let $\gamma_0$ and $\gamma_1$ be closed piecewise smooth curves that are homotopic in $U$. Then
$$ \oint_{\gamma_0} f(z) \, dz = \oint_{\gamma_1} f(z) \, dz . $$ {#eq:cint-homotopy}
:::

::: proof
Let $H$ be a homotopy from $\gamma_0$ to $\gamma_1$ in $U$. Its image $K$ is compact by @thm:mcont-compact-image. If $U \ne \mathbb{C}$, the distance from $z$ to $\mathbb{C} \setminus U$ is a continuous positive function on $K$. By @thm:mcont-extreme-value it has a positive minimum $\delta$, and then $D(z, \delta) \subseteq U$ for each $z \in K$. If $U = \mathbb{C}$, take $\delta = 1$.

The map $H$ is uniformly continuous on the compact square, by @thm:mcont-heine-cantor. So there is an integer $n$ with $|H(s, t) - H(s', t')| < \delta$ whenever $|s - s'| \le \frac1n$ and $|t - t'| \le \frac1n$. Let
$$ z_{j, k} = H \big( \tfrac{j}{n}, \tfrac{k}{n} \big) , \qquad D_{j, k} = D(z_{j, k}, \delta) \qquad (0 \le j, k \le n) . $$
The map $H$ takes the small square $[\frac{j}{n}, \frac{j + 1}{n}] \times [\frac{k}{n}, \frac{k + 1}{n}]$ into the disc $D_{j, k}$, which lies in $U$. On each such disc $f$ has a primitive, by @thm:cint-cauchy-disc.

For each $k$ let $P_k$ be the closed polygon $[z_{0, k}, z_{1, k}, \dots, z_{n, k}]$. It is closed, since $z_{n, k} = H(1, \frac{k}{n}) = H(0, \frac{k}{n}) = z_{0, k}$. Let $\sigma_{j, k}$ be the closed polygon
$$ \sigma_{j, k} = [z_{j, k}, \, z_{j + 1, k}, \, z_{j + 1, k + 1}, \, z_{j, k + 1}, \, z_{j, k}] \qquad (0 \le j, k < n) . $$
Its four corners lie in the convex disc $D_{j, k}$, so the whole polygon lies there, and $\oint_{\sigma_{j, k}} f = 0$. Add these integrals over $j = 0, \dots, n - 1$ for a fixed $k$. The side $[z_{j + 1, k}, z_{j + 1, k + 1}]$ of $\sigma_{j, k}$ appears reversed in $\sigma_{j + 1, k}$, and the two integrals cancel. The first and the last vertical sides are $[z_{0, k + 1}, z_{0, k}]$ and $[z_{n, k}, z_{n, k + 1}]$, which are reverses of each other, since $z_{n, \cdot} = z_{0, \cdot}$. What is left is the lower sides, which form $P_k$, and the upper sides, which form $P_{k + 1}$ reversed. So
$$ 0 = \sum_{j = 0}^{n - 1} \oint_{\sigma_{j, k}} f = \oint_{P_k} f - \oint_{P_{k + 1}} f . $$

It remains to compare $\gamma_0$ with $P_0$. Let $\gamma_0^j$ be the piece of $\gamma_0$ on $[\frac{j}{n}, \frac{j + 1}{n}]$. It lies in $D_{j, 0}$, and so does the segment $[z_{j, 0}, z_{j + 1, 0}]$. The primitive of $f$ on this disc gives $\int_{\gamma_0^j} f = \int_{[z_{j, 0}, z_{j + 1, 0}]} f$, by @thm:cint-primitive-integral. The sum over $j$ is $\oint_{\gamma_0} f = \oint_{P_0} f$. In the same way $\oint_{\gamma_1} f = \oint_{P_n} f$. The chain of equal integrals from $P_0$ to $P_n$ gives @eq:cint-homotopy.
:::

The homotopy theorem finishes @ex:cint-estimate. Two circles $C(0, R_1)$ and $C(0, R_2)$ with $R_1, R_2 > 1$ are homotopic in the region $|z| > 1$ by @eq:cint-straight-homotopy. So the integral of $1/(z^2 + 1)$ is the same on all these circles, and it is $0$.

## Simply connected regions

::: definition def:cint-simply-connected (Simply connected region)
A region $U$ is a **simply connected region** if every closed curve in $U$ is null-homotopic in $U$.
:::

::: lean def:cint-simply-connected
:::

Every star-shaped region is simply connected. If $U$ is star-shaped about $c$ and $\gamma$ is a closed curve in $U$, then $H(s, t) = (1 - t) \gamma(s) + t c$ lies on the segment from $\gamma(s)$ to $c$, so it lies in $U$. This covers discs, half planes, convex regions and the slit plane $\mathbb{C} \setminus (-\infty, 0]$. The image of a simply connected region under a continuous map with a continuous inverse is again simply connected: compose the homotopy with the map.

::: theorem thm:cint-simply-connected (Cauchy's theorem for simply connected regions) {lean="none: rests on thm:cint-homotopy"}
Let $U$ be a simply connected region and $f$ holomorphic on $U$. Then $\oint_\gamma f(z) \, dz = 0$ for every closed piecewise smooth curve $\gamma$ in $U$, and $f$ has a primitive on $U$.
:::

::: proof
The curve $\gamma$ is homotopic in $U$ to a constant curve, whose integral is $0$. By @thm:cint-homotopy, $\oint_\gamma f = 0$. Then @thm:cint-primitive-exists gives the primitive.
:::

A region with a hole is not simply connected. @fig:cint-hole shows the annulus $A = \{ 1 < |z| < 2 \}$ and the circle $C(0, \frac32)$ in it. The function $1/z$ is holomorphic on $A$, and its integral along the circle is $2\pi i \ne 0$. If the circle were null-homotopic in $A$, @thm:cint-homotopy would give $0$. So $A$ is not simply connected. The same argument works for the punctured disc and for $\mathbb{C} \setminus \{0\}$.

::: figure fig:cint-hole {fig=n5-cint-hole width=0.42}
The annulus $1 < |z| < 2$ with the circle $C(0, 1.5)$. The integral of $1/z$ along the circle is $2\pi i$, so the circle is not null-homotopic in the annulus. The dashed circles are the curves $s \mapsto 1.5 (1 - t) e^{2\pi i s}$ of the straight homotopy to the centre, for $t = \frac13$ and $t = \frac23$. For $t \ge \frac13$ they leave the annulus.
:::

::: corollary cor:cint-log-simply-connected (Logarithms and roots)
Let $U$ be a simply connected region and $f$ holomorphic on $U$ with no zeros. Then there is a holomorphic $g$ on $U$ with $e^{g} = f$. For each integer $m \ge 2$ there is a holomorphic $h$ on $U$ with $h^m = f$.
:::

::: proof
Chapter 4 proves that the derivative of a holomorphic function is holomorphic (@thm:cif-derivative-formula), and that proof does not use this corollary. So $f'/f$ is holomorphic on $U$, and by @thm:cint-simply-connected it has a primitive $G$. Then
$$ \big( f e^{-G} \big)' = f' e^{-G} - f G' e^{-G} = \big( f' - f \cdot \tfrac{f'}{f} \big) e^{-G} = 0 . $$
A function with the derivative $0$ on a region is constant (@thm:hol-zero-derivative), so $f e^{-G} = c$ with $c \ne 0$. The exponential function takes every value except $0$ (Chapter 2), so $c = e^b$ for some $b$. Then $g = G + b$ has $e^g = f$. Put $h = e^{g/m}$. Then $h^m = e^{g} = f$.
:::

::: lean cor:cint-log-simply-connected
:::

A logarithm $g$ of $f$ is unique up to an added constant $2\pi i k$, since $e^{g_1 - g_2} = 1$ on a region forces $g_1 - g_2$ to be a continuous function with values in $2\pi i \mathbb{Z}$ (@prop:mcon-constant). On $\mathbb{C} \setminus \{0\}$ the function $z$ has no logarithm (@prop:cps-no-global-log), which is one more proof that $\mathbb{C} \setminus \{0\}$ is not simply connected.

Topology calls the homotopy classes of closed curves the elements of the fundamental group, and a region is simply connected when this group has one element. Chapter 10 shows that for a region of the plane, simply connected means that every holomorphic function has a primitive. It also means that no closed curve has a nonzero index about a point outside the region.

::: check chk:cint-homotopy
1. Write down a homotopy from $C(0, 1)$ to $C(3, 1)$ in $\mathbb{C}$. Can it avoid the point $0$?
2. Is the slit annulus $\{ 1 < |z| < 2 \} \setminus [-2, -1]$ simply connected? Give a reason.
3. Is $\mathbb{C} \setminus \{0\}$ simply connected?
:::
