---
title: Solutions
---

## Check yourself

::: answer chk:lipf-opening
1. The zero map, because the slope is $0$ in the directions $(1, 0)$ and $(0, 1)$. The point $(1, 1)$ shows that it is not the derivative: $g(t, t) = \frac t2$.
2. Not on $[-1, 1]$: the quotient for $0$ and $h > 0$ is $h^{-1/2}$. On $[1, \infty)$ it has the constant $\frac12$, the largest value of its derivative.
3. All signs are $-1$, so $f'(x) = -\sum_j 2^{-j} = -1$.
:::

::: answer chk:lipf-extension
1. For $A = \varnothing$ the infimum in @eq:lipf-mcshane is $+\infty$. The proof takes a point $a_0 \in A$ to show that the infimum is a real number.
2. For $x \in [0, 1]$, where $F^+(x) = F^-(x) = x$. For $x > 1$ we have $F^+(x) = \min(x, x) = x$ and $F^-(x) = \max(-x, 2 - x) = 2 - x < x$. For $x < 0$ we have $F^+(x) = |x|$ and $F^-(x) = x$.
3. The common center $y_i$ itself, since all radii are at least $0$.
:::

::: answer chk:lipf-rademacher
1. Only at $0$. With $F = \{0\}$ it is the function $d$. Each $x \ne 0$ has the only nearest point $0$, and at $0$ the slopes are $1$ in all directions.
2. The factor $r^{1 - n/p}$ and Morrey's inequality. For $p = n$ the exponent is $0$, and the inequality fails, as @ex:lipf-poles shows.
3. No. By @thm:lipf-rademacher the derivative has a norm of at most $1$. This matrix sends the unit vector $\frac{1}{\sqrt2}(1, 1)$ to $(\sqrt2, 0)$, so its norm is $\sqrt2$.
:::

::: answer chk:lipf-stepanov
1. $S = \varnothing$. Near each point $f$ takes both values, and so $|f(y) - f(x)| = 1$ for points $y$ as close to $x$ as we like.
2. For $\sqrt{|x|}$ the quotient $|y|^{-1/2}$ is unbounded, so $0 \notin S$. For $x \sin \frac1x$ the quotients are at most $1$, so $0 \in S$. In no case is $f$ differentiable at $0$: in the second case the quotient $\sin \frac1y$ has no limit. So one point of $S$ can be bad.
3. For each pair $(B, k)$ there is a null set $Z_{B,k}$. The union of uncountably many null sets need not be a null set.
:::

::: answer chk:lipf-whitney
1. The intervals $[2^j, 2^{j+1}]$ with $j \in \mathbb{Z}$. Such an interval has the length $2^j$ and the distance $2^j$ from $0$, so @eq:lipf-whitney-size holds with equality. The next larger dyadic interval $[0, 2^{j+1}]$ contains $0$. These intervals cover $(0, \infty)$.
2. In Step 2 and Step 3: if $\varphi_Q(x) \ne 0$ or $\nabla \varphi_Q(x) \ne 0$, then $x \in Q^*$, and part 3 of @lem:lipf-whitney-cubes gives $|x - p_Q| \le 6 \, d(x, F)$. The bound on the number of terms also needs it.
3. All data. If $t$ is smaller than the smallest distance of two points of $F$, there are no pairs, and $\rho_K(t) = 0$.
:::

::: answer chk:lipf-lusin
1. $\mathbb{R}^n$ has infinite measure, and Egorov's theorem and @lem:lipf-lusin-measure need finite measure. No compact set has a complement of small measure in $\mathbb{R}^n$.
2. No. If it is empty, then $f = g$ everywhere, and $f$ is of class $C^1$.
3. Near each point yes, because $\nabla g$ is bounded on each ball. The theorem as stated gives no bound for $\nabla g$ on all of $\mathbb{R}^n$, so it does not say that $g$ is Lipschitz on $\mathbb{R}^n$.
:::

