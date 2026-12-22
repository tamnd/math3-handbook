---
title: Solutions
---

## Check yourself

::: answer chk:hip-opening
1. The midpoint of $(\frac12, \frac16)$ and $(\frac14, \frac14)$ is $(\frac38, \frac{5}{24})$. So $p = \frac83$ and $q = \frac{24}{5}$.
2. For $p = \frac43$, $p_0 = 1$ and $p_1 = 2$ we have $\frac34 = 1 - \frac{\theta}{2}$, so $\theta = \frac12$. Hence $\lVert f \rVert_{4/3} \le 4^{1/2} \cdot 1^{1/2} = 2$.
:::

::: answer chk:hip-three-lines
1. On the line $\operatorname{Re} z = x$ the number $|1 + z|$ is least at $y = 0$. So $M_x = \frac{1}{1 + x}$, and $\log M_x = -\log(1 + x)$ has the second derivative $\frac{1}{(1 + x)^2} > 0$.
2. By @eq:hip-three-lines, $M_x = 0$ for $0 < x < 1$. By continuity $F = 0$ on $S$.
3. $|e^{z^2}| = e^{x^2 - y^2} \le e$ on $S$, so $e^{z^2}$ is bounded. The function $e^{-z^2}$ has the modulus $e^{y^2 - x^2}$. It satisfies the growth condition @eq:hip-growth, but it is unbounded on the two sides. So there are no numbers $M_0$ and $M_1$, and the proposition says nothing.
:::

::: answer chk:hip-riesz-thorin
1. $\frac1p = \frac23 + \frac13 \cdot \frac13 = \frac79$ and $\frac1q = \frac23 \cdot \frac12 + \frac13 \cdot \frac16 = \frac{7}{18}$. So $T$ maps $L^{9/7}$ to $L^{18/7}$ with norm at most $8^{2/3} \cdot 1^{1/3} = 4$.
2. In the formula for $F(z)$. There $T f_z$ is a combination of the fixed functions $T 1_{A_k}$ with coefficients that are analytic in $z$. The last step uses it again in $T s_n = T g_n + T h_n$.
3. By the symmetries of the matrix it is enough to take $x = (1, a)$ with $0 \le a \le 1$. The ratio is $R(a) = \big( (1 + a)^{4/3} + (1 - a)^{4/3} \big)^{3/4} (1 + a^4)^{-1/4}$. Let $u = (1 + a)^{1/3}$ and $v = (1 - a)^{1/3}$. For $0 < a < 1$ the derivative of $\log R$ vanishes only if $(u - v)(1 + a^4) = a^3 (u^4 + v^4)$. Since $u^4 + v^4 = (1 + a) u + (1 - a) v$, this says $u - v = a^3 (u + v)$. Put $r = \frac vu$, so that $a = \frac{1 - r^3}{1 + r^3}$. Then $(1 - r)(1 + r^3)^3 = (1 + r)(1 - r^3)^3$. We divide by $(1 - r)(1 + r) r^4$ and put $s = r + \frac1r$. The result is $(s + 2)(s - 1)^3 = (s - 2)(s + 1)^3$, that is, $s^2 = 5$. So $s = \sqrt5 = \varphi + \frac1\varphi$, and $r = \frac1\varphi$ because $0 < r < 1$. The one critical point is $a = \frac1\varphi$, since there $1 + a = \varphi$ and $1 - a = \varphi^{-2}$, so $r^3 = \varphi^{-3}$. By @ex:hip-real-complex $R = \sqrt3$ at this point. At $a = 0$ and $a = 1$ the ratio is $2^{3/4} < \sqrt3$. So $\sqrt3$ is the maximum.
:::

::: answer chk:hip-kernels
1. $\frac1q = \frac23 + \frac56 - 1 = \frac12$, so $q = 2$.
2. The norm is at most $2^{2/3} \cdot 8^{1/3} = 2^{5/3} = 3.1748$.
3. It is $\frac{\pi}{\sin(\pi/4)} = \pi \sqrt2 = 4.4429$.
:::

::: answer chk:hip-marcinkiewicz
1. For $1 < p < 3$.
2. $\frac1p = \frac12 + \frac14 = \frac34$ and $\frac1q = \frac14$, so $p = \frac43$ and $q = 4$. Here $r_0 = 2$, and the term of $q_1 = \infty$ is left out. So $C = 2 \big( \frac{4 \cdot 2}{4 - 2} \big)^{1/4} = 2\sqrt2$.
3. Let $s' \le p < \infty$ and $\frac1r = \frac1p + \frac1s$, so that $r \ge 1$, and let $\lVert f \rVert_p = 1$. If $x^{-1/s} |f(x)| > \alpha$, then $x^{-1/s} > t$ or $|f(x)| > \frac{\alpha}{t}$. So the measure of this set is at most $t^{-s} + t^p \alpha^{-p}$ for each $t > 0$. The choice $t^{s+p} = \alpha^p$ gives $2 \alpha^{-r}$. So $T$ is of weak type $(p, r)$. The function $f(x) = x^{-1/p} (\log x)^{-1/r} 1_{\{x > e\}}$ is in $L^p$, since $\frac pr > 1$. But $|Tf|^r = \frac{1}{x \log x}$ for $x > e$ is not integrable. So $T$ is not of type $(p, r)$.
:::

