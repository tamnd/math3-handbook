---
title: Answers and solutions
---

## Check yourself

::: answer chk:mdns-opening
1. $q(0, 1) = 2^{-s} = 0.6458$, and $q(0, \frac23) = \frac12 (\frac34)^s = 4^{-s} = 0.4170$.
2. The part of $C$ in $[0, \frac13]$ is $\frac13 C$, and it carries half of the mass. The denominator halves too, because $3^{-s} = \frac12$.
3. For $r > 1$ the ball contains all of $C$, so $q(0, r) = (2r)^{-s}$. The density is a limit for $r \to 0$, and only small radii count.
:::

::: answer chk:mdns-density
1. It is $1$. A small ball around the corner contains two segments of the length $r$, so the quotient is $\frac{2r}{2r}$.
2. In the choice of the indices $i_1, i_2, \dots$ with $x \in F_k$. Then $F_k$ lies in the ball around $x$.
3. No. The upper density is at most $1$ at almost every point by @cor:hcov-density-bounds, and the lower density is not larger.
:::

::: answer chk:mdns-tangent-measures
1. $\operatorname{Tan}(\mu, x) = \{ c \, \delta_0 : c > 0 \}$, where $\delta_0$ is the point mass at $0$. All blow-ups at $x$ are the same multiple of $\delta_0$.
2. The limit $\nu$ can be $0$. Then it is not a tangent measure, and the choice $c_j = r_j^{-s}$ is not the right one for this sequence.
3. The points $a_j$ have their own bad measures, which depend on $j$. In a small set $\mathcal{D}_l$ all these measures are close to $\nu_{y,1}$. This gives one contradiction for all large $j$.
:::

::: answer chk:mdns-marstrand
1. At the start of the induction. In $\mathbb{R}^0$ all balls have the same mass, and this is $c r^s$ only for $s = 0$. The two lemmas have the hypothesis too.
2. The first one is made at a point $y$ that a ball outside the support touches. It gives a uniform measure on one side of a hyperplane. The second one moves the support into the hyperplane.
3. The left side. For small $|y|$ a multiple of $|y|$ is larger than a multiple of $|y|^2$. So such a behavior is excluded.
:::

::: answer chk:mdns-uniform
1. It is $\frac{4\pi}{3} r^3$, as long as the ball does not reach the other sheet.
2. For $r \ge \sqrt2$. The squared distance from a point of the lower sheet is $2(\varrho - 1)^2 + 2 \varrho v + 4 \varrho = 2 \varrho^2 + 2 + 2 \varrho v \ge 2$, with equality only at the vertex.
3. The four-corner set with $m = 1$. Its measure has a positive lower density by @prop:mdns-self-similar and a finite upper density, and it is purely unrectifiable by @thm:rcfb-four-corner.
:::

::: answer chk:mdns-frostman
1. For $0 < s \le \frac{\log 2}{\log 3}$. For the equality case see @exr:mdns-cantor-energy, and smaller exponents give weaker bounds for $r \le 1$. A larger $s$ is impossible by @thm:mdns-frostman.
2. A bounded open set at a positive distance from $A$ has measure $0$ for all large $k$, and so for the limit. The complement of the closed set $A$ is a countable union of such sets.
3. With $x = L u$ we get $I_{1/2} = L^2 L^{-1/2} \cdot \frac83 = \frac83 L^{3/2}$.
:::

::: answer chk:mdns-projections
1. In the statement $c_t < \infty$. The function $|\cos \theta|^{-t}$ is integrable near $\frac{\pi}{2}$ only for $t < 1$.
2. Only the direction $\theta$ orthogonal to the segment is exceptional, and its projection is a point. The set of the exceptional directions has dimension $0$. The proposition gives the bound $u$ for every $u > 0$, and this implies $0$ here, since the set is the same for all $u \in (0, 1]$.
3. No. It says that the length is positive. A compact set of positive length need not contain an interval.
:::

