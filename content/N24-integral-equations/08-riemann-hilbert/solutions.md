---
title: Solutions
---

## Check yourself

::: answer chk:rhpr-opening
1. In @eq:rhpr-first the value at $\infty$ is $c_1$. So $c_1 = 0$, and the solutions are $\Phi = c_0$ inside and $\Phi(z) = \frac{c_0}{z}$ outside.
2. Now the series outside may also have the term $b_1 z$. The equations are $a_n = b_{n+1}$ for $n \ge 0$ and $b_{n+1} = 0$ for $n < 0$. So $a_0 = b_1 = c$, and all other coefficients are 0. The solutions are $\Phi = c$ inside and $\Phi(z) = cz$ outside.
3. The coefficients of $g$ are $g_3 = 1$ and $g_{-3} = -1$, and $g_{-1} = 0$. So there is one solution. Inside it is $\Phi(z) = z^3$. Outside $b_{-1} = -g_{-3} = 1$, so $\Phi(z) = \frac1z$. Check: $t^{-2} \cdot t^{-1} + t^3 - t^{-3} = t^3$.
:::

::: answer chk:rhpr-index
1. The poles are 2 and $-2$. The unit circle has none of them inside, so the index is 0. The circle $|t| = 3$ has both inside, so the index is $-2$.
2. The principal logarithm is continuous in the right half-plane. So $\operatorname{Log} G$ is a continuous logarithm on $\Gamma$, and part 5 of @prop:rhpr-index gives the index 0.
3. By part 5 of @prop:rhpr-index the function $t$ would then have the index 0. Its index is 1.
:::

::: answer chk:rhpr-homogeneous
1. The index is 0, and $X = 5$ inside and $X = 1$ outside. The solutions that are bounded at $\infty$ are $5c$ inside and $c$ outside.
2. The zero 3 is outside, and the pole $-\frac12$ is inside. So $\kappa = -1$, and $X(z) \sim z$ for large $|z|$. We write $G(t) = \frac{t - 3}{2} \cdot \frac{1}{t + 1/2}$. So $X(z) = \frac{z - 3}{2}$ inside and $X(z) = z + \frac12$ outside.
3. Only for $\kappa = 0$. The solution is $XP$, and $P$ has no zeros, so it is a constant $c \ne 0$. Then $z^\kappa \Phi(z) \to c$, and a finite limit of $\Phi$ different from 0 needs $\kappa = 0$.
:::

::: answer chk:rhpr-nonhomogeneous
1. By @thm:rhpr-nonhomogeneous there are $-\kappa - 1 = 3$ conditions for a bounded solution and $-\kappa = 4$ for a solution with $\Phi(\infty) = 0$.
2. Here $\kappa = -1$, $X = 1$ inside and $X = z$ outside. So $\frac{g}{X^+} = g$, and $\Psi = z$ inside and $\Psi(z) = -\frac1z$ outside. The solution is $\Phi = z$ inside and $\Phi = -1$ outside. It has $\Phi(\infty) = -1 \ne 0$.
3. Yes. A constant polynomial $P$ is allowed. Since $X(z_0) \ne 0$, we take $P = -\Psi(z_0)$.
:::

::: answer chk:rhpr-dominant
1. $a + b = 2t^2$ and $a - b = 2$, so $G(t) = t^{-2}$ and $\kappa = -2$. There are two conditions on $f$.
2. Here $a = t$ and $b = 1$, so $a^2 - b^2 = t^2 - 1$ has no zero on the circle $|t| = \frac12$. The function $G(t) = \frac{t - 1}{t + 1}$ has its zero and its pole outside. So $\kappa = 0$. For each $f$ there is exactly one solution.
3. At such a point $G = 0$. The canonical solution uses $\log G$, and @exr:rhpr-zero shows that the counts are false for a coefficient with a zero.
:::

::: answer chk:rhpr-arcs
1. $e^{2\pi i\gamma} = i$ gives $\gamma = \frac14$. In the class $\{-1, 1\}$ the canonical solution is $(z + 1)^{3/4} (z - 1)^{1/4}$. It is 0 at both ends, and $\kappa = -1$.
2. We can take $h$ real. Then $\frac{h(a)}{2\pi i}$ and $\frac{h(b)}{2\pi i}$ are imaginary, so $\operatorname{Re} \gamma_c = n_c$. Both rules for $n_c$ give $n_c = 0$. So $\kappa = 0$, and the solutions that are bounded at $\infty$ are $cX$, a space of dimension 1.
3. Yes. The condition is $\int_{-1}^1 \frac{x}{\sqrt{1 - x^2}} \, dx = 0$, and it holds because the function is odd.
:::

::: answer chk:rhpr-hilbert
1. This is $\lambda = 1$ and $c = \operatorname{Re} t^2$. One solution is $z^2$, and the homogeneous problem has the solutions $ia$ with $a \in \mathbb{R}$. So $F(z) = z^2 + ia$.
2. $\kappa = 2$, so there are 5 real parameters. With $h_0, h_1 \in \mathbb{C}$ and $h_2 \in i\mathbb{R}$ the solutions are $F(z) = h_0 + h_1 z + h_2 z^2 - \overline{h_1} z^3 - \overline{h_0} z^4$.
3. $\lambda = \bar\ell$ has the index $\kappa = -2$, so there are $-2\kappa - 1 = 3$ real conditions.
:::

::: answer chk:rhpr-matrix
1. The problem is two separate problems with the indices 1 and $-2$. These are the partial indices. A factorization is $X^+ = \operatorname{diag} \big( \frac{2}{t + 3}, 1 \big)$ and $X^- = \operatorname{diag} \big( 1 - \frac{1}{2t}, 1 \big)$ with $\operatorname{diag}(t, t^{-2})$ in the middle.
2. By @eq:rhpr-count with $m = -1$ the dimension is $2 + 0 + 0 = 2$. In the variables $u_j$ the third problem has the index $-3$, so there are 3 conditions on $g$.
3. $t^k G$ has the same factors with $t^{\kappa_j + k}$ in the middle. So the partial indices are $\kappa_j + k$.
:::