::: answer chk:hip-lorentz
1. $f^* = 3$ on $(0, 1)$, $f^* = 1$ on $[1, 3)$ and $f^* = 0$ after that. So $\lVert f \rVert_{1,\infty} = \max(3 \cdot 1, 1 \cdot 3) = 3$ and $\lVert f \rVert_1 = 3 + 2 = 5$.
2. Here $f^* = f$, and $t^{1/2} f^*(t) = 1$ on $(0, 1)$. So only $q = \infty$ is possible.
3. For $2 < p < 4$, by @thm:hip-restricted with $q_j = p_j$.
:::

::: answer chk:hip-fractional
1. For $1 < p < 2$. For $p = \frac32$ we have $\frac1q = \frac23 - \frac12 = \frac16$, so $q = 6$.
2. In the far part. The condition says that $(n - a) p' > n$, and without it the integral over $|y| \ge r$ diverges.
3. No. By @ex:hip-scaling a bound needs $\frac1q = \frac1p - \frac an$, and this is less than $\frac1p$.
:::

::: answer chk:hip-stein
1. For $z = iy$ the factor has the modulus $e^{-y^2} \le 1$, and for $z = 1 + iy$ it is $e^{1 - y^2} \le e$. So $M_0 = 1$ and $M_1 = e$. The theorem gives the bound $e^\theta$, and the norm of $T_\theta$ is $e^{\theta^2} < e^\theta$.
2. By @eq:hip-bad-growth the factor has modulus $1$ on both sides of the strip, but the modulus $e$ at $z = \frac12$. The growth condition fails, because it needs $a < \pi$, and here $a = \pi$.
:::

::: answer chk:hip-computing
1. The columns have the $\ell^2$ norms $\sqrt{10}$ and $\sqrt{20}$, so the first norm is $\sqrt{20} = 4.4721$. The rows have the $\ell^2$ norms $\sqrt5$ and $5$, so the second norm is $5$.
2. The norm is at least $5$. Nothing more follows.
3. The last one: $\sum_j x_j^p (f_j / x_j)^q \le \big( \sum_j x_j^p (f_j / x_j)^p \big)^{q/p}$ needs $q \le p$.
:::

## Solutions

::: solution exr:hip-diagram
We have $g \in L^r$ for $1 \le r \le 2$, by @eq:hip-log-convex. Young's inequality gives the points with $\frac1q = \frac1p + \frac1r - 1$ and $\frac12 \le \frac1r \le 1$. This is the region $\frac1p - \frac12 \le \frac1q \le \frac1p$ of the square. Its corners are $(0, 0)$, $(1, 1)$, $(1, \frac12)$ and $(\frac12, 0)$.
:::

::: solution exr:hip-identity
Let $p \le q$ and $\lVert x \rVert_p = 1$. Then $|x_j| \le 1$, so $\sum |x_j|^q \le \sum |x_j|^p = 1$ for $q < \infty$, and $\lVert x \rVert_\infty \le 1$ for $q = \infty$. So the norm is at most $1$, and a unit vector gives $1$.

Let $p > q$. Hölder's inequality for $|x_j|^q \cdot 1$ with the exponent $\frac pq$ gives $\lVert x \rVert_q \le n^{\frac1q - \frac1p} \lVert x \rVert_p$. The vector $(1, \dots, 1)$ gives equality. So the norm is $n^{\frac1q - \frac1p}$.
:::

::: solution exr:hip-three-values
$d_f = 6$ on $[0, 1)$, $d_f = 4$ on $[1, 2)$, $d_f = 1$ on $[2, 5)$ and $d_f = 0$ on $[5, \infty)$. So $f^* = 5$ on $(0, 1)$, $f^* = 2$ on $[1, 4)$, $f^* = 1$ on $[4, 6)$ and $f^* = 0$ after that. The norms are $\lVert f \rVert_1 = 5 + 6 + 2 = 13$ and $\lVert f \rVert_{1,\infty} = \sup_t t f^*(t) = \max(5, 8, 6) = 8$.
:::

