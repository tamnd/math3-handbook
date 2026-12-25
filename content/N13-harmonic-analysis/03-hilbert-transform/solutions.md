---
title: Solutions
---

## Check your understanding

::: answer chk:hht-opening
1. $|x| = |x - 1|$ holds only for $x = \frac12$.
2. $f = 0$. From $Hf = f$ we get $H^2 f = f$, and $H^2 f = -f$.
3. The left side has the factor $r^{-1 - 1/q}$ and the right side $r^{-1/p}$. So $1 + \frac1q = \frac1p \le 1$, since $p \ge 1$, and only $p = 1$, $q = \infty$ is possible. The integral $\int_{-\infty}^x f$ is an example.
:::

::: answer chk:hht-riesz
1. $1 + \sqrt2$ at $p = \frac43$ by duality. With $c = 1 + \sqrt2$ we get $c + \sqrt{c^2 + 1} = 5.0273$ at $p = 8$.
2. We divide by $\lVert f \rVert_{2p} \lVert Hf \rVert_{2p}$. If $X = \infty$ is possible, $X^2 \le 1 + 2cX$ gives nothing.
3. $f = -H(Hf)$, so $\lVert f \rVert_p \le N_p \lVert Hf \rVert_p$.
:::

::: answer chk:hht-weak
1. In @eq:hht-cancel, to subtract $\frac{1}{x - c_j}$. Without it $|H b_j|$ decays only like $\frac{1}{|x|}$, which is not integrable.
2. By the law of the next section, or by direct solution, $\alpha |\{ |H 1_{[0,1]}| > \alpha \}| = \frac{2 \alpha}{\sinh \pi \alpha}$. This tends to $\frac2\pi$ for $\alpha \to 0$.
3. It sees $|f|$. The means $m_j$ are taken from $f$ itself.
:::

::: answer chk:hht-stein-weiss
1. $\sinh \pi \alpha = 2$, so $\alpha = \frac1\pi \log(2 + \sqrt5) = 0.4595$.
2. $\frac{4}{\sinh \pi \alpha}$, because $1_E + 1_F = 1_{E \cup F}$.
3. $2 \cdot 1_E$ is not an indicator function. $|2 H 1_E| > \alpha$ means $|H 1_E| > \frac\alpha2$, so the measure is $2|E| / \sinh \frac{\pi \alpha}{2}$.
:::

::: answer chk:hht-truncations
1. It is $0$, because the set $\{y \in [0, 1] : |y - \frac12| > \varepsilon\}$ is symmetric about $\frac12$.
2. For the near part $f_1$ we know only $\lVert f_1 \rVert_1 \le 2 \varepsilon Mf(x)$. A bound on $L^p$ needs $\lVert f_1 \rVert_p$, and gives $(M(|f|^p))^{1/p}$ in the place of $Mf$.
3. $Hf$ is not integrable near $0$, and each point is the center of an interval that contains $0$. So $M(Hf) = \infty$ everywhere, and the second form says nothing. By part 1 of @cor:hht-pointwise and its proof the right side of @eq:hht-cotlar is finite almost everywhere.
:::

::: answer chk:hht-fourier
1. The projection to the frequencies $k \ge 0$: the factor is $1$ for $k > 0$, $0$ for $k < 0$, and $1$ for $k = 0$. It is bounded on $L^p(\mathbb{T})$ by @prop:hht-conjugate.
2. Not for small $R$: $\hat f$ is continuous with $\hat f(0) = 1$, so $\hat f(R) \ne 0$ for small $R > 0$. If $\hat f = 0$ outside $[-1, 1]$, then $S_R f = f$ for $R \ge 1$, and this is integrable.
3. Yes: $\sum \frac{1}{k \log^4 k} (1 + \log_2 k)^2$ converges like $\sum \frac{1}{k \log^2 k}$.
:::

::: answer chk:hht-characterization
1. Only $aI$, because $H$ anticommutes with the reflection.
2. It does not commute with dilations: $f(rx - 1)$ and $f(r(x - 1))$ are different.
:::