::: answer chk:rhpr-small-norm
1. We need $\|\Delta F\| \le \delta \|F\|$, and $|AB|_F \le |A| \, |B|_F$ is enough for this. Since $|A| \le |A|_F$, the condition $|\Delta| < 1$ is weaker than $|\Delta|_F < 1$. For $\Delta = \delta I$ the first number is $\delta$ and the second one is $\delta \sqrt N$.
2. $\Phi = 1$ inside and $\Phi(z) = \frac{1}{1 + \delta / z}$ outside. This function is holomorphic for $|z| > 1$, because $|\delta| < 1$. The first two terms are 1 and $T1 = -P_-(\frac\delta t) = -\frac\delta t$. They are the first two terms of the geometric series.
3. By @eq:rhpr-small-split the norms $\|\Phi^+ - I\|$ and $\|\Phi^- - I\|$ are at most $\|\Delta\Phi^-\|$. So $\|\Delta\Phi^-\| \le \|\Delta\| + \|\Delta(\Phi^- - I)\| \le \|\Delta\| + \delta \|\Delta\Phi^-\|$, and $\|\Delta\Phi^-\| \le \frac{\|\Delta\|}{1 - \delta}$. Since $|\Delta|_F \le \sqrt N |\Delta|$, we have $\|\Delta\|^2 \le \frac{\eta}{2\pi} N\delta^2$. Hence $\|\Phi^+ - I\| \le \frac{\delta}{1 - \delta} \sqrt{\frac{N\eta}{2\pi}}$.
:::

## Exercises

::: solution exr:rhpr-index-rational
1. We count with part 4 of @prop:rhpr-index. Inside the unit circle there is the zero $\frac12$ and the pole 0 of order 3. So $\kappa = 1 - 3 = -2$.
2. Inside $|t| = 3$ there are both zeros, so $\kappa = 2 - 3 = -1$.
3. No. The functions $G(rt)$ on the unit circle depend continuously on $r > 0$. By part 3 of @prop:rhpr-index the index is constant on each interval of $r$ in which $G(rt)$ has no zero. It can jump only at $r = \frac12$ and $r = 2$: it is $-3$, then $-2$, then $-1$.
:::

::: solution exr:rhpr-t-squared
1. With @eq:rhpr-two-series the equation is $a_n = b_{n-2}$, where $a_n = 0$ for $n < 0$ and $b_n = 0$ for $n > 0$. So $a_n = 0$ for $n \ge 3$, $b_n = 0$ for $n \le -3$, and $a_0 = b_{-2}$, $a_1 = b_{-1}$, $a_2 = b_0$ are free. The solutions are
$$ \Phi(z) = c_0 + c_1 z + c_2 z^2 \quad \text{inside} , \qquad \Phi(z) = \frac{c_0}{z^2} + \frac{c_1}{z} + c_2 \quad \text{outside} . $$
There are $3 = \kappa + 1$ free constants.
2. $\Phi(\infty) = c_2 = 0$ and $\Phi(0) = c_0 = 1$. One constant is left: $\Phi(z) = 1 + c_1 z$ inside and $\Phi(z) = \frac{1}{z^2} + \frac{c_1}{z}$ outside.
:::

::: solution exr:rhpr-additive
1. The function $\frac{1}{z - 3}$ is holomorphic in the unit disc. So $\Phi(z) = \frac{1}{z - 3}$ inside and $\Phi = 0$ outside.
2. Now $\frac{1}{z - 3}$ is holomorphic outside the circle and tends to 0 at $\infty$. So $\Phi = 0$ inside and $\Phi(z) = -\frac{1}{z - 3}$ outside.

There is only one solution with $\Phi(\infty) = 0$, by part 4 of @thm:plem-boundary-values. The right side is the same function in both parts, but the answer depends on the place of the pole.
:::

::: solution exr:rhpr-zero
1. Let $Q = \Phi$ inside and $Q(z) = (z - 1)\Phi(z)$ outside. Both limits of $Q$ on the circle are $\Phi^+(t) = (t - 1)\Phi^-(t)$. So $Q$ is entire by @lem:plem-glue. For large $|z|$ we have $|Q(z)| \le M|z|$, so $Q$ is a polynomial of degree at most 1. From outside $Q(1) = 0 \cdot \Phi^-(1) = 0$. So $Q(z) = c(z - 1)$, and
$$ \Phi(z) = c(z - 1) \quad \text{inside} , \qquad \Phi(z) = c \quad \text{outside} . $$
These functions are solutions. The dimension is 1.
2. $t - (1 - \varepsilon)$ has its zero inside, so $\kappa = 1$ and the dimension is 2. $t - (1 + \varepsilon)$ has its zero outside, so $\kappa = 0$ and the dimension is 1. The curve $G(\Gamma)$ goes through 0 for $\varepsilon = 0$, and an index cannot be defined there.
3. Let $\Phi$ be a solution. The function $k(z) = \big( 1 - \frac1z \big)^{1/2}$ is holomorphic for $|z| > 1$, because $\operatorname{Re}(1 - \frac1z) > 0$. It is continuous up to the circle with the values $g$. Let $Q = \Phi$ inside and $Q(z) = (z - 1)\Phi(z) + k(z)$ outside. The limits on the circle agree, so $Q$ is entire, and it is a polynomial, because it has finite degree at $\infty$. From outside $Q(1) = 0$. So for $z$ outside and near 1
$$ |k(z)| = |Q(z) - (z - 1)\Phi(z)| \le M|z - 1| . $$
But $|k(z)| = |z|^{-1/2} |z - 1|^{1/2}$, and this is larger if $z$ is close to 1. So there is no solution.

If $G$ has no zero and $\kappa \ge -1$, there is a solution for each $g$. The zero of $G$ on the curve destroys this, although the homogeneous problem looks harmless.
:::