::: answer chk:mdns-furstenberg
1. If $\dim_H A \le 1$, then for $u = \dim_H A$ both are $u$. For smaller $u > 0$ the sharp bound is smaller, since $2u - \dim_H A < u$. If $\dim_H A > 1$, then they agree for no $u > 0$.
2. The terms are $1.5$, $1.25$ and $1.5$. The middle one is the smallest.
3. The plane contains all lines, and this family has dimension $2$. So $\mathbb{R}^2$ qualifies for all $s \le 1$ and $t \le 2$. One line $E$ meets each other line in at most one point. Only the family with the one element $E$ gives $\dim_H(E \cap \ell) > 0$, and this family has dimension $0$. So $E$ qualifies for no $t > 0$.
:::

::: answer chk:mdns-computing
1. The remainders are $\frac{5}{36}, \frac{5}{12}, \frac14, \frac34$, and then $\frac14$ again. So there are $4$ different ones.
2. The remainders are $\frac{1}{10}, \frac{3}{10}, \frac{9}{10}, \frac{7}{10}, \frac{1}{10}$, with the digits $0, 0, 2, 2$. So $F(\frac{1}{10}) = \frac18 + \frac{1}{16} + \frac{1}{16} F(\frac{1}{10})$, and $F(\frac{1}{10}) = \frac15$.
3. These pairs give $\infty$, since each end point has a positive mass. The measure $\nu$ has no point masses, so the pairs $x = y$ are a null set of $\nu \times \nu$.
:::

## Exercises

::: solution exr:mdns-three-radii
The masses are $F(\frac19) = \frac14$, $F(\frac29) = \frac14$ and $F(\frac13) = \frac12$. With $9^s = 4$ and $3^s = 2$ we get
$$ \begin{gathered} q(0, \tfrac19) = \tfrac14 \big( \tfrac92 \big)^s = 2^{-s} = 0.6458 , \quad q(0, \tfrac29) = \tfrac14 \big( \tfrac94 \big)^s = 4^{-s} = 0.4170 , \\ q(0, \tfrac13) = \tfrac12 \big( \tfrac32 \big)^s = 2^{-s} = 0.6458 . \end{gathered} $$
These are the two extreme values of @eq:mdns-extremes.
:::

::: solution exr:mdns-three-segments
At the common end a small ball contains three segments of length $r$, so the density is $\frac{3r}{2r} = \frac32$. At the other three ends it is $\frac12$. At all other points of $E$ a small ball contains a segment of length $2r$, and the density is $1$. The four exceptional points form a null set of $\mathcal{H}^1$. So $E$ is regular.
:::

::: solution exr:mdns-point-mass
Let $\mu = m \, \delta_a$ with $m > 0$. The product measure $\mu \times \mu$ is the mass $m^2$ at the pair $(a, a)$, and there $|x - y|^{-s} = \infty$. So $I_s(\mu) = \infty$ for every $s > 0$. For $\mu = m \, \delta_a + \rho$ the energy is at least the part of the pair $(a, a)$, so it is $\infty$ too. A finite energy excludes point masses.
:::

::: solution exr:mdns-segment-projection
The points of $A$ are $x_0 + t (\cos \alpha, \sin \alpha)$ with $0 \le t \le 1$. So $p_\theta(x) = p_\theta(x_0) + t \cos(\theta - \alpha)$, and $p_\theta(A)$ is an interval of length $|\cos(\theta - \alpha)|$. The dimension is $1$ if $\cos(\theta - \alpha) \ne 0$. For the one direction $\theta \in [0, \pi)$ that is orthogonal to $A$, the projection is a point, with length $0$ and dimension $0$.
:::

