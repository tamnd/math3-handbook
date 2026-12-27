---
title: Solutions
---

## Check yourself

::: answer chk:hsev-opening
1. For $t \ne 0$ the value on the line is $\frac{tx}{x^2 + t^2}$, and it goes to 0. On the two axes the value is 0. On the parabola the value is $\frac{x^4}{2x^4} = \frac12$ for each $x \ne 0$. So $g$ is not continuous at the origin, and no line shows it.
2. Exactly for $\lvert w \rvert > 1$. Then $\lvert z^2 + w^2 \rvert \ge \lvert w \rvert^2 - 1 > 0$. For $\lvert w \rvert \le 1$ the function has the poles $z = \pm iw$ in the closed disc, and it is not bounded near them in the open disc.
3. The step from $(z, 0)$ to $(z, w)$ uses @eq:hsev-slope for a function of $w$. For fixed $z \ne 0$ the function $g_1$ is not holomorphic in $w$, so this bound does not hold for it.
:::

::: answer chk:hsev-space
1. A point with exactly one coordinate equal to 0 stands for a circle. The origin stands for one point.
2. The numbers $\lvert z \rvert^2 + \lvert w \rvert^2$ on the bidisc come as close to $2\delta^2$ as we like and do not reach it. So the condition is $2\delta^2 \le 1$, that is $\delta \le \frac{1}{\sqrt2}$.
3. $L(z, w) = \frac12 z + \frac12 \bar z + \frac12 w - \frac12 \bar w$, because $i \operatorname{Im} w = \frac12 (w - \bar w)$.
:::

::: answer chk:hsev-cauchy
1. In the limit $t \to 1$. There $f$ must be uniformly continuous on the closed polydisc, so that its values on the smaller tori converge to its values on $\mathbb{T}(a, r)$.
2. It is holomorphic in $w$ for each fixed $z$. It is holomorphic in $z$ only for $w = 0$. We have $\bar\partial_1 f = w$ and $\bar\partial_2 f = 0$, so $f$ is complex differentiable exactly at the points $(z, 0)$. It is not holomorphic on any open set that is not empty.
3. The value is 1. This is Cauchy's formula for the function $f = 1$ at the point $(0, 0)$.
:::

::: answer chk:hsev-series
1. It is $\binom31 / 3^4 = \frac{3}{81} = \frac{1}{27}$. Cauchy's estimate with $M = 1$ and radii 1 gives only $\lvert c_{(2,1)} \rvert \le 1$.
2. For all radii with $P(0, r) \subseteq B_2$. These are the radii with $r_1^2 + r_2^2 \le 1$.
3. The set must satisfy $e^{i\theta} E = E$ for each real $\theta$, and with $\zeta$ it must contain $\tau\zeta$ for all $\lvert \tau \rvert \le 1$. The set $\{ \lvert z \rvert + \lvert w \rvert < 1 \}$ has both properties.
:::

::: answer chk:hsev-same
1. Yes. Let $p \ne q$ be two points of the set. On the complex line $p + \tau (q - p)$ the first coordinate is $p_1 + \tau (q_1 - p_1)$. It is 0 for at most one $\tau$, and this is not $\tau = 0$ or $\tau = 1$. The plane without one point is path connected, so there is a path from $\tau = 0$ to $\tau = 1$ that avoids this $\tau$.
2. No, $f(z, w) = w$ is an example. The second answer is yes: $\partial_1^k f(0)$ is the $k$-th derivative of $z \mapsto f(z, 0) = 0$ at 0.
3. On $\Delta^2$ yes, since $\lvert f_k \rvert \le 1$ for all $k$. On $\mathbb{C}^2$ no, since $f_k(2, 1) = 2^k$.
:::