::: answer chk:lipf-linearization
1. Positive rational numbers. On $E_i$ the speed $|f'(x)|$ lies between $\frac1t T_i$ and $t \, T_i$.
2. We need $\frac1t + \delta < 1$ and $1 < t - \delta$ to have room: for a rational $T$ near $S$ the quotient of $|Mv|$ and $|Tv|$ is near $1$ but in general not equal to $1$. With equality on one side only the matrix $T = S$ or matrices on one side of it would be allowed, and $S$ need not be rational.
3. For $m > N$ no matrix with $N$ rows and $m$ columns is injective. So $E = \varnothing$, and the statement is true with empty sets, but it says nothing.
:::

::: answer chk:lipf-null-sets
1. The slope over $I_k$ differs from $(-1)^k$ by at most $2 \cdot \frac14 = \frac12$, so the slopes for even and for odd $k$ stay apart. With $\frac12$ the bound is $1$, and it allows the slope $0$ for all $k$. The proof does not work then. Any factor below $\frac12$ is enough.
2. $h = 0$, so $f = 0$. There is no point where $f$ must fail to be differentiable.
3. For the sum with corners the quotients have two different limits at a rational point, one from each side. For the function of @prop:lipf-null-line they have no limit: slopes of at least $\frac12$ and of at most $-\frac12$ come in turn.
:::

::: answer chk:lipf-computing
1. $F^+(x) = f(a) + L|x - a|$ and $F^-(x) = f(a) - L|x - a|$, two cones with the tip at the data point.
2. For the two points where the quotient is $2$, the program returns at the point with the larger value a number $F^+$ below the given value, and at the other point a number $F^-$ above it. So the results are not extensions.
3. The data together do not have the constant $L$. If they had it, @lem:lipf-balls would give $\lambda \le 1$, apart from rounding errors.
:::

## Exercises

::: solution exr:lipf-constants
*The sine.* By the mean value theorem the constant is at most $\sup |\cos| = 1$. The quotient $\frac{\sin h}{h}$ tends to $1$ for $h \to 0$. So $\operatorname{Lip}(f) = 1$.

*The square.* We have $\big| |x|^2 - |y|^2 \big| = |(x + y) \cdot (x - y)| \le 2|x - y|$ on the unit ball. For $x = e_1$ and $y = (1 - t) e_1$ the quotient is $2 - t$, and it tends to $2$ for $t \to 0$. So $\operatorname{Lip}(f) = 2$.

*The maximum.* Let $x_k$ be the largest coordinate of $x$. Then $f(x) - f(y) \le x_k - y_k \le |x - y|$, and we can exchange $x$ and $y$. The points $e_1$ and $0$ have the quotient $1$ for $n \ge 1$. For $n = 1$ the function is $x$. So $\operatorname{Lip}(f) = 1$.
:::

::: solution exr:lipf-opening-constant
Put $x = r \cos \theta$ and $y = r \sin \theta$ in @eq:lipf-slopes-gradient. Then $\partial_x g = 2 \cos \theta \sin^3 \theta$ and $\partial_y g = \cos^2 \theta \, (\cos^2 \theta - \sin^2 \theta)$. With $u = \sin^2 \theta$
$$ |\nabla g|^2 = 4(1 - u) u^3 + (1 - u)^2 (1 - 2u)^2 = \big( 4u^3 - 4u^4 \big) + \big( 1 - 6u + 13u^2 - 12u^3 + 4u^4 \big) = 1 - 6u + 13u^2 - 8u^3 . $$
So $1 - |\nabla g|^2 = u \, (6 - 13u + 8u^2)$. The discriminant of the second factor is $169 - 192 < 0$, so the factor is positive. Hence $|\nabla g| \le 1$ away from $0$, with equality only for $u = 0$.

By the mean value theorem $|g(p) - g(q)| \le |p - q|$ if the segment from $p$ to $q$ does not contain $0$. The other pairs are limits of such pairs if $n = 2$, and $g$ is continuous. So $g$ has the constant $1$. It has no smaller constant, because $\partial_y g(1, 0) = 1$. So $\operatorname{Lip}(g) = 1$.
:::

::: solution exr:lipf-tent
By @eq:lipf-mcshane $F^+(x) = \min(|x|, |x - l|)$ and $F^-(x) = -F^+(x)$. On $[0, l]$ the graph of $F^+$ is a tent with the height $\frac l2$ at $x = \frac l2$. Every extension $F$ satisfies $F \le F^+$, so the largest integral is that of $F^+$, the area of a triangle: $\frac12 \cdot l \cdot \frac l2 = \frac{l^2}{4}$.
:::