::: answer chk:hht-discrete
1. $(H_d a)_n = \frac1n$ for $n \ne 0$ and $(H_d a)_0 = 0$. The square of the norm is $2 \sum \frac{1}{n^2} = \frac{\pi^2}{3}$, and $\int_0^1 \pi^2 (1 - 2x)^2 \, dx = \frac{\pi^2}{3}$.
2. No. $H_d^2$ multiplies $f$ by $-\pi^2 (1 - 2x)^2$, which is not constant.
3. No. The sequence of part 1 is not in $\ell^1$.
:::

::: answer chk:hht-computing
1. The term $\frac{2}{\pi L} \int f$ vanishes. $Hf$ then decays at least like $\frac{1}{x^2}$, and the error at the edge has the order $L^{-2}$.
2. The end points $p_j$ with large $|p_j|$. The interval around $p_j$ has a length of the order $e^{-\pi \alpha}$, and a number near $p_j$ is stored with an error of about $10^{-16} |p_j|$. If the error is larger than the length, the interval is lost. It is better to compute with $x - p_j$.
:::

## Exercises

::: solution exr:hht-two-blocks
By linearity $H 1_E(x) = \frac1\pi \log \big| \frac{x (x - 2)}{(x - 1)(x - 3)} \big|$. At $x = \frac32$ the fraction is $\frac{(3/2)(-1/2)}{(1/2)(-3/2)} = 1$. So the value is $0$.
:::

::: solution exr:hht-scaling
The transform of $f(rx)$ is $\frac1r \hat f(\frac\xi r)$. We multiply by $-i \operatorname{sgn} \xi = -i \operatorname{sgn} \frac\xi r$ and get the transform of $(Hf)(rx)$. The transform of $f(-x)$ is $\hat f(-\xi)$, and $-i \operatorname{sgn} \xi \, \hat f(-\xi) = - \widehat{Hf}(-\xi)$. A translation multiplies the transform by $e^{-2 \pi i h \xi}$, and multiplications commute.
:::

::: solution exr:hht-even
By @eq:hht-symmetry, $f(-x) = f(x)$ gives $Hf(x) = -Hf(-x)$. If $f$ is odd, then $-Hf(x) = H(f(- \, \cdot))(x) = -Hf(-x)$, so $Hf$ is even.
:::

::: solution exr:hht-sine
Let $b = \frac{1}{2 \pi}$. The transform of $\cos x$ is $\frac12 (\delta_b + \delta_{-b})$. The product with $-i \operatorname{sgn} \xi$ is $\frac{1}{2i} (\delta_b - \delta_{-b})$, the transform of $\sin x$. So $H \cos = \sin$. The transform $\frac{1}{2i}(\delta_b - \delta_{-b})$ of $\sin x$ goes to $-\frac12 (\delta_b + \delta_{-b})$, so $H \sin = -\cos$. This agrees with @exr:plch-hilbert-cos.
:::

::: solution exr:hht-transpose
By @eq:hht-transpose the identity holds for $f, g \in S(\mathbb{R})$. Let $f_n \to f$ in $L^p$ and $g_n \to g$ in $L^{p'}$ with $f_n, g_n \in S(\mathbb{R})$. Then $H f_n \to Hf$ in $L^p$ and $H g_n \to Hg$ in $L^{p'}$ by @thm:hht-riesz. By Hölder's inequality both integrals converge.
:::