::: answer chk:hsev-maps
1. The derivative is $F'(z, w) = \begin{pmatrix} 1 & 2w \\ 0 & 1 \end{pmatrix}$, and the inverse map is $(u, v) \mapsto (u - v^2, v)$. Since $J_F = 1$, $F$ keeps all volumes.
2. We have $\partial_2 F = 2w$. At $(1, 1)$ this is 2, so the theorem applies, and $g(z)$ is the square root of $z$ near $z = 1$ with $g(1) = 1$. At $(0, 0)$ it is 0, so the theorem does not apply.
3. Yes, of dimension 1. For $h = z^2 + w^2 - 1$ the matrix is $(2z \;\; 2w)$. It is 0 only at the origin, and the origin is not in the set. So @prop:hsev-equations applies at each point.
:::

::: answer chk:hsev-forms
1. $\partial (z \bar z w) = \bar z w \, dz + z \bar z \, dw$ and $\bar\partial (z \bar z w) = z w \, d\bar z$.
2. There are $3 \cdot 3 = 9$ of type $(1, 1)$. There are $\binom62 = 15$ basis forms of degree 2.
3. Yes, $u = w \bar z$ is a solution.
:::

::: answer chk:hsev-ball
1. In the bound $R$ for the components of $F^m$. It is the same for all $m$, and it stands on the right side of Cauchy's estimate.
2. The first one is not: $(-2.9, 0)$ is in the set and $(2.9, 0)$ is not. The second one is.
3. The map $(z, w) \mapsto (w, z)$ is linear and keeps the norm, so it is an automorphism of $B_2$. It moves $(0, \frac12)$ to $(\frac12, 0)$.
4. For $n = 1$ there is no second vector $e_2$. The boundary of $\Delta$ is a circle and contains no flat disc.
:::

## Exercises

::: solution exr:hsev-square
We have $f = \sum_j z_j \bar z_j$, so $\bar\partial_j f = z_j$ and
$$ \bar\partial f = \sum_j z_j \, d\bar z_j , \qquad \partial\bar\partial f = \sum_j dz_j \wedge d\bar z_j . $$
The function is smooth, so it is complex differentiable exactly where all $\bar\partial_j f = z_j$ are 0. This is only the origin.
:::

::: solution exr:hsev-ellipsoid
Call the set $E$. With $\rho_1 = \lvert z \rvert$ and $\rho_2 = \lvert w \rvert$, @eq:hsev-volume gives
$$ \lambda(E) = 4\pi^2 \int_0^a \rho_1 \int_0^{b \sqrt{1 - \rho_1^2/a^2}} \rho_2 \, d\rho_2 \, d\rho_1 = 2\pi^2 b^2 \int_0^a \Bigl( \rho_1 - \frac{\rho_1^3}{a^2} \Bigr) d\rho_1 = 2\pi^2 b^2 \cdot \frac{a^2}{4} = \frac{\pi^2 a^2 b^2}{2} . $$
Also $E = T(B_2)$ for $T(z, w) = (az, bw)$. We have $\det T' = ab$, so the real determinant is $a^2 b^2$, and $\lambda(E) = a^2 b^2 \lambda(B_2) = a^2 b^2 \frac{\pi^2}{2}$.
:::

::: solution exr:hsev-product-series
By @eq:hsev-geometric the series is $\sum_{j, k \ge 0} z^j w^k$ for $\lvert z \rvert < 1$ and $\lvert w \rvert < 1$. All coefficients are 1. On the bidisc $\Delta^2$ it converges absolutely.

It converges at no other point. If $\lvert z \rvert \ge 1$, then the terms $z^j$ with $k = 0$ do not go to 0. If $\lvert w \rvert \ge 1$, the terms $w^k$ do not go to 0. So the set is exactly $\Delta^2$.
:::

::: solution exr:hsev-closed-forms
*First form.* $\bar\partial f = d\bar w \wedge d\bar z + d\bar z \wedge d\bar w = 0$, so it is closed. A solution is $u = \bar z \bar w$.

*Second form.* $\bar\partial f = d\bar w \wedge d\bar z - d\bar z \wedge d\bar w = -2 \, d\bar z \wedge d\bar w \ne 0$. It is not closed. So by @eq:hsev-compatible there is no solution of class $C^2$.