::: solution exr:hip-hls-exponent
$\frac1q = \frac56 - \frac23 = \frac16$, so $q = 6$. The double integral is $\int |f| \, T_2 |f| \, dx$. The exponents $\frac65$ and $6$ are conjugate, so Hölder's inequality and @thm:hip-hls give the bound $\lVert f \rVert_{6/5} \lVert T_2 |f| \rVert_6 \le C \lVert f \rVert_{6/5}^2$.
:::

::: solution exr:hip-log-convex
For $p_0 = p_1$ there is nothing to prove. Let $p_0 < p_1$; otherwise exchange the end points.

*Hölder.* If $p_1 = \infty$, then $1 - \theta = \frac{p_0}{p}$. From $|f|^p \le \lVert f \rVert_\infty^{p - p_0} |f|^{p_0}$ we get $\lVert f \rVert_p \le \lVert f \rVert_{p_0}^{p_0/p} \lVert f \rVert_\infty^{1 - p_0/p}$, which is the claim. If $p_1 < \infty$, write $|f|^p = |f|^{(1-\theta) p} \cdot |f|^{\theta p}$. The exponents $\frac{p_0}{(1 - \theta) p}$ and $\frac{p_1}{\theta p}$ are conjugate by @eq:hip-theta. Hölder's inequality gives
$$ \int |f|^p \, d\mu \le \Big( \int |f|^{p_0} \, d\mu \Big)^{\frac{(1-\theta) p}{p_0}} \Big( \int |f|^{p_1} \, d\mu \Big)^{\frac{\theta p}{p_1}} , $$
and the $p$-th root is @eq:hip-log-convex.

*Three lines.* We may assume $\lVert f \rVert_{p_0} > 0$. Let $F(z) = \int_{\{f \ne 0\}} |f|^{(1-z) p_0 + z p_1} \, d\mu$ for $z \in S$. The integrand has the modulus $|f|^{(1-x) p_0 + x p_1} \le |f|^{p_0} + |f|^{p_1}$. So $F$ is bounded, and it is continuous by dominated convergence. By Fubini's theorem and @thm:cif-morera it is holomorphic inside $S$. (The set $\{f \ne 0\}$ is a countable union of sets of finite measure, so Fubini's theorem applies.) Here $M_x = F(x)$. So @thm:hip-three-lines gives $F(\lambda) \le F(0)^{1-\lambda} F(1)^\lambda$ for $0 < \lambda < 1$. Take $\lambda = \frac{\theta p}{p_1}$. By @eq:hip-theta, $1 - \lambda = \frac{(1-\theta) p}{p_0}$, so $(1 - \lambda) p_0 + \lambda p_1 = p$. This is the same inequality as before.
:::

::: solution exr:hip-schur
Let $f \in L^p(\mu)$. By Hölder's inequality and the first condition, for almost every $y$
$$ \int |K(y, x)| |f(x)| \, d\mu(x) = \int |K|^{1/p'} u \cdot |K|^{1/p} u^{-1} |f| \, d\mu \le A \, v(y) \Big( \int |K(y, x)| \, u(x)^{-p} |f(x)|^p \, d\mu(x) \Big)^{1/p} . $$
We raise this to the power $p$ and integrate over $y$. By Tonelli's theorem and the second condition the result is at most
$$ A^p \int u(x)^{-p} |f(x)|^p \int |K(y, x)| \, v(y)^p \, d\nu(y) \, d\mu(x) \le A^p B^p \int |f|^p \, d\mu . $$
So the left side of the first display is finite for almost every $y$. It is at least $|Tf(y)|$, and the claim follows.
:::

::: solution exr:hip-hardy
The kernel is $K(y, x) = \frac1y 1_{\{x < y\}}$. Let $u(x) = x^{-1/(pp')}$ and $v(y) = y^{-1/(pp')}$. Then
$$ \int_0^y \frac1y \, x^{-1/p} \, dx = p' \, y^{-1/p} , \qquad \int_x^\infty \frac1y \, y^{-1/p'} \, dy = p' \, x^{-1/p'} . $$
So $A^{p'} = B^p = p'$, and $AB = (p')^{1/p' + 1/p} = p'$.

For the lower bound let $f(x) = x^{-1/p} 1_{(1,N)}(x)$, so $\lVert f \rVert_p^p = \log N$. For $1 < y < N$ we have $Hf(y) = \frac1y \, p' (y^{1/p'} - 1) = p' y^{-1/p} (1 - y^{-1/p'})$. Hence
$$ \frac{\lVert Hf \rVert_p^p}{\lVert f \rVert_p^p} \ge \frac{(p')^p}{\log N} \int_1^N (1 - y^{-1/p'})^p \, \frac{dy}{y} . $$
The factor $(1 - y^{-1/p'})^p$ tends to $1$ as $y \to \infty$, so the right side tends to $(p')^p$ as $N \to \infty$.
:::

::: solution exr:hip-maximal
Let $g = f$ where $|f| > \lambda\alpha$, $g = 0$ elsewhere, and $h = f - g$. Then $Mh \le \lambda\alpha$, so $Mf > \alpha$ implies $Mg > (1 - \lambda)\alpha$. By the weak bound the set $\{Mf > \alpha\}$ has measure at most $\frac{3^n}{(1-\lambda)\alpha} \int_{\{|f| > \lambda\alpha\}} |f| \, dx$. The layer-cake formula and Tonelli's theorem give
$$ \lVert Mf \rVert_p^p \le \frac{3^n p}{1 - \lambda} \int |f| \int_0^{|f|/\lambda} \alpha^{p-2} \, d\alpha \, dx = \frac{3^n p}{(p - 1)(1 - \lambda) \lambda^{p-1}} \lVert f \rVert_p^p . $$
The product $(1 - \lambda) \lambda^{p-1}$ is largest at $\lambda = \frac{p-1}{p} = \frac{1}{p'}$, where it is $\frac1p (p')^{1-p}$. Since $\frac{p}{p-1} = p'$, the constant is $3^n p \, (p')^p$, and its $p$-th root is $p' (3^n p)^{1/p}$.