::: solution exr:mdns-square-corner
*The area.* The measure $r^{-2} \mu_{0,r}$ is Lebesgue measure on $[0, \frac1r]^2$. For $r \to 0$ it converges to Lebesgue measure on the quadrant $W = [0, \infty)^2$. By @prop:mdns-tangent-exists $\operatorname{Tan}(\mu, 0) = \{ c \, \mathcal{L}^2 \llcorner W : c > 0 \}$, where $\mathcal{L}^2$ is Lebesgue measure. It is not uniform: a ball around $0$ has the mass $\frac{\pi}{4} r^2$, and a small ball around an inner point of $W$ has the mass $\pi r^2$.

*The length.* The boundary near $0$ consists of two segments on the axes. As in @ex:mdns-corner, $\operatorname{Tan}(\mu, 0) = \{ c \, \mathcal{H}^1 \llcorner V : c > 0 \}$ with $V$ the union of the two rays $[0, \infty) \times \{ 0 \}$ and $\{ 0 \} \times [0, \infty)$. It is not uniform. The ball with radius $\sqrt2$ around $0$ has the length $2\sqrt2 = 2.83$. The ball with the same radius around $(1, 0)$ has the length $(\sqrt2 + 1) + 1 = 3.41$.
:::

::: solution exr:mdns-line-uniform
Let $\nu$ be $1$-uniform on $\mathbb{R}$ with the constant $c$. Suppose that $\operatorname{supp} \nu \ne \mathbb{R}$. The second case in the proof of @thm:mdns-marstrand then gives a $1$-uniform measure on a point, which does not exist. So $\operatorname{supp} \nu = \mathbb{R}$, and every interval $[a, b]$ with $a < b$ is a ball around a point of the support. Hence $\nu([a, b]) = \frac c2 (b - a)$, and $\nu$ is $\frac c2$ times Lebesgue measure.

For the counting measure of $\mathbb{Z}$ the ball $\overline{B}(k, r)$ around a whole number $k$ has the mass $2 \lfloor r \rfloor + 1$. It does not depend on $k$, so the measure is uniformly distributed. For $r < 1$ the mass is $1$. This is not $c r^s$ with $s > 0$.
:::

::: solution exr:mdns-uniform-support
Let $c$ be the constant of $\nu$ and $t = c/\omega_s$. For $x \in S$ the quotient $\nu(\overline{B}(x, r))/(\omega_s r^s)$ is $t$ for all $r$, so $\Theta^s(\nu, x) = t$. The set $A = S \cap \overline{B}(x, r)$ is compact, and it has the mass $c r^s \in (0, \infty)$. By @thm:hcov-density-comparison
$$ t \, \mathcal{H}^s(A) \le \nu(A) \le 2^s t \, \mathcal{H}^s(A) . $$
So $0 < \mathcal{H}^s(A) < \infty$, and $\dim_H A = s$. The set $S$ is the union of the sets $S \cap \overline{B}(x, k)$ for $k \ge 1$. By @prop:haus-countable-stability $\dim_H S = s$.
:::

::: solution exr:mdns-lower-upper
By @sec:mdns-opening the lower density is $\liminf_{r \to 0} q(x, r)$. Let $L \ge 1$. We show that almost every $x \in C$ has infinitely many places $m$ after which $L$ digits $0$ follow. Take the disjoint blocks of the places $M + (i - 1)L + 1, \dots, M + iL$ for $i = 1, \dots, J$. The intervals of the step $M + JL$ in which none of these blocks is zero have together the mass $(1 - 2^{-L})^J$. This tends to $0$ for $J \to \infty$. So for each $M$ almost every $x$ has such a block after the place $M$. The union of the null sets for all $M$ and $L$ is a null set.