*Third form.* The coefficient $e^z w \bar z$ depends on $\bar z$ only through the factor $\bar z$, so $\bar\partial f = e^z w \, d\bar z \wedge d\bar z = 0$. A solution is $u = \frac12 e^z w \bar z^2$: indeed $\bar\partial_1 u = e^z w \bar z$ and $\bar\partial_2 u = 0$.
:::

::: solution exr:hsev-cusp
*The bijection.* The points $(t^3, t^2)$ lie in $M$. Let $(z, w) \in M$. If $w = 0$, then $z = 0$, and only $t = 0$ gives this point. If $w \ne 0$, then $t$ must be $z / w$. This choice works: $t^2 = z^2 / w^2 = w$ and $t^3 = t \cdot t^2 = z$.

*The submanifold.* For $h = z^2 - w^3$ the matrix of derivatives is $(2z \;\; -3w^2)$, and it is 0 only at the origin. Now use @prop:hsev-equations on a neighborhood that does not contain the origin.

*No graph.* Suppose that near the origin $M$ is $w = g(z)$ with $g$ holomorphic near 0. Then $g(t^3) = t^2$ for all small $t$. So $g \ne 0$ and $g(0) = 0$. If the first term of $g$ that is not 0 has degree $m \ge 1$, then the left side has a zero of order $3m$ at $t = 0$. The right side has a zero of order 2. This is impossible. If $M$ is $z = g(w)$, then $g(t^2) = t^3$, and $2m = 3$ is impossible too.
:::

::: solution exr:hsev-modulus-only
Let $a \in \Omega$ with $a_1 \ne 0$. For small real $\theta$ the point $a(\theta) = (e^{i\theta} a_1, a_2, \ldots, a_n)$ lies in $\Omega$, and $f(a(\theta)) = f(a)$. The derivative at $\theta = 0$ is $0 = i a_1 \partial_1 f(a)$. So $\partial_1 f(a) = 0$.

The points of $\Omega$ with $a_1 \ne 0$ are dense in $\Omega$, and $\partial_1 f$ is continuous. So $\partial_1 f = 0$ on $\Omega$.
:::

::: solution exr:hsev-growth
By @thm:hsev-taylor, $f(z, w) = \sum c_{jk} z^j w^k$ on $\mathbb{C}^2$. Cauchy's estimate on the polydisc with the radii $R$ and $S$ gives
$$ \lvert c_{jk} \rvert \le C \, \frac{(1 + R)^\alpha}{R^j} \cdot \frac{(1 + S)^\beta}{S^k} \qquad \text{for all } R, S > 0 . $$
If $j > \alpha$, take $S = 1$ and let $R \to \infty$: then $c_{jk} = 0$. If $k > \beta$, take $R = 1$ and let $S \to \infty$. So only the terms with $j \le \alpha$ and $k \le \beta$ are left.
:::

::: solution exr:hsev-ball-automorphisms
*Unitary maps.* If $U$ is unitary, then $\lvert Uz \rvert = \lvert z \rvert$, and the same holds for $U^{-1}$. So $U$ maps $B_n$ onto $B_n$, and $U$ and $U^{-1}$ are linear, so they are holomorphic.

*Existence.* Let $F$ be an automorphism of $B_n$. Put $a = F^{-1}(0)$ and $G = F \circ \varphi_a$. Then $G$ is an automorphism with $G(0) = F(a) = 0$. By @cor:hsev-circular it is the restriction of a linear map $U$, and $U$ is invertible. Let $z \ne 0$ and $0 < t < 1 / \lvert z \rvert$. Then $tz \in B_n$, so $t \lvert Uz \rvert < 1$. Let $t \to 1 / \lvert z \rvert$: this gives $\lvert Uz \rvert \le \lvert z \rvert$. The same argument for $G^{-1}$ gives $\lvert U^{-1} z \rvert \le \lvert z \rvert$. So $\lvert Uz \rvert = \lvert z \rvert$ for all $z$, and $U$ is unitary by @thm:cip-unitary-equivalent. Since $\varphi_a \circ \varphi_a = \mathrm{id}$, $F = U \circ \varphi_a$.