::: solution exr:rhpr-rational-factor
1. By @prop:rhpr-index $\kappa = m - n$. Let
$$ X(z) = c \, \frac{\prod_{j=1}^p (z - c_j)}{\prod_{j=1}^q (z - d_j)} \quad \text{inside} , \qquad X(z) = \frac{\prod_{j=1}^n (z - b_j)}{\prod_{j=1}^m (z - a_j)} \quad \text{outside} . $$
Then $X^+ = GX^-$. The function inside has its zeros and poles outside, and the one outside has them inside. For $z \to \infty$ we have $z^{m-n} X(z) \to 1$. So $X$ is the canonical solution by the uniqueness in @thm:rhpr-canonical.
2. $G(t) = \frac32 \cdot \frac{t - 1/3}{t (t + 1/2)} \cdot (t - 2)$. So $\kappa = 1 - 2 = -1$, and
$$ X(z) = \tfrac32 (z - 2) \quad \text{inside} , \qquad X(z) = \frac{z \big( z + \frac12 \big)}{z - \frac13} \quad \text{outside} . $$
3. We have $\frac{g}{X^+} = \frac{2}{3t(t - 2)} = \frac13 \big( \frac{1}{t - 2} - \frac1t \big)$. The first term belongs to the inside, and the second one to the outside. So $\Psi(z) = \frac{1}{3(z - 2)}$ inside and $\Psi(z) = \frac{1}{3z}$ outside. Since $\kappa = -1$, there is exactly one solution, $\Phi = X\Psi$:
$$ \Phi(z) = \tfrac12 \quad \text{inside} , \qquad \Phi(z) = \frac{2z + 1}{2(3z - 1)} \quad \text{outside} . $$
Check: $G\Phi^- + \frac1t = \frac{(3t - 1)(t - 2)}{t(2t + 1)} \cdot \frac{2t + 1}{2(3t - 1)} + \frac1t = \frac{t - 2}{2t} + \frac1t = \frac12$.
:::

::: solution exr:rhpr-conditions
1. $\kappa = -3$, $X = 1$ inside and $X = z^3$ outside. By @thm:rhpr-nonhomogeneous the conditions are $\int_\Gamma g \, d\tau = 0$ and $\int_\Gamma g \, \tau \, d\tau = 0$.
2. By Cauchy's formula $\frac{1}{2\pi i} \int_\Gamma g \, d\tau = 1 + p$ and $\frac{1}{2\pi i} \int_\Gamma g \, \tau \, d\tau = \frac12 + q$. So $p = -1$ and $q = -\frac12$. Then
$$ g(t) = \frac{1}{t - \frac12} - \frac1t - \frac{1}{2t^2} = \frac{1}{4t^2 \big( t - \frac12 \big)} . $$
This function is holomorphic outside $\Gamma$ and tends to 0 at $\infty$. So $\Psi = 0$ inside and $\Psi = -g$ outside, and
$$ \Phi = 0 \quad \text{inside} , \qquad \Phi(z) = -z^3 g(z) = -\frac{z}{4z - 2} \quad \text{outside} . $$
3. The third condition is $\int_\Gamma g \, \tau^2 \, d\tau = 0$. Here $\frac{1}{2\pi i} \int_\Gamma g \, \tau^2 \, d\tau = \frac14$, so it does not hold. This agrees with $\Phi(\infty) = -\frac14$.
:::

::: solution exr:rhpr-exponential
1. $\log G = t + \frac1t$ is continuous, so $\kappa = 0$. As in @ex:rhpr-exponential $X(z) = e^z$ inside and $X(z) = e^{-1/z}$ outside.
2. $\frac{g}{X^+} = 1$, so $\Psi = 1$ inside and $\Psi = 0$ outside. With a constant polynomial $c$ the solutions are $\Phi(z) = (1 + c) e^z$ inside and $\Phi(z) = c \, e^{-1/z}$ outside.
3. $\frac{g(t)}{X^+(t)} = \frac{e^{-t}}{t} = \frac{e^{-t} - 1}{t} + \frac1t$. The first term is holomorphic inside, and the second one outside. So
$$ \Phi(z) = \frac{1 - e^z}{z} \quad \text{inside} , \qquad \Phi(z) = -\frac{e^{-1/z}}{z} \quad \text{outside} . $$
This is the only solution with $\Phi(\infty) = 0$. Check: $G\Phi^- + g = -\frac{e^t}{t} + \frac1t = \Phi^+$.
:::

::: solution exr:rhpr-real
1. The curve $\Gamma$ is connected, so $G > 0$ on $\Gamma$ or $G < 0$ on $\Gamma$. The function $\log |G|$ or $\log |G| + \pi i$ is a continuous logarithm. By part 5 of @prop:rhpr-index $\kappa = 0$.
2. Let $h = \log G = \sum_k c_k t^k$. Since $h$ is real, $c_{-k} = \overline{c_k}$. By @eq:rhpr-fourier we have for $|z| < 1$
$$ X(z) = \exp \Big( \sum_{k \ge 0} c_k z^k \Big) , \qquad \overline{X(1/\bar z)} = \exp \Big( -\sum_{k < 0} \overline{c_k} \, z^{-k} \Big) = \exp \Big( -\sum_{k > 0} c_k z^k \Big) . $$
The product is $e^{c_0}$, and $c_0$ is the mean value of $h$.
3. For $z \to t$ part 2 gives $X^+ \, \overline{X^-} = e^{c_0}$. Since $c_0$ is real, $\frac{1}{X^-} = e^{-c_0} \, \overline{X^+}$. So $G = \frac{X^+}{X^-} = e^{-c_0} |X^+|^2$. Take $f = e^{-c_0 / 2} X$ in the disc.
:::

::: solution exr:rhpr-segment
1. By @thm:rhpr-arcs $\Phi = XP$ with the four functions of @eq:rhpr-roots. In the class $\varnothing$ we have $zX(z) \to 1$. So $P = 1$, and $\Phi(z) = \frac{1}{\sqrt{z^2 - 1}}$ is the only solution. In the other three classes $X$ tends to 1 or behaves like $z$. Then $XP \to 0$ holds only for $P = 0$. So there is no solution in these classes.
2. Above the segment $\sqrt{z^2 - 1}$ has the limit $i\sqrt{1 - x^2}$. So $\Phi^+ = \frac{-i}{\sqrt{1 - x^2}}$, and $\varphi = 2\Phi^+ = \frac{-2i}{\sqrt{1 - x^2}}$. The integral is $-2i\pi$. This agrees with $\Phi = C\varphi$, because $z \, (C\varphi)(z) \to -\frac{1}{2\pi i} \int \varphi \, dx = 1$.
3. The function $\frac{z^2}{(z^2 - 1)^{3/2}}$ also changes its sign on the segment and satisfies $z\Phi(z) \to 1$. Near the ends it is as large as $|z \mp 1|^{-3/2}$. So it is in no class of @def:rhpr-class.
:::