Let $x$ have the digits $0$ at the places $m + 1, \dots, m + L$. Let $a$ be the left end of the interval of the step $m$ that contains $x$. Then $0 \le x - a \le 3^{-m-L}$. Put
$$ r = \tfrac23 \cdot 3^{-m} - 3^{-m-L} . $$
On the right $x + r \le a + \frac23 \cdot 3^{-m}$. So the ball meets the right half of the interval at most in one point. On the left of $a$ there is a gap of length at least $3^{-m} > r$. So the ball has at most the mass $\frac12 \cdot 2^{-m}$. With $(3^{-m})^s = 2^{-m}$ we get
$$ q(x, r) \le \frac{2^{-m}/2}{(2r)^s} = \frac12 \Big( \frac43 - 2 \cdot 3^{-L} \Big)^{-s} . $$
This holds for infinitely many $m$, so it bounds the lower density. Let $L \to \infty$. The bound tends to $\frac12 (\frac34)^s = 4^{-s}$.

By @exr:hcov-cantor-densities the upper density is $(\frac34)^s = 2 \cdot 4^{-s}$ at almost every point. So the two differ at least by the factor $2$.
:::

::: solution exr:mdns-sum-uniform
1. Let $S$ be the common support, and let $c_1$, $c_2$ be the constants. The support of the sum is $S$, and for $x \in S$ the ball $\overline{B}(x, r)$ has the mass $(c_1 + c_2) r^s$.
2. A ball around a point of one line has the mass $2r$ for $r < 1$. For $r \ge 1$ it has the mass $2r + 2 \sqrt{r^2 - 1}$. This does not depend on the point, so the sum is uniformly distributed. It is not $1$-uniform, since the quotient by $r$ is not constant.
3. Around the crossing point the ball has the mass $4r$. Around another point it has the mass $2r$ for small $r$. So the sum is not uniformly distributed, and not $1$-uniform.
:::

::: solution exr:mdns-energy-levels
For all $x, y$ we have $|x - y|^{-s} = s \int_{|x - y|}^\infty r^{-s-1} \, dr$, also for $x = y$, where both sides are $\infty$. By @thm:fub-tonelli we can exchange the integrals over $r$ and $y$:
$$ \int \frac{d\mu(y)}{|x - y|^s} = s \int_0^\infty \mu \{ y : |x - y| \le r \} \, \frac{dr}{r^{s+1}} . $$
Integrate over $x$. This is the formula.

Let $I_s(\mu) < \infty$. Then for $\mu$-almost every $x$ the inner integral is finite. For such an $x$ the integral over $[r, 2r]$ tends to $0$ for $r \to 0$. The mass of the ball increases with the radius, so
$$ s \int_r^{2r} \frac{\mu(\overline{B}(x, \varrho))}{\varrho^{s+1}} \, d\varrho \ge \mu(\overline{B}(x, r)) \, \big( r^{-s} - (2r)^{-s} \big) = (1 - 2^{-s}) \, \frac{\mu(\overline{B}(x, r))}{r^s} . $$
Hence $r^{-s} \mu(\overline{B}(x, r)) \to 0$.
:::

::: solution exr:mdns-product-energy
For $z = (x, y) \in \mathbb{R}^n \times \mathbb{R}^k$ we have $|z| \ge |x|$ and $|z| \ge |y|$. So $|z|^{-(s+t)} = |z|^{-s} |z|^{-t} \le |x|^{-s} |y|^{-t}$, where a zero in the denominator gives $\infty$. By @thm:fub-tonelli
$$ I_{s+t}(\mu \times \nu) \le \int \int \int \int \frac{d\mu(x) \, d\mu(x') \, d\nu(y) \, d\nu(y')}{|x - x'|^s \, |y - y'|^t} = I_s(\mu) \, I_t(\nu) . $$

Let $A$ and $B$ be compact and not empty. If both dimensions are positive, let $0 < s < \dim_H A$ and $0 < t < \dim_H B$. By @cor:mdns-energy-dimension there are finite measures $\mu \ne 0$ on $A$ and $\nu \ne 0$ on $B$ with finite energies $I_s(\mu)$ and $I_t(\nu)$. The measure $\mu \times \nu$ lives on the compact set $A \times B$ and has a finite energy of order $s + t$. So $\dim_H(A \times B) \ge s + t$. Now let $s$ and $t$ increase to the dimensions. If one dimension is $0$, say $\dim_H B = 0$, then the isometric copy $A \times \{ b \}$ of $A$ in $A \times B$ gives the inequality.
:::