::: solution exr:hht-mean-zero
Suppose that $I = \int f \ne 0$. Choose $R$ so large that $f_1 = f 1_{[-R, R]}$ and $f_2 = f - f_1$ satisfy $\lVert f_2 \rVert_1 \le \eta |I|$ with $\eta = \frac{1}{400}$. Then $|\int f_1| \ge \frac{399}{400} |I|$. For $T > 2R$ and almost all $x$ with $T < |x| < 2T$, @lem:hht-away gives
$$ \Big| H f_1(x) - \frac{1}{\pi x} \int f_1 \Big| \le \frac1\pi \int_{-R}^R |f(y)| \frac{|y|}{|x - y| |x|} \, dy \le \frac{2R}{\pi T^2} \lVert f \rVert_1 . $$
So $|H f_1(x)| \ge \frac{|I|}{4 \pi T}$ there for large $T$, since $\frac{399}{800} > \frac14$. By @eq:hht-weak the set where $|H f_2| > \frac{|I|}{8 \pi T}$ has measure at most $72 \pi \eta T < T$. The set $T < |x| < 2T$ has measure $2T$. So $|Hf| \ge \frac{|I|}{8 \pi T}$ on a part of measure at least $T$, and the integral of $|Hf|$ over $T < |x| < 2T$ is at least $\frac{|I|}{8 \pi}$. We add over $T = 2^k$ for all large $k$ and get $\int |Hf| = \infty$, a contradiction.
:::

::: solution exr:hht-square
If $\eta$ and $\xi - \eta$ have the same sign $s$, then $\xi$ has this sign too. The left side is $(-is)^2 = -1$, and the right side is $1 + (-is)(-2is) = -1$. If they have different signs, the left side is $(-i)(i) = 1$, and the sum in the bracket is $0$.

As $f$ and $Hf$ are in $L^2$, @prop:plch-product gives the transforms of the products for every $\xi$. With the identity, for $\xi \ne 0$,
$$ \widehat{(Hf)^2}(\xi) = \int m(\eta) m(\xi - \eta) \hat f(\eta) \hat f(\xi - \eta) \, d\eta = \widehat{f^2}(\xi) + 2 m(\xi) \, \widehat{f \, Hf}(\xi) , $$
because the two terms with $m(\eta)$ and with $m(\xi - \eta)$ are equal by the substitution $\eta \to \xi - \eta$. As $f \, Hf \in L^1 \cap L^2$, the last term is the transform of $2 H(f \, Hf) \in L^2$. So the function $(Hf)^2 - f^2$ in $L^1$ and the function $2 H(f \, Hf)$ in $L^2$ have the same transform as tempered distributions, and they are equal almost everywhere. Now $f^2 \in L^2$, because $f$ is bounded. So $(Hf)^2 \in L^2$.
:::

::: solution exr:hht-dual-norm
Step 3 of the proof of @thm:hht-riesz works for every $p \in (1, \infty)$ once $N_{p'}$ is finite, and gives $N_p \le N_{p'}$. We apply it to $p$ and to $p'$. By part 2 of the theorem the norms on the whole spaces are $N_p$ and $N_{p'}$.
:::

::: solution exr:hht-l1-divergence
$S_N$ is bounded on $L^1(\mathbb{T})$ with some norm $\lambda_N$. Let $F_n$ be the Fejér kernels, so $\lVert F_n \rVert_1 = 1$. For fixed $N$ and $n \to \infty$ the coefficients of $F_n$ with $|k| \le N$ tend to $1$. So $S_N F_n$ tends uniformly to the Dirichlet kernel $D_N$, and $\lambda_N \ge \lVert D_N \rVert_1 \ge \frac{4}{\pi^2} \log(N + 1)$ by @ex:fejr-lebesgue-bounds. If $S_N f$ converged in $L^1$ for every $f$, then the norms $\lambda_N$ would be bounded by @thm:omap-banach-steinhaus.
:::