::: solution exr:lipf-square
*The solid square.* In the interior $d = 0$, and $d$ is differentiable. A point outside has exactly one nearest point in the convex set $Q$, so $d$ is differentiable there by @ex:lipf-distance. Let $x \in \partial Q$, for instance with $x_1 = 1$. Then $d(x + te_1) = t$ for $t \ge 0$, and $d(x + te_1) = 0$ for $-2 \le t \le 0$. The two slopes are $1$ and $0$. So the bad set is $\partial Q$, including the corners.

*The boundary.* Outside $Q$ nothing changes. At $x \in \partial Q$ the function $d \ge 0$ has a minimum, so a derivative would be $0$. But for $x_1 = 1$ we have $d(x + te_1) = t$ for $t \ge 0$, so there is none. For $x$ in the interior the distances from the four sides are $1 - x_1$, $1 + x_1$, $1 - x_2$, $1 + x_2$, and $d(x) = 1 - \max(|x_1|, |x_2|)$. The nearest point is unique if and only if exactly one of the four numbers is the smallest. This fails exactly for $|x_1| = |x_2|$. So the bad set consists of $\partial Q$ and the two diagonals.
:::

::: solution exr:lipf-chain
*Part 1.* We can make $Z$ larger, so let $Z$ be a Borel set. Let $n = 1$, and let $E$ be the set of the points $x \in u^{-1}(Z)$ where $u'(x)$ exists and is not $0$. For $k \in \mathbb{N}$ let $A_k$ be the set of the points $x \in E$ with $|u(y) - u(x)| \ge \frac1k |y - x|$ for all $y$ with $|y - x| < \frac1k$. Then $E = \bigcup_k A_k$. Let $J$ be an interval of a length less than $\frac1k$. On $A_k \cap J$ the function $u$ is injective, and its inverse has the constant $k$. The set $u(A_k \cap J) \subseteq Z$ has measure $0$. By @thm:cvar-lipschitz-null its image $A_k \cap J$ under the inverse has measure $0$. Countably many intervals $J$ cover the line, so $|E| = 0$.

For $n \ge 2$ let $E_i$ be the set of the points of $u^{-1}(Z)$ where $\partial_i u$ exists and is not $0$. It is a Borel set, as in @lem:lipf-borel. By the first case it meets each line in the direction $e_i$ in a set of measure $0$. By Tonelli's theorem $|E_i| = 0$. Since $Du$ exists almost everywhere, $Du = 0$ at almost every point of $u^{-1}(Z)$.

*Part 2.* The function $h \circ u$ is Lipschitz. Let $Z$ be the null set where $h$ is not differentiable. Let $u$ be differentiable at $x$. If $u(x) \notin Z$, this is the chain rule. If $u(x) \in Z$, then by part 1 we may assume $Du(x) = 0$. With a constant $H$ of $h$
$$ |h(u(y)) - h(u(x))| \le H |u(y) - u(x)| , $$
and the right side divided by $|y - x|$ tends to $0$. So $D(h \circ u)(x) = 0$.
:::

::: solution exr:lipf-limits
The inequality $|f_j(x) - f_j(y)| \le L|x - y|$ passes to the limit. So $f$ has the constant $L$.

Let $K$ be compact and $\varepsilon > 0$. There are points $z_1, \dots, z_k$ such that each $x \in K$ has a distance of at most $\varepsilon$ from one of them. For large $j$ we have $|f_j(z_i) - f(z_i)| \le \varepsilon$ for all $i$. Then for $x \in K$ and a near point $z_i$
$$ |f_j(x) - f(x)| \le |f_j(x) - f_j(z_i)| + |f_j(z_i) - f(z_i)| + |f(z_i) - f(x)| \le (2L + 1) \varepsilon . $$

The derivatives need not converge. The functions $f_j(x) = \frac1j \sin(jx)$ on the line have the constant $1$ and tend to $0$. If $f_j'(x) = \cos(jx)$ tended to $0$ almost everywhere, then $\int_0^{2\pi} \cos^2(jx) \, dx \to 0$ by @thm:mct-dominated. But this integral is $\pi$ for each $j$.
:::