::: solution exr:rhpr-hilbert-negative
1. Here $\kappa = -1$, $|\lambda| = 1$ and $\omega = 0$. So $q = 0$ and $c_1 = c$. By @thm:rhpr-hilbert there is one condition, $\int_0^{2\pi} c(e^{i\theta}) \, d\theta = 0$. Then
$$ F(z) = \frac{K(z)}{z} = 2 \sum_{k=0}^\infty \hat c_{k+1} z^k $$
is the only solution.
2. The coefficients are $\hat c_1 = \frac12$ and $\hat c_3 = \frac{2}{2i} = -i$. So $F(z) = 1 - 2iz^2$.
3. With $\ell(t) = t$ the formula @eq:rhpr-oblique says that $F = u_x - iu_y$ solves the problem of part 1. The function $F$ is the derivative of $U(z) = z - \frac{2i}{3} z^3$, and $u = \operatorname{Re} U + C$ with a real constant $C$. So in polar coordinates
$$ u = r\cos\theta + \tfrac23 r^3 \sin 3\theta + C . $$
Its derivative by $r$ at $r = 1$ is $\cos\theta + 2\sin 3\theta$.
:::

::: solution exr:rhpr-minus-one
1. Part 2 of @thm:rhpr-nonhomogeneous with $\kappa = -1$ gives exactly one solution $\Phi = X\Psi$. For $z \to \infty$ we have $\frac{X(z)}{z} \to 1$, and by @eq:rhpr-moment-series $z\Psi(z) \to -\frac{\mu_0}{2\pi i}$. The product is the claim.
2. $X = 1$ inside and $X = z$ outside. The term $\frac{1}{t - 3}$ belongs to the inside. The term $\frac{1}{3t - 1}$ has its pole at $\frac13$, so it belongs to the outside. So
$$ \Phi(z) = \frac{1}{z - 3} \quad \text{inside} , \qquad \Phi(z) = -\frac{z}{3z - 1} \quad \text{outside} , $$
and $\Phi(\infty) = -\frac13$. The moment is $\mu_0 = \int_\Gamma \frac{d\tau}{3\tau - 1} = \frac{2\pi i}{3}$, and this gives the same value.
3. A solution exists only if $\mu_0 = 0$. The errors of $g$ change $\mu_0$, so the problem with the given data has no solution in general, even if the exact problem has one. A program that solves linear equations then has a remainder that does not become small, or it stops with a singular matrix. A good program computes $\mu_0$ first. If $\mu_0$ is as small as the errors, it solves the problem with $g - \frac{\mu_0}{2\pi i} \frac{X^+}{\tau}$, for which the moment is 0. If $\mu_0$ is larger, the model is wrong.
:::

::: solution exr:rhpr-null-space
1. Here $G = \frac{a - b}{a + b} = p$ and $\kappa = m$. We write $p = p_i p_o$, where $p_o$ is a polynomial with zeros outside $\Gamma$ only. By @exr:rhpr-rational-factor $X = p_o$ inside and $X = \frac{1}{p_i}$ outside. So $Z = (a + b)X^+ = p_o$. In @eq:rhpr-closed with $f = 0$ we have $a^2 - b^2 = p$, and
$$ \varphi = \frac{b Z Q}{a^2 - b^2} = \frac{b \, p_o \, Q}{p_i p_o} = \frac{bQ}{p_i} , \qquad \deg Q \le m - 1 . $$
For $m = 0$ the kernel is $\{0\}$.
2. $a = \frac{1 + p}{2} = 2t^2$ and $b = \frac{1 - p}{2} = 1 - 2t^2$. Both zeros $\pm\frac12$ of $p$ are inside, and $p_i(t) = t^2 - \frac14$. The kernel consists of
$$ \varphi(t) = \frac{(1 - 2t^2)(c_0 + c_1 t)}{t^2 - \frac14} . $$
For $c_0 = 1$ and $c_1 = 0$ we have $\varphi(t) = -2 + \frac{1/2}{t^2 - 1/4}$. The constant belongs to the inside and the fraction to the outside. So $P_+\varphi = -2$ and $P_-\varphi = \frac{1/2}{t^2 - 1/4}$. The equation is $(a + b)P_+\varphi + (a - b)P_-\varphi = -2 + (4t^2 - 1) \cdot \frac{1/2}{t^2 - 1/4} = -2 + 2 = 0$.
:::

::: solution exr:rhpr-point
1. The function $t - z_0$ has the index 1, because $z_0 \in D$. So $(\tau - z_0)^{-\kappa} G(\tau)$ has the index 0 and a logarithm $h_0 \in C^\alpha(\Gamma)$. Let $Y = e^{Ch_0}$ inside and $Y(z) = (z - z_0)^{-\kappa} e^{(Ch_0)(z)}$ outside. The proof of parts 1 and 2 of @thm:rhpr-canonical does not change, so $Y^+ = GY^-$, and $Y$ and its limits have no zeros. At $\infty$ we have $(z - z_0)^\kappa Y(z) \to 1$. Since $\big( \frac{z}{z - z_0} \big)^\kappa \to 1$, also $z^\kappa Y(z) \to 1$. By the uniqueness in @thm:rhpr-canonical $Y = X$. So the choice of the point changes the formula, but not the function.
2. If $z_0$ is outside $\Gamma$, then $t - z_0$ has the index 0. So $(\tau - z_0)^{-\kappa} G(\tau)$ still has the index $\kappa$, and for $\kappa \ne 0$ it has no continuous logarithm on $\Gamma$.
3. Let $\Phi$ be such a solution with the poles $w_1, \ldots, w_k$, where each pole appears as often as its order says. Let $p(z) = \prod_j (z - w_j)$. Then $p\Phi$ is holomorphic off $\Gamma$, and $(p\Phi)^+ = G(p\Phi)^-$. By @thm:rhpr-homogeneous $p\Phi = XP$ with a polynomial $P$. So $\Phi = XR$ with $R = \frac Pp$, and $R$ has no pole on $\Gamma$, because no $w_j$ is on $\Gamma$. Conversely, each $XR$ with such an $R$ is a solution, because $R$ has no jump.
4. By part 3 the solutions are $\frac{XP}{z - z_1}$ with a polynomial $P$. They are bounded at $\infty$ if and only if $\deg P \le \kappa + 1$. So there are $\kappa + 2$ independent solutions, one more than without the pole.
:::