::: solution exr:hht-characterization
*$T$ is a multiplication.* Let $f$ be in the Schwartz space $\mathcal{S}(\mathbb{R})$, let $\tau_y g = g(\cdot - y)$, and let $h \in L^2$. The map $u \mapsto \langle Tu, h \rangle$ is continuous on $L^2$, so it is the inner product with a function in $L^2$. By Fubini's theorem it goes under the integral $f * g = \int f(y) \, \tau_y g \, dy$, and
$$ \langle T(f * g), h \rangle = \int f(y) \langle T \tau_y g, h \rangle \, dy = \int f(y) \langle \tau_y (Tg), h \rangle \, dy = \langle f * Tg, h \rangle . $$
So $T(f * g) = f * Tg$, with the transform $\hat f \, \widehat{Tg} = m \hat f \hat g$, where $\hat g(\xi) = e^{-\pi \xi^2} > 0$. The bound of $T$ gives $\int (|m|^2 - \lVert T \rVert^2) |\varphi|^2 \hat g^2 \, d\xi \le 0$ for all $\varphi = \hat f \in \mathcal{S}(\mathbb{R})$. We let $\varphi$ tend to the indicator function of a bounded interval. So the integral of $(|m|^2 - \lVert T \rVert^2) \hat g^2$ over each bounded interval is at most $0$, and $|m| \le \lVert T \rVert$ almost everywhere. The functions $f * g$ are dense in $L^2$: if $\int \hat f \hat g \overline{\hat h} = 0$ for all $f$, then $\hat g \hat h = 0$. So $\widehat{Tf} = m \hat f$ for all $f \in L^2$.

*Dilations.* The transforms of $T(f(r \, \cdot))$ and $(Tf)(r \, \cdot)$ are $m(\xi) \frac1r \hat f(\frac\xi r)$ and $\frac1r m(\frac\xi r) \hat f(\frac\xi r)$. So for each $r > 0$ we have $m(\xi) = m(\frac\xi r)$ for almost every $\xi$. By Fubini's theorem there is $\xi_0 > 0$ with $m(\xi_0) = m(\frac{\xi_0}{r})$ for almost every $r > 0$. So $m$ is a constant $c_+$ almost everywhere on $(0, \infty)$, and in the same way a constant $c_-$ on $(-\infty, 0)$. With $a = \frac12 (c_+ + c_-)$ and $b = \frac i2 (c_+ - c_-)$ we get $m = a - i b \operatorname{sgn} \xi$. This is part 1.

*Reflection.* $T$ and the reflection anticommute, so $m(-\xi) = -m(\xi)$. So $c_- = -c_+$ and $a = 0$.
:::

::: solution exr:hht-growth
By @eq:hmx-power and @thm:hht-stein-weiss, and with $\frac{1}{\sinh t} = 2 \sum_{j \ge 0} e^{-(2j + 1) t}$ for $t > 0$,
$$ \lVert H 1_E \rVert_p^p = 2 p |E| \int_0^\infty \frac{\alpha^{p-1}}{\sinh \pi \alpha} \, d\alpha = 4 p |E| \sum_{j \ge 0} \frac{\Gamma(p)}{((2j + 1) \pi)^p} . $$
The sum is at least $1$, and $\Gamma(p + 1) \ge \int_p^\infty t^p e^{-t} \, dt \ge p^p e^{-p}$. So $N_p \ge \frac1\pi (4 \Gamma(p + 1))^{1/p} \ge \frac{p}{e \pi}$. For $p = 2$ the sum is $\frac{\pi^2}{8}$ and the result is $|E|$, as it must be. For $p = 4$ the sum is $\frac{\pi^4}{96}$, and $\frac{4 \cdot 24}{\pi^4} \cdot \frac{\pi^4}{96} = 1$. So $\lVert H 1_E \rVert_4 = \lVert 1_E \rVert_4$ too.
:::

