---
title: The monotonicity formula
---

Let $V$ be stationary, and look at the mass in the balls around a point $x$. For a plane through $x$ it is $\omega_m r^m$. For a stationary varifold the quotient of the mass and $r^m$ does not decrease when $r$ grows. This one fact controls densities, lower bounds for the area, and limits. The proof moves the space along the rays from $x$.

::: theorem thm:vrfd-monotonicity (Monotonicity formula) {lean="none: Mathlib has no varifolds"}
Let $V$ be a varifold in $U$ with mean curvature bounded by $\Lambda$, let $x \in U$ and $B(x, R) \subset U$. Then
$$ r \mapsto e^{\Lambda r} \, r^{-m} \, \lVert V \rVert(B(x, r)) $$ {#eq:vrfd-quotient}
does not decrease on $(0, R)$. For $0 < \rho < \sigma < R$ its increase from $\rho$ to $\sigma$ is at least
$$ \int_{(B(x, \sigma) \setminus B(x, \rho)) \times \mathbf{G}(n, m)} \frac{|P_{S^\perp}(y - x)|^2}{|y - x|^{m + 2}} \, dV(y, S) . $$ {#eq:vrfd-increase}
If $V$ is stationary, then the increase of $r^{-m} \lVert V \rVert(B(x, r))$ is equal to @eq:vrfd-increase.
:::

We call this the **monotonicity formula for area**. The integrand is $0$ where the tangent plane contains the direction to $x$. So the quotient is constant when the surface consists of rays from $x$.

::: proof
Let $x = 0$ and $\mu = \lVert V \rVert$. Let $\gamma \colon \mathbb{R} \to [0, 1]$ be of class $C^1$ and nonincreasing, with $\gamma = 1$ on $(-\infty, \frac12]$ and $\gamma = 0$ on $[1, \infty)$. For $0 < r < R$ take the field $X(y) = \gamma(\frac{|y|}{r}) y$. It is of class $C^1$, and its support lies in $\overline{B}(0, r) \subset U$. Let
$$ q(y, S) = \frac{|P_{S^\perp} y|^2}{|y|^2} \quad (q = 0 \text{ for } y = 0) , \qquad I(r) = \int \gamma \Big( \frac{|y|}{r} \Big) d\mu , \qquad J(r) = \int \gamma \Big( \frac{|y|}{r} \Big) q \, dV . $$

*The divergence.* We have $\operatorname{div}_S y = m$ and $y \cdot P_S y = |P_S y|^2 = |y|^2(1 - q)$. So
$$ \operatorname{div}_S X = m \gamma \Big( \frac{|y|}{r} \Big) + \gamma' \Big( \frac{|y|}{r} \Big) \frac{|y|}{r} (1 - q) = m \gamma \Big( \frac{|y|}{r} \Big) - (1 - q) \, r \, \frac{\partial}{\partial r} \gamma \Big( \frac{|y|}{r} \Big) . $$
The derivative in $r$ is bounded for $r$ in a compact interval, so we can integrate:
$$ \delta V(X) = m I(r) - r I'(r) + r J'(r) . $$ {#eq:vrfd-derivative-identity}

*The inequality.* From @eq:vrfd-derivative-identity we get $(r^{-m} I)' = r^{-m} J' - r^{-m-1} \delta V(X)$. By @eq:vrfd-bounded-curvature $|\delta V(X)| \le \Lambda \int \gamma(\frac{|y|}{r}) |y| \, d\mu \le \Lambda r I(r)$. Hence
$$ \big( e^{\Lambda r} r^{-m} I(r) \big)' \ge e^{\Lambda r} r^{-m} J'(r) \ge r^{-m} J'(r) \ge 0 , $$ {#eq:vrfd-smooth-monotone}
since $\gamma(\frac{|y|}{r})$ does not decrease in $r$. If $\delta V = 0$, then $(r^{-m} I)' = r^{-m} J'$.

*Integration.* Integrate @eq:vrfd-smooth-monotone from $\rho$ to $\sigma$. The right side is $\int g \, q \, dV$ with
$$ g(y) = \int_\rho^\sigma r^{-m} \frac{\partial}{\partial r} \gamma \Big( \frac{|y|}{r} \Big) dr = \Big[ r^{-m} \gamma \Big( \frac{|y|}{r} \Big) \Big]_{r = \rho}^{r = \sigma} + m \int_\rho^\sigma r^{-m-1} \gamma \Big( \frac{|y|}{r} \Big) dr . $$

*The limit.* Take a sequence of functions $\gamma$ that increases to the indicator function of $(-\infty, 1)$. Only the property $\gamma = 1$ near $0$ was used, so the transition may lie close to $1$. Then $I(r) \to \mu(B(0, r))$ for *every* $r \in (0, R)$. The functions $g$ are bounded by $3 \rho^{-m}$ and vanish outside $B(0, \sigma)$. Their limit is $0$ for $|y| < \rho$ and for $|y| \ge \sigma$. For $\rho \le |y| < \sigma$ it is $\sigma^{-m} + (|y|^{-m} - \sigma^{-m}) = |y|^{-m}$. So $\int g q \, dV$ tends to @eq:vrfd-increase by dominated convergence.
:::

@fig:vrfd-monotonicity shows the quotient for three surfaces.

::: figure fig:vrfd-monotonicity {fig=n20-vrfd-monotonicity width=0.95}
The quotient $\frac{\lVert V \rVert(B(x, r))}{\pi r^2}$ for three stationary surfaces in space. For a plane it is $1$. For the catenoid and a point of its neck it rises from $1$ to $2$. For three half-planes and a point at the distance $1$ from the edge it is $1$ up to $r = 1$, and then it rises to $\frac32$.
:::

::: corollary cor:vrfd-density (Density and support) {lean="none: Mathlib has no varifolds"}
Let $V$ have mean curvature bounded by $\Lambda$ in $U$.

1. At every $x \in U$ the density $\Theta^m(\lVert V \rVert, x)$ exists and is finite. If $B(x, r) \subset U$, then $\lVert V \rVert(B(x, r)) \ge e^{-\Lambda r} \, \Theta^m(\lVert V \rVert, x) \, \omega_m r^m$.
2. The density is upper semicontinuous: $x_j \to x$ in $U$ implies $\limsup_j \Theta^m(\lVert V \rVert, x_j) \le \Theta^m(\lVert V \rVert, x)$.
3. Suppose that $\Theta^m(\lVert V \rVert, x) \ge 1$ for $\lVert V \rVert$-almost every $x$, for example that $V$ is an integral varifold. Then this holds at every point $x$ of the support of $\lVert V \rVert$, and
$$ \lVert V \rVert(B(x, r)) \ge e^{-\Lambda r} \omega_m r^m \qquad \text{if } B(x, r) \subset U . $$ {#eq:vrfd-lower-mass}
The support $M$ has finite measure $\mathcal{H}^m$ on compact subsets of $U$, and an integral $V$ is $\mathbf{v}(M, \Theta^m(\lVert V \rVert, \cdot))$.
:::

::: proof
Let $\mu = \lVert V \rVert$. *Part 1.* The quotient @eq:vrfd-quotient has a limit for $r \to 0$, and $e^{\Lambda r} \to 1$. So $\frac{\mu(B(x, r))}{\omega_m r^m}$ has the same limit up to the factor $\omega_m$. Closed balls give the same limit, since $B(x, r) \subset \overline{B}(x, r) \subset B(x, (1 + \varepsilon) r)$ for every $\varepsilon > 0$. The limit is at most the quotient at $r$. For $B(x, r) \subset U$ use radii that increase to $r$.

*Part 2.* Let $B(x, 2r) \subset U$ and $|x_j - x| < r$. By part 1
$$ \Theta^m(\mu, x_j) \, \omega_m r^m \le e^{\Lambda r} \mu(B(x_j, r)) \le e^{\Lambda r} \mu \big( B(x, r + |x_j - x|) \big) . $$
For $j \to \infty$ the right side tends to at most $e^{\Lambda r} \mu(\overline{B}(x, r))$. Divide by $\omega_m r^m$ and let $r \to 0$.

*Part 3.* The points with density at least $1$ are dense in the support, since every ball around a point of the support has positive weight. By part 2 all points of the support have density at least $1$, and part 1 gives @eq:vrfd-lower-mass. By @thm:hcov-density-comparison $\mathcal{H}^m(M \cap K) \le \mu(K) < \infty$ for compact $K$. Let $V = \mathbf{v}(M', \theta)$ be integral. Up to a null set $M'$ is the set of points with positive density. So it is a subset of $M$ up to a null set, and all points of $M$ have positive density.
:::

A rectifiable varifold can be dense without filling anything, as in @ex:rcfb-dense. Part 3 excludes this for an integral varifold with bounded mean curvature: it lives on a closed set of locally finite area. Part 1 also shows that a stationary surface with integer multiplicity, through the center of a ball and with no boundary inside, has at least the area of a flat disc.

::: example ex:vrfd-three-halves (Three half-planes)
Let $V$ consist of three half-planes in $\mathbb{R}^3$ with a common edge and with angles of $120°$. It is stationary by @ex:vrfd-rays. A ball around a point of the edge contains three half-discs, so the density there is $\frac32$. Away from the edge the density is $1$ on the sheets.

This is not a whole number, and $V$ is integral all the same. The definition asks for whole numbers at almost every point, and the edge has the measure $\mathcal{H}^2$ zero. The density $\frac32$ at the edge is at least the limit of the densities $1$ nearby. So the example shows a jump in the direction that part 2 of @cor:vrfd-density allows.
:::

::: example ex:vrfd-catenoid (The quotient for a catenoid)
The catenoid $x_1^2 + x_2^2 = \cosh^2 x_3$ has $\vec H = 0$. Take the point $p = (1, 0, 0)$ of the neck. In cylindrical coordinates the area element is $\cosh^2 z \, d\omega \, dz$. The point $(\cosh z \cos \omega, \cosh z \sin \omega, z)$ lies in $B(p, r)$ if $\cosh^2 z - 2 \cosh z \cos \omega + 1 + z^2 < r^2$. The program `CatenoidRatio` of the package `varifolds` solves this for $\omega$ and integrates over $z$:

| $r$ | $0.1$ | $1$ | $2$ | $5$ | $10$ | $20$ |
| --- | --- | --- | --- | --- | --- | --- |
| quotient | $1.001$ | $1.113$ | $1.455$ | $1.749$ | $1.875$ | $1.948$ |

For $r \to 0$ the surface looks like its tangent plane. For $r \to \infty$ the two halves look like two parallel planes that come together after division by $r$: the height grows only like $\log r$. So the limit is $2$.
:::

::: check chk:vrfd-monotonicity
1. In the proof, which property of $\gamma$ makes $J' \ge 0$?
2. A stationary integral varifold in $B(0, 1)$ has the mass $1.9 \, \omega_m$. Which densities can the point $0$ have?
3. Let $V = \mathcal{H}^2 \llcorner D \otimes \delta_S$ for a disc $D \subset \mathbb{R}^2$ and a line $S$, with $n = 2$ and $m = 1$. Which density has $V$ at the points of $D$? Is $V$ stationary in the interior of $D$?
:::