As $p \to 1$ this grows like $\frac{3^n}{p - 1}$, and the constant $2 (3^n p')^{1/p}$ of @ex:hip-maximal grows like $\frac{2 \cdot 3^n}{p - 1}$. So the order is the same. As $p \to \infty$ the new constant tends to $1$ and the old one to $2$. The limit $1$ is the best one, because $Mf \ge |f|$ almost everywhere.
:::

::: solution exr:hip-finite
*The bound.* From @eq:uncp-dft we read $\lVert \hat f \rVert_\infty \le \frac1N \lVert f \rVert_1$. Plancherel's theorem says $\lVert \hat f \rVert_2 = N^{-1/2} \lVert f \rVert_2$. With $\frac1p = 1 - \frac\theta2$, @thm:hip-riesz-thorin gives the constant $N^{-(1-\theta)} N^{-\theta/2} = N^{-1/p}$.

*The functions of the list.* Let $f = c \, e^{2\pi i jm/N} 1_{a+H}$. By the proof of @prop:uncp-subgroups, $|\hat f|$ is $\frac{|c| |H|}{N}$ on $\frac{N}{|H|}$ points and $0$ elsewhere. So $\lVert \hat f \rVert_{p'} = |c| \frac{|H|}{N} \big( \frac{N}{|H|} \big)^{1/p'} = |c| \big( \frac{|H|}{N} \big)^{1/p} = N^{-1/p} \lVert f \rVert_p$.

*No others.* Let $\lVert f \rVert_p = 1$ and $\lVert \hat f \rVert_{p'} = N^{-1/p}$. By the equality case of Hölder's inequality there is $h$ with $\lVert h \rVert_p = 1$ and $\sum_k \hat f(k) h(k) = N^{-1/p}$. In the proof of @thm:hip-riesz-thorin we now have $P(z) = Q(z) = p(1 - \frac z2)$. Let $f_z, h_z$ and $F$ be as there, and let $G(z) = N^{1 - z/2} F(z)$. Then $|G| \le 1$ on the two sides, so $|G| \le 1$ on $S$, and $G(\theta) = 1$. By the maximum modulus principle $G = 1$ on $S$.

Let $A = \operatorname{supp} f$ and $B = \operatorname{supp} h$. These are also the supports of $f_0, f_1$ and of $h_0, h_1$. From $G(0) = 1$ we get $\sum_k \widehat{f_0}(k) h_0(k) = \frac1N$, where $\lVert f_0 \rVert_1 = \lVert h_0 \rVert_1 = 1$ and $|\widehat{f_0}| \le \frac1N$. So $|\widehat{f_0}(k)| = \frac1N$ for each $k \in B$. This means that for $k \in B$ the numbers $f_0(j) e^{-2\pi i jk/N}$, $j \in A$, have the same argument. We compare $k$ with $k' \in B$: the number $e^{-2\pi i j (k - k')/N}$ is the same for all $j \in A$. So $N$ divides $(j - j')(k - k')$ for $j, j' \in A$ and $k, k' \in B$.

Let $H$ be the subgroup that the differences $j - j'$ generate. Then $A \subseteq a + H$ for each $a \in A$. If $b \in B$, then $e^{2\pi i h (k - b)/N} = 1$ for all $h \in H$ and $k \in B$.