*Uniqueness.* If $F = U \circ \varphi_a$, then $F(a) = U0 = 0$. So $a = F^{-1}(0)$, and then $U = F \circ \varphi_a$ on $B_n$.
:::

::: solution exr:hsev-torus-maximum
*The polydisc.* Let $m$ be the maximum of $\lvert f \rvert$ on $\mathbb{T}(a, r)$, and let $z \in P(a, r)$. For each $k \ge 1$ the function $f^k$ satisfies the hypotheses of @thm:hsev-cauchy. The integral has at most the size
$$ \lvert f(z) \rvert^k \le C m^k , \qquad C = \prod_{j=1}^n \frac{r_j}{r_j - \lvert z_j - a_j \rvert} , $$
and $C$ does not depend on $k$. So $\lvert f(z) \rvert \le C^{1/k} m$. Let $k \to \infty$: $\lvert f(z) \rvert \le m$. By continuity this holds on $\overline{P}(a, r)$.

*The ball.* Let $S \subset \partial B_n$ be closed with $S \ne \partial B_n$, and take $p \in \partial B_n$ with $p \notin S$. Let $f(z) = 1 + \langle z, p \rangle$. On $\overline{B_n}$ we have $\lvert f(z) \rvert \le 2$, and $f(p) = 2$. If $\lvert f(z) \rvert = 2$, then $\langle z, p \rangle = 1$. So $\lvert z - p \rvert^2 = \lvert z \rvert^2 + 1 - 2 \operatorname{Re} \langle z, p \rangle \le 0$ and $z = p$. So $\lvert f \rvert$ takes its maximum only at $p$, and not on $S$.
:::

::: solution exr:hsev-schwarz-ball
Let $z \in B_n$ with $z \ne 0$ and $F(z) \ne 0$. Put $v = z / \lvert z \rvert$ and $w = F(z) / \lvert F(z) \rvert$. The function $g(\tau) = \langle F(\tau v), w \rangle$ is holomorphic on $\Delta$. We have $\lvert g(\tau) \rvert \le \lvert F(\tau v) \rvert < 1$ and $g(0) = 0$. By @thm:conf-schwarz-lemma $\lvert g(\tau) \rvert \le \lvert \tau \rvert$. For $\tau = \lvert z \rvert$ this says $\lvert F(z) \rvert \le \lvert z \rvert$.

For the derivative let $v \in \mathbb{C}^n$. Then $F(tv) = t F'(0) v + o(t)$ for real $t \to 0$. So $\lvert F'(0) v \rvert = \lim_{t \to 0} \lvert F(tv) \rvert / \lvert t \rvert \le \lvert v \rvert$.
:::

::: solution exr:hsev-hurwitz
*Part 1.* Suppose that $f \ne 0$ and $f(a) = 0$. Let $B(a, \varepsilon) \subseteq \Omega$. By @thm:hsev-identity $f$ is not 0 on this whole ball. So there is a vector $v$ with $\lvert v \rvert = 1$ such that $g(\tau) = f(a + \tau v)$ is not identically 0 on the disc $\lvert \tau \rvert < \varepsilon$. The functions $g_k(\tau) = f_k(a + \tau v)$ have no zeros and converge locally uniformly to $g$. By part 2 of @thm:argp-hurwitz $g$ has no zero. But $g(0) = 0$.

*Part 2.* We may take $a = 0$. Put $h(z, w) = f(z, w, 0, \ldots, 0)$. Suppose that for some $\varepsilon > 0$ the function $h$ is holomorphic near the closed bidisc with both radii $\varepsilon$ and has no zero there except the origin. The functions $g_k(z) = h(z, \varepsilon / k)$ have no zeros on the disc $\lvert z \rvert < \varepsilon$. Since $h$ is uniformly continuous on the closed bidisc, they converge uniformly to $g(z) = h(z, 0)$. This function is 0 at $z = 0$ and not 0 at the other points. This contradicts @thm:argp-hurwitz. So $h$ has other zeros in each neighborhood of the origin.
:::

