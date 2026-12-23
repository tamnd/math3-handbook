---
title: Solutions
---

## Check yourself

::: answer chk:hcov-opening
1. Each disc has the diameter $2h$, and there is one disc for each hexagon of area $\frac{3\sqrt3}{2} h^2$. So the limit is $4h^2 / \big( \frac{3\sqrt3}{2} h^2 \big) = \frac{8}{3\sqrt3} = 1.540$, the same as for the hexagons.
2. The squared diameter is $(1 + k^2) h^2$ and the area is $k h^2$, so the limit is $k + \frac1k$. It is at least $2$, with equality for the square, and it tends to infinity with $k$. Long thin pieces are expensive.
3. Let $d$ be the common diameter of the tiles, or the greatest diameter for the discs. Then $\sum_j d_j \ge \frac1d \sum_j d_j^2$. The sum on the right side stays near $d^2/a > 0$, and $d \to 0$.
:::

::: answer chk:hcov-normalized
1. $\omega_2 2^{-2} = \frac\pi4 = 0.785$ and $\omega_3 2^{-3} = \frac{4\pi}{3 \cdot 8} = \frac\pi6 = 0.524$. Both measures of a point are $0$, because the point covers itself with diameter $0$.
2. $\mathcal{H}^0(A) = 2$, the number of points. For $\delta < 1$ a set of the cover contains at most one of the points, so $\mathcal{H}^0_\delta(A) = 2$. For $\delta = \infty$ one set covers both, so $\mathcal{H}^0_\infty(A) = 1$.
3. Only $\mathcal{H}^s(A) \le 1$. The others keep their truth value under a positive factor.
:::

::: answer chk:hcov-isodiametric
1. $A_x$ is the one point $x$ for $0 \le x \le 1$, so its length is $0$. The result is the segment from $(0, 0)$ to $(1, 0)$. The area is $0$ before and after. The diameter falls from $\sqrt2$ to $1$, and so does the length of the segment. The symmetrization keeps the area but not the length.
2. The symmetrization needs sets $A_x$ with a length, and its lemma is for compact sets. The closure has the same diameter as $A$, and $|A| \le |K|$. So it is enough to prove the inequality for $K$.
3. $1 \le \frac\pi4 d^2$ gives $d \ge \frac{2}{\sqrt\pi} = 1.128$. The disc of area $1$ has this diameter.
4. The maximum of two numbers is at least their mean, and the mean $\frac12 \big( (b - a) + (d - c) \big)$ is at least $0$.
:::

::: answer chk:hcov-lebesgue
1. The surface consists of six squares of area $1$, which meet in segments. So $\mathcal{H}^2 = 6$. The surface is a null set for the volume, so $\mathcal{H}^3 = 0$.
2. $\theta = \frac14 \cdot \frac19 \cdot \frac12 = \frac{1}{72}$. The least $k$ with $(\frac{71}{72})^k < \frac12$ is $50$.
3. The isodiametric inequality gives the lower bound $|A| \le \mathcal{H}^n_\delta(A)$. Vitali's lemma is behind @lem:hcov-fill, and this lemma gives the upper bound.
:::

::: answer chk:hcov-besicovitch
1. Let $x$ and $y$ be the centers and $r$ the radius. Then $|x - y| > r$, and $|x|, |y| \le r$ because both balls contain $0$. Both $|x|$ and $|y|$ are positive, since otherwise $|x - y| \le r$. So in the triangle $0, x, y$ the side opposite to $0$ is longer than both others. The angle opposite to the longest side is the largest one, and here it is strictly larger than both others. The three angles add up to $180$ degrees, so the angle at $0$ is larger than $60$ degrees.
2. The largest radius is $2$, so the radius must be larger than $1.6$. This holds for the centers $4$ and $6$, with the radii $2$ and $1.9$. The center $9$ has exactly the radius $1.6$, so it cannot come first.
3. In step 2. The finite union $F$ is closed, so $U \setminus F$ is open, and each point of $A \setminus F$ is the center of small balls of $\mathcal{F}$ inside of $U \setminus F$.
:::

::: answer chk:hcov-differentiation
1. $\operatorname{supp} \mu = \{ 0 \}$. At $0$ the quotient is $\frac{2r}{1}$, so $D_\mu \nu(0) = 0$. All other points are outside of the support, so $S = \mathbb{R} \setminus \{ 0 \}$ and $\nu = \nu \llcorner S$.
2. For $x \notin L$ the quotient is $0$ for small $r$, so $D_\mu \nu(x) = 0$. For $x \in L$ it is $\frac{2r}{\pi r^2} \to \infty$. So $S = L$, and $\nu$ is singular.
3. The first one, $\nu(A) \le \sum_j \nu(\overline{B}_j)$. If the balls fill $A$ only up to a null set of $\mu$, then the rest of $A$ can have a positive measure for $\nu$.
:::