From $G(1) = 1$ we get $\sum_k \widehat{f_1}(k) h_1(k) = N^{-1/2}$, where $\lVert h_1 \rVert_2 = 1$ and $\lVert \widehat{f_1} \rVert_2 = N^{-1/2}$. This is equality in the inequality of Cauchy and Schwarz, so $\widehat{f_1} = N^{-1/2} \, \overline{h_1}$, and its support is $B$. By the inversion formula, for $h \in H$,
$$ f_1(j + h) = \sum_{k \in B} \widehat{f_1}(k) \, e^{2\pi i (j + h) k/N} = e^{2\pi i h b/N} f_1(j) . $$
So $A = a + H$, and $f_1(j) = c_1 e^{2\pi i j b/N}$ on $A$. Since $f$ has the argument of $f_1$ and $|f| = |f_1|^{2/p}$, it has the same form.
:::

::: solution exr:hip-hls-ends
1. Let $f = 0$ outside $B_R(0)$. For $|x| \ge R$ and $|y| \le R$ we have $|x - y| \le 2|x|$, so $T_a f(x) \ge (2|x|)^{a-n} \int f \, dy$. Hence $(T_a f)^{n/(n-a)} \ge c |x|^{-n}$ for $|x| \ge R$ with $c > 0$. In polar coordinates $\int_{\{|x| > R\}} |x|^{-n} \, dx = n \omega_n \int_R^\infty \frac{dr}{r} = \infty$.

2. In polar coordinates $\int |f|^{n/a} \, dx = n \omega_n \int_0^{1/2} (\log \frac1r)^{-n/a} \frac{dr}{r}$. With $s = \log \frac1r$ this is $n \omega_n \int_{\log 2}^\infty s^{-n/a} \, ds$, which is finite because $\frac na > 1$. Let $0 < |x| < \frac12$. If $|y| \ge |x|$, then $|x - y| \le 2|y|$. So
$$ T_a f(x) \ge 2^{a-n} \int_{\{|x| < |y| < 1/2\}} \frac{|y|^{a-n} |y|^{-a}}{\log(1/|y|)} \, dy = 2^{a-n} n \omega_n \int_{\log 2}^{\log(1/|x|)} \frac{ds}{s} , $$
and this tends to $\infty$ as $x \to 0$.
:::

::: solution exr:hip-paley
For $p = 2$ this is Plancherel's theorem. On $Y = \mathbb{R}^n \setminus \{0\}$ let $d\nu = |\xi|^{-2n} \, d\xi$, a $\sigma$-finite measure, and let $Tf(\xi) = |\xi|^n \hat f(\xi)$. This operator is linear on $L^1(\mathbb{R}^n) + L^2(\mathbb{R}^n)$, and
$$ \int_Y |Tf|^p \, d\nu = \int_{\mathbb{R}^n} |\hat f(\xi)|^p \, |\xi|^{n(p-2)} \, d\xi . $$
For $p = 2$ the right side is $\lVert f \rVert_2^2$, so $T$ is of type $(2, 2)$ with the constant $1$. Let $f \in L^1$, $f \ne 0$ and $\alpha > 0$. If $|Tf(\xi)| > \alpha$, then $|\xi|^n > s$ with $s = \alpha / \lVert f \rVert_1$. So
$$ \nu\{ |Tf| > \alpha \} \le n \omega_n \int_{s^{1/n}}^\infty r^{-2n + n - 1} \, dr = \frac{\omega_n}{s} = \frac{\omega_n \lVert f \rVert_1}{\alpha} . $$
So $T$ is of weak type $(1, 1)$. @thm:hip-marcinkiewicz with $p_j = q_j$ proves the claim for $1 < p < 2$.
:::

::: solution exr:hip-dual
*The inequality.* By part 4 of @prop:hip-rearrangement and $g^*(t) \le t^{-1/p'} \lVert g \rVert_{p',\infty}$,
$$ \int |fg| \, d\mu \le \int_0^\infty f^* g^* \, dt \le \lVert g \rVert_{p',\infty} \int_0^\infty t^{1/p - 1} f^*(t) \, dt = \lVert g \rVert_{p',\infty} \lVert f \rVert_{p,1} . $$

*The function $g$.* Let $X_1 \subseteq X_2 \subseteq \cdots$ be sets of finite measure with union $X$. By @prop:hip-lorentz, $|\ell(1_E)| \le K p \, \mu(E)^{1/p}$ for $E \subseteq X_n$. If $E$ is the disjoint union of $E_1, E_2, \dots$, then $\mu(E \setminus (E_1 \cup \dots \cup E_m)) \to 0$. So $E \mapsto \ell(1_E)$ is countably additive on the subsets of $X_n$, and it vanishes on null sets. We apply @thm:radn-radon-nikodym to its real and its imaginary part. This gives an integrable function on $X_n$, and by uniqueness these functions fit together to one function $g$ on $X$. So $\ell(f) = \int fg \, d\mu$ for each simple $f$ that vanishes outside some $X_n$. A bounded measurable $f$ that vanishes outside $X_n$ is a uniform limit of such functions $s_k$, and $\lVert f - s_k \rVert_{p,1} \le p \, \mu(X_n)^{1/p} \sup |f - s_k|$. So the formula holds for $f$ too.