::: solution exr:rhpr-transposed
1. By @eq:plem-pairing with $b\psi$ in place of $\psi$ we have $\int_\Gamma b \, (S\varphi) \, \psi \, d\tau = -\int_\Gamma \varphi \, S(b\psi) \, d\tau$. We add $\int_\Gamma a\varphi\psi \, d\tau$ to both sides.
2. The density is $b\psi \in C^\alpha(\Gamma)$, so $\Theta^+ - \Theta^- = b\psi$ and $\Theta^+ + \Theta^- = S(b\psi) = a\psi$. The half sum and the half difference give the two formulas. So
$$ \Theta^+ = \frac{a + b}{a - b} \, \Theta^- = G^{-1} \Theta^- , \qquad \Theta(\infty) = 0 . $$
3. The coefficient $G^{-1}$ has the index $-\kappa$ and the canonical solution $\frac1X$, by the uniqueness in @thm:rhpr-canonical. By @thm:rhpr-homogeneous $\Theta = \frac PX$ with $\deg P \le -\kappa - 1$, and $\Theta = 0$ if $\kappa \ge 0$. So $\psi = \frac{2\Theta^+}{a + b} = \frac{2P}{(a + b)X^+} = \frac{2P}{Z}$. Conversely, let $\Theta = \frac PX$ with $\deg P \le -\kappa - 1$, and let $\psi = \frac{2P}{Z}$. Then $\Theta^+ = \frac12 (a + b)\psi$ and $\Theta^- = \frac12 (a - b)\psi$. So $\Theta$ has the jump $b\psi$ and the limit 0 at $\infty$, and $\Theta = C(b\psi)$ by part 4 of @thm:plem-boundary-values. Hence $S(b\psi) = \Theta^+ + \Theta^- = a\psi$, that is, $A'\psi = 0$. With $Q = 2P$ this is the claim.
4. For $\kappa \ge 0$ there is always a solution, and only $\psi = 0$ is in the kernel of $A'$. For $\kappa < 0$ the condition for the functions $\psi = \frac{\tau^m}{Z}$ with $0 \le m \le -\kappa - 1$ is @eq:rhpr-dominant-conditions. These functions span the kernel of $A'$.
5. As in part 3 the solutions are $\Theta = \frac PX$ with $\deg P \le -\kappa - 1$. So $\int_\Gamma g \, \Theta^+ \, d\tau = 0$ for all of them says that $\int_\Gamma \frac{g \, \tau^m}{X^+} \, d\tau = \mu_m = 0$ for $m = 0, \ldots, -\kappa - 1$. These are the conditions of part 4 of @thm:rhpr-nonhomogeneous. For $\kappa \ge 0$ there is no condition.
:::

::: solution exr:rhpr-jump
1. For $0 < \theta < 2\pi$ we have $1 - e^{i\theta} = -2i \sin\frac\theta2 \, e^{i\theta/2} = 2\sin\frac\theta2 \, e^{i(\theta - \pi)/2}$. The angle $\frac{\theta - \pi}{2}$ is between $-\frac\pi2$ and $\frac\pi2$, so it is the principal argument. For $1 - e^{-i\theta}$ we take the conjugate. So
$$ X_0^+ = e^{i\pi\beta} \Big( 2\sin\frac\theta2 \Big)^\beta e^{i\beta(\theta - \pi)/2} , \qquad X_0^- = \Big( 2\sin\frac\theta2 \Big)^\beta e^{-i\beta(\theta - \pi)/2} . $$
The quotient is $e^{i\pi\beta} e^{i\beta(\theta - \pi)} = e^{i\beta\theta}$.
2. Let $\Phi$ be such a solution and $q = \frac{\Phi}{X_0}$. The function $X_0$ has no zero off the circle and on it for $t \ne 1$. So $q$ has no jump, and by @lem:plem-glue it is holomorphic on $\mathbb{C} \setminus \{1\}$. Near 1 the modulus of $X_0$ is at least a positive number times $|z - 1|^\beta$. So $|z - 1| \, |q(z)| \le M|z - 1|^{1 - \beta} |\Phi(z)| \to 0$, because $\beta < 1$ and $\Phi$ is almost bounded. The singularity at 1 is removable, and $q$ is entire. Since $X_0 \to 1$ at $\infty$, $q$ is bounded, so it is a constant. The solutions are $cX_0$. The dimension is 1, and the index of this class is 0.
3. Let $X_1(z) = \frac{X_0(z)}{z - 1}$. Near 1 it is as large as $|z - 1|^{\beta - 1}$, so $\delta = 1 - \beta < 1$ is possible. For a solution $\Phi$ of this class and $q = \frac{\Phi}{X_1}$ we have $|z - 1| \, |q(z)| \le M|z - 1|^{2 - \beta - \delta} \to 0$, because $\beta + \delta < 2$. So $q$ is entire. Since $zX_1(z) \to 1$, $q$ is a polynomial of degree at most 1. The solutions are $X_1(z)(c_0 + c_1 z)$. The dimension is 2, and the index of this class is 1.
4. For $\beta \to 1$ the coefficient tends to $t$, and $X_1$ tends to 1 inside and $\frac1z$ outside. This is the canonical solution for $G = t$, and the index 1 is the right one. $X_0$ tends to $z - 1$ inside and $\frac{z - 1}{z}$ outside. This is the solution for $G = t$ that is 0 at $t = 1$. For $\beta \to 0$ the coefficient tends to 1 and $X_0$ tends to 1, the canonical solution for $G = 1$ with the index 0. $X_1$ tends to $\frac{1}{z - 1}$. This function is in no class with $\delta < 1$. So for $\beta$ near 0 the first class is the natural one, and for $\beta$ near 1 the second one.
:::