::: solution exr:hsev-fold
Let $(u, v) = (z, zw)$ with $(z, w) \in \Delta^2$. If $z \ne 0$, then $0 < \lvert u \rvert < 1$ and $\lvert v \rvert < \lvert u \rvert$. Each such $(u, v)$ is the image of $(u, v/u) \in \Delta^2$. If $z = 0$, the image is the origin. So
$$ F(\Delta^2) = \{ (u, v) : \lvert v \rvert < \lvert u \rvert < 1 \} \cup \{ (0, 0) \} . $$
It contains the origin and none of the points $(0, \frac1k)$. So it is not open.

On the set $\{ z \ne 0 \}$ the inverse is $(u, v) \mapsto (u, v/u)$. It is holomorphic for $u \ne 0$, so $F$ is biholomorphic there. The line $z = 0$ and the origin have measure 0. With $J_F = \lvert z \rvert^2$ the volume is
$$ \lambda(F(\Delta^2)) = \int_{\Delta^2} \lvert z \rvert^2 \, d\lambda = \Bigl( 2\pi \int_0^1 \rho^3 \, d\rho \Bigr) \cdot \pi = \frac{\pi^2}{2} . $$
A second way: for fixed $u$ the points $v$ fill a disc of area $\pi \lvert u \rvert^2$, and the integral over $\lvert u \rvert < 1$ is again $\frac{\pi^2}{2}$.
:::

::: solution exr:hsev-lines
*Continuous.* Away from the origin $f$ is a quotient of continuous functions, and the denominator is not 0. At the origin use $\lvert f(z, w) \rvert \le \lvert z \rvert$.

*Lines through 0.* For $(a, b) \ne (0, 0)$ and all $\tau \in \mathbb{C}$
$$ f(\tau a, \tau b) = \tau \, \frac{a \lvert b \rvert^2}{\lvert a \rvert^2 + \lvert b \rvert^2} . $$
This is linear in $\tau$, so it is holomorphic.

*Not holomorphic.* Fix $z \ne 0$. If $f$ is holomorphic near 0 and $z$ is small, then $w \mapsto f(z, w) / z = \lvert w \rvert^2 / (\lvert z \rvert^2 + \lvert w \rvert^2)$ is holomorphic near $w = 0$. Its values are real, so by @thm:argp-open-mapping it is constant. But it is 0 only at $w = 0$.

*Not real differentiable at 0.* We have $f(z, 0) = 0$ and $f(0, w) = 0$. So a real derivative at 0 is 0 on both coordinate lines, and by linearity it is 0. But $f(t, t) = \frac t2$ for real $t$, and this is not $o(t)$.
:::

::: solution exr:hsev-torus
*Part 1, one variable.* Let $g$ be holomorphic on an open set that contains the disc $\lvert \zeta \rvert \le R$, with $\lvert g \rvert \le M$ on this disc. Let $0 < r < R$ and $\lvert z \rvert < r$, and let $q < 1$ be at least $\lvert z \rvert / r$ and $r / R$. Write $z = ru$, and let $\omega$ run through the $N$ numbers with $\omega^N = 1$. Then
$$ T_N g(z) = \frac1N \sum_\omega \frac{g(r\omega)}{1 - u / \omega} = \sum_{l=0}^\infty u^l \, \frac1N \sum_\omega \omega^{-l} g(r\omega) . $$
For $g = \zeta^m$ the inner mean is $r^m$ if $N$ divides $m - l$, and it is 0 for all other $l$. Let $s$ be the remainder of $m$ after division by $N$. Then
$$ T_N(\zeta^m)(z) = r^m (u^s + u^{s+N} + \cdots) = \frac{r^m u^s}{1 - u^N} . $$
For $m < N$ we have $s = m$, and the error against $z^m = r^m u^m$ is $r^m u^{m+N} / (1 - u^N)$. Its size is at most $r^m q^N / (1 - q^N)$. For $m \ge N$ the size of the error is at most $r^m \bigl( \frac{1}{1 - q^N} + 1 \bigr) \le \frac{2 r^m}{1 - q^N}$.

