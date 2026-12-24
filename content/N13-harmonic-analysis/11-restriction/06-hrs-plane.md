---
title: The plane
---

The theorem of Stein and Tomas has the exponent $2$ on the surface. For $q < 2$ the two conditions of Section 11.3 allow larger $p$. In the plane they are also sufficient.

::: theorem thm:hrs-plane (Restriction to curves in the plane) {lean="none: Mathlib has no restriction estimates"}
Let $S$ be a smooth curve in $\mathbb{R}^2$. Let $\psi \ge 0$ be a continuous function on $S$ with compact support, such that $S$ has nonzero curvature at each point of $\operatorname{supp} \psi$, and let $\mu = \psi\sigma$. Let $1 \le p < \frac43$ and $1 \le q \le \frac{p'}{3}$. Then there is a constant $C$ with
$$ \lVert \hat f \rVert_{L^q(\mu)} \le C \, \lVert f \rVert_p \qquad (f \in \mathcal{S}(\mathbb{R}^2)) . $$ {#eq:hrs-plane}
:::

For the circle and $p = \frac43$ the bound fails for every $q$, by @eq:hrs-dual-bounds and because $E1 \notin L^4$. For $p = \frac65$ we have $\frac{p'}{3} = 2$, and this is the Stein-Tomas theorem for $n = 2$.

The proof uses that the exponents on the dual side are larger than $4$. The norm of $Eg$ in $L^{p'}$ is the square root of a norm of $(Eg)^2$, and the product of two integrals over $S$ is one integral over pairs of points. A pair of points of a curve has two parameters, as many as the plane has. So $(Eg)^2$ is the transform of a function on the plane, and no longer of a measure on a curve (@fig:hrs-plane).

::: figure fig:hrs-plane {fig=n13-hrs-plane width=0.95}
Left: a point $m$ with $0 < |m| < 2$ is the sum of two points of the unit circle in only one way, up to the order. Right: the sums $\omega + \omega'$ for pairs of $40$ equally spaced points of the circle. They fill the disc of radius $2$, and they are densest near the center and near the edge.
:::

::: proof thm:hrs-plane
*Reduction.* For $p = 1$ the bound is trivial, so let $p > 1$. The measure $\mu$ is finite, so Hölder's inequality reduces the claim to $q = \frac{p'}{3}$. We use finitely many functions $\eta_j$ as in @eq:hos-partition, with small supports. By rotations we can suppose that $S$ is a graph $\{(s, h(s)) : s \in I\}$ over a compact interval $I$, with $|h''| \ge c_0 > 0$ on $I$. By reflection we can take $h'' \ge c_0$. The density of $\mu$ with respect to $ds$ is bounded. So by @eq:hrs-dual-bounds it is enough to prove that
$$ \lVert Eg \rVert_{p'} \le C \, \lVert g \rVert_{L^{q'}(I)} , \qquad Eg(x) = \int_I e^{2\pi i (x_1 s + x_2 h(s))} \, g(s) \, ds , $$ {#eq:hrs-plane-dual}
for bounded Borel functions $g$ on $I$. Note that $4 < p' < \infty$.

*The square.* Let $D = \{(s, t) \in I \times I : s < t\}$ and $\Phi(s, t) = (s + t, \, h(s) + h(t))$. The product of two integrals is
$$ (Eg(x))^2 = 2 \iint_D e^{2\pi i x \cdot \Phi(s, t)} \, g(s) \, g(t) \, ds \, dt . $$
The map $\Phi$ has the Jacobian determinant $J(s, t) = h'(t) - h'(s) \ge c_0 (t - s) > 0$ on $D$. It is one-to-one on $D$: if $s + t = s' + t'$ and $s < s' < t' < t$, then $h(s) + h(t) > h(s') + h(t')$, because $h$ is strictly convex. The boundary of $D$ has measure $0$. So we can substitute $\xi = \Phi(s, t)$ on the interior of $D$ (@thm:cvar-change-of-variables). We get
$$ (Eg(x))^2 = 2 \int_{\mathbb{R}^2} e^{2\pi i x \cdot \xi} \, G(\xi) \, d\xi , \qquad G(\Phi(s, t)) = \frac{g(s) \, g(t)}{J(s, t)} , $$ {#eq:hrs-square-plane}
with $G = 0$ outside $\Phi(D)$.

*Hausdorff-Young.* Let $r$ be the dual exponent of $\frac{p'}{2}$. Then $1 < r < 2$, and by @cor:hip-hausdorff-young $\lVert Eg \rVert_{p'}^2 = \lVert (Eg)^2 \rVert_{p'/2} \le 2 \lVert G \rVert_r$. We substitute back:
$$ \lVert G \rVert_r^r = \iint_D |g(s)|^r |g(t)|^r \, J(s, t)^{1 - r} \, ds \, dt \le c_0^{1-r} \int_I \int_I |g(s)|^r \, |g(t)|^r \, |s - t|^{-(r-1)} \, ds \, dt . $$ {#eq:hrs-plane-energy}

*Hardy-Littlewood-Sobolev.* On the right there is the fractional integral of order $a = 2 - r$ in dimension $1$, applied to $\varphi = |g|^r$. Let $b = \frac{2}{3 - r}$. Then $\frac1b - \frac{1}{b'} = \frac2b - 1 = a$, and $1 < b < \frac1a$ because $1 < r < 2$. So @thm:hip-hls and Hölder's inequality bound the double integral by $\lVert \varphi \rVert_b \lVert T_a \varphi \rVert_{b'} \le C \lVert \varphi \rVert_b^2 = C \lVert g \rVert_{rb}^{2r}$. With $r = \frac{p'}{p' - 2}$ we find
$$ rb = \frac{2r}{3 - r} = \frac{p'}{p' - 3} = q' . $$
Altogether $\lVert Eg \rVert_{p'}^2 \le C \lVert g \rVert_{q'}^2$, which is @eq:hrs-plane-dual.
:::

Where does the curvature enter? It bounds the Jacobian from below by the distance of the two points. For a line $J = 0$, and all sums lie on one line. In $\mathbb{R}^3$ the pairs of points of a surface have four parameters, and each sum comes from a whole curve of pairs. The square then says less, and this proof does not solve the problem there.

::: check chk:hrs-plane
1. What is the largest $q$ in @thm:hrs-plane for $p = \frac54$?
2. For the unit circle $J$ in @eq:hrs-square-plane becomes $|{\sin(\theta' - \theta)}|$. Where is it $0$, and why does the proof use small arcs?
3. Which step fails for $p = \frac43$?
:::
