---
title: Subharmonic functions in the plane
---

A convex function on an interval lies below each affine function that agrees with it at two points. In the plane the harmonic functions take the place of the affine ones, and circles take the place of pairs of points. The functions of this chapter are often not continuous, and they may take the value $-\infty$. An example is $\log \lvert z \rvert$.

Let $X$ be a metric space. A function $v \colon X \to [-\infty, \infty)$ is *upper semicontinuous* if $\{ v < c \}$ is open in $X$ for each $c \in \mathbb{R}$. The same condition is $\limsup_{x \to a} v(x) \le v(a)$ for each $a \in X$. We need two facts about such a function on a compact space $X \ne \emptyset$.

First, $v$ takes a largest value. For the open sets $\{ v < c \}$ with $c < \sup v$ cannot cover $X$, since finitely many of them would do so already.

Second, $v$ is the limit of a decreasing sequence of continuous functions:
$$ g_k(x) = \max_{y \in X} \bigl( \max(v(y), -k) - k \operatorname{dist}(x, y) \bigr) , \qquad k = 1, 2, \ldots $$ {#eq:plsh-regular}
Each $g_k$ is a supremum of functions with the Lipschitz constant $k$, so it is continuous. The expression decreases with $k$, and $g_k \ge v$ (take $y = x$). Let $c > v(x)$. There is $\delta > 0$ with $v < c$ on the ball of radius $\delta$ around $x$. Outside this ball the expression is at most $\max(\max_X v, -k) - k \delta$, and this is below $c$ for large $k$. So $g_k(x) \le \max(c, -k) = c$ for large $k$, and $g_k(x) \to v(x)$.

Upper semicontinuous functions are Borel functions. On a circle in $\mathbb{C}$ they are bounded above, so the *circle mean*
$$ M_v(a, r) = \frac{1}{2\pi} \int_0^{2\pi} v(a + r e^{i\theta}) \, d\theta $$ {#eq:plsh-mean}
exists as a number in $[-\infty, \infty)$.

::: definition def:plsh-subharmonic (Subharmonic function) {lean="none: Mathlib has UpperSemicontinuousOn and Real.circleAverage, but not this definition"}
Let $U \subseteq \mathbb{C}$ be open. A function $v \colon U \to [-\infty, \infty)$ is *subharmonic* on $U$ if it is upper semicontinuous and each $a \in U$ has a number $r_a > 0$ such that $\overline{D}(a, r_a) \subset U$ and
$$ v(a) \le M_v(a, r) \qquad \text{for } 0 < r \le r_a . $$ {#eq:plsh-sub-mean}
:::

Two conventions hold in the whole chapter. The function $v = -\infty$ is subharmonic, on $U$ or on one component of $U$ only. The set $U$ need not be connected, and it may be empty. Other books exclude the function $-\infty$, so compare definitions before you use a theorem from them.

The definition asks for small circles only. So it is local: if each point of $U$ has a neighborhood on which $v$ is subharmonic, then $v$ is subharmonic on $U$. For the same reason it is not clear at once that @eq:plsh-sub-mean holds for a large circle in $U$. This is part 2 of the next proposition.

A real function $h$ of class $C^2$ is harmonic if $\partial \bar\partial h = \frac14 \bigl( \frac{\partial^2 h}{\partial x^2} + \frac{\partial^2 h}{\partial y^2} \bigr) = 0$. By @thm:harm-mean-value it satisfies @eq:plsh-sub-mean with equality.

::: proposition prop:plsh-subharmonic (Six facts on subharmonic functions) {lean="none: not in Mathlib"}
Let $U \subseteq \mathbb{C}$ be open and $v$ subharmonic on $U$.

1. *Maximum principle.* If $U$ is connected and $v$ takes a largest value at a point of $U$, then $v$ is constant. If $U$ is bounded, $m \in \mathbb{R}$, and $\limsup_{z \to p} v(z) \le m$ for each $p \in \partial U$, then $v \le m$ on $U$.
2. *Comparison.* Let $\overline{D}(a, r) \subset U$, and let $h$ be continuous on $\overline{D}(a, r)$ and harmonic on $D(a, r)$. If $v \le h$ on the circle, then $v \le h$ on the disc. The inequality $v(a) \le M_v(a, r)$ holds for each closed disc $\overline{D}(a, r) \subset U$.
3. *Growth of the means.* Let $D(a, R) \subseteq U$. Then $M_v(a, r)$ increases with $r$ for $0 < r < R$, and it tends to $v(a)$ as $r \to 0$.
4. *Integrability.* On each component $C$ of $U$ either $v = -\infty$, or $v$ is integrable on each compact subset of $C$. In the second case $M_v(a, r) > -\infty$ for each closed disc $\overline{D}(a, r) \subset C$ with $r > 0$.
5. *Smooth functions.* A real function $v$ of class $C^2$ on $U$ is subharmonic if and only if $\partial \bar\partial v \ge 0$ on $U$.
6. *Mollified functions.* Let $\kappa$ be a mollifier on $\mathbb{C} = \mathbb{R}^2$ that depends on $\lvert z \rvert$ only, and let $v$ be integrable on each compact subset of $U$. For $\varepsilon > 0$ let $U_\varepsilon$ be the set of all $z$ with $\overline{D}(z, \varepsilon) \subset U$. Then
$$ v_\varepsilon(z) = \int_{\lvert \zeta \rvert \le 1} v(z + \varepsilon \zeta) \, \kappa(\zeta) \, d\lambda(\zeta) , \qquad z \in U_\varepsilon , $$ {#eq:plsh-mollified}
is subharmonic and of class $C^\infty$ on $U_\varepsilon$. At each point $z$ the values $v_\varepsilon(z)$ decrease to $v(z)$ as $\varepsilon$ decreases to 0.
:::

Recall from @def:lsp-mollifier that $\kappa \ge 0$ is of class $C^\infty$, that $\kappa(z) = 0$ for $\lvert z \rvert \ge 1$, and that $\int \kappa \, d\lambda = 1$.

::: proof
*Part 1.* Let $m = v(b)$ be the largest value. For $m = -\infty$ there is nothing to prove. For $m \in \mathbb{R}$ the set $\{ v = m \} = \{ v \ge m \}$ is closed in $U$. It is also open. For let $v(a) = m$ and $0 < r \le r_a$. By @eq:plsh-sub-mean the mean of $m - v \ge 0$ over the circle is at most 0. If $m - v$ were positive at a point of the circle, it would be at least some $\eta > 0$ on an arc around this point, by upper semicontinuity, and the mean would be positive. So $v = m$ on all small circles around $a$. Since $U$ is connected, $v = m$ on $U$.

For the second claim put $v(p) = \limsup_{z \to p} v(z)$ for $p \in \partial U$. This gives an upper semicontinuous function on the compact set $\overline{U}$. It has a largest value. Suppose that this value is larger than $m$. Then $v$ takes it at a point $b \in U$, and $v$ is constant on the component $C$ of $U$ that contains $b$. The set $C$ is bounded, so it has a boundary point $p$, and $p \in \partial U$. There $v(p) > m$, a contradiction.

*Part 2.* The function $h$ has equality in @eq:plsh-sub-mean. So $v - h$ is subharmonic on $D(a, r)$. At a point $p$ of the circle its upper limit is at most $v(p) - h(p) \le 0$. By part 1, $v - h \le 0$ on the disc.

Let $g_k$ be the continuous functions of @eq:plsh-regular on the circle, for the function $v$. By @thm:harm-dirichlet-disc, after a change of scale, there is a continuous $h_k$ on $\overline{D}(a, r)$ that is harmonic inside and equal to $g_k$ on the circle. Then $v \le g_k = h_k$ on the circle, so
$$ v(z) \le h_k(z) \quad \text{for } \lvert z - a \rvert < r , \qquad h_k(a) = \frac{1}{2\pi} \int_0^{2\pi} g_k(a + r e^{i\theta}) \, d\theta . $$ {#eq:plsh-majorant}
The formula for $h_k(a)$ is the mean value property on circles of radius $s < r$, with $s \to r$. The functions $g_1 - g_k \ge 0$ increase to $g_1 - v$. By @thm:mct-monotone the numbers $h_k(a)$ tend to $M_v(a, r)$, also if this is $-\infty$. With $z = a$ we get $v(a) \le M_v(a, r)$.

*Part 3.* Let $0 < s < r < R$. Integrate the inequality in @eq:plsh-majorant over the circle of radius $s$. The mean of $h_k$ over this circle is $h_k(a)$. So $M_v(a, s) \le h_k(a)$ for each $k$, and $k \to \infty$ gives $M_v(a, s) \le M_v(a, r)$. Let $c > v(a)$. Then $v < c$ on a disc around $a$, so $v(a) \le M_v(a, r) \le c$ for small $r$.

*Part 4.* Let $\overline{D}(b, R) \subset U$ and $v(b) > -\infty$. Integrate $v(b) \le M_v(b, r)$ with the factor $2\pi r$ over $0 < r < R$. In polar coordinates (@eq:cvar-polar-plane) this is
$$ \pi R^2 \, v(b) \le \int_{D(b, R)} v \, d\lambda . $$ {#eq:plsh-area-mean}
Since $v$ is bounded above on the disc, it is integrable on $D(b, R)$. Let $E$ be the set of points in $C$ with a neighborhood on which $v$ is integrable. This set is open. Let $a \in C$ be a limit of points of $E$, and choose $R > 0$ with $D(a, 3R) \subseteq C$. There is a point of $E$ in $D(a, R)$, and near it $v$ is integrable, so $v(b) > -\infty$ for some $b \in D(a, R)$. Then $v$ is integrable on $D(b, R)$, and $a \in D(b, R)$. So $a \in E$, and $E$ is closed in $C$. Hence $E = C$ or $E = \emptyset$. In the second case $v = -\infty$ on $C$, because one finite value would give a point of $E$.

Suppose that $E = C$. By Tonelli's theorem $M_v(a, s) > -\infty$ for almost all $s \in (0, r)$. The means increase, so $M_v(a, r) > -\infty$ as well.

*Part 5.* Let $v$ be of class $C^2$ and $\overline{D}(a, R) \subset U$. For $0 < r \le R$ write $m(r) = M_v(a, r)$. In polar coordinates
$$ 4 \partial \bar\partial v = \frac{\partial^2 v}{\partial r^2} + \frac1r \frac{\partial v}{\partial r} + \frac{1}{r^2} \frac{\partial^2 v}{\partial \theta^2} . $$
Take the mean over $\theta$. The last term gives 0, since $\frac{\partial v}{\partial \theta}$ has the period $2\pi$. We get $m'' + \frac1r m' = \frac1r (r m')'$, and $r m'(r) \to 0$ as $r \to 0$. So
$$ r \, m'(r) = 4 \int_0^r s \, M_{\partial \bar\partial v}(a, s) \, ds . $$ {#eq:plsh-derivative}
If $\partial \bar\partial v \ge 0$, then $m$ increases, and $v(a) = \lim_{s \to 0} m(s) \le m(r)$. If $\partial \bar\partial v(a) < 0$, then $\partial \bar\partial v < 0$ near $a$. So $m$ decreases strictly for small $r$, and $v(a) > m(r)$. Then $v$ is not subharmonic.

*Part 6.* Since $\kappa$ depends on $\lvert \zeta \rvert$ only, polar coordinates give
$$ v_\varepsilon(z) = 2\pi \int_0^1 M_v(z, \varepsilon s) \, \kappa(s) \, s \, ds , \qquad 2\pi \int_0^1 \kappa(s) \, s \, ds = 1 . $$
By part 3 the values $M_v(z, \varepsilon s)$ decrease to $v(z)$ as $\varepsilon \to 0$. By monotone convergence $v_\varepsilon(z)$ decreases to $v(z)$. With $\omega = z + \varepsilon \zeta$ we can also write
$$ v_\varepsilon(z) = \varepsilon^{-2} \int_U v(\omega) \, \kappa \Bigl( \frac{\omega - z}{\varepsilon} \Bigr) \, d\lambda(\omega) . $$
Here $z$ stands only in the smooth factor. For $z$ near a point of $U_\varepsilon$ the integral extends over a fixed compact set, on which $v$ is integrable. So we may differentiate under the integral as often as we like (@thm:mct-parameter-derivative), and $v_\varepsilon$ is of class $C^\infty$. Let $\overline{D}(a, r) \subset U_\varepsilon$. By Fubini's theorem $M_{v_\varepsilon}(a, r)$ is the integral of $M_v(a + \varepsilon \zeta, r) \, \kappa(\zeta) \ge v(a + \varepsilon \zeta) \, \kappa(\zeta)$, so it is at least $v_\varepsilon(a)$.
:::

The six facts will be used so often that we do not always cite the part. Fact 6 replaces a function with the value $-\infty$ by smooth ones, and the approximation always comes from above.

## The logarithm of a holomorphic function

::: example ex:plsh-log (The function log |f|)
Let $f$ be holomorphic on $U \subseteq \mathbb{C}$, and put $\log 0 = -\infty$. Then $\log \lvert f \rvert$ is subharmonic. It is upper semicontinuous, since $\lvert f \rvert$ is continuous. At a zero of $f$ the inequality @eq:plsh-sub-mean is trivial. Near a point with $f(a) \ne 0$ there is a holomorphic $g$ with $f = e^g$, and $\log \lvert f \rvert = \operatorname{Re} g$ is harmonic.

Take $f(z) = z - b$. For $\lvert a - b \rvert > r$ the function is harmonic near $\overline{D}(a, r)$, so $M_v(a, r) = \log \lvert a - b \rvert$. For $\lvert a - b \rvert < r$ and $\zeta = a + r e^{i\theta}$ we have $\lvert \zeta - b \rvert = \bigl\lvert r - (\bar b - \bar a) e^{i\theta} \bigr\rvert$. This is the modulus of the holomorphic function $r - (\bar b - \bar a) \omega$ at $\omega = e^{i\theta}$, which has no zero for $\lvert \omega \rvert \le 1$. The mean of its logarithm is the value at $\omega = 0$, which is $\log r$. Together
$$ M_v(a, r) = \max(\log \lvert a - b \rvert , \log r) , \qquad v(z) = \log \lvert z - b \rvert . $$ {#eq:plsh-log-mean}
For $r = \lvert a - b \rvert$ the formula holds too, because the means increase with $r$. In @fig:plsh-means you see this function of $r$ for $a = 0$ and $b = \frac12$. It is constant as long as the circle does not go around the point $b$, and then it grows.
:::

::: figure fig:plsh-means {fig=n15-plsh-means width=0.95 panels=2}
The function $v(z) = \log \lvert z - \frac12 \rvert$. Left: its values on the circles of radius 0.3, 0.5 and 0.8 around 0, over the angle. On the middle circle the value at the angle 0 is $-\infty$. Right: the mean over the circle of radius $r$. The points come from sums over 4000 angles, and the line is the formula @eq:plsh-log-mean.
:::

## Hartogs' lemma

Let $v_1, v_2, \ldots$ be functions with $\limsup_k v_k(z) \le c$ for each $z$. In general nothing follows for the largest values on a set: the bad point can move with $k$. For subharmonic functions it cannot hide, because a large value at one point forces large means around it.

::: lemma lem:plsh-hartogs (Hartogs' lemma) {lean="none: not in Mathlib"}
Let $U \subseteq \mathbb{C}$ be open and let $v_1, v_2, \ldots$ be subharmonic on $U$. Suppose that for each compact $K \subset U$ there is a number $M_K$ with $v_k \le M_K$ on $K$ for all $k$. Let $c \in \mathbb{R}$, and suppose that
$$ \limsup_{k \to \infty} v_k(z) \le c \qquad \text{for each } z \in U . $$
Then for each compact $K \subset U$ and each $\varepsilon > 0$ there is a $k_0$ with $v_k \le c + \varepsilon$ on $K$ for all $k \ge k_0$.
:::

::: proof
Let $a \in K$ and choose $r > 0$ with $\overline{D}(a, 2r) \subset U$. It is enough to find a $\delta > 0$ and a $k_a$ with $v_k \le c + \varepsilon$ on $D(a, \delta)$ for $k \ge k_a$. For finitely many such discs cover $K$.

Let $M$ be a common upper bound of the $v_k$ on $\overline{D}(a, 2r)$. Replace $v_k$ by $v_k - M$ and $c$ by $c - M$. So we may assume that $v_k \le 0$ on this disc. If $c \ge 0$, we are done. Let $c < 0$. We may also assume that $c + \varepsilon < 0$.

Fatou's lemma (@thm:mct-fatou) for the functions $-v_k \ge 0$ on $D(a, r)$ gives
$$ \liminf_{k \to \infty} \int_{D(a, r)} (-v_k) \, d\lambda \ge \int_{D(a, r)} \liminf_{k \to \infty} (-v_k) \, d\lambda \ge -c \, \pi r^2 . $$
So there is a $k_a$ with $\int_{D(a, r)} v_k \, d\lambda \le (c + \frac\varepsilon2) \pi r^2$ for $k \ge k_a$. Let $0 < \delta \le \frac r2$ and $\lvert z - a \rvert < \delta$. Then $D(a, r) \subseteq D(z, r + \delta)$, and the closure of $D(z, r + \delta)$ lies in $D(a, 2r)$. By @eq:plsh-area-mean and $v_k \le 0$,
$$ \pi (r + \delta)^2 \, v_k(z) \le \int_{D(z, r + \delta)} v_k \, d\lambda \le \int_{D(a, r)} v_k \, d\lambda \le \Bigl( c + \frac\varepsilon2 \Bigr) \pi r^2 . $$ {#eq:plsh-two-discs}
As $\delta \to 0$, the number $(c + \frac\varepsilon2) \frac{r^2}{(r + \delta)^2}$ tends to $c + \frac\varepsilon2$. So it is at most $c + \varepsilon$ for some $\delta$, and $v_k(z) \le c + \varepsilon$ for all $\lvert z - a \rvert < \delta$ and $k \ge k_a$.
:::

::: example ex:plsh-lemma (The lemma is not true for all functions)
On $U = \mathbb{C}$ let $v_k(z) = \frac1k \log \lvert z \rvert$. Then $v_k(z) \to 0$ for $z \ne 0$, and $v_k(0) = -\infty$. The lemma holds with $c = 0$: for $\lvert z \rvert \le R$ and $R > 1$ we have $v_k \le \frac1k \log R$. The convergence from below is not uniform, and the lemma does not claim it.

Now let $u_k(z) = \max(0, 1 - k \lvert z - \frac1k \rvert)$. For each $z$ we have $u_k(z) \to 0$, but $u_k(\frac1k) = 1$. These functions are continuous with values in $[0, 1]$. They are not subharmonic, since $u_k(\frac1k)$ is larger than each mean around $\frac1k$.
:::

::: check chk:plsh-subharmonic
1. Is $v(z) = -\lvert z \rvert^2$ subharmonic? Is $v(z) = \lvert \operatorname{Re} z \rvert$?
2. Let $v = 0$ on $\mathbb{C} \setminus \{0\}$ and $v(0) = 1$. Which part of the definition fails? What if $v(0) = -1$?
3. In the proof of the lemma, why do we use the larger disc $D(z, r + \delta)$ and not $D(z, r)$?
:::