Let $g = \sum_m c_m \zeta^m$. By Cauchy's estimate $\lvert c_m \rvert r^m \le M (r/R)^m \le M q^m$. So the series converges uniformly on the circle, and
$$ \lvert T_N g(z) - g(z) \rvert \le \frac{M}{1 - q^N} \Bigl( q^N \sum_{m < N} q^m + 2 \sum_{m \ge N} q^m \Bigr) \le \frac{3 M q^N}{(1 - q)(1 - q^N)} . $$

*Part 1, several variables.* Let $T_j$ be this sum in the $j$-th variable, with the radius $r_j$ and the point $z_j$. Then $T_N f = T_1 T_2 \cdots T_n f$, and
$$ T_N f - f = \sum_{j=1}^n T_1 \cdots T_{j-1} (T_j f - f) . $$
In the $j$-th term the first $j - 1$ coordinates lie on their circles, and the last $n - j$ ones are $z_{j+1}, \ldots, z_n$. As a function of the $j$-th coordinate $f$ is holomorphic near the disc with radius $R_j$ and at most $M$ in size, because these points are in $E_j$. So $\lvert T_j f - f \rvert \le \frac{3 M q^N}{(1 - q)(1 - q^N)}$.

Each $T_i$ multiplies a bound by at most $\frac{1}{1 - q}$, since $\lvert \zeta_i / (\zeta_i - z_i) \rvert \le \frac{1}{1 - q}$ on the circle. So the $j$-th term is at most $\frac{3 M q^N}{(1 - q)^j (1 - q^N)}$. Add the $n$ terms and use $(1 - q)^j \ge (1 - q)^n$.

*Part 2.* At $z = 0$ the sum is the mean of $f$ over the grid. The mean of $\zeta^\nu$ is 1 if $N$ divides both $\nu_1$ and $\nu_2$, and 0 if not. So the error is the sum of the coefficients $c_{(jN, kN)}$ with $(j, k) \ne (0, 0)$, where $c_{(j,k)} = \binom{j+k}{j} / 3^{j+k+1}$. The function `Value` of Section 1.3 gives:

| $N$ | error | $c_{(N,N)}$ | $c_{(N,0)} + c_{(0,N)}$ |
| --- | --- | --- | --- |
| 4 | $1.27 \cdot 10^{-2}$ | $3.56 \cdot 10^{-3}$ | $8.23 \cdot 10^{-3}$ |
| 8 | $2.03 \cdot 10^{-4}$ | $9.97 \cdot 10^{-5}$ | $1.02 \cdot 10^{-4}$ |
| 16 | $1.24 \cdot 10^{-7}$ | $1.08 \cdot 10^{-7}$ | $1.55 \cdot 10^{-8}$ |
| 32 | $1.78 \cdot 10^{-13}$ | $1.78 \cdot 10^{-13}$ | $3.60 \cdot 10^{-16}$ |

For small $N$ the pure powers count too. For large $N$ the coefficient of $(zw)^N$ rules the error. By Stirling's formula
$$ c_{(N,N)} = \binom{2N}{N} \frac{1}{3^{2N+1}} \approx \frac{1}{3 \sqrt{\pi N}} \Bigl( \frac49 \Bigr)^N . $$
This falls faster than the bound of part 1. There each $R_j$ must be less than 2, so $q > \frac12$.
:::

::: solution exr:hsev-cartan-fails
*Part 1.* By induction $F^m(z, w) = (z, w + m z^2)$. So the term of degree 2 grows with $m$, as in the proof of @thm:hsev-cartan. But the components of points of $\mathbb{C}^2$ have no common bound $R$. So Cauchy's estimate gives no contradiction.