::: solution exr:hht-two-intervals
Here $R(x) = \frac{x (x - 2)}{(x - 1)(x - 3)}$ and $k > 1$. $R = k$ is $q(x) = (k - 1) x^2 - (4k - 2) x + 3k = 0$. We have $q(1) = 1$, $q(2) = -k$ and $q(3) = -3$, and $q(x) \to \infty$. So there is one root in $(1, 2)$ and one in $(3, \infty)$:
$$ r_{1,2} = \frac{2k - 1 \mp \sqrt{k^2 - k + 1}}{k - 1} . $$
$R = -k$ is $(k + 1) x^2 - (4k + 2) x + 3k = 0$. The left side is $3k$, $-1$, $-k$, $3$ at $x = 0, 1, 2, 3$. So the roots are in $(0, 1)$ and $(2, 3)$:
$$ s_{1,2} = \frac{2k + 1 \mp \sqrt{k^2 + k + 1}}{k + 1} . $$
The four intervals are $(s_1, 1)$, $(1, r_1)$, $(s_2, 3)$, $(3, r_2)$. (The points $1$ and $3$ have measure $0$.) Their total length is $r_1 + r_2 - s_1 - s_2 = \frac{4k - 2}{k - 1} - \frac{4k + 2}{k + 1} = \frac{4k}{k^2 - 1} = \frac{2}{\sinh \pi \alpha}$. The set $\{ H 1_E < -\alpha \}$ is the mirror image about $\frac32$. So the measure is $\frac{4}{\sinh \pi \alpha}$, and $|E| = 2$. For $\alpha = \frac12$ the roots are $r = 1.1086, 3.4163$ and $s = 0.9019, 2.7539$.
:::

::: solution exr:hht-cotangent
The kernel is odd, so the integral over $\varepsilon < |y| < \frac12$ is $\int_\varepsilon^{1/2} (f(x - y) - f(x + y)) \cot(\pi y) \, dy$. The difference is at most $2y \sup |f'|$ and $y \cot \pi y \le \frac1\pi$, so the limit is the integral over $(0, \frac12)$.

For $f = e_k$ with $k \ge 1$ it is $-2i e_k(x) \int_0^{1/2} \sin(2 \pi k y) \cot(\pi y) \, dy$. As $\sin(2 \pi k y) \cot(\pi y) = 1 + 2 \sum_{j=1}^{k-1} \cos(2 \pi j y) + \cos(2 \pi k y)$, the last integral is $\frac12$, and the result is $-i e_k(x)$. For $k \le -1$ the result is $i e_k(x)$, and for $k = 0$ it is $0$.

For $f$ in general $\sum |k| |c_k(f)| \le \big( \sum_{k \ne 0} k^{-2} \big)^{1/2} \big( \sum k^4 |c_k(f)|^2 \big)^{1/2} < \infty$, because $f'' \in L^2$. The term for $e_k$ in the integrand is at most $4 \pi |k| |c_k(f)| \, y \cot \pi y \le 4 |k| |c_k(f)|$. So we may exchange the sum and the integral, and we get $\sum_k (-i \operatorname{sgn} k) c_k(f) e_k(x) = \tilde f(x)$.
:::

::: solution exr:hht-rademacher
The $r_j$ are orthonormal on $(0, 1)$: for $i < j$ the function $r_i$ is constant on intervals over which $r_j$ has the integral $0$. So $\sum a_j r_j$ converges in $L^2(0, 1)$ to some $f$. Let $I$ be a dyadic interval of length $2^{-n}$. For $j \le n$ the function $r_j$ is constant on the interior of $I$. For $j > n$ the period $2^{1-j}$ of $r_j$ divides $2^{-n}$, so $\int_I r_j = 0$. Hence for $x$ in the interior of $I$
$$ \sum_{j \le n} a_j r_j(x) = \frac{1}{|I|} \int_I f \, dy . $$
For almost every $x$ the right side tends to $f(x)$ for $n \to \infty$. Indeed, it differs from $f(x)$ by at most $\frac{1}{|I|} \int_{x - |I|}^{x + |I|} |f - f(x)| \, dy$, and this tends to $0$ at each Lebesgue point (@thm:ldiff-lebesgue-differentiation). @thm:hht-rademacher-menshov needs $\sum |a_j|^2 (1 + \log_2 j)^2 < \infty$. For this system the logarithm is not necessary.
:::