::: solution exr:lipf-modulus
Let $F(x) = \inf_{a \in A} \big( f(a) + \omega(d(x, a)) \big)$. Fix $a_0 \in A$. Since $\omega$ is nondecreasing, $\omega(d(a, a_0)) \le \omega \big( d(a, x) + d(x, a_0) \big) \le \omega(d(a, x)) + \omega(d(x, a_0))$. So
$$ f(a) + \omega(d(x, a)) \ge f(a_0) - \omega(d(a, a_0)) + \omega(d(x, a)) \ge f(a_0) - \omega(d(x, a_0)) , $$
and $F(x)$ is a real number.

For $x \in A$ the choice $a = x$ gives $F(x) \le f(x)$, because $\omega(0) = 0$. The hypothesis on $f$ gives $f(a) + \omega(d(x, a)) \ge f(x)$, so $F(x) = f(x)$. For $x, y \in X$ we have $\omega(d(x, a)) \le \omega(d(x, y)) + \omega(d(y, a))$. Add $f(a)$ and take the infimum: $F(x) \le F(y) + \omega(d(x, y))$. Exchange $x$ and $y$.

Now let $\omega(t) = t^2$, $A = \{0, 1\}$, $f(0) = 0$ and $f(1) = 1$. The data satisfy the inequality. An extension would have $|F(\frac12) - 0| \le \frac14$ and $|1 - F(\frac12)| \le \frac14$, and so $1 \le \frac12$. This is false.
:::

::: solution exr:lipf-maxnorm
Two different points of $A$ have a difference of $(2, -2)$, $(2, 0)$ or $(0, 2)$, up to the sign. In the maximum norm each has the length $2$. The corners $y_1, y_2, y_3$ of the triangle also have the distance $2$ from each other. So $f$ keeps all distances, and it has the constant $1$.

Each point of $A$ has the distance $1$ from $0$. An extension with the constant $c$ needs a point $y$ with $|y - y_i| \le c$ for all $i$. Let $s$ be the center of the triangle, with $|y_i - s| = \frac{2}{\sqrt3}$. Since $\sum_i (y_i - s) = 0$,
$$ 3c^2 \ge \sum_{i=1}^{3} |y - y_i|^2 = 3|y - s|^2 + \sum_{i=1}^{3} |y_i - s|^2 \ge 3 \cdot \tfrac43 = 4 . $$
So $c \ge \frac{2}{\sqrt3} > 1$. With $y = s$ the constant $\frac{2}{\sqrt3} = 1.1547\ldots$ is possible, so this is the smallest one.
:::

::: solution exr:lipf-level
Let $Z = \{f = c\}$, a closed set. By @thm:lipf-rademacher and @thm:ldiff-density almost every $x \in Z$ is a point of density of $Z$ at which $f$ is differentiable. Let $x$ be such a point, and suppose $Df(x) v \ne 0$ for a unit vector $v$. Then there are $\eta > 0$ and an open set $V$ of unit vectors with $v \in V$ and $|Df(x) w| \ge \eta$ for $w \in V$. For small $s > 0$ and all $w \in V$
$$ |f(x + sw) - c| \ge s|Df(x) w| - \tfrac{\eta}{2} s \ge \tfrac{\eta}{2} s > 0 . $$
So for small $r$ the points $x + sw$ with $0 < s < r$ and $w \in V$ are not in $Z$. They fill a fixed positive part of $B(x, r)$. This contradicts the density. So $Df(x) = 0$.

For two Lipschitz maps $f$ and $g$ apply this to $f - g$ and $c = 0$: $Df = Dg$ at almost every point of $\{f = g\}$.
:::

::: solution exr:lipf-monotone
Let $E$ be the set of the points $x \in (a, b)$ near which the quotients $\frac{|f(y) - f(x)|}{|y - x|}$ are not bounded, and let $M > 0$. For each $x \in E$ there is $y \in (a, b)$, $y \ne x$, with $|f(y) - f(x)| > M|y - x|$. Let $I_x$ be the open interval with the ends $x$ and $y$. By part 2 of @thm:ldiff-vitali-lemma there are countably many disjoint intervals $I_1, I_2, \dots$ among them such that the intervals $5I_j$ cover the union of all $I_x$. For each $x$ the interval $I_x$ is contained in one of the $5I_j$. So its end $x$ is in the closure of $5I_j$.