*Part 2.* Let $\Omega$ be $\mathbb{C}^2$ or $\Delta \times \mathbb{C}$. In both cases $F$ maps $\Omega$ onto itself, with the holomorphic inverse $(z, w) \mapsto (z, w - z^2)$. Suppose that $\Phi \colon \Omega \to D$ is biholomorphic with a bounded domain $D$. Put $G = \Phi \circ F \circ \Phi^{-1}$ and $p = \Phi(0)$. Then $G \colon D \to D$ is holomorphic with $G(p) = p$, and $G'(p) = \Phi'(0) \, I \, \Phi'(0)^{-1} = I$. By @thm:hsev-cartan $G$ is the identity, and so is $F$. This is false.
:::

::: solution exr:hsev-polydisc-automorphisms
Let $F$ be an automorphism of $\Delta^n$ and $b = F(0)$. By @prop:hsev-automorphisms $G = \psi_b \circ F$ is an automorphism with $G(0) = 0$. By @cor:hsev-circular it is the restriction of an invertible linear map $L$ with $L(\Delta^n) = \Delta^n$. As in @exr:hsev-ball-automorphisms it follows that $\lvert Lz \rvert_\infty = \lvert z \rvert_\infty$ for all $z$.

Let $(l_{ij})$ be the matrix of $L$. For a row $i$ choose $z$ with $\lvert z_j \rvert = 1$ and $l_{ij} z_j = \lvert l_{ij} \rvert$ for all $j$. Then $\sum_j \lvert l_{ij} \rvert = \lvert (Lz)_i \rvert \le 1$. For a column $j$ we have $\max_i \lvert l_{ij} \rvert = \lvert L e_j \rvert_\infty = 1$. So each column $j$ has an entry of absolute value 1 in some row $i$. All other entries of this row are 0, because the sum of the row is at most 1. So different columns have different rows. There are $n$ columns and $n$ rows, so each row $i$ has exactly one entry that is not 0. Let it be $c_i$ at the place $\sigma(i)$. Then $\lvert c_i \rvert = 1$, and $\sigma$ is a permutation.

So $G(z)_i = c_i z_{\sigma(i)}$. Since $F = \psi_b \circ G$, the $i$-th component of $F$ is $g_i(z_{\sigma(i)})$ with
$$ g_i(t) = \frac{b_i - c_i t}{1 - \bar b_i c_i t} . $$
This is a rotation of $\Delta$ followed by an automorphism of $\Delta$.
:::

::: solution exr:hsev-shears
*Part 1.* We have $S_h(S_k(z, w)) = (z, w + k(z) + h(z))$, so $S_h \circ S_k = S_{h+k}$, and $S_{-h}$ is the inverse of $S_h$. Also $S_h(0) = 0$, and $S_h'(0) = I$ because $h'(0) = 0$. If $S_h$ is the identity, then $h = 0$. The polynomials $c_2 z^2 + \cdots + c_{N+1} z^{N+1}$ form a group $\mathbb{C}^N$ of such $h$.

*Part 2.* Let $S(z, w) = (z, w + z^2)$ and $T(z, w) = (z + w^2, w)$. Both are in $G$. Then $S(T(0, 1)) = S(1, 1) = (1, 2)$, and $T(S(0, 1)) = T(0, 1) = (1, 1)$.

*Part 3.* Put $H = \frac{1}{k+1} (w p - z q)$. For a homogeneous polynomial $p$ of degree $k$ we have $z \partial_1 p + w \partial_2 p = k p$: it holds for each term $z^i w^{k-i}$. With $\partial_2 q = -\partial_1 p$ we get
$$ (k+1) \, \partial_2 H = p + w \partial_2 p - z \partial_2 q = p + w \partial_2 p + z \partial_1 p = (k + 1) p . $$
In the same way $(k+1) \, \partial_1 H = w \partial_1 p - q - z \partial_1 q = -q - w \partial_2 q - z \partial_1 q = -(k+1) q$.