::: solution exr:hht-best-constants
Let $1 < p < 2$ and $0 < a < \frac1p$. For $\operatorname{Im} z > 0$ the number $\zeta = \frac{z+1}{z-1}$ has $\operatorname{Im} \zeta < 0$, so $\operatorname{Re}(i \zeta) > 0$ and $G$ is analytic. As $\zeta \to 1$ for $|z| \to \infty$, $|G(z)| \le \frac{C}{|z|}$ for large $|z|$. For real $x \ne \pm 1$ the argument of $i \zeta$ is $\frac\pi2$ if $|x| > 1$ and $-\frac\pi2$ if $|x| < 1$. So the boundary values are $u + iv$ with
$$ u = \cos \tfrac{\pi a}{2} \, (|\zeta|^a - 1) , \qquad v = \sin \tfrac{\pi a}{2} \, (\pm |\zeta|^a - 1) . $$

*$Hu = v$.* Let $t > 0$, let $G_t(x) = G(x + it) = u_t + i v_t$ in $L^2$, and let $\operatorname{Im} w > 0$. The function $\frac{G(z + it)}{z - \overline w}$ is analytic for $\operatorname{Im} z \ge 0$ and at most $C |z|^{-2}$ for large $|z|$. So its integral over $\mathbb{R}$ is $0$. The transform of $\frac{1}{x - \overline w}$ is $-2 \pi i e^{-2 \pi i \overline w \xi} 1_{(0, \infty)}(\xi)$, and Plancherel's theorem gives
$$ \int_0^\infty \hat G_t(-\xi) e^{-2 \pi i \overline w \xi} \, d\xi = 0 \qquad (\operatorname{Im} w > 0) . $$
For $w = s + i$ this is the transform at $s$ of an integrable function, so $\hat G_t = 0$ on $(-\infty, 0)$. As $u_t$ and $v_t$ are real, $\hat u_t = \frac12 \hat G_t$ and $\hat v_t = \frac{1}{2i} \hat G_t = -i \hat u_t$ on $(0, \infty)$, and $H u_t = v_t$. For $0 < t \le 1$ we have $|G_t(x)| \le C (1 + |x - 1|^{-a})$ for $|x| \le 2$ and $|G_t(x)| \le \frac{C}{|x|}$ for $|x| > 2$. This majorant is in $L^p$, because $ap < 1$. So $u_t \to u$ and $v_t \to v$ in $L^p$, and $Hu = v$.