The function $f$ is nondecreasing, and it increases by more than $M|I_j|$ over $I_j$. Finitely many disjoint intervals together have an increase of at most $f(b) - f(a)$. Hence
$$ |E| \le \sum_j 5|I_j| \le \frac5M \sum_j M |I_j| \le \frac5M \big( f(b) - f(a) \big) . $$
This holds for all $M > 0$, so $|E| = 0$. Almost every point of $(a, b)$ is in the set $S$ of @eq:lipf-stepanov-set for $U = (a, b)$. By @thm:lipf-stepanov $f$ is differentiable almost everywhere.
:::

::: solution exr:lipf-convex
*Bounded.* Let $a \in \mathbb{R}^n$ and $R > 0$. The ball $B(a, R)$ lies in a closed cube with the center $a$. Each point of the cube is a convex combination of its $2^n$ corners. So $f \le m$ on the cube, where $m$ is the largest value at a corner. For $x \in B(a, R)$ the point $2a - x$ is in the ball too, and $f(a) \le \frac12 f(x) + \frac12 f(2a - x)$. So $f(x) \ge 2f(a) - m$.

*Lipschitz.* Let $|f| \le m'$ on $B(a, 2r)$. Let $x \ne y$ be points of $B(a, r)$, let $\delta = |y - x|$ and $z = y + \frac{r}{\delta}(y - x)$. Then $z \in B(a, 2r)$ and $y = \frac{r}{r + \delta} x + \frac{\delta}{r + \delta} z$. By convexity
$$ f(y) - f(x) \le \frac{\delta}{r + \delta} \big( f(z) - f(x) \big) \le \frac{2m'}{r} |y - x| . $$
Exchange $x$ and $y$. So $f$ has the constant $\frac{2m'}{r}$ on $B(a, r)$.

*Differentiable.* So $f$ is Lipschitz on compact sets, and @thm:lipf-rademacher applies with $U = \mathbb{R}^n$.
:::

::: solution exr:lipf-touching
Let $s$ be the side of $Q$. Let $Q' \ne Q$ be a Whitney cube with a common point $z \in Q \cap Q'$. By part 2 of @lem:lipf-whitney-cubes the side of $Q'$ is at least $\frac s4$. So $Q'$ is a union of dyadic cubes of side $\frac s4$, and one of them, $P$, contains $z$. The interiors of $P$ and $Q$ are disjoint, because those of $Q'$ and $Q$ are.

So $P$ is one of the dyadic cubes of side $\frac s4$ that touch $Q$ from outside. Together with the $4^n$ cubes of this side in $Q$ they fill a cube of side $\frac{6s}{4}$, which has $6^n$ cubes. So there are $6^n - 4^n$ of them. Two different Whitney cubes have disjoint interiors, so they contain different cubes $P$. This gives the bound. In the plane it is $36 - 16 = 20$.
:::

::: solution exr:lipf-random
*The bound.* Let $a \in A$. Then $F^+(x) \le f(a) + L|x - a|$ and $F^-(x) \ge f(a) - L|x - a|$. So $F^+(x) - F^-(x) \le 2L|x - a|$ for all $a \in A$. For the finite set $A$ the smallest $|x - a|$ is $d(x, A)$.

The function $f$ has the constant $1$, because it is a distance. The test of the package uses one fixed list of random points. It gives the following numbers, rounded to three digits after the point.

| $k$ | constant of the data | largest $F^+ - F^-$ | largest error of the mean |
| --- | --- | --- | --- |
| $10$ | $0.840$ | $0.732$ | $0.285$ |
| $40$ | $1.000$ | $0.429$ | $0.213$ |
| $160$ | $1.000$ | $0.192$ | $0.095$ |
| $640$ | $1.000$ | $0.120$ | $0.060$ |

The error is never larger than half of the gap, as @sec:lipf-computing shows, and in the last three rows it is near this bound. From the first to the last row the number of points grows by the factor $64$, so the typical distance of a point from the data falls by a factor of about $8$. The gap falls by the factor $6.1$. The first row shows a danger. If you take the constant of the data $0.840$ for $L$, the function $f$ itself is not an extension with this constant. Other random points give other numbers.
:::

::: solution exr:lipf-dense-poles
*One pole.* The function $\varphi$ is $0$ for $|x| \ge 1$ and continuous away from $0$, and $\int |\varphi|^2$ is finite, since $\varphi$ grows more slowly than any power of $\frac{1}{|x|}$. By @eq:lipf-pole-energy with $n = 2$ we have $\int |\nabla \varphi|^2 = 2\pi$. The function $\nabla \varphi$ is the weak gradient. For a test function $\psi$ integrate by parts on $\{\varepsilon < |x| < 1\}$. The boundary term on $|x| = 1$ is $0$, because $\varphi = 0$ there. The one on $|x| = \varepsilon$ is at most $2\pi\varepsilon \, \varphi(\varepsilon) \sup |\psi|$, which tends to $0$. Compare @ex:esb-loglog. So $\varphi \in W^{1,2}(\mathbb{R}^2)$.

*The sum.* All functions $\varphi(\cdot - q_j)$ have the same norm $c$ in $W^{1,2}(\mathbb{R}^2)$. For $k < l$ the partial sums satisfy $\lVert u_l - u_k \rVert \le \sum_{j > k} 2^{-j} c = 2^{-k} c$. The space is complete (@thm:esb-complete), so $u_k$ tends to a function $u$ in $W^{1,2}(\mathbb{R}^2)$.

*Unbounded.* All terms are at least $0$. A subsequence of $u_k$ tends to $u$ almost everywhere, so $u \ge 2^{-j} \varphi(\cdot - q_j)$ almost everywhere, for each $j$. Let $v = u$ almost everywhere. Let $B$ be an open ball and $T > 0$. It contains some $q_j$. Since $\varphi(x) \to \infty$ for $x \to 0$, there is $\delta > 0$ with $B(q_j, \delta) \subset B$ and $2^{-j} \varphi(x - q_j) > T$ for $0 < |x - q_j| < \delta$. So $v > T$ at almost every point of $B(q_j, \delta)$. Hence $v$ is not bounded on $B$.
:::

::: solution exr:lipf-sequence
*Part 1, necessary.* If $g$ is as in the problem, then $c_j = g(a_j) \to g(0)$. By the mean value theorem $s_j = g'(\xi_j)$ with $a_{j+1} < \xi_j < a_j$. So $s_j \to g'(0)$.

*Part 1, sufficient.* Let $c_j \to c$ and $s_j \to s$. Let $F = \{0\} \cup \{a_1, a_2, \dots\}$, a compact set, with $f(a_j) = c_j$, $f(0) = c$, $L(a_j) = s_j$ and $L(0) = s$. The only limit point of $F$ is $0$, so $f$ and $L$ are continuous. For $i < j$ the slope of $f$ between $a_i$ and $a_j$ is a mean of the numbers $s_i, \dots, s_{j-1}$ with the weights $a_l - a_{l+1}$. For $j \to \infty$ the slope between $a_i$ and $0$ is a limit of such means.

Let $\varepsilon > 0$. Choose $k$ with $|s_j - s| \le \varepsilon$ for $j \ge k$. For two points of $F \cap [0, a_k]$ the slope differs from $s$ by at most $\varepsilon$, and so do the values of $L$. So the quotient in @eq:lipf-whitney-condition is at most $2\varepsilon$ for such a pair. If a pair has a point $a_i$ with $i < k$, then its distance is at least the smallest of the numbers $a_l - a_{l+1}$ with $l < k$. For smaller $t$ there are no such pairs, and $\rho_F(t) \le 2\varepsilon$. By @thm:lipf-whitney there is a function $g \in C^1(\mathbb{R})$ with $g = f$ on $F$.

*Part 2.* In decreasing order the points are $a_{2i-1} = 2^{-i} + 8^{-i}$ and $a_{2i} = 2^{-i}$, since $2^{-i-1} + 8^{-i-1} < 2^{-i}$. We have $\frac{c_j}{a_j} = 0$ for even $j$ and $\frac{c_j}{a_j} \le \frac{8^{-i}}{2^{-i}} = 4^{-i}$ for $j = 2i - 1$. So $\frac{c_j}{a_j} \to 0$, and the data have the derivative $0$ at the point $0$. But $s_{2i-1} = \frac{8^{-i}}{8^{-i}} = 1$, and $s_{2i} < 0$, because the value rises from $0$ to $8^{-i-1}$ when the point falls from $a_{2i}$ to $a_{2i+1}$. So the slopes do not converge, and there is no such function $g$.
:::

::: solution exr:lipf-mixed
*A closed set without inner points.* In each open interval $J$ there is a compact set of positive measure that contains no interval. Take a compact interval $J' \subset J$ of length $l > 0$, and remove from $J'$ an open interval of length $2^{-j-1} l$ around the rational number $q_j$, for each $j$. The removed set has a measure of at most $\frac l2$.

*The sets.* Let $I_1, I_2, \dots$ be the open intervals with rational ends. We choose compact sets $A_1, B_1, A_2, B_2, \dots$ one after the other, all of positive measure, without inner points and disjoint, with $A_j, B_j \subset I_j$. This is possible. The union of the finitely many sets chosen before is closed and contains no interval. So its complement in $I_j$ is open and not empty, and it contains an open interval, in which we find the next set.

*The function.* Let $E = \bigcup_j A_j$, let $h = 1$ on $E$ and $h = -1$ on $\mathbb{R} \setminus E$, and let $f(x) = \int_0^x h(s) \, ds$. Then $f$ has the constant $1$, and $f' = h$ almost everywhere by @thm:ldiff-ftc. Every open interval contains some $I_j$. So it contains $A_j$, where $h = 1$, and $B_j$, where $h = -1$, because $B_j$ is disjoint from all the sets $A_i$.
:::

::: solution exr:lipf-lean
The proof follows @thm:lipf-mcshane. The first step is the inequality $F(x) \le F(y) + L \, d(x, y)$, called `one`. The words `IsGLB` give two facts: `(hF x).1` says that `F x` is a lower bound, and `(hF x).2` says that it is the greatest one.

```lean
import Mathlib.Topology.MetricSpace.Basic
import Mathlib.Tactic.Linarith

variable {X : Type*} [PseudoMetricSpace X]

/-- The largest extension, from a greatest lower bound. -/
theorem largest_extension {A : Set X} {f F : X → ℝ} {L : ℝ} (hL : 0 ≤ L)
    (hf : ∀ a ∈ A, ∀ b ∈ A, |f a - f b| ≤ L * dist a b)
    (hF : ∀ x, IsGLB ((fun a => f a + L * dist x a) '' A) (F x)) :
    (∀ a ∈ A, F a = f a) ∧ (∀ x y, |F x - F y| ≤ L * dist x y) ∧
      ∀ G : X → ℝ, (∀ a ∈ A, G a = f a) → (∀ x y, |G x - G y| ≤ L * dist x y) →
        ∀ x, G x ≤ F x := by
  have one : ∀ x y, F x ≤ F y + L * dist x y := by
    intro x y
    have h : F x - L * dist x y ≤ F y := by
      apply (hF y).2
      rintro _ ⟨a, ha, rfl⟩
      have h1 : F x ≤ f a + L * dist x a := (hF x).1 ⟨a, ha, rfl⟩
      have h2 := mul_le_mul_of_nonneg_left (dist_triangle x y a) hL
      rw [mul_add] at h2
      change F x - L * dist x y ≤ f a + L * dist y a
      linarith
    linarith
  refine ⟨?_, ?_, ?_⟩
  · intro a ha
    apply le_antisymm
    · have h : F a ≤ f a + L * dist a a := (hF a).1 ⟨a, ha, rfl⟩
      simpa using h
    · apply (hF a).2
      rintro _ ⟨b, hb, rfl⟩
      have h := (abs_le.1 (hf a ha b hb)).2
      change f a ≤ f b + L * dist a b
      linarith
  · intro x y
    have h1 := one x y
    have h2 := one y x
    rw [dist_comm y x] at h2
    exact abs_le.2 ⟨by linarith, by linarith⟩
  · intro G hG hGL x
    apply (hF x).2
    rintro _ ⟨a, ha, rfl⟩
    have h := (abs_le.1 (hGL x a)).2
    rw [hG a ha] at h
    change G x ≤ f a + L * dist x a
    linarith
```

The hypothesis `hF` replaces the infimum. In Mathlib the infimum of a set without a lower bound is $0$, so with `sInf` you would first prove that the numbers are bounded below. For an empty set $A$ no real number `F x` is a greatest lower bound, and the hypothesis excludes this case.
:::

::: solution exr:lipf-c11
*The function.* For the data $\rho_K(t) \le Mt$, and $L$ is continuous. The function $f$ is continuous too, by the first inequality. So @thm:lipf-whitney gives $g \in C^1(\mathbb{R}^n)$ with $g = f$ and $\nabla g = L$ on $F$. If $F = \mathbb{R}^n$, then $\nabla g = L$ has the constant $M$. Otherwise we use the function in @eq:lipf-whitney-extension. In the following $C_1, C_2, \dots$ depend only on $n$.

*Polynomials.* For $b, c \in F$ the formula of Step 1 gives
$$ |P_b(x) - P_c(x)| \le M|b - c| \, \big( |b - c| + |x - b| \big) , \qquad |\nabla P_b - \nabla P_c| \le M|b - c| . $$
Let $x \in U$, let $d = d(x, F)$, and let $b$ be a nearest point of $x$ in $F$. If $x \in Q^*$, then $|x - p_Q| \le 6d$ and $|p_Q - b| \le 7d$. So
$$ |P_{p_Q}(x) - P_b(x)| \le 7Md \cdot 13d = 91 Md^2 , \qquad |L(p_Q) - L(b)| \le 7Md . $$

*Second derivatives in $U$.* The functions $P_{p_Q} - P_b$ are affine, and the derivatives of $\sum_Q \varphi_Q = 1$ are $0$. So
$$ \partial_i \partial_k g = \sum_Q \Big( \partial_i \partial_k \varphi_Q \, (P_{p_Q} - P_b) + \partial_i \varphi_Q \, \partial_k (P_{p_Q} - P_b) + \partial_k \varphi_Q \, \partial_i (P_{p_Q} - P_b) \Big) $$
at $x$. At most $3 \cdot 2^n$ terms are not $0$. By @eq:lipf-partition-bound the sum is at most $C_1 \big( d^{-2} \cdot Md^2 + d^{-1} \cdot Md \big) = 2C_1 M$. So $|D^2 g| \le C_2 M$ in $U$.

*Points of $F$.* From @eq:lipf-whitney-gradient, with $L(b)$ subtracted in the first sum, $|\nabla g(x) - L(b)| \le 7Md + C_3 \, d^{-1} \cdot Md^2 = C_4 Md$. Let $a \in F$. Then $d \le |x - a|$ and $|b - a| \le |b - x| + |x - a| \le 2|x - a|$. So
$$ |\nabla g(x) - \nabla g(a)| \le C_4 Md + M|b - a| \le (C_4 + 2) M|x - a| . $$
For $x \in F$ this holds by hypothesis.

*Two points.* Let $x, y \in \mathbb{R}^n$. If the segment from $x$ to $y$ lies in $U$, then $|\nabla g(x) - \nabla g(y)| \le C_2 M|x - y|$ by the mean value theorem. Otherwise the segment contains a point $a \in F$, and
$$ |\nabla g(x) - \nabla g(y)| \le (C_4 + 2) M \big( |x - a| + |a - y| \big) = (C_4 + 2) M|x - y| . $$
So $\nabla g$ has the constant $CM$ with $C = \max(C_2, C_4 + 2)$.

*Necessary.* Let $g \in C^1(\mathbb{R}^n)$, and let $\nabla g$ have the constant $M'$. Let $f = g$ and $L = \nabla g$ on $F$. Then $|L(b) - L(a)| \le M'|b - a|$, and
$$ |g(b) - g(a) - \nabla g(a) \cdot (b - a)| = \Big| \int_0^1 \big( \nabla g(a + t(b - a)) - \nabla g(a) \big) \cdot (b - a) \, dt \Big| \le M'|b - a|^2 \int_0^1 t \, dt = \tfrac{M'}{2} |b - a|^2 . $$
So @eq:lipf-c11 holds with $M = M'$.
:::