*The norm of $g$.* Let $\alpha > 0$ and $E = X_n \cap \{ |g| > \alpha \}$. For $f = \overline{\operatorname{sgn} g} \, 1_E$ we get $\alpha \mu(E) \le \int_E |g| \, d\mu = \ell(f) \le K p \, \mu(E)^{1/p}$, so $\alpha \mu(E)^{1/p'} \le pK$. Let $n \to \infty$. Then $\lVert g \rVert_{p',\infty} \le pK$.

*All $f$.* Let $f \in L^{p,1}$ and $f_n = f$ on $X_n \cap \{ |f| \le n \}$, $f_n = 0$ elsewhere. Then $|f - f_n| \le |f|$ decreases to $0$ almost everywhere. Since $d_f(\alpha) < \infty$ for $\alpha > 0$, the distribution function of $f - f_n$ tends to $0$ at each $\alpha > 0$, and so $(f - f_n)^* \to 0$ on $(0, \infty)$. By dominated convergence $\lVert f - f_n \rVert_{p,1} \to 0$. So $\ell(f_n) \to \ell(f)$, and by the first part $\int f_n g \, d\mu \to \int fg \, d\mu$.
:::

::: solution exr:hip-fourier-lorentz
Let $t > 0$, $A = f^*(\frac1t)$, $g = f 1_{\{|f| > A\}}$ and $h = f - g$. By part 1 of @prop:hip-rearrangement, $d_f(A) \le \frac1t$. So $g^* \le f^*$ and $g^* = 0$ on $[\frac1t, \infty)$, while $h^* \le \min(f^*, A)$. Hence
$$ \lVert \hat g \rVert_\infty \le \int_0^{1/t} f^* \, ds , \qquad \lVert \hat h \rVert_2^2 = \lVert h \rVert_2^2 \le \frac{A^2}{t} + \int_{1/t}^\infty (f^*)^2 \, ds . $$
From $|\hat f| \le \lVert \hat g \rVert_\infty + |\hat h|$ and $(\hat h)^*(t) \le t^{-1/2} \lVert \hat h \rVert_2$ we get $(\hat f)^*(t) \le \lVert \hat g \rVert_\infty + t^{-1/2} \lVert h \rVert_2$. Put $t = \frac1s$ and divide by $s$. With $\sqrt{a + b} \le \sqrt a + \sqrt b$ this gives
$$ \frac1s (\hat f)^*\Big( \frac1s \Big) \le \frac1s \int_0^s f^* \, dr + f^*(s) + \Big( \frac1s \int_s^\infty (f^*)^2 \, dr \Big)^{1/2} . $$
The substitution $t = \frac1s$ shows that $\lVert \hat f \rVert_{p',p}^p = \int_0^\infty t^{p-2} (\hat f)^*(t)^p \, dt$ is the integral of the $p$-th power of the left side. So it is enough to bound the three terms in $L^p(0, \infty)$. The first has norm at most $p' \lVert f \rVert_p$ by @ex:hip-hardy, and the second has norm $\lVert f \rVert_p$. For the third, $\int_s^\infty (f^*)^2 \, dr \le \sum_{k \ge 0} 2^k s \, f^*(2^k s)^2$. Since $\frac p2 < 1$, the power $\frac p2$ of a sum is at most the sum of the powers. So the $p$-th power of the third term is at most $\sum_{k \ge 0} 2^{kp/2} f^*(2^k s)^p$. The integral over $s$ is
$$ \sum_{k \ge 0} 2^{kp/2} \, 2^{-k} \, \lVert f \rVert_p^p = \frac{\lVert f \rVert_p^p}{1 - 2^{p/2 - 1}} . $$
This is better than the bound of $\lVert \hat f \rVert_{p'}$: here $p < p'$, so $L^{p',p}$ is contained in $L^{p',p'} = L^{p'}$ by part 2 of @prop:hip-lorentz, and that part also bounds the norm.
:::

::: solution exr:hip-lorentz-holder
Let $t > 0$. If $|f| \le f^*(t)$ and $|g| \le g^*(t)$ at a point, then $|fg| \le f^*(t) g^*(t)$ there. By part 1 of @prop:hip-rearrangement each of the two conditions fails on a set of measure at most $t$. So $d_{fg}(f^*(t) g^*(t)) \le 2t$, that is, $(fg)^*(2t) \le f^*(t) g^*(t)$. We substitute $t \mapsto 2t$ in the definition of the norm. For $q < \infty$
$$ \lVert fg \rVert_{p,q} = 2^{1/p} \Big( \int_0^\infty \big( t^{1/p} (fg)^*(2t) \big)^q \frac{dt}{t} \Big)^{1/q} \le 2^{1/p} \Big( \int_0^\infty \big( t^{1/p_1} f^*(t) \cdot t^{1/p_2} g^*(t) \big)^q \frac{dt}{t} \Big)^{1/q} . $$
Hölder's inequality for the measure $\frac{dt}{t}$ with $\frac1q = \frac{1}{q_1} + \frac{1}{q_2}$ gives the claim. For $q = \infty$ the suprema give it at once.
:::

::: solution exr:hip-beckner
*At least.* For $f \in L^p(\mathbb{R}^m)$ and $g \in L^p(\mathbb{R}^n)$ the function $f(x) g(y)$ has the transform $\hat f(\xi) \hat g(\eta)$. The norms of such products are products of norms. So $A_p(m + n) \ge A_p(m) A_p(n)$.

*Minkowski's integral inequality.* Let $r \ge 1$ and let $\varphi(\xi, y) \ge 0$ be measurable. Then
$$ \Big( \int \Big( \int \varphi(\xi, y) \, dy \Big)^r d\xi \Big)^{1/r} \le \int \Big( \int \varphi(\xi, y)^r \, d\xi \Big)^{1/r} dy . $$
Indeed, let $k \ge 0$ with $\lVert k \rVert_{r'} \le 1$. By Tonelli's theorem and Hölder's inequality $\iint \varphi(\xi, y) k(\xi) \, dy \, d\xi$ is at most the right side. The functions $k$ of the proof of @lem:hip-converse show that the supremum over $k$ is the left side.

*At most.* It is enough to take $f \in L^1 \cap L^p$ on $\mathbb{R}^{m+n}$, because these functions are dense in $L^p$. Let $G(\xi, y) = \int f(x, y) e^{-2\pi i x \cdot \xi} \, dx$, the transform in the first variable. Then $\hat f(\xi, \cdot)$ is the transform of $G(\xi, \cdot)$, and $G(\xi, \cdot)$ is in $L^1(\mathbb{R}^n)$ because $|G(\xi, y)| \le \int |f(x, y)| \, dx$. So $\lVert \hat f(\xi, \cdot) \rVert_{p'} \le A_p(n) \lVert G(\xi, \cdot) \rVert_p$. We take the $L^{p'}$ norm in $\xi$, and use Minkowski's integral inequality for $\varphi = |G|^p$ with $r = \frac{p'}{p} \ge 1$:
$$ \lVert \hat f \rVert_{p'} \le A_p(n) \Big( \int \Big( \int |G|^p \, dy \Big)^{p'/p} d\xi \Big)^{1/p'} \le A_p(n) \Big( \int \lVert G(\cdot, y) \rVert_{p'}^p \, dy \Big)^{1/p} . $$
Since $\lVert G(\cdot, y) \rVert_{p'} \le A_p(m) \lVert f(\cdot, y) \rVert_p$, the right side is at most $A_p(n) A_p(m) \lVert f \rVert_p$.

*Beckner's theorem.* It says that Gaussians attain the norm on the line: $A_p(1) = \big( p^{1/p} (p')^{-1/p'} \big)^{1/2}$ [@beckner1975]. The bound from below is @ex:hip-gaussian, and we do not prove the bound from above. By the first part $A_p(n) = A_p(1)^n = \big( p^{1/p} (p')^{-1/p'} \big)^{n/2}$. This is the ratio of the Gaussian on $\mathbb{R}^n$.
:::

::: solution exr:hip-zygmund
We may assume that $\int |f| \, d\mu$ and $\int |f| \log^+ |f| \, d\mu$ are finite. The layer-cake formula with the substitution of $2\alpha$ gives
$$ \int_Y |Tf| \, d\nu = 2 \int_0^\infty d_{Tf}(2\alpha) \, d\alpha \le 2 \nu(Y) + 2 \int_1^\infty d_{Tf}(2\alpha) \, d\alpha . $$
For $\alpha > 1$ let $g = f 1_{\{|f| > \alpha\}}$ and $h = f - g$. Then $g \in L^1$, and $h \in L^r$ because $|h|^r \le \alpha^{r-1} |f|$. As in @eq:hip-split
$$ d_{Tf}(2\alpha) \le \frac{M_0}{\alpha} \int_{\{|f| > \alpha\}} |f| \, d\mu + \frac{M_1^r}{\alpha^r} \int_{\{|f| \le \alpha\}} |f|^r \, d\mu . $$
We integrate over $\alpha > 1$ and use Tonelli's theorem. The first term gives $M_0 \int |f| \int_1^{\max(1, |f|)} \frac{d\alpha}{\alpha} \, d\mu = M_0 \int |f| \log^+ |f| \, d\mu$. The second term gives
$$ M_1^r \int |f|^r \int_{\max(1, |f|)}^\infty \alpha^{-r} \, d\alpha \, d\mu = \frac{M_1^r}{r - 1} \int |f|^r \max(1, |f|)^{1 - r} \, d\mu \le \frac{M_1^r}{r - 1} \int |f| \, d\mu . $$
For $|f| \ge 1$ the last integrand is $|f|$, and for $|f| < 1$ it is $|f|^r \le |f|$. Twice the sum of the two terms gives the claim. This is a bound of the kind that Zygmund's paper studies at the end point [@zygmund1956].
:::

::: solution exr:hip-hilbert-compute
1. Let $K$ be the compact set of the $x$ with entries at least $0$ and $\lVert x \rVert_p = 1$. For $x \in K$ all entries of $Ax$ are positive, so the step $x \mapsto x^+$ is a continuous map of $K$ into the vectors with positive entries. Let $x^{(k)}$ be the vectors of the method. Their values increase to a limit $\lambda$. A subsequence of $(x^{(k)})_{k \ge 1}$ converges to some $x$ in the compact image of $K$, so $x$ has positive entries. By continuity $\lVert Ax \rVert_q = \lambda = \lVert Ax^+ \rVert_q$. So all terms of @eq:hip-power are equal, and $\sum_j x_j z_j = \lVert z \rVert_{p'}$. By the uniqueness in Hölder's inequality $x = D_{p'}(z)$. Hence $x^{p-1}$ is a multiple of $z$, and so of $A^{T} (Ax)^{q-1}$. The product with $x$ and a sum over $j$ show that $A^T (Ax)^{q-1} = \lambda^q x^{p-1}$. By part 2, $\lambda = \lVert A \rVert$.

2. The test `TestHilbert` of the package starts from the vector $(1, \dots, 1)$ and makes 40 steps.

| $N$ | $p = 2$ | $p = 3$ |
| --- | --- | --- |
| $10$ | $1.7519$ | $1.8337$ |
| $100$ | $2.1827$ | $2.3538$ |
| $300$ | $2.3220$ | $2.5287$ |
| limit | $3.1416$ | $3.6276$ |

3. Let $c = \frac{\pi}{\sin(\pi/p)}$. The matrix of size $N$ is a block of the matrix of size $N + 1$, so the norms increase. Let $a_j, b_i \ge 0$, and put $f = \sum_j a_j 1_{(j-1, j]}$ and $h = \sum_i b_i 1_{(i-1, i]}$. The function $(x, y) \mapsto \frac{1}{x + y}$ is convex, so by Jensen's inequality its mean over a unit square is at least its value at the centre. For the square $(j-1, j] \times (i-1, i]$ this value is $\frac{1}{i + j - 1}$. So
$$ \sum_{i, j} \frac{a_j b_i}{i + j - 1} \le \int_0^\infty \! \int_0^\infty \frac{f(x) h(y)}{x + y} \, dx \, dy \le c \, \lVert a \rVert_p \lVert b \rVert_{p'} $$
by @prop:hip-hilbert-kernel, and all norms are at most $c$. For the other direction let $a_j = j^{-1/p}$ and $b_i = i^{-1/p'}$ for $i, j \le N$. Then $\lVert a \rVert_p \lVert b \rVert_{p'} = \sum_{j \le N} \frac1j \le 1 + \log N$. The function $\frac{x^{-1/p} y^{-1/p'}}{x + y}$ decreases in $x$ and in $y$, so
$$ \sum_{i, j \le N} \frac{a_j b_i}{i + j - 1} \ge \int_1^N \! \int_1^N \frac{x^{-1/p} y^{-1/p'}}{x + y} \, dx \, dy . $$
By the proof of @prop:hip-hilbert-kernel the right side divided by $\log N$ tends to $c$. So the norms tend to $c$. The convergence is slow, as the table shows.
:::

::: solution exr:hip-lean
This is the inequality of the weighted arithmetic and geometric means for two numbers.

```lean
import Mathlib.Analysis.MeanInequalities

example (a b θ : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (h0 : 0 ≤ θ) (h1 : θ ≤ 1) :
    a ^ (1 - θ) * b ^ θ ≤ (1 - θ) * a + θ * b :=
  Real.geom_mean_le_arith_mean2_weighted (by linarith) h0 ha hb (by ring)
```

The chapter uses it through Hölder's inequality, whose proof adds this inequality over all points. It also shows that the bound $M_0^{1-\theta} M_1^\theta$ of @thm:hip-riesz-thorin is never larger than $(1 - \theta) M_0 + \theta M_1$.

The code was checked with Lean 4.36.0 and Mathlib.
:::