*Part 4.* Take $H$ from part 3 and write $H = \sum_l c_l \ell_l^{k+1}$ as a finite sum with $\ell_l = \alpha_l z + \beta_l w$. Put
$$ F_l(z, w) = (z, w) + (k + 1) c_l \, \ell_l(z, w)^k \, (\beta_l, -\alpha_l) . $$
Since $\alpha_l \beta_l - \beta_l \alpha_l = 0$, $\ell_l$ has the same value at $F_l(z, w)$ and at $(z, w)$. So the same formula with $-c_l$ gives the inverse map. Since $k \ge 2$, $F_l \in G$.

The added term is $c_l \bigl( \partial_2 \ell_l^{k+1}, -\partial_1 \ell_l^{k+1} \bigr)$. The sum of these terms over $l$ is $(\partial_2 H, -\partial_1 H) = (p, q)$.

It is left to see that a composition adds the terms of degree $k$. Let $A$ and $B$ be homogeneous of degree $k$, and let two maps be $x + A(x)$ and $x + B(x)$ up to $O(\lvert x \rvert^{k+1})$. Their composition is $x + B(x) + A(x + O(\lvert x \rvert^k))$ up to $O(\lvert x \rvert^{k+1})$. As in the proof of @eq:hsev-iterates, $A(x + O(\lvert x \rvert^k)) = A(x) + O(\lvert x \rvert^{2k-1})$, and $2k - 1 \ge k + 1$. So the composition of all $F_l$ is the map $F$.

The survey [@forstnerickutzschebauch2022] tells how far such compositions of shears go.
:::

::: solution exr:hsev-lean
```lean
import Mathlib.Analysis.Complex.CauchyIntegral

open Metric Topology

theorem eq_zero_on_disc {g : ℂ → ℂ} {r : ℝ}
    (hg : DifferentiableOn ℂ g (ball 0 r)) (h0 : ∀ᶠ z in 𝓝 0, g z = 0) :
    ∀ z ∈ ball (0 : ℂ) r, g z = 0 := by
  intro z hz
  have hr : (0 : ℂ) ∈ ball (0 : ℂ) r := mem_ball_self (pos_of_mem_ball hz)
  exact (hg.analyticOnNhd isOpen_ball).eqOn_of_preconnected_of_eventuallyEq
    analyticOnNhd_const (convex_ball 0 r).isPreconnected hr h0 hz

theorem eq_zero_on_bidisc {f : ℂ × ℂ → ℂ} {r s : ℝ}
    (hf : DifferentiableOn ℂ f (ball 0 r ×ˢ ball 0 s))
    (h0 : ∀ᶠ p in 𝓝 ((0 : ℂ), (0 : ℂ)), f p = 0) :
    ∀ p ∈ ball (0 : ℂ) r ×ˢ ball (0 : ℂ) s, f p = 0 := by
  rintro ⟨z, w⟩ ⟨hz, hw⟩
  have hr : ball (0 : ℂ) r ∈ 𝓝 0 := ball_mem_nhds 0 (pos_of_mem_ball hz)
  have h1 : ∀ᶠ a in 𝓝 (0 : ℂ), f (a, w) = 0 := by
    filter_upwards [h0.curry_nhds, hr] with a ha har
    exact eq_zero_on_disc (g := fun b => f (a, b))
      (hf.comp (by fun_prop) fun b hb => ⟨har, hb⟩) ha w hw
  exact eq_zero_on_disc (g := fun a => f (a, w))
    (hf.comp (by fun_prop) fun a ha => ⟨ha, hw⟩) h1 z hz
```

For the slice with fixed $w$ the first theorem needs that it is 0 near $z = 0$. This is the step `h1`. For $z$ close to 0 the slice with fixed $z$ is 0 near $w = 0$, so the first theorem makes it 0 on the whole disc, also at the given $w$.
:::