::: answer chk:hcov-densities
1. A small ball around $0$ contains $m$ pieces of length $r$, so the density is $\frac{mr}{2r} = \frac m2$. For $m \ge 3$ this is larger than $1$. The bounds hold for almost every point, and one point has $\mathcal{H}^1$ measure $0$.
2. The quotient is $\frac{\omega_n}{\omega_s} r^{n - s}$. So the density is $0$ for $s < n$, it is $1$ for $s = n$, and it is $\infty$ for $s > n$.
3. $\omega_0 = 1$ and the measure of $\overline{B}(x, r)$ tends to $\mu(\{ x \})$, so $\Theta^0(\mu, x) = \mu(\{ x \})$. The measure $\mathcal{H}^0$ counts points. If each point of $A$ has at least the mass $t$, then $\mu(A)$ is at least $t$ times the number of points. If each point has at most the mass $t$, then $\mu(A)$ is at most $t$ times this number. For an uncountable set the second bound is $\infty$.
:::

::: answer chk:hcov-vector-measures
1. $|\nu| = 3 \delta_0 + 2 \delta_1$, $\sigma(0) = 1$ and $\sigma(1) = -1$. The values at other points do not matter.
2. $\int \varphi \, d\mu_j = \varphi(\frac1j) \to \varphi(0)$, so $\mu = \delta_0$. For $[0, 1]$ the values are $1 \to 1$, and this is $\mu([0, 1])$, although the boundary contains $0$. The condition in @prop:hcov-weak-limits is sufficient but not necessary. For $(0, 1]$ we have $\mu_j(B) = 1$ and $\mu(B) = 0$, so the limit is wrong. For $[-1, 1]$ it is right.
3. Yes, with $\nu = 0$: $\varphi(\frac1j) - \varphi(0) \to 0$. The variations $|\nu_j| = \delta_{1/j} + \delta_0$ converge to $2 \delta_0$, but $|\nu| = 0$.
:::

::: answer chk:hcov-computing
1. A ball is skipped only if its center lies in a chosen ball. Otherwise the ball itself is chosen, and it contains its center.
2. The second one. Now $r_j \ge r_i$ for $i < j$, and there is no upper bound for $r_j / r_i$. The first inequality stays, because no chosen center lies in an earlier ball. Step 3 of the proof uses the second inequality. Without it a new ball can meet any number of earlier balls, as in @exr:hcov-greedy-random.
:::

## Exercises

::: solution exr:hcov-omega
$\Gamma(\frac32) = \frac{\sqrt\pi}{2}$, $\Gamma(2) = 1$, $\Gamma(\frac52) = \frac{3 \sqrt\pi}{4}$, $\Gamma(3) = 2$ and $\Gamma(\frac72) = \frac{15 \sqrt\pi}{8}$. So
$$ \omega_1 = 2 , \quad \omega_2 = \pi , \quad \omega_3 = \frac{4\pi}{3} = 4.189 , \quad \omega_4 = \frac{\pi^2}{2} = 4.935 , \quad \omega_5 = \frac{8 \pi^2}{15} = 5.264 . $$
For the recursion use $\Gamma(\frac{n+2}{2} + 1) = \frac{n+2}{2} \, \Gamma(\frac n2 + 1)$. Then
$$ \omega_{n+2} = \frac{\pi \cdot \pi^{n/2}}{\frac{n+2}{2} \, \Gamma(\frac n2 + 1)} = \frac{2\pi}{n+2} \, \omega_n . $$
:::

::: solution exr:hcov-polygon
On a line, and so on each side, $\mathcal{H}^1$ is the length. Two sides have at most one common point, and points have $\mathcal{H}^1$ measure $0$. So $\mathcal{H}^1(\partial P) = \ell$. A set of finite $\mathcal{H}^1$ measure has $\mathcal{H}^2$ measure $0$, so $\mathcal{H}^2(\partial P) = 0$.

By @thm:hcov-lebesgue $\mathcal{H}^2(P) = |P| = a$. The interior of $P$ contains a square with some side $h > 0$. This square contains $m$ disjoint parallel segments of length $h$ for every $m$. So $\mathcal{H}^1(P) \ge mh$ for every $m$, and $\mathcal{H}^1(P) = \infty$.
:::