::: solution exr:rhpr-determinant
1. By @eq:rhpr-birkhoff $\det G(t) = \det X^+(t) \cdot t^{\kappa_1 + \dots + \kappa_N} \cdot \det X^-(t)$. The function $(r, t) \mapsto \det X^+(rt)$ is continuous on $[0, 1] \times \Gamma$ and has no zeros. For $r = 0$ it is constant in $t$, so its index is 0. By part 3 of @prop:rhpr-index $\operatorname{wind} \det X^+ = 0$. For $X^-$ we use $\det X^-(\frac tr)$ for $0 < r \le 1$ and the value $\det X^-(\infty)$ for $r = 0$. So $\operatorname{wind} \det X^- = 0$. By part 1 of the same proposition the index of $\det G$ is $\kappa_1 + \dots + \kappa_N$.
2. We have $\det G = 1$, so $\kappa_1 + \kappa_2 = 0$ and $\kappa_1 = -\kappa_2 \ge 0$. By @eq:rhpr-count with $m = -1$ the number $\kappa_1$ is the dimension of the space of solutions with $\Phi(\infty) = 0$. The first line of the system is $\Phi_1^+ = t\Phi_1^-$. So $\Phi_1 = c$ inside and $\Phi_1(z) = \frac cz$ outside. The second line is
$$ \Phi_2^+ = \frac1t \, \Phi_2^- + \frac{c \, p(t)}{t} , \qquad \Phi_2(\infty) = 0 . $$
This coefficient has the index $-1$ and $X^+ = 1$. By part 4 of @thm:rhpr-nonhomogeneous there is a solution if and only if $c \int_\Gamma \frac{p(\tau)}{\tau} \, d\tau = 2\pi i \, c \, \hat p_0 = 0$, and then it is unique. So for $\hat p_0 \ne 0$ we get $c = 0$ and $\Phi = 0$, and the partial indices are 0 and 0. For $\hat p_0 = 0$ the constant $c$ is free, and the partial indices are 1 and $-1$. In @ex:rhpr-partial-indices $p = \varepsilon$ is constant.
:::

::: solution exr:rhpr-near-identity
1. For $0 \le s \le 1$ we have $|s\Delta(t)| < 1$. So $(I + s\Delta(t))v = 0$ gives $|v| = |s\Delta(t)v| < |v|$ unless $v = 0$, and $I + s\Delta(t)$ is invertible. The function $\det(I + s\Delta(t))$ is continuous on $[0, 1] \times \Gamma$ and has no zeros. By part 3 of @prop:rhpr-index $\operatorname{wind} \det G = \operatorname{wind} 1 = 0$. By @thm:rhpr-birkhoff $G$ has partial indices, and by @exr:rhpr-determinant their sum is 0.

Suppose that one of them is positive. By @prop:rhpr-partial-indices with $m = -1$ there is a solution $\Phi \ne 0$ of $\Phi^+ = G\Phi^-$ with $\Phi(\infty) = 0$, a column of $N$ functions that are continuous up to the circle. The power series inside gives $\Phi^+$ the Fourier coefficients with $n \ge 0$ only. The series outside gives $\Phi^-$ those with $n < 0$ only, because $\Phi(\infty) = 0$. So $\Phi^+$ and $\Phi^-$ are orthogonal in the space $L^2$ of columns, and
$$ \|\Phi^+\|^2 + \|\Phi^-\|^2 = \|\Phi^+ - \Phi^-\|^2 = \|\Delta\Phi^-\|^2 \le \delta^2 \|\Phi^-\|^2 . $$
Since $\delta < 1$, this gives $\Phi^- = 0$, then $\Phi^+ = G\Phi^- = 0$. So $\Phi = 0$, a contradiction. Therefore all partial indices are at most 0. Their sum is 0, so all are 0.

2. By part 1 the factorization is $G = X^+ X^-$. Let
$$ \Phi^+ = X^+ \, X^-(\infty) , \qquad \Phi^- = (X^-)^{-1} \, X^-(\infty) . $$
Then $G\Phi^- = X^+ X^-(\infty) = \Phi^+$. The entries extend to the inside and to the outside as holomorphic functions that are Hölder continuous up to the circle, because $\det X^-$ has no zeros. At $\infty$ the value is $I$. So this is a solution in the sense of $L^2$. By part 1 of @thm:rhpr-small-norm there is only one.
3. Let $M = \max_t |G(t)|$. For a vector $v$ with $|v| = 1$ and $s > 0$
$$ |(I - sG(t))v|^2 = 1 - 2s \operatorname{Re} \langle G(t)v, v \rangle + s^2 |G(t)v|^2 \le 1 - 2sc + s^2 M^2 . $$
For $s = \frac{c}{M^2}$ the right side is $1 - \frac{c^2}{M^2} < 1$, for all $t$. So $sG = I + \Delta$ with $\Delta = sG - I$ and $\sup |\Delta| < 1$. By part 1 the partial indices of $sG$ are 0. If $sG = X^+X^-$, then $G = \big( \frac1s X^+ \big) X^-$. So the partial indices of $G$ are 0 too.
:::

::: solution exr:rhpr-fft
1. $\big( 1 - \frac t2 \big) \big( 1 - \frac{1}{2t} \big) = 1 + \frac14 - \frac12 \big( t + \frac1t \big) = \frac54 - \cos\theta$. So $\kappa = 1$, and
$$ X(z) = \frac{1}{1 - \frac z2} \quad \text{inside} , \qquad X(z) = \frac1z \Big( 1 - \frac{1}{2z} \Big) \quad \text{outside} . $$
2. The largest errors at 1000 points of the circle, from the test of the package:

| $n$ | error of $X^+$ | error of $X^-$ |
| --- | --- | --- |
| 8 | $3.5 \cdot 10^{-2}$ | $2.4 \cdot 10^{-2}$ |
| 16 | $1.2 \cdot 10^{-3}$ | $7.3 \cdot 10^{-4}$ |
| 32 | $2.4 \cdot 10^{-6}$ | $1.4 \cdot 10^{-6}$ |
| 64 | $1.9 \cdot 10^{-11}$ | $1.1 \cdot 10^{-11}$ |

3. With $r = 1.01 - \sqrt{1.01^2 - 1} = 0.86823$ we have $1.01 - \cos\theta = \frac{1}{2r} (1 - rt) \big( 1 - \frac rt \big)$. So $X(z) = \frac{2r}{1 - rz}$ inside. The largest relative errors of $X^+$ are:

| $n$ | 16 | 32 | 64 | 128 | 256 |
| --- | --- | --- | --- | --- | --- |
| error | $2.1 \cdot 10^{-1}$ | $3.6 \cdot 10^{-2}$ | $2.0 \cdot 10^{-3}$ | $1.2 \cdot 10^{-5}$ | $7.4 \cdot 10^{-10}$ |

The logarithm is $h(t) = \log(2r) - \log(1 - rt) - \log \big( 1 - \frac rt \big)$, with $r = \frac12$ in part 2 (there the constant is 0). Its Fourier coefficients are $c_k = \frac{r^{|k|}}{|k|}$ for $k \ne 0$. With $n$ points the program keeps the coefficients with $|k|$ up to about $\frac n2$. So the error is about as large as $r^{n/2}$: if $n$ doubles, the error is squared, up to factors that change slowly. For $r = \frac12$ this is $2^{-n/2}$. For $r = 0.86823$ one needs about five times as many points, because $\frac{\log 2}{-\log 0.86823} = 4.9$.
:::

::: solution exr:rhpr-lean
Part 1: by Cauchy's estimate on the circle $|z| = r$ the Taylor coefficient with the number $k$ is at most $C(1 + r)^n r^{-k}$. This tends to 0 for $r \to \infty$ if $k > n$. So the Taylor series is a polynomial of degree at most $n$.

Part 2: the functions $f(z)$ and $z^n g(\frac1z)$ are holomorphic for $z \ne 0$ and agree on the circle. By the identity theorem they agree for all $z \ne 0$. For $|z| \ge 1$ the function $g(\frac1z)$ is bounded, so $|f(z)| \le N|z|^n$ there, and part 1 applies.

Part 3: by part 2 with $n = 0$ the function $z^n f(z)$ is constant. Its value at 0 is 0.