*The ratio.* For $a \to \frac1p$ the norm $\Lambda$ of $|\zeta|^a$ on $(0, 2)$ tends to $\infty$. Outside $(0, 2)$ the norms of $u$ and $v$ stay bounded, and on $(0, 2)$ the number $1$ changes them by at most $2^{1/p}$. So
$$ N_p \ge \frac{\lVert v \rVert_p}{\lVert u \rVert_p} \ge \frac{\Lambda \sin \frac{\pi a}{2} - C}{\Lambda \cos \frac{\pi a}{2} + C} \longrightarrow \tan \frac{\pi}{2p} . $$
For $p > 2$ we have $N_p = N_{p'} \ge \tan \frac{\pi}{2p'} = \cot \frac{\pi}{2p}$, because $\frac{1}{p'} = 1 - \frac1p$.
:::

::: solution exr:hht-kolmogorov-proof
For $z = x + it$ we have $F = P_t * f + i Q_t * f$ with $P_t(x) = \frac{1}{\pi} \frac{t}{x^2 + t^2}$ and $Q_t(x) = \frac1\pi \frac{x}{x^2 + t^2}$. So $\operatorname{Re} F \ge 0$. Let $D = |F + \alpha|^2 = |F|^2 + 2 \alpha \operatorname{Re} F + \alpha^2$. Then $\operatorname{Re} \Phi = 1 - \frac{\alpha (\operatorname{Re} F + \alpha)}{D}$. As $D \ge \alpha (\operatorname{Re} F + \alpha)$, $\operatorname{Re} \Phi \ge 0$. If $|F| \ge \alpha$, then $D \ge 2 \alpha (\operatorname{Re} F + \alpha)$, and $\operatorname{Re} \Phi \ge \frac12$.

*The integral.* Let $I = \lVert f \rVert_1$. As $f$ has compact support, $F(z) = \frac{i I}{\pi z} + O(|z|^{-2})$, and so $\Phi(z) = \frac{i I}{\pi \alpha z} + O(|z|^{-2})$ for $|z| \to \infty$. By Cauchy's theorem the integral of $\Phi$ from $-\rho + it$ to $\rho + it$ is minus the integral over the upper half circle on this segment. For $\rho \to \infty$ it tends to $- \frac{i I}{\pi \alpha} \cdot i \pi = \frac I\alpha$. So $\int \operatorname{Re} \Phi(x + it) \, dx = \frac I\alpha$, and
$$ |\{ x : |F(x + it)| \ge \alpha \}| \le \frac{2I}{\alpha} . $$

*The limit.* The transforms of $P_t * f$ and $Q_t * f$ are $e^{-2 \pi t |\xi|} \hat f$ and $-i \operatorname{sgn} \xi \, e^{-2 \pi t |\xi|} \hat f$. So $F(\cdot + it) \to f + i Hf$ in $L^2$ for $t \to 0$, and almost everywhere for a sequence $t_n \to 0$. If $|Hf(x)| > \alpha$, then $|F(x + i t_n)| > \alpha$ for large $n$. Fatou's lemma gives $|\{ |Hf| > \alpha \}| \le \frac2\alpha \lVert f \rVert_1$.

*Real $f$.* Let $f^+$ and $f^-$ be the positive and the negative part, with norms $\beta, \gamma > 0$. If $|Hf| > \alpha$, then $|H f^+| > \frac{\beta \alpha}{\beta + \gamma}$ or $|H f^-| > \frac{\gamma \alpha}{\beta + \gamma}$. Each set has measure at most $\frac{2 (\beta + \gamma)}{\alpha}$. So the constant is $4$.
:::

::: solution exr:hht-compute
```go file=examples/N13/hilbert/hilbert.go region=maximal
s, p, top := complex128(0), complex128(1), 0.0
for _, v := range c {
    p *= z
    s += v * p
    top = math.Max(top, cmplx.Abs(s))
}
```

The code runs once for each point $e^{2 \pi i x}$ of a grid with $4n$ points, and `top` is the maximum at this point. The norm of $f$ is $1$. The means over $10$ choices are

| $n$ | norm of the maximum | bound $\log_2 n + 1$ |
|---|---|---|
| $16$ | $1.17$ | $5$ |
| $64$ | $1.20$ | $7$ |
| $256$ | $1.22$ | $9$ |

The norms stay near $1.2$, far below the bound. This agrees with the theorem of Hunt for $p = 2$, which gives a bound for $\mathcal{C}$ that does not depend on $n$. If all $a_k$ are equal, the norm is between $1.08$ and $1.09$ for each of these $n$.
:::

::: solution exr:hht-lean
```lean
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Basic.Real.Basic

example (x y z : ℝ) (h1 : x ≠ y) (h2 : y ≠ z) (h3 : z ≠ x) :
    1 / ((x - y) * (y - z)) + 1 / ((y - z) * (z - x)) + 1 / ((z - x) * (x - y)) = 0 := by
  have a := sub_ne_zero.mpr h1
  have b := sub_ne_zero.mpr h2
  have c := sub_ne_zero.mpr h3
  field_simp
  ring
```

The identity says that $\frac{1}{(x - y)(x - z)} = \frac{1}{(x - y)(y - z)} + \frac{1}{(x - z)(z - y)}$. We multiply by $\frac{1}{\pi^2} f(y) f(z)$ and integrate over $y$ and $z$, without attention to convergence. The left side gives $(Hf(x))^2$. Each term on the right gives $H(f \, Hf)(x)$. The term $f^2$ is not visible in this form, because it comes from the points near $y = z = x$. So the identity explains the lemma but does not prove it.

The code was checked with Lean 4.36.0 and Mathlib.
:::