::: solution exr:hcov-reuleaux-ratio
1. The areas for the diameter $1$ are $\frac{\pi - \sqrt3}{2}$ and $\frac\pi4$. The quotient is $\frac{2 (\pi - \sqrt3)}{\pi} = 2 - \frac{2\sqrt3}{\pi} = 0.8973$, so it is $89.7$ percent. The quotient is the same for every diameter.
2. The triangle of Reuleaux has three arcs with radius $1$ and angle $\frac\pi3$. Their total length is $\pi$. The circle with diameter $1$ has the length $\pi$ too. So the two lengths are equal, and only the areas differ.
:::

::: solution exr:hcov-half-disc
*Direction $(1, 0)$.* The chord at the height $y \in [0, 1]$ is the segment from $-\sqrt{1 - y^2}$ to $\sqrt{1 - y^2}$. Its midpoint is on the axis $x = 0$ already, so the result is $H$ itself.

*Direction $(0, 1)$.* The chord over $x \in [-1, 1]$ goes from $0$ to $\sqrt{1 - x^2}$. So the result is $\{ |y| \le \frac12 \sqrt{1 - x^2} \}$. This is the ellipse $x^2 + 4y^2 \le 1$ with the half axes $1$ and $\frac12$.

All three areas are $\frac\pi2$. The diameter is $2$ each time: the three sets lie in the closed unit disc, and they contain $(\pm 1, 0)$.
:::

::: solution exr:hcov-besicovitch-line
1. Choose a subfamily with the least number of intervals that covers $A$. Suppose that the point $p$ lies in three of them. Let $I = [a, b]$ be the one with the least left end, and let $J = [c, d]$ be the one with the greatest right end. Then $I \cup J \supset [a, p] \cup [p, d] = [a, d]$, and this contains all three intervals. So we can remove a third interval, or two of them if $I = J$. This contradicts the choice.
2. No interval of the subfamily contains another one, again by the choice. So if we sort them by their left ends, $a_1 < a_2 < \dots < a_m$, then also $b_1 < b_2 < \dots < b_m$. Suppose that $I_j$ and $I_k$ meet with $k \ge j + 2$. Then $a_k \le b_j$, and
$$ a_j < a_{j+1} < a_k \le b_j < b_{j+1} . $$
So $a_k$ lies in $I_j$, $I_{j+1}$ and $I_k$, against part 1. Hence the intervals with odd numbers are disjoint, and so are the intervals with even numbers.
3. Let $A = \{ 0, 2 \}$ with the intervals $[-1, 1]$ and $[1, 3]$. Each center lies only in its own interval, so we need both, and they have the common point $1$.
:::

::: solution exr:hcov-unbounded
1. Every interval $[0, 2k]$ contains $0$. So a family of disjoint intervals of $\mathcal{F}$ has at most one member. Finitely many families have only finitely many intervals together, and their union is bounded. But $A$ is unbounded. The interval $[0, 2k]$ has the center $k$ and the radius $k$, so all hypotheses of @thm:hcov-besicovitch hold except the bound for the radii.
2. The theorem still holds. Suppose that some ball of $\mathcal{F}$ with its center in $A$ has a radius $r \ge \operatorname{diam} A$. This ball contains $A$, and one family with one ball is enough. Otherwise all radii are less than $\operatorname{diam} A < \infty$. Then the theorem applies as it stands.
:::