::: solution exr:mdns-infinite-measure
By @exr:mdns-energy-levels there is a Borel set $A' \subset A$ with $\mu(A') = \mu(A) > 0$ and $\Theta^{*s}(\mu, x) = 0$ for all $x \in A'$. For every $t > 0$ the second part of @thm:hcov-density-comparison gives $\mu(A') \le 2^s t \, \mathcal{H}^s(A')$. So $\mathcal{H}^s(A') \ge \frac{\mu(A')}{2^s t}$ for every $t > 0$. Let $t \to 0$. Then $\mathcal{H}^s(A) \ge \mathcal{H}^s(A') = \infty$.
:::

::: solution exr:mdns-four-corner
1. For $r < 3$ the ball $\overline{B}(0, \frac r4)$ has a radius less than $\frac34$. So it meets only the square of the first level at $0$. There $F$ is $\frac14 F$ with a quarter of the mass. Hence $\lambda(\overline{B}(0, \frac r4)) = \frac14 \lambda(\overline{B}(0, r))$, and the quotient by $2 \cdot \frac r4$ is $Q(r)$.

2. The square $[0, \frac14]^2$ lies in the ball with the radius $\frac34$. The other squares meet this ball at most in the points $(\frac34, 0)$ and $(0, \frac34)$, which have no mass. So $Q(\frac34) = \frac14/\frac32 = \frac16$. The number $\frac{\sqrt{17}}{4} = 1.0308$ is the distance of $0$ from $(1, \frac14)$, the point of the square $[\frac34, 1] \times [0, \frac14]$ that is farthest from $0$. So this ball contains three squares, and $Q(\frac{\sqrt{17}}{4}) \ge \frac34 / \frac{\sqrt{17}}{2} = \frac{3}{2\sqrt{17}} = 0.3638$.

   By part 1 both values return at the radii divided by $4^k$. The measure $\mathcal{H}^1 \llcorner F$ is $\mathcal{H}^1(F) \, \lambda$ with $0 < \mathcal{H}^1(F) < \infty$. So its lower density at $0$ is at most $\frac16 \mathcal{H}^1(F)$, and its upper density is at least $0.3638 \, \mathcal{H}^1(F)$. There is no density.

3. The function `Corner` in `examples/N20/densities` starts with the unit square. If a square lies in the ball, it adds the mass. If the circle cuts the square, it goes on with the four smaller squares. At the last level the squares that are cut give the difference between the lower and the upper bound. A grid of radii in one period gives the smallest value $0.167$ and the largest value $0.364$. They are the two values of part 2.
:::

::: solution exr:mdns-cantor-energy
For $r \ge 1$ the mass is at most $1 \le 4 r^s$. Let $3^{-k-1} \le r < 3^{-k}$ with $k \ge 0$. The intervals of the step $k$ have the length $3^{-k}$, and the gaps between them have at least this length. An interval that meets three of them has at least the length $3 \cdot 3^{-k}$. The ball has the length $2r < 2 \cdot 3^{-k}$, so it meets at most two of them. Hence
$$ \nu(\overline{B}(x, r)) \le 2 \cdot 2^{-k} = 4 \cdot (3^{-k-1})^s \le 4 r^s . $$

For $0 < t < s$ the first part of @lem:mdns-energy with $M = 1$ and $b = 4$ gives $I_t(\nu) \le 1 + \frac{4t}{s - t} < \infty$. If $I_s(\nu)$ were finite, then $\mathcal{H}^s(C) = \infty$ by @exr:mdns-infinite-measure. But $\mathcal{H}^s(C)$ is finite.
:::

::: solution exr:mdns-plane-lines
1. For $y \in S$ the mass of a ball around $y$ depends only on the radius. By the layer-cake formula $\int e^{-t|z - y|^2} d\nu(z) = \int_0^\infty 2tr \, e^{-tr^2} c r \, dr = I(t)$ for all $y \in S$, and $0 < I(t) < \infty$. With $|z - y|^2 = |z|^2 - 2 z \cdot y + |y|^2$ this is the formula.

   Let $P_t$ be the probability measure $e^{-t|z|^2} \nu/I(t)$ and $E$ its mean. The mass of $\overline{B}(0, r)$ is $cr$. So for a function of $|z|$ we can integrate with $c \, dr$, and the substitution $u = \sqrt{t} \, r$ shows that the law of $\sqrt{t} \, |z|$ does not depend on $t$. It has the density $\frac{2}{\sqrt{\pi}} e^{-u^2}$ on $[0, \infty)$, and $E|z|^2 = \frac{1}{2t}$. Now use $|e^h - 1 - h - \frac{h^2}{2}| \le |h|^3 e^{|h|}$ for $h = 2t z \cdot y$. For fixed $y$ and $t \le 1$ the mean of the error is at most
$$ 8 t^{3/2} |y|^3 \, E \big[ (\sqrt{t} |z|)^3 e^{2 \sqrt{t} |z| |y|} \big] = O(t^{3/2}) . $$
Let $b_t = E z$, and let $M_t$ be the matrix with the entries $2t \, E(z_i z_j)$. It is symmetric with $M_t \ge 0$ and the trace $2t \, E|z|^2 = 1$. The formula becomes
$$ 1 + 2t \, b_t \cdot y + t \, y \cdot M_t y + O(t^{3/2}) = e^{t|y|^2} = 1 + t|y|^2 + O(t^2) , $$
so $2 b_t \cdot y + y \cdot M_t y \to |y|^2$ for each $y \in S$. The matrices $M_t$ are bounded. So $b_t \cdot y$ is bounded for each $y \in S$. The set $S$ contains two independent vectors, because it contains $0$ and lies in no line. So $b_t$ is bounded. A sequence $t_j \to 0$ gives limits $b$ and $M$ with the equation.

2. In coordinates in which $M$ is diagonal, with the entries $1 - \kappa$ and $\kappa$, the equation is $\kappa y_1^2 + (1 - \kappa) y_2^2 = 2 b \cdot y$. If $0 < \kappa < 1$, then $S$ is bounded. This is impossible, since $\nu(\overline{B}(0, r)) = cr$ is unbounded. Otherwise let $\kappa = 1$, after an exchange of the coordinates. Then $y_1^2 = 2 b_1 y_1 + 2 b_2 y_2$. For $b_2 \ne 0$ this is a parabola. For $b_2 = 0$ it says $y_1 \in \{ 0, 2b_1 \}$, and $S$ lies in one or two parallel lines. One line is excluded here.

3. Let $\Gamma$ be the parabola or the pair of lines. The density $\Theta^1(\nu, y)$ is $\frac c2$ for all $y \in S$. By @thm:hcov-density-comparison $\nu$ vanishes on the subsets of $S$ of length $0$. By @thm:rcfb-tangent $\mathcal{H}^1 \llcorner S$ has the density $1$ at almost every point of $S$. So the derivative of $\nu$ by $\mathcal{H}^1 \llcorner S$ is $\frac c2$ almost everywhere, and @thm:hcov-differentiation gives $\nu = \frac c2 \mathcal{H}^1 \llcorner S$. Hence $\mathcal{H}^1(S \cap \overline{B}(y, r)) = 2r$ for all $y \in S$ and $r > 0$.

   Let a component of $\Gamma$ contain points of $S$ and also other points. Then there is an end point $y \in S$ of an open arc of $\Gamma \setminus S$. For small $r$ the ball around $y$ contains two arcs of $\Gamma$ from $y$, each of length at most $\frac32 r$, and one of them has no points of $S$ except $y$. So $2r \le \frac32 r$, a contradiction. Hence $S$ is a union of components of $\Gamma$, and since it lies in no line, $S = \Gamma$. If $\Gamma$ is a pair of lines at distance $d$, then a ball of radius $r > d$ around a point of $S$ has the length $2r + 2\sqrt{r^2 - d^2} > 2r$. If $\Gamma$ is a parabola, then both branches from $y$ leave the ball. Each has at least the length $r$ in the ball, and more than $r$ because it is curved. Both contradict the length $2r$.

   So $S$ lies in a line. The balls of the plane around points of this line cut intervals out of it, and $\nu$ is a $1$-uniform measure on the line. By @exr:mdns-line-uniform $S$ is the whole line and $\nu = \frac c2 \mathcal{H}^1 \llcorner S$.
:::

::: solution exr:mdns-frostman-line
Let $h = \mathcal{H}^s_\infty(A)$. The function $\varphi$ increases, it is $0$ on the left of $A$ and $h$ on the right of $A$. For $a < b$ the subadditivity of the content gives
$$ 0 \le \varphi(b) - \varphi(a) \le \mathcal{H}^s_\infty(A \cap (a, b]) \le \frac{\omega_s}{2^s} (b - a)^s . $$
So $\varphi$ is continuous. By @thm:omeas-stieltjes there is a Borel measure $\mu$ with $\mu((a, b]) = \varphi(b) - \varphi(a)$. It has no point masses, and its total mass is $h$.

The complement of $A$ is a countable union of open intervals $(a, b)$. For $a < a' < b' < b$ the set $A \cap (a', b']$ is empty, so $\mu((a', b']) = 0$. Hence $\mu(\mathbb{R} \setminus A) = 0$. For a ball
$$ \mu(\overline{B}(x, r)) = \varphi(x + r) - \varphi(x - r) \le \frac{\omega_s}{2^s} (2r)^s = \omega_s r^s . $$

The measure $\mu/\omega_s$ satisfies @eq:mdns-frostman with the mass $h/\omega_s$. The bound of @thm:mdns-frostman for $n = 1$ is $h/(2^{1+s} \omega_s)$. So the order of the line gives a constant that is better by the factor $2^{1+s}$, and it needs no limit of measures.
:::

::: solution exr:mdns-lean
```lean
import Mathlib.Topology.MetricSpace.HausdorffDimension

open MeasureTheory MeasureTheory.Measure
open scoped NNReal ENNReal

variable {X : Type*} [MetricSpace X] [MeasurableSpace X] [BorelSpace X]

theorem mass_le {μ : Measure X} {d : ℝ} {b ε : ℝ≥0∞} (hb0 : b ≠ 0) (hb : b ≠ ⊤)
    (hε : 0 < ε) (h : ∀ U : Set X, Metric.ediam U ≤ ε → μ U ≤ b * Metric.ediam U ^ d)
    (E : Set X) : μ E ≤ b * μH[d] E := by
  have h1 : b⁻¹ • μ ≤ μH[d] := by
    refine le_hausdorffMeasure d _ ε hε fun U hU => ?_
    calc b⁻¹ * μ U ≤ b⁻¹ * (b * Metric.ediam U ^ d) := by gcongr; exact h U hU
      _ = Metric.ediam U ^ d := by
        rw [← mul_assoc, ENNReal.inv_mul_cancel hb0 hb, one_mul]
  have h2 : b⁻¹ * μ E ≤ μH[d] E := h1 E
  calc μ E = b * (b⁻¹ * μ E) := by
        rw [← mul_assoc, ENNReal.mul_inv_cancel hb0 hb, one_mul]
    _ ≤ b * μH[d] E := by gcongr

theorem le_dim {μ : Measure X} {d : ℝ≥0} {b ε : ℝ≥0∞} (hb0 : b ≠ 0) (hb : b ≠ ⊤)
    (hε : 0 < ε)
    (h : ∀ U : Set X, Metric.ediam U ≤ ε → μ U ≤ b * Metric.ediam U ^ (d : ℝ))
    {E : Set X} (hE : μ E ≠ 0) : (d : ℝ≥0∞) ≤ dimH E := by
  refine le_dimH_of_hausdorffMeasure_ne_zero fun h0 => hE ?_
  have h1 := mass_le hb0 hb hε h E
  rw [h0, mul_zero] at h1
  exact le_antisymm h1 zero_le
```

The first theorem is @thm:haus-mass-distribution. The library has the theorem `le_hausdorffMeasure` for the constant `1`: if `μ U ≤ ediam U ^ d` for all sets of small diameter, then `μ ≤ μH[d]`. We use it for the measure `b⁻¹ • μ` and multiply by `b` at the end. Here `b ≠ 0` and `b ≠ ⊤` give `b * b⁻¹ = 1` in `ℝ≥0∞`. In the second theorem `μH[d] E = 0` would imply `μ E = 0`. So the Hausdorff measure of `E` is not `0`, and `d` is at most the dimension.

The measure of the library is the one of N6, without the factor $\omega_s 2^{-s}$. So the constant here is `b`, and in this volume it is $b \, 2^s/\omega_s$.
:::

::: solution exr:mdns-lines-in-space
1. Let $z \ne 0$, and let $\beta$ be the angle between $z$ and $e$. In spherical coordinates around the axis $z$ the surface measure is $\sin \beta \, d\beta \, d\varphi$. With $u = \cos \beta$
$$ \int_{S^2} \frac{d\sigma(e)}{|z \cdot e|^t} = \frac{2\pi}{|z|^t} \int_{-1}^1 \frac{du}{|u|^t} = \frac{4\pi}{1 - t} \cdot \frac{1}{|z|^t} . $$

2. The map $p_e$ has the Lipschitz constant $1$ and maps into $\mathbb{R}$, so $\dim_H p_e(A) \le \min(\dim_H A, 1)$. Let $0 < t < \min(\dim_H A, 1)$, and take a finite measure $\mu \ne 0$ on $A$ with $I_t(\mu) < \infty$ (@cor:mdns-energy-dimension). Let $\mu_e$ be its image under $p_e$. By @thm:fub-tonelli and part 1
$$ \int_{S^2} I_t(\mu_e) \, d\sigma(e) = \frac{4\pi}{1 - t} \, I_t(\mu) < \infty . $$
So $I_t(\mu_e) < \infty$ and $\dim_H p_e(A) \ge t$ for almost every $e$. Take a sequence of $t$ that increases to $\min(\dim_H A, 1)$.

3. Take $\mu \ne 0$ on $A$ with $I_1(\mu) < \infty$. The computation of part 1 shows $\sigma \{ e : |z \cdot e| \le r \} \le 4\pi r/|z|$. As in the second part of the proof of @thm:mdns-projections, the lemma of Fatou gives
$$ \int_{S^2} \int \liminf_{j \to \infty} \frac{\mu_e(\overline{B}(u, 1/j))}{2/j} \, d\mu_e(u) \, d\sigma(e) \le 2\pi \, I_1(\mu) < \infty . $$
For almost every $e$ the lower derivative of $\mu_e$ is finite $\mu_e$-almost everywhere. By @lem:hcov-derivative-bounds $\mu_e$ vanishes on null sets. Since $\mu_e(p_e(A)) > 0$, the set $p_e(A)$ has positive length.

4. Let $A$ be a segment of length $1$ in the direction $v \in S^2$. Its dimension is $1$. The projection $p_e(A)$ is an interval of length $|v \cdot e|$. It is a point exactly for the $e$ orthogonal to $v$. These $e$ form a great circle, which has the dimension $1$.
:::