```lean
import Mathlib.Analysis.Complex.Liouville
import Mathlib.Analysis.Complex.TaylorSeries
import Mathlib.Analysis.Complex.CauchyIntegral
import Mathlib.Analysis.Analytic.Uniqueness
import Mathlib.Analysis.Normed.Module.Connected
import Mathlib.Algebra.Polynomial.BigOperators
import Mathlib.LinearAlgebra.Complex.FiniteDimensional

open Complex Polynomial Filter Topology

/-- Part 1. -/
theorem poly_of_growth {f : ℂ → ℂ} (hf : Differentiable ℂ f) {A : ℝ} {n : ℕ}
    (h : ∀ z, ‖f z‖ ≤ A * (1 + ‖z‖) ^ n) :
    ∃ p : ℂ[X], p.natDegree ≤ n ∧ ∀ z, f z = p.eval z := by
  have hd (m : ℕ) : iteratedDeriv (n + (m + 1)) f 0 = 0 := by
    set c : ℝ := ((n + (m + 1)).factorial : ℝ)
    have hb (r : ℝ) (hr : 0 < r) :
        ‖iteratedDeriv (n + (m + 1)) f 0‖ ≤
          c * (A * (1 + r) ^ n) / r ^ (n + (m + 1)) :=
      norm_iteratedDeriv_le_of_forall_mem_sphere_norm_le _ hr hf.diffContOnCl
        fun z hz => by simpa [mem_sphere_zero_iff_norm.1 hz] using h z
    have hr (r : ℝ) (hr : 0 < r) : c * (A * (1 + r) ^ n) / r ^ (n + (m + 1)) =
        c * A * (r⁻¹ + 1) ^ n * r⁻¹ ^ (m + 1) := by
      have : r⁻¹ + 1 = (1 + r) * r⁻¹ := by field_simp
      rw [this, mul_pow, pow_add r, inv_pow, inv_pow, div_eq_mul_inv, mul_inv]
      ring
    have hi := tendsto_inv_atTop_zero (𝕜 := ℝ)
    have hl : Tendsto (fun r : ℝ => c * A * (r⁻¹ + 1) ^ n * r⁻¹ ^ (m + 1))
        atTop (𝓝 0) := by
      simpa using (((hi.add_const 1).pow n).const_mul (c * A)).mul (hi.pow (m + 1))
    refine norm_le_zero_iff.1 (ge_of_tendsto hl ?_)
    filter_upwards [eventually_gt_atTop 0] with r h0
    exact (hb r h0).trans_eq (hr r h0)
  refine ⟨∑ k ∈ Finset.range (n + 1),
    Polynomial.C ((k.factorial : ℂ)⁻¹ * iteratedDeriv k f 0) * X ^ k, ?_, fun z => ?_⟩
  · refine natDegree_sum_le_of_forall_le _ _ fun k hk => ?_
    exact (natDegree_C_mul_X_pow_le _ _).trans (by simpa [Nat.lt_succ_iff] using hk)
  · rw [← taylorSeries_eq_of_entire' (c := 0) z hf, eval_finsetSum,
      tsum_eq_sum (s := Finset.range (n + 1))]
    · exact Finset.sum_congr rfl fun k _ => by simp
    · intro k hk
      obtain ⟨m, rfl⟩ := Nat.exists_eq_add_of_le (not_lt.1 (mt Finset.mem_range.2 hk))
      rw [add_assoc, add_comm 1 m, hd m]
      simp

/-- Two holomorphic functions off 0 that agree on the unit circle are equal. -/
theorem eq_of_circle {F H : ℂ → ℂ} (hF : DifferentiableOn ℂ F {0}ᶜ)
    (hH : DifferentiableOn ℂ H {0}ᶜ) (h : ∀ t : ℂ, ‖t‖ = 1 → F t = H t) :
    ∀ z, z ≠ 0 → F z = H z := by
  have ho : IsOpen ({0}ᶜ : Set ℂ) := isOpen_compl_singleton
  have hc : IsPreconnected ({0}ᶜ : Set ℂ) :=
    (isConnected_compl_singleton_of_one_lt_rank
      (rank_real_complex ▸ Cardinal.one_lt_two) 0).isPreconnected
  have hd : HasDerivAt (fun s : ℝ => cexp (s * I)) I 0 := by
    simpa using ((hasDerivAt_id (0 : ℝ)).ofReal_comp.mul_const I).cexp
  have ht : Tendsto (fun s : ℝ => cexp (s * I)) (𝓝[≠] 0) (𝓝[≠] 1) := by
    simpa using hd.tendsto_nhdsNE I_ne_zero
  have hf : ∃ᶠ t in 𝓝[≠] (1 : ℂ), F t = H t :=
    ht.frequently
      (Eventually.of_forall fun s : ℝ => h _ (norm_exp_ofReal_mul_I s)).frequently
  intro z hz
  exact (hF.analyticOnNhd ho).eqOn_of_preconnected_of_frequently_eq
    (hH.analyticOnNhd ho) hc (by simp) hf hz

theorem differentiableOn_pow_mul_inv {g : ℂ → ℂ} (hg : Differentiable ℂ g)
    (n : ℕ) :
    DifferentiableOn ℂ (fun z => z ^ n * g z⁻¹) {0}ᶜ :=
  (differentiable_id.pow n).differentiableOn.mul
    (hg.comp_differentiableOn (differentiableOn_id.inv fun _ hz => hz))

/-- Part 2. -/
theorem poly_of_circle {f g : ℂ → ℂ} (hf : Differentiable ℂ f)
    (hg : Differentiable ℂ g) {n : ℕ}
    (h : ∀ t : ℂ, ‖t‖ = 1 → f t = t ^ n * g t⁻¹) :
    ∃ p : ℂ[X], p.natDegree ≤ n ∧ ∀ z, f z = p.eval z := by
  have hfg := eq_of_circle hf.differentiableOn (differentiableOn_pow_mul_inv hg n) h
  obtain ⟨M, hM⟩ := (isCompact_closedBall (0 : ℂ) 1).exists_bound_of_continuousOn
    hf.continuous.continuousOn
  obtain ⟨N, hN⟩ := (isCompact_closedBall (0 : ℂ) 1).exists_bound_of_continuousOn
    hg.continuous.continuousOn
  have hM0 : 0 ≤ M := (norm_nonneg _).trans (hM 0 (by simp))
  have hN0 : 0 ≤ N := (norm_nonneg _).trans (hN 0 (by simp))
  refine poly_of_growth hf (A := M + N) fun z => ?_
  have hp : 1 ≤ (1 + ‖z‖) ^ n := one_le_pow₀ (by linarith [norm_nonneg z])
  rcases le_total ‖z‖ 1 with hz | hz
  · calc ‖f z‖ ≤ M := hM z (by simpa using hz)
      _ ≤ (M + N) * 1 := by linarith
      _ ≤ _ := by gcongr
  · have hz0 : z ≠ 0 := norm_pos_iff.1 (by linarith)
    rw [hfg z hz0, norm_mul, norm_pow, mul_comm]
    gcongr
    · exact (hN _ (by simpa using inv_le_one_of_one_le₀ hz)).trans (by linarith)
    · linarith

/-- Part 3. -/
theorem zero_of_circle {f g : ℂ → ℂ} (hf : Differentiable ℂ f)
    (hg : Differentiable ℂ g) {n : ℕ}
    (hn : n ≠ 0) (h : ∀ t : ℂ, ‖t‖ = 1 → t ^ n * f t = g t⁻¹) : ∀ z, f z = 0 := by
  obtain ⟨p, hp, hpe⟩ := poly_of_circle (n := 0) ((differentiable_id.pow n).mul hf) hg
    (by simpa using h)
  obtain ⟨c, rfl⟩ := natDegree_eq_zero.1 (Nat.le_zero.1 hp)
  have hc : c = 0 := by simpa [hn] using (hpe 0).symm
  have h0 (z : ℂ) (hz : z ≠ 0) : f z = 0 := by simpa [hc, hz, hn] using hpe z
  have : f = fun _ => 0 := hf.continuous.ext_on (dense_compl_singleton 0) continuous_const h0
  exact fun z => congrFun this z
```

*On paper.* Let $\Phi$ be a solution for $G(t) = t^\kappa$ that is bounded at $\infty$. Here $X = 1$ inside the circle and $X = z^{-\kappa}$ outside. Let $f = \Phi$ inside and $f = z^\kappa \Phi$ outside. The limits on the circle agree, since $\Phi^+ = t^\kappa \Phi^-$. By @lem:plem-glue $f$ is entire. Let $g(w) = \Phi(\frac1w)$ for $0 < |w| < 1$ and $g(w) = w^\kappa \Phi(\frac1w)$ for $|w| > 1$. These limits also agree on the circle. The point $w = 0$ is a removable singularity, because $\Phi$ is bounded at $\infty$. So $g$ is entire. On the circle $f(t) = \Phi^+(t)$ and $g(\frac1t) = \Phi^-(t)$, and the equation of the problem is $f(t) = t^\kappa g(\frac1t)$.

- For $\kappa = n \ge 0$ part 2 says that $f$ is a polynomial of degree at most $n$. Conversely, each such polynomial gives the solution $\Phi = Xf$. So the dimension is $n + 1 = \kappa + 1$.
- For $\kappa = -n < 0$ the equation is $t^n f(t) = g(\frac1t)$. Part 3 says $f = 0$, and then $\Phi = 0$. So the dimension is 0.

This is the count in part 2 of @thm:rhpr-homogeneous.
:::