::: solution exr:hcov-jung
1. The function $f(x) = \max_{y \in K} |x - y|$ is continuous, since $|f(x) - f(x')| \le |x - x'|$. It tends to infinity for $|x| \to \infty$. So it has a minimum $\varrho$. A point where $f$ takes this value is the center. Here $\varrho > 0$, because $K$ has the diameter $1$. We shift the center to $0$.

2. Let $T = \{ y \in K : |y| = \varrho \}$. It is compact and not empty. We show that $0$ is in its convex hull. The convex hull of a compact set in $\mathbb{R}^n$ is compact. If it does not contain $0$, let $p$ be its point nearest to $0$, and put $c = |p| > 0$ and $e = p / c$. Then $e \cdot y \ge c$ for all $y \in T$. Move the center to $\varepsilon e$ with $0 < \varepsilon < c$. The points $y \in K$ with $e \cdot y > \frac c2$ have
$$ |y - \varepsilon e|^2 = |y|^2 - 2 \varepsilon \, e \cdot y + \varepsilon^2 \le \varrho^2 - \varepsilon c + \varepsilon^2 < \varrho^2 . $$
The points $y \in K$ with $e \cdot y \le \frac c2$ form a compact set without points of $T$. So $|y| \le \varrho'$ holds on it with some $\varrho' < \varrho$, and $|y - \varepsilon e| \le \varrho' + \varepsilon < \varrho$ if $\varepsilon$ is small. For such $\varepsilon$ we have $f(\varepsilon e) < \varrho$, and this is impossible.

So $0 = \sum_{i=1}^m \lambda_i x_i$ with $x_i \in T$, $\lambda_i > 0$ and $\sum_i \lambda_i = 1$. Take such a sum with the least $m$. If $m > n + 1$, then there are numbers $\beta_i$, not all $0$, with $\sum_i \beta_i = 0$ and $\sum_i \beta_i x_i = 0$, since these are $n + 1$ linear equations for $m$ unknowns. Let $t$ be the largest number with $\lambda_i - t \beta_i \ge 0$ for all $i$. It exists, because some $\beta_i$ is positive. Then one of the numbers $\lambda_i - t \beta_i$ is $0$, and $0$ is a convex combination of fewer points. This contradicts the choice of $m$.

3. Since $\sum_i \lambda_i x_i = 0$,
$$ \sum_i \lambda_i |x_i - x_k|^2 = \sum_i \lambda_i \big( 2 \varrho^2 - 2 x_i \cdot x_k \big) = 2 \varrho^2 . $$
The term with $i = k$ is $0$, and the others are at most $\lambda_i$. So $2 \varrho^2 \le 1 - \lambda_k$. The sum over $k = 1, \dots, m$ is $2 m \varrho^2 \le m - 1$. Hence
$$ \varrho^2 \le \frac{m - 1}{2m} = \frac12 - \frac{1}{2m} \le \frac12 - \frac{1}{2(n + 1)} = \frac{n}{2n + 2} . $$

4. Let $x_1, \dots, x_{n+1}$ be the corners of a regular simplex with side $1$, for example the points $\frac{1}{\sqrt2} e_i$ in the hyperplane $\sum_i y_i = \frac{1}{\sqrt2}$ of $\mathbb{R}^{n+1}$. Let its center be $0$, so $\sum_i x_i = 0$ and $|x_i| = \varrho$ for all $i$. The sum of part 3 with $\lambda_i = \frac{1}{n+1}$ is now $\frac{n}{n+1} = 2 \varrho^2$, so $\varrho^2 = \frac{n}{2n+2}$. For every $z \in \mathbb{R}^n$
$$ \sum_i |x_i - z|^2 = (n + 1) ( \varrho^2 + |z|^2 ) , $$
so some corner has a distance of at least $\varrho$ from $z$. No ball with a smaller radius contains the simplex.
:::

::: solution exr:hcov-isodiametric-equality
For $n = 1$ the set $K$ is an interval of length $2$. This is a ball. Let $n \ge 2$.

1. $K$ is compact and convex and $K^s$ is the unit ball. So for $|x| \le 1$ the set $K_x$ is a segment of length $2H(x)$, and it consists of the numbers from $c(x) - H(x)$ to $c(x) + H(x)$. The points $x + (c(x) + H(x)) e$ and $-x + (c(-x) - H(x)) e$ belong to $K$. With $D = c(x) - c(-x)$ their distance gives
$$ 4 |x|^2 + (D + 2H(x))^2 \le 4 , \quad \text{so} \quad (D + 2H(x))^2 \le 4H(x)^2 \quad \text{and} \quad D \le 0 . $$
The same with $-x$ in the place of $x$ gives $-D \le 0$. So $D = 0$.

2. Let $H = H(x)$, $H' = H(z)$ and $D = c(x) - c(z)$. We can assume $D \ge 0$. The points $x + (c(x) + H) e$ and $-z + (c(-z) - H') e$ belong to $K$, and $c(-z) = c(z)$. So $|x + z|^2 + (D + H + H')^2 \le 4$. Since $|x + z|^2 = 2|x|^2 + 2|z|^2 - |x - z|^2$, we have $4 - |x + z|^2 = 2H^2 + 2H'^2 + |x - z|^2$. Hence
$$ 2D (H + H') \le D^2 + 2D (H + H') \le 2H^2 + 2H'^2 - (H + H')^2 + |x - z|^2 = (H - H')^2 + |x - z|^2 . $$
On a ball $\{ |x| \le \rho \}$ with $\rho < 1$ the function $H$ is Lipschitz, and it is at least $\sqrt{1 - \rho^2} > 0$. So there is a number $M$ with $|c(x) - c(z)| \le M |x - z|^2$ on this ball. Divide the segment from $x$ to $z$ into $k$ equal parts. Then $|c(x) - c(z)| \le k M (|x - z| / k)^2 \to 0$ for $k \to \infty$. So $c$ is a constant $c_0$ for $|x| < 1$.

Thus $K$ contains the points $x + te$ with $|x| < 1$ and $|t - c_0| \le H(x)$. Since $K$ is closed, it contains the closed unit ball around $c_0 e$. Suppose that $K$ has a point $y$ outside of this ball. The point of the ball opposite to $y$ has a distance larger than $2$ from $y$, against $\operatorname{diam} K = 2$. So $K$ is this ball.

3. Let $K_0 = K$, and let $K_i$ be the symmetrization of $K_{i-1}$ in the direction $e_i$. All $K_i$ are compact, with $|K_i| = \omega_n$ and $\operatorname{diam} K_i \le 2$. They are also convex: if $A$ is convex, then $A_{(1 - t) x + t z}$ contains $(1 - t) A_x + t A_z$, so the length $|A_x|$ is a concave function of $x$. By @thm:hcov-isodiametric the diameters are exactly $2$.

By the proof of the theorem $K_n$ lies in the closed unit ball around $0$. It is closed and has the full volume, so it is this ball. If a point of the ball were missing, then a small ball around it would be missing too, and this has a part of positive volume in the unit ball.

Now go backwards. Suppose that $K_i$ is a closed unit ball with the center $w$. Since $K_i$ is symmetric for the reflection in $e_i^\perp$, we have $w \in e_i^\perp$. A shift by $-w$ commutes with the symmetrization in the direction $e_i$. So the symmetrization of $K_{i-1} - w$ is the closed unit ball around $0$, and by part 2 the set $K_{i-1}$ is a ball. After $n$ steps we see that $K_0 = K$ is a ball.
:::

::: solution exr:hcov-line-density
1. For $x \in L$ we have $\mu(\overline{B}(x, r)) = 2r$, so the quotient is $\frac{2}{\omega_s} r^{1 - s}$. The density is $0$ for $s < 1$, it is $1$ for $s = 1$, and it is $\infty$ for $s > 1$. For $x \notin L$ small balls do not meet $L$, and the density is $0$ for every $s$.
2. For $r \ge a$ the ball cuts out a segment of length $2 \sqrt{r^2 - a^2}$. This is larger than $r$ if and only if $4 (r^2 - a^2) > r^2$, that is, $r > \frac{2a}{\sqrt3} = 1.155 \, a$. For $r < a$ the measure is $0$.
:::

::: solution exr:hcov-different-densities
Let $\nu = \mu / \mu(C)$. By scaling each interval of level $k$ has $\nu$ measure $2^{-k}$, and $(3^{-k})^s = 2^{-k}$. We show that $q(r) = \nu(\overline{B}(x, r)) / r^s$ has different upper and lower limits for $r \to 0$. The densities of $\mu$ are the same limits times the constant $\mu(C) / \omega_s$.

*End points.* Let $x$ be an end point of an interval of level $j$. By symmetry let it be the left one. To the left of $x$ there is a gap of length at least $3^{-j}$. For $k \ge j$ the ball with radius $3^{-k}$ contains the interval of level $k$ that begins at $x$, so $q(3^{-k}) \ge 1$. For $k > j$ let $r = 2 \cdot 3^{-k-1}$. The ball contains the left third of this interval of level $k$ and only one point of the right third. Its measure is $2^{-k-1}$, so
$$ q(r) = \frac{2^{-k-1}}{2^s \cdot 2^{-k-1}} = 2^{-s} = 0.6458 . $$
So the lower limit is at most $0.6458$, and the upper limit is at least $1$.

*Other points.* Write $x$ in base $3$ with the digits $0$ and $2$. Since $x$ is not an end point, the digits do not become constant. So for infinitely many $k$ the digits number $k + 1$ and $k + 2$ are $02$ or $20$. Let $I$ be the interval of level $k$ that contains $x$. Then $x$ divides $I$ in such a way that both parts have at most the length $\frac79 \cdot 3^{-k}$. The ball with radius $r = \frac79 \cdot 3^{-k}$ contains $I$, so $q(r) \ge (\frac97)^s = 1.172$.

On the other side, the gaps next to $I$ have at least the length $3^{-k}$. So for $r < 3^{-k}$ the ball meets no other interval of level $k$, and $q(r) \le 2^{-k} / r^s$. This tends to $1$ for $r \to 3^{-k}$. So the lower limit is at most $1$, and the upper limit is at least $1.172$.
:::

::: solution exr:hcov-spherical-segment
1. Let $\ell$ be the length of $E$. Divide $E$ into $m$ equal parts, and take the closed balls around their midpoints with the radius $\frac{\ell}{2m}$. They cover $E$, and $\omega_1 \cdot m \cdot \frac{\ell}{2m} = \ell$. For $m \to \infty$ the diameters tend to $0$, so $\mathcal{S}^1(E) \le \ell$.

For the other direction let sets $U_j$ cover $E$. Each $E \cap U_j$ lies in a closed segment of length at most $\operatorname{diam} U_j$. The lengths of segments that cover $E$ add up to at least $\ell$. Hence $\ell \le \mathcal{H}^1(E) \le \mathcal{S}^1(E) \le \ell$.

2. Let $T \colon V \to \mathbb{R}^m$ be an isometry. Let balls of $\mathbb{R}^m$ with the centers $y_j$ and the radii $r_j$ cover $T(A)$. Then the balls of $\mathbb{R}^n$ with the centers $T^{-1} y_j$ and the same radii cover $A$. So $\mathcal{S}^m(A) \le \mathcal{S}^m(T(A))$. By @thm:hcov-lebesgue in $\mathbb{R}^m$ the right side is equal to $\mathcal{H}^m(T(A))$, and this is $\mathcal{H}^m(A)$, since $T$ is an isometry. With $\mathcal{H}^m(A) \le \mathcal{S}^m(A)$ from @prop:hcov-spherical we get equality.
:::

::: solution exr:hcov-lost-mass
1. Let $\varphi \in C_c((0, 1))$. Its support begins at some $a > 0$, so $\int \varphi \, d\mu_j = 0$ for $\frac1j < a$. The limit in $\Omega$ is $0$. For $\varphi \in C_c(\mathbb{R})$ the number $j \int_0^{1/j} \varphi \, dx$ is a mean of $\varphi$ near $0$, and it tends to $\varphi(0)$. The limit in $\mathbb{R}$ is $\delta_0$. The mass $1$ goes to the boundary of $\Omega$.
2. Part 1 of @prop:hcov-weak-limits with $V = \Omega$ gives $\mu(\Omega) \le \liminf_j \mu_j(\Omega)$. Let $\varepsilon > 0$ and take the compact set $K$. Then $\mu_j(\Omega) \le \mu_j(K) + \varepsilon$, and by part 2 of the proposition
$$ \limsup_{j \to \infty} \mu_j(\Omega) \le \limsup_{j \to \infty} \mu_j(K) + \varepsilon \le \mu(K) + \varepsilon \le \mu(\Omega) + \varepsilon . $$
The number $\mu(K)$ is finite, so all these limits are finite. Let $\varepsilon \to 0$.
:::

::: solution exr:hcov-greedy-random
1. The package `examples/N20/covering` has a generator for random discs. With the start value $1$ the program finds the following numbers.

| $m$ | $100$ | $1000$ | $10000$ |
| --- | --- | --- | --- |
| chosen discs | $49$ | $76$ | $74$ |
| families | $3$ | $6$ | $6$ |

Other start values give $3$ or $4$ families for $m = 100$, and $5$ or $6$ for the two larger numbers. The bound of the proof is $81$. A disc of radius near $0$ is chosen only if no larger disc covers its center, so there are few small discs among the chosen ones.

2. All $m$ discs contain the point $0$, so any two of them meet. The disc number $i$ meets the horizontal axis in $[0, 2 \cdot 3^{-i}]$.

*Largest first.* The first disc has the center $\frac13$ and the radius $\frac13$. It contains all points $3^{-j}$. The program chooses one disc, and one family is enough.

*Smallest first.* The center $3^{-j}$ is not in a disc with a number $i > j$, since $3^{-j} \ge 3 \cdot 3^{-i} > 2 \cdot 3^{-i}$. So the program chooses all $m$ discs, and each needs its own family. The order by size is what bounds the number of families.
:::

::: solution exr:hcov-counting
1. $\kappa(B) = 0$ only for $B = \varnothing$, and $\lambda(\varnothing) = 0$.
2. Suppose that there is such an $f$. For $B = \{ x \}$ we get $f(x) = \int_{\{ x \}} f \, d\kappa = \lambda(\{ x \}) = 0$ for every $x$. So $f = 0$ and $\lambda = 0$, and this is false.
3. The theorem of Radon and Nikodym needs $\sigma$-finite measures. A countable union of sets with finite counting measure is countable, so $\kappa$ is not $\sigma$-finite on $\mathbb{R}$. @thm:hcov-differentiation needs a Radon measure. But $\kappa([0, 1]) = \infty$, and $[0, 1]$ is compact.
:::

::: solution exr:hcov-cantor-densities
Let $\nu = \mu / \mu(C)$, and let $F(t) = \nu([0, t])$. Then
$$ \frac{\mu(\overline{B}(x, r))}{\omega_s r^s} = \frac{\nu(\overline{B}(x, r))}{(2r)^s} . $$
An interval of level $k$ has the length $3^{-k}$ and $\nu$ measure $2^{-k} = (3^{-k})^s$. We use $F(t) \le t^s$ for $0 \le t \le 1$, which is a part of @exr:haus-hausdorff.

1. The ball with radius $3^{-k}$ around $x$ contains the interval of level $k$ of $x$. So the quotient for $r = 3^{-k}$ is at least $2^{-k} / (2^s \cdot 2^{-k}) = 2^{-s}$. At $x = 0$ the quotient is $F(r) / (2r)^s \le 2^{-s}$ for every $r \le 1$. So the upper density at $0$ is $2^{-s}$.

2. Let $x \in C$ and $0 < r < \frac13$. Let $I$ be the interval of the largest level $k$ that contains $\overline{B}(x, r) \cap C$. It exists, since this set has more than one point. Scale $I$ to $[0, 1]$. Then $\nu$ gets the factor $2^k$ and $r^s$ gets the same factor $3^{ks} = 2^k$, so the quotient does not change. Now the scaled ball meets both $[0, \frac13]$ and $[\frac23, 1]$ in points of $C$. By symmetry let $x \le \frac13$, and write $r$ for the scaled radius. Then $x + r \ge \frac23$, so $r \ge \frac13$. In the right third the ball reaches at most the length $x + r - \frac23 \le r - \frac13$. With $v = \min(3r - 1, 1)$ this gives
$$ \nu(\overline{B}(x, r)) \le \tfrac12 + \tfrac12 F(v) \le \tfrac12 (1 + v^s) \le \Big( \frac{1 + v}{2} \Big)^s \le \Big( \frac{3r}{2} \Big)^s , $$
because $t^s$ is a concave function. So the quotient is at most $(\frac34)^s = 0.8340$ for all $r < \frac13$.

3. Let $m \ge 1$. Suppose that the digits of $x$ in base $3$ after place $k$ are $0$ and then $m$ times $2$. Scale the interval $I$ of level $k$ of $x$ to $[0, 1]$. Then $\frac13 - 3^{-m-1} \le x \le \frac13$. The ball with the scaled radius $\frac23$ contains $[0, \frac13]$, and it contains $[\frac23, 1 - 3^{-m-1}]$. It misses at most one interval of measure $2^{-m-1}$. So the quotient is at least
$$ \frac{1 - 2^{-m-1}}{(4/3)^s} = \big( \tfrac34 \big)^s \big( 1 - 2^{-m-1} \big) . $$
The digits of $x$ are independent for $\nu$, and each of them is $0$ or $2$ with probability $\frac12$. Divide the places into blocks of length $m + 1$. A block is $0$ and then $m$ times $2$ with probability $2^{-m-1}$. The probability that none of the blocks after a given place has this form is $\prod (1 - 2^{-m-1}) = 0$. So for $\nu$-almost every $x$ there are infinitely many such $k$, and this holds for all $m$ at the same time. The radii $\frac23 \cdot 3^{-k}$ tend to $0$. Hence $\Theta^{*s}(\mu, x) \ge (\frac34)^s (1 - 2^{-m-1})$ for every $m$, and $m \to \infty$ gives equality in part 2.

4. By part 3 the upper density is $t = (\frac34)^s$ at almost every point of $C$. The other points form a null set for $\mu$ and for $\mathcal{H}^s$. So the theorem gives
$$ 0.8340 \cdot \mathcal{H}^s(C) \le \mu(C) \le 2^s \big( \tfrac34 \big)^s \, \mathcal{H}^s(C) = \big( \tfrac32 \big)^s \, \mathcal{H}^s(C) = 1.2915 \cdot \mathcal{H}^s(C) . $$
In truth $\mu(C) = \mathcal{H}^s(C)$. So neither constant is $1$, and a loss is possible in both directions.
:::

::: solution exr:hcov-cubes
1. $Q(x, r)$ is the closed ball for the norm $|x|_\infty = \max_i |x_i|$. The proof of @thm:hcov-besicovitch uses only the following facts.

- Steps 1, 2, 3 and 5 use the triangle inequality and $|tx| = |t| \, |x|$. In step 3 the points $y_i = 2 x_i / |x_i|$ and $z = \rho x_j / |x_j|$ are defined for every norm, and $|x_j - z| = |x_j| - \rho$ holds for every norm.
- Steps 2 and 3 use that a ball of radius $r$ has $r^n$ times the volume of the unit ball. The cube has the volume $(2r)^n$.

So the proof holds word for word with $|\cdot|_\infty$ in the place of $|\cdot|$, and it gives $9^n$ again.

2. The proof of @thm:hcov-fill-radon uses the covering theorem, and it uses that small closed balls around a point of an open set lie in this set. So it holds for cubes. The proofs of @lem:hcov-derivative-bounds and @thm:hcov-differentiation use only the filling theorem and general measure theory. The support of $\mu$ is the same set for cubes and for balls, since each cube contains a ball with the same center and the other way round. The limit in the part on Borel functions also holds: for $x_k \to x$ we have $\limsup_k 1_{Q(x_k, r)} \le 1_{Q(x, r)}$.

So the limit $D'(x) = \lim_{r \to 0} \nu(Q(x, r)) / \mu(Q(x, r))$ exists for $\mu$-almost every $x$. By @eq:hcov-decomposition for cubes, $D'$ is a density of the absolutely continuous part $\nu_a$ with respect to $\mu$, and the same is true for $D_\mu \nu$. By @thm:radn-radon-nikodym such a density is unique up to a null set of $\mu$.
:::

::: solution exr:hcov-lean
```lean
import Mathlib.Analysis.SpecialFunctions.Gamma.BohrMollerup
import Mathlib.MeasureTheory.Measure.Hausdorff

open MeasureTheory Measure

theorem square : (μH[2] : Measure (Fin 2 → ℝ)) = volume := by
  have h := hausdorffMeasure_pi_real (ι := Fin 2)
  simpa using h

theorem factor : Real.pi ^ ((2 : ℝ) / 2) / Real.Gamma ((2 : ℝ) / 2 + 1) / 2 ^ (2 : ℝ)
    = Real.pi / 4 := by
  norm_num [Real.Gamma_two]
```

1. The theorem `hausdorffMeasure_pi_real` of Mathlib is for `ι → ℝ` with any finite index type, and here the index type has two elements. The distance is the maximum of $|x_1 - y_1|$ and $|x_2 - y_2|$, and its balls are squares. A set of diameter $d$ for this distance lies in a square with side $d$, so its area is at most $d^2$. The square has this diameter, and squares tile the plane. So no factor appears.
2. The left side is $\pi^{s/2} / \Gamma(\frac s2 + 1) / 2^s$ for $s = 2$, and $\Gamma(2) = 1$.
:::

::: solution exr:hcov-many-balls
The number $\kappa$ is finite, because the balls of radius $\frac12$ around the points of $P$ are disjoint and lie in a bounded set.

1. Take $A = P$ and let $\mathcal{F}$ consist of the closed unit balls with centers in $P$. The point $p$ lies in no ball except its own, since the distances are larger than $1$. So all $\kappa$ balls are needed to cover $A$. All of them contain $0$, so a family of disjoint balls has at most one member. This gives $N(n) \ge \kappa$.
2. Let $|y| = 1$. If $|y - p| > 1$ for all $p \in P$, then $P \cup \{ y \}$ would be a larger set of the same kind. So there is a $p \in P$ with $|y - p| \le 1$. If $\gamma$ is the angle between $y$ and $p$, then $1 \ge |y - p|^2 = 2 - 2 \cos \gamma$. So $\cos \gamma \ge \frac12$ and $\gamma \le 60$ degrees.
3. Let $x$ belong to the cone, that is, $x \cdot p \ge \frac12 |x|$, and let $|x| = t \le 1$. Then
$$ \big| x - \tfrac12 p \big|^2 = t^2 - x \cdot p + \tfrac14 \le t^2 - \tfrac t2 + \tfrac14 \le \tfrac34 . $$
The last step holds since the convex function $t^2 - \frac t2$ is at most the larger one of its values $0$ and $\frac12$ at the ends of $[0, 1]$. So this part of the unit ball lies in the ball with the center $\frac12 p$ and the radius $\frac{\sqrt3}{2}$. By part 2 the $\kappa$ cones cover the whole space. So $\kappa$ balls of radius $\frac{\sqrt3}{2}$ cover the unit ball. The volumes give $\kappa \, (\frac{\sqrt3}{2})^n \ge 1$, and so $N(n) \ge \kappa \ge (\frac{2}{\sqrt3})^n$.
:::
