---
title: Solutions
---

## Check yourself

::: answer chk:argp-log-derivative
1. By @eq:argp-log-rules, $f'/f = 3/(z - 2) + 1 - 1/(z + 1)$. The residues are $3$ at $2$ and $-1$ at $-1$.
2. The function $\cos z$ has a simple zero at $\pi/2$, so $(\cos z)'/\cos z$ has the residue $1$ there by @prop:argp-log-derivative-residues. So $\tan z$ has the residue $-1$.
3. For large $|z|$, $\frac{p'}{p} = \frac{2}{z} \big( 1 - \frac{1}{z} \big) \big( 1 - \frac{2}{z} + \frac{5}{z^2} \big)^{-1} = \frac{2}{z} \big( 1 - \frac{1}{z} \big) \big( 1 + \frac{2}{z} - \frac{1}{z^2} + \dots \big) = \frac{2}{z} + \frac{2}{z^2} - \frac{6}{z^3} + \dots$. So $s_1 = 2$ and $s_2 = -6$. The roots are $1 \pm 2i$, and indeed $(1 + 2i)^2 + (1 - 2i)^2 = -6$.
:::

::: answer chk:argp-principle
1. In $D(0, 4)$ the function $\tan z$ has the simple zeros $0$ and $\pm \pi$ and the simple poles $\pm \pi/2$. The next poles $\pm 3\pi/2$ have modulus above $4$. The integral is $3 - 2 = 1$.
2. A polynomial has no poles and finitely many zeros. For $R$ larger than the moduli of all the zeros, the circle encloses all of them, and their orders add up to $n$.
3. The zeros of $f$ are the fifth roots of $-1/10$, with the modulus $10^{-1/5} \approx 0.63 < 1$. So the image of the circle winds $5$ times about $0$.
:::

::: answer chk:argp-rouche
1. On $|z| = 1$, $|z^4 + 3| \le 4 < 6 = |6z|$, so the polynomial has as many zeros in $\mathbb{D}$ as $6z$, which is one. On $|z| = 2$, $|6z + 3| \le 15 < 16 = |z^4|$, so it has four zeros in $D(0, 2)$.
2. On $|z| = 1$, $|z^6 + z - 1| \le 3 < 5 = |{-5z^4}|$. So there are four zeros in $\mathbb{D}$.
3. With $f(z) = z$ and $g(z) = 2z$, $|f - g| = 1 = |f|$ on the circle, so the strict inequality fails. With the roles exchanged, $|g - f| = 1 < 2 = |g|$, and the theorem applies. Both functions have one zero in $\mathbb{D}$.
:::

::: answer chk:argp-open-mapping
1. A disc that contains $0$ contains $\varepsilon$ and $-\varepsilon$ for small $\varepsilon > 0$, and these have the same square. On the right half plane, $z^2 = w^2$ gives $z = \pm w$, and $-w$ is not in the half plane when $w$ is.
2. The image $f(U)$ lies on a circle $|w| = c$, and no disc fits inside a circle. If $f$ were not constant, $f(U)$ would be open and not empty by @thm:argp-open-mapping, which is not possible. So $f$ is constant.
3. Each $w$ with $|w| < 1$ has a square root $z$ with $|z| = |w|^{1/2} < 1$. So the image is the unit disc, which is open.
:::

::: answer chk:argp-hurwitz
1. The zeros of $\cos(z/n)$ are $n \pi (k + 1/2)$, and the smallest modulus is $n\pi/2 > R$. The limit is the constant $1$, which has no zero, and @thm:argp-hurwitz with a disc larger than $D(0, R)$ also gives no zeros for large $n$.
2. The zeros of $f_n$ are $0$ and $\pm \sqrt{3/n}$, and the limit $z^3$ has a zero of order $3$ at $0$. For $n > 12$, $\sqrt{3/n} < 1/2$, so $f_n$ has three zeros in $D(0, 1/2)$, the same count as $z^3$.
3. Yes. The limit is $z$. Each $f_n$ is univalent: $f_n(z) = f_n(w)$ gives $(z - w)(1 + (z + w)/n) = 0$, and $|z + w| < 2 \le n$. This agrees with @cor:argp-univalent-limits.
:::

::: answer chk:argp-counting
1. The zeros $0$ and $\pm 1$ lie in $D(0, 2)$, so the integral is $s_2 = 0 + 1 + 1 = 2$.
2. By @eq:argp-newton, $e_1 = 0$, $e_2 = (0 - 2)/2 = -1$ and $3 e_3 = e_2 s_1 - e_1 s_2 + s_3 = 0$. The polynomial is $z^3 - z$, with the zeros $0$ and $\pm 1$.
3. Since $\pi > 3$, the only zero of $\sin z$ in $D(0, 3)$ is $0$. The integral is the power sum $s_1 = 0$.
:::

::: answer chk:argp-stability
1. The first one is $(z + 1)^3$, with all zeros at $-1$, so it is stable. For the second one, $a b = 2 < 3 = c$, so it is not stable. Its zeros are near $-1.28$ and $0.14 \pm 1.53 i$.
2. If $c = 0$, then $0$ is a zero. If $b = 0$ and $c > 0$, the zeros $\pm i \sqrt c$ lie on the axis. Otherwise $p(iy) = (c - y^2) + i b y$ has no zero. For $b > 0$ and $c > 0$ the curve comes from the direction $-1$ in the lower half plane and crosses the negative imaginary axis, the point $c > 0$ and the positive imaginary axis. Then it returns to the direction $-1$ in the upper half plane. The argument increases by $2\pi$, so $L - R = 2$ and $L = 2$. For $b < 0$ the curve runs the other way, the change is $-2\pi$ and $R = 2$. For $c < 0$ the curve stays in the left half plane, the change is $0$ and $L = R = 1$.
3. By the rule for cubics, it is stable exactly when $k > 0$ and $2 \cdot 3 > k$, that is $0 < k < 6$.
:::

## Exercises

::: solution exr:argp-rouche-polynomials
For $z^4 - 5z + 1$: on $|z| = 1$, $|z^4 + 1| \le 2 < 5 = |5z|$, so there is one zero in $\mathbb{D}$ and none on the circle. On $|z| = 2$, $|5z - 1| \le 11 < 16 = |z^4|$, so all four zeros lie in $D(0, 2)$. So three zeros lie in the annulus. Their moduli are $1.64$ and $1.75$ twice, and the fourth zero is near $0.2$.

For $z^6 + 4z^2 - 1$: on $|z| = 1$, $|z^6 - 1| \le 2 < 4 = |4z^2|$, so there are two zeros in $\mathbb{D}$. On $|z| = 2$, $|4z^2 - 1| \le 17 < 64$, so all six lie in $D(0, 2)$, and four lie in the annulus. In fact $w = z^2$ solves $w^3 + 4w - 1 = 0$, which has a real root near $0.246$ and two complex roots of modulus $2.015$.
:::

::: solution exr:argp-index-picture
By @eq:argp-w-points, the number of solutions in $\mathbb{D}$ is the index $n(f \circ \gamma, w)$ for $\gamma = C(0, 1)$. Count the crossings of the image curve with a ray from $w$, as in @eq:argp-winding. The point $w = 2$ lies between the two loops, and the index is $1$. The point $w = -0.3$ lies inside the small loop, and the index is $2$. The point $w = 4$ lies outside the large loop, and the index is $0$. The direct check for $w = -0.3$: the cubic $f + 0.3$ has two zeros in $\mathbb{D}$, near $0.82 - 0.15i$ and $-0.17 - 0.29i$, and one near $1.66$.
:::

::: solution exr:argp-residues
For the first function, $f(z) = (z - 1)^2 / \big( (z - i)^3 (z + i)^2 \big)$, since $z^2 + 1 = (z - i)(z + i)$ and one factor $z + i$ cancels. By @prop:argp-log-derivative-residues, $f'/f$ has the residues $2$ at $1$, $-3$ at $i$ and $-2$ at $-i$.

For $\sin z/z^3$, $f'/f = \cot z - 3/z$. It has simple poles at $k\pi$ with residue $1$ for $k \ne 0$, and at $0$ the residue is $1 - 3 = -2$, the order of the pole of $f$ at $0$ with a minus sign.

For $\cos(\pi z)$, $f'/f = -\pi \tan(\pi z)$. It has simple poles at the points $k + 1/2$, $k \in \mathbb{Z}$, each with the residue $1$.
:::

::: solution exr:argp-quintic
On $|z| = 1/2$, $|z^5 + 1| \le 1 + 1/32 < 7.5 = |15 z|$, so there is one zero in $D(0, 1/2)$. On $|z| = 3/2$, $|z^5 + 1| \le 7.6 + 1 < 22.5 = |15 z|$, so there is one zero in $D(0, 3/2)$. On $|z| = 2$, $|15 z + 1| \le 31 < 32 = |z^5|$, so all five zeros lie in $D(0, 2)$. No zero lies on the three circles, since the inequalities are strict. So four zeros lie in the annulus $3/2 < |z| < 2$. Their moduli are $1.96$ and $1.98$, each twice.
:::

::: solution exr:argp-exp-power
Let $f(z) = 3z^n$ and $g(z) = 3z^n - e^z$. On $|z| = 1$, $|f - g| = |e^z| = e^{\operatorname{Re} z} \le e < 3 = |f|$. By @thm:argp-rouche, $g$ has $n$ zeros in $\mathbb{D}$, counted with their orders. At a zero, $e^z = 3z^n$, so $g'(z) = 3n z^{n - 1} - e^z = 3 z^{n - 1} (n - z)$. Here $z \ne 0$, since $g(0) = -1$, and $z \ne n$, since $|z| < 1$. So $g'(z) \ne 0$, and the $n$ zeros are simple and distinct.
:::

::: solution exr:argp-injective-entire
1. An injective function is not constant. By @thm:argp-open-mapping, $f(\mathbb{D})$ is open. Suppose that $g(z) = f(1/z)$ has an essential singularity at $0$. By @thm:laur-casorati-weierstrass, $g(\{ 0 < |z| < 1 \}) = f(\{ |z| > 1 \})$ is dense in $\mathbb{C}$, so it meets the open set $f(\mathbb{D})$. Then $f(z) = f(w)$ with $|z| > 1 > |w|$, against injectivity.
2. So $g$ has a removable singularity or a pole at $0$. If it is removable, $f$ is bounded outside $\mathbb{D}$ and on $\bar{\mathbb{D}}$, so $f$ is constant by @thm:cif-liouville, which is not possible. So $f$ has a pole at $\infty$, and it is a polynomial by @thm:laur-entire-polynomial. If its degree $d$ is at least $2$, then $f - f(0)$ has $d$ zeros counted with their orders. Injectivity leaves only the zero $0$, of order $d \ge 2$, so $f'(0) = 0$, against @prop:argp-univalent-derivative. So $d = 1$.
:::

::: solution exr:argp-open-z2
1. If $|z| < r$, then $|z^2| < r^2$. If $w = \rho e^{i\theta}$ with $\rho < r^2$, then $z = \rho^{1/2} e^{i\theta/2}$ has $z^2 = w$ and $|z| < r$. On the half disc, $z = \rho e^{i\theta}$ with $0 < \rho < 1$ and $|\theta| < \pi/2$, and $z^2 = \rho^2 e^{2i\theta}$ with $|2\theta| < \pi$. These are the points of $\mathbb{D}$ off the half line $(-1, 0]$, and each of them comes from one $z$.
2. Let $|w - a^2| < r(2|a| - r)$, and let $\pm z$ be the square roots of $w$. Put $u = z - a$ and $v = -z - a$. Then $uv = a^2 - w$ and $u + v = -2a$, so $|u| + |v| \ge 2|a|$. Let $m = \min(|u|, |v|)$. If $m \ge r$, then either $m \le |a|$ and $|uv| \ge m(2|a| - m) \ge r(2|a| - r)$, since $t(2|a| - t)$ increases on $[0, |a|]$, or $m > |a|$ and $|uv| \ge m^2 > |a|^2 \ge r(2|a| - r)$. Both contradict $|uv| = |w - a^2| < r(2|a| - r)$. So one square root of $w$ lies in $D(a, r)$.
3. The image of $(-1, 1)$ is $[0, 1)$, and no interval about $0$ lies in it. The step with no real analogue is the count: for $w$ near $f(a)$ the equation $f(z) = w$ has $m$ complex solutions near $a$ by @thm:argp-local-form, but $x^2 = w$ has no real solution for $w < 0$.
:::

::: solution exr:argp-stable-cubic
For $z^3 + 4z^2 + 5z + 2$, $\Delta_1 = 4$, $\Delta_2 = 20 - 2 = 18$ and $\Delta_3 = 2 \cdot 18 = 36$. It is stable. In fact it is $(z + 1)^2 (z + 2)$.

For $z^3 + z^2 + 4z + 30$, $\Delta_2 = 4 - 30 < 0$, so it is not stable. In fact $-3$ is a zero, and the polynomial is $(z + 3)(z^2 - 2z + 10)$, with the zeros $1 \pm 3i$. So $L = 1$ and $R = 2$. On the axis, $p(iy) = (30 - y^2) + i y (4 - y^2)$. For $y \to -\infty$ the point goes to $\infty$ in the direction $i$, and for $y \to \infty$ in the direction $-i$. In between it crosses the positive imaginary axis at $y = -\sqrt{30}$, crosses the positive real axis three times at $y = -2, 0, 2$ without going around $0$, and crosses the negative imaginary axis at $y = \sqrt{30}$. The argument goes from $\pi/2$ to $-\pi/2$, a change of $-\pi = \pi (L - R)$.

For $z^4 + 2z^3 + 3z^2 + 2z + 1$, the Hurwitz matrix has the rows $(2, 2, 0, 0)$, $(1, 3, 1, 0)$, $(0, 2, 2, 0)$ and $(0, 1, 3, 1)$. The minors are $\Delta_1 = 2$, $\Delta_2 = 4$, $\Delta_3 = 4$ and $\Delta_4 = 4$, so it is stable. In fact it is $(z^2 + z + 1)^2$.
:::

::: solution exr:argp-one-root
Multiply by $e^{z}$: the solutions are the zeros of $g(z) = e^{\lambda} z - e^{z}$. Let $f(z) = e^\lambda z$. On $|z| = 1$, $|f - g| = |e^z| \le e < e^\lambda = |f|$. By @thm:argp-rouche, $g$ has one zero in $\mathbb{D}$, as $f$ has. On $[0, 1]$ the real function $x e^{\lambda - x} - 1$ is $-1$ at $0$ and $e^{\lambda - 1} - 1 > 0$ at $1$. So it has a zero in $(0, 1)$, and this is the only solution in $\mathbb{D}$.
:::

::: solution exr:argp-principle-direct
Let $f$ be meromorphic near $\bar D(c, r)$ with no zero or pole on $C(c, r)$. The zeros and poles are isolated, so finitely many lie in $\bar D(c, r)$, and there is $r' > r$ such that none lies in $r \le |z - c| < r'$. Let $a_j$ be the zeros and $b_k$ the poles in $D(c, r)$, repeated by their orders. Then $g = f \prod_k (z - b_k) / \prod_j (z - a_j)$ has removable singularities at these points, and after the removal $g$ is holomorphic without zeros on $D(c, r')$. By @eq:argp-log-rules,
$$ \frac{f'}{f} = \frac{g'}{g} + \sum_j \frac{1}{z - a_j} - \sum_k \frac{1}{z - b_k} . $$
The function $g'/g$ is holomorphic on $D(c, r')$, so its integral over $C(c, r)$ is $0$ by @thm:cint-cauchy-disc. For $|a - c| < r$, $\oint_{C(c, r)} dz/(z - a) = 2\pi i$, since $C(c, r)$ has the index $1$ about $a$. So the integral of $f'/f$ is $2\pi i$ times the number of zeros minus the number of poles.
:::

::: solution exr:argp-rouche-symmetric
If $f(z) = 0$ at a point of $\Gamma^*$, the inequality gives $|g(z)| < |g(z)|$. So $f \ne 0$ on $\Gamma^*$, and $g \ne 0$ in the same way. Let $h = g/f$ near $\Gamma^*$. Dividing by $|f|$ gives $|1 - h| < 1 + |h|$. Equality holds in the triangle inequality $|1 - h| \le 1 + |h|$ exactly when $-h$ is a real number $\ge 0$. So $h$ takes no value in $(-\infty, 0]$ on $\Gamma^*$, and so on an open set $W \supseteq \Gamma^*$. On $W$, $\operatorname{Log} h$ is holomorphic with the derivative $h'/h$. So $\oint_\Gamma h'/h \, dz = 0$ by @thm:cint-primitive-integral, and the end of the proof of @thm:argp-rouche gives the same count for $f$ and $g$.
:::

::: solution exr:argp-open-minimum
Since $|f - f(a)| > 0$ on the compact circle, $\delta > 0$. Let $|w - f(a)| < \delta$. On $C(a, r)$, $|f - w| \ge |f - f(a)| - |f(a) - w| > 2\delta - \delta = \delta$, while $|f(a) - w| < \delta$. So the minimum of $|f - w|$ on $\bar D(a, r)$ is attained at a point of $D(a, r)$. If $f - w$ had no zero in $D(a, r)$, then $f - w$ would be constant on $D(a, r)$ by @cor:cif-minimum-modulus, and $f$ would be constant on $U$ by @thm:cif-identity. So $D(f(a), \delta) \subseteq f(D(a, r))$.

For an open set $V \subseteq U$ and $a \in V$, the zeros of $f - f(a)$ are isolated, so there is $r > 0$ with $\bar D(a, r) \subseteq V$ and $f \ne f(a)$ on $C(a, r)$. Then $f(V)$ contains a disc about $f(a)$, so $f(V)$ is open.
:::

::: solution exr:argp-hurwitz-integral
Let $\delta = \min_{C(a, r)} |f| > 0$. By @thm:cif-weierstrass, $f_n \to f$ and $f_n' \to f'$ uniformly on the compact circle. For large $n$, $|f_n| \ge \delta/2$ on the circle, and
$$ \Big| \frac{f_n'}{f_n} - \frac{f'}{f} \Big| = \frac{|f_n' f - f' f_n|}{|f_n| \, |f|} \le \frac{2}{\delta^2} \big( |f_n' - f'| \, |f| + |f'| \, |f - f_n| \big) \to 0 $$
uniformly on $C(a, r)$. So the integrals converge by @thm:cint-estimate. By @thm:argp-argument-principle they are the numbers $N_n$ of zeros of $f_n$ in $D(a, r)$, and the limit is the number $N$ of zeros of $f$. A convergent sequence of integers is constant from some index on, so $N_n = N$ for large $n$.
:::

::: solution exr:argp-szego
1. With $j = n - k$,
$$ \frac{n!}{(nz)^n} s_n(nz) = \sum_{j = 0}^{n} c_{n, j} \, z^{-j} , \qquad c_{n, j} = \frac{n (n - 1) \cdots (n - j + 1)}{n^j} . $$
Here $0 \le c_{n, j} \le 1$, and $c_{n, j} \to 1$ for each fixed $j$. For $|z| \ge \rho > 1$ the terms are at most $\rho^{-j}$, a summable bound, so the sum tends to $\sum_j z^{-j} = 1/(1 - 1/z)$, uniformly on $|z| \ge \rho$.
2. With $k = n + j$,
$$ \frac{n!}{(nz)^n} \big( e^{nz} - s_n(nz) \big) = \sum_{j \ge 1} d_{n, j} \, z^j , \qquad d_{n, j} = \frac{n^j}{(n + 1) \cdots (n + j)} . $$
Again $0 < d_{n, j} \le 1$ and $d_{n, j} \to 1$, and for $|z| \le \rho < 1$ the terms are at most $\rho^j$. So the sum tends to $z/(1 - z)$, uniformly on $|z| \le \rho$.
3. By Stirling's formula, $n! = \sqrt{2\pi n} \, n^n e^{-n} (1 + o(1))$. So $\big| (nz)^n/(n! \, e^{nz}) \big| = |z|^n e^{n (1 - \operatorname{Re} z)} (2\pi n)^{-1/2} (1 + o(1))$, and the $n$-th root tends to $|z| e^{1 - \operatorname{Re} z} = |z e^{1 - z}|$.
4. Split $K$ into the compact parts $K_1 = K \cap \{ |z| \ge 1 \}$, $K_2 = K \cap \{ |z| \le 1, |z e^{1 - z}| \le 1 \}$ and $K_3 = K \cap \{ |z| \le 1, |z e^{1 - z}| \ge 1 \}$. On $K_1$ the points have $|z| \ge \rho > 1$, and part 1 gives $s_n(nz) = \frac{(nz)^n}{n!} \big( \frac{z}{z - 1} + o(1) \big)$, which is not $0$ for large $n$. On $K_2$, $|z e^{1 - z}| \le q < 1$ and $|z| \le \rho < 1$, so by parts 2 and 3
$$ s_n(nz) = e^{nz} \Big( 1 - \frac{(nz)^n}{n! \, e^{nz}} \big( \tfrac{z}{1 - z} + o(1) \big) \Big) , $$
and the second term in the bracket tends to $0$. On $K_3$, $|z e^{1 - z}| \ge q > 1$, so $z \ne 0$, and the same formula, divided by $(nz)^n/n!$, gives $s_n(nz) \, n!/(nz)^n = -z/(1 - z) + o(1)$, which is not $0$ for large $n$. So every limit point of the zeros of $s_n(nz)$ lies on the curve or on the unit circle. Szegő showed with a finer estimate near $|z| = 1$ that the limit points are exactly the points of the curve, as @fig:argp-szego suggests.
:::

::: solution exr:argp-delves-lyness
1. For $|z| = r$, $\frac{z^{p + 1}}{z - a} = \sum_{m \ge 0} a^m z^{p - m}$. The mean of $(r\omega^k)^{p - m}$ over $k$ is $r^{p - m}$ when $N$ divides $p - m$, and $0$ otherwise. Since $0 \le p < N$, the indices that count are $m = p + jN$, $j \ge 0$. The sum is $\sum_j a^{p + jN} r^{-jN} = a^p/(1 - (a/r)^N)$.
2. By @eq:argp-log-rules, $f'/f = \sum_j 1/(z - a_j) + h$, where $h = g'/g$ and $g = f / \prod_j (z - a_j)$ has no zero in $D(0, \rho)$. The sum @eq:argp-trapezoid with $c = 0$ is the mean of $z_k^{p + 1} f'(z_k)/f(z_k)$. By part 1, the first part gives $\sum_j a_j^p / (1 - (a_j/r)^N)$, which differs from $s_p$ by at most $\sum_j |a_j|^p \, q^N / (1 - q^N)$ with $q = \max_j |a_j|/r$. The second part is the discrete mean of $H(z) = z^{p + 1} h(z)$, which is holomorphic on $D(0, \rho)$ with $H(0) = 0$. By @prop:cif-trapezoid-error with $n = 0$ and a radius $\rho' < \rho$, it is at most $M' (r/\rho')^N / (1 - (r/\rho')^N)$ with $M' = \max_{C(0, \rho')} |H|$.
3. If $s_0$ is large, the polynomial of step 6 has a high degree, and its zeros depend sensitively on its coefficients, which carry the errors of the sums. So Delves and Lyness split the disc until each part holds a few zeros. If a zero lies near the circle, $q$ is close to $1$ and the error decays slowly in $N$. Also $f'/f$ is large near the zero, so the terms of the sum lose accuracy.
:::

::: solution exr:argp-count-compute
The zeros in the squares are $-0.37$ and $0.61$ for $h = 1$, also $4.71$ for $h = 5$ and $h = 8$, and also $6.26 \pm 8.11 i$ for $h = 9$. So the true counts are $2$, $3$, $3$ and $5$.

1. With the halving rule the function returns $2$, $3$, $3$ for $h = 1, 5, 8$ with both $n = 1$ and $n = 4$, after $26$ to $68$ evaluations. For $h = 9$ and $n = 1$ it returns $2$, which is wrong, and with $n = 4$ it returns $5$ after $60$ evaluations.
2. Without the halving, $n = 1$ gives $0$ for each square. For $h = 1$, every $n \ge 2$ gives $2$. For $h = 5$, $n = 2$ and $n = 4$ give $1$, and $n = 8$ gives $3$. For $h = 8$, $n = 2$ gives $1$, $n = 4$ gives $-1$, and $n = 8$ gives $3$. For $h = 9$, $n = 2$ and $n = 4$ give $1$, and $n = 8$ gives $5$.
3. The rule halves a step when the argument of $f(b)/f(a)$ exceeds $\pi/4$. It cannot see a turn of the image by a multiple of $2\pi$ inside a step, if the two end values happen to be close in argument. On the large squares $e^z$ grows like $e^{h}$ on the right edge and turns fast, since $\arg e^{z} = \operatorname{Im} z$. For $h = 9$ and $n = 1$ some first steps pass this test with a wrong argument. A finer start, or a bound on $|f'|$ that controls the step, removes the error.
:::

::: solution exr:argp-lean
The theorem `AnalyticOnNhd.is_constant_or_isOpen` says that a function analytic on a preconnected open set is constant there or maps open subsets to open sets. An entire function is analytic at each point.

```lean
example (f : ℂ → ℂ) (hf : Differentiable ℂ f) (h : ¬ ∃ w, ∀ z, f z = w) :
    IsOpen (Set.range f) := by
  have ha : AnalyticOnNhd ℂ f Set.univ := fun z _ => hf.analyticAt z
  rcases ha.is_constant_or_isOpen isPreconnected_univ with ⟨w, hw⟩ | h2
  · exact absurd ⟨w, fun z => hw z (Set.mem_univ z)⟩ h
  · simpa [Set.image_univ] using h2 Set.univ subset_rfl isOpen_univ
```
:::
