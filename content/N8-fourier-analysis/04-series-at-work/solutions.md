---
title: Solutions
---

## Check yourself

::: answer chk:fwrk-examples
1. $\frac{\pi}{3} \cot \frac{\pi}{3} = \frac{\pi}{3\sqrt3} = 0.60460$. A triangle with side $s$ has $L = 3s$ and $A = \frac{\sqrt3}{4} s^2$, so $4\pi A/L^2 = \frac{\pi\sqrt3}{9} = 0.60460$ again.
2. Three of them: $0.41421$, $0.24264$ and $0.07107$.
3. Only $\hat f(\pm 1) = \frac12$ are nonzero, so $u(\theta, t) = e^{-t} \cos\theta$.
:::

::: answer chk:fwrk-wirtinger
1. $\lVert \sin 2\theta \rVert_2^2 = \frac12$ and $f' = 2 \cos 2\theta$ has $\lVert f' \rVert_2^2 = 2$. So $\frac12 \le 2$, and the ratio of the norms is $\frac12$.
2. Its mean is $1$, not $0$. Indeed $\lVert f \rVert_2^2 = 1 + \frac12$ is larger than $\lVert f' \rVert_2^2 = \frac12$.
3. With $\ell = 1$ the constant is $\frac{1}{4\pi^2}$.
:::

::: answer chk:fwrk-isoperimetric
1. Only $c_{-1} = 1$ is nonzero, so $\mathcal{A}(z) = \pi \cdot (-1) \cdot 1 = -\pi$. The curve is the unit circle run clockwise, and the sign records the direction.
2. $z = (1 + \varepsilon) \cos\theta + i (1 - \varepsilon) \sin\theta$, with the semi-axes $1 + \varepsilon$ and $1 - \varepsilon$. @eq:fwrk-area gives $\pi (1 - \varepsilon^2)$, which is $\pi$ times the product of the semi-axes.
3. In the step $n(n - 1) \ge 0$. For $0 < n < 1$ the product would be negative. No integer lies strictly between $0$ and $1$.
:::

::: answer chk:fwrk-weyl
1. The terms take only the ten values $0, 0.1, \dots, 0.9$ modulo $1$. The interval $[0.01, 0.1)$ has length $0.09$ but gets no terms, so the proportion is $0$.
2. Use condition (3) of @thm:fwrk-weyl-criterion. The averages for $x_n + c$ are those for $x_n$ times $e^{2\pi i k c}$, which has absolute value $1$, so they still tend to $0$.
3. $\log_{10} 3 = 0.47712 \le 0.50515 < 0.60206 = \log_{10} 4$, so the digit is $3$. Indeed $2^5 = 32$.
:::

::: answer chk:fwrk-heat
1. Here $\hat f(0) = 2$ and $\hat f(\pm 1) = \pm \frac{1}{2i}$, so $u = 2 + e^{-t} \sin\theta$. It tends to the mean $2$.
2. At an interior maximum of $u$ itself we only learn $u_t \ge 0$ and $u_{\theta\theta} \le 0$. This agrees with $u_t = u_{\theta\theta}$ when both vanish, so there is no contradiction. The term $-\varepsilon t$ makes $v_t - v_{\theta\theta} = -\varepsilon$ strictly negative.
:::

::: answer chk:fwrk-heat-kernel
1. $\hat H_t(n) = e^{-n^2 t}$. By @thm:fser-convolution, $H_s * H_t$ has the coefficients $e^{-n^2 s} e^{-n^2 t} = e^{-n^2 (s + t)}$. Both sides are continuous with the same coefficients, so they are equal by @thm:fser-uniqueness.
2. The proof uses $1 - \cos\theta \ge 1 - \cos\delta$ on the tail, and drops the integral over $|\theta| < \delta$. Both steps need a nonnegative integrand. They also give the tail of $|H_t|$, as @def:fejr-good-kernel asks, only because $|H_t| = H_t$.
3. $\cos 2\theta$ has the coefficients $\frac12$ at $\pm 2$, so $H_t * f = e^{-4t} \cos 2\theta$.
:::

::: answer chk:fwrk-nowhere
1. By @eq:fwrk-vallee-poussin with $N = 2$, $\hat T_2(n) = 1$ for $|n| \le 3$, then $\frac23$, $\frac13$ and $0$ for $|n| = 4, 5, 6$, and $0$ beyond. So $T_2(0) = \sum_n \hat T_2(n) = 7 + 2 = 9$. By @prop:fejr-fejer-formula, $F_N(0) = N + 1$, and $2 F_5(0) - F_2(0) = 12 - 3 = 9$.
2. The frequencies $m$ with $b^n < |m| < 2b^n$. The series of $g$ has no frequency there, since $b^{n+1} \ge 2b^n$. So the factors meet only zero coefficients.
3. The two bounds $C_1 (1 + b) n (ab)^{-n}$ and $2 C_1 n (ab)^{-n}$ grow, and give no contradiction. N3 shows that then the series of the derivatives converges uniformly, and $W$ is differentiable at every point.
:::

## Solutions

::: solution exr:fwrk-ellipse
1. $2 \cos\theta + i \sin\theta = \frac32 e^{i\theta} + \frac12 e^{-i\theta}$, so $c_1 = \frac32$, $c_{-1} = \frac12$, and the other coefficients are $0$. Then $A = \pi (\frac94 - \frac14) = 2\pi$.
2. $\frac{1}{2\pi} \int |z'|^2 = \frac94 + \frac14 = \frac52$. By the Cauchy-Schwarz inequality, $L = \int |z'| \le \sqrt{2\pi} \big( \int |z'|^2 \big)^{1/2} = 2\pi \sqrt{5/2} = 9.93459$. Equality would need a constant speed, but $|z'|^2 = 4 \sin^2\theta + \cos^2\theta$ varies.
3. $4\pi A/L^2 = 8\pi^2/9.68845^2 = 0.84117$, which is below $1$, as @thm:fwrk-isoperimetric says.
:::

::: solution exr:fwrk-third
The numbers $e^{2\pi i k n/3}$ repeat with period $3$ in $n$. If $3$ divides $k$, they are all $1$, and the averages are $1$. Otherwise their sum over a period is $1 + \omega + \omega^2 = 0$ with $\omega = e^{2\pi i k/3} \ne 1$, so the averages for $N = 3, 6, 9, \dots$ are $0$. Condition (3) fails exactly for the nonzero multiples of $3$. The fractional parts are $0$, $\frac13$ and $\frac23$, and the interval $[0.1, 0.3)$ contains none of them.
:::

::: solution exr:fwrk-cos3
Only $\hat f(\pm 3) = \frac12$ are nonzero, so $u = e^{-9t} \cos 3\theta$, with the largest value $e^{-9t}$. It is below $0.01$ for $t > \frac{\log 100}{9} = 0.51169$. For $\cos\theta$ the solution is $e^{-t} \cos\theta$, which needs $t > \log 100 = 4.60517$, nine times longer. Fast waves die fast.
:::

::: solution exr:fwrk-digit-seven
As in the proof of @cor:fwrk-benford, $2^n$ begins with $7$ exactly when the fractional part of $n \log_{10} 2$ lies in $[\log_{10} 7, \log_{10} 8)$. By @thm:fwrk-equidistribution the proportion tends to $\log_{10} \frac87 = 0.05799$. For $n \ge 4$, $2^n$ begins with $12$ exactly when $2^n = y \cdot 10^m$ with $1.2 \le y < 1.3$. This happens when the fractional part lies in $[\log_{10} 1.2, \log_{10} 1.3)$, and the limit is $\log_{10} \frac{13}{12} = 0.03476$.
:::

::: solution exr:fwrk-deltoid
1. $c_1 = 2$ and $c_{-2} = 1$, so $A = \pi (1 \cdot 4 + (-2) \cdot 1) = 2\pi$.
2. $z' = 2i (e^{i\theta} - e^{-2i\theta}) = 2i e^{-i\theta/2} (e^{3i\theta/2} - e^{-3i\theta/2}) = -4 e^{-i\theta/2} \sin \frac{3\theta}{2}$, so $|z'| = 4 |\sin \frac{3\theta}{2}|$. The function $|\sin \frac{3\theta}{2}|$ has period $\frac{2\pi}{3}$, and its integral over a period is $\frac23 \int_0^\pi \sin u \, du = \frac43$. So $L = 4 \cdot 3 \cdot \frac43 = 16$.
3. $4\pi A/L^2 = 8\pi^2/256 = \frac{\pi^2}{32} = 0.30843$. The proof needs the nonzero velocity to make the arc length parametrization $\gamma$ of class $C^1$. At a cusp the unit tangent reverses, so here $\gamma$ is only continuous and piecewise $C^1$. That suffices. The proofs of @prop:fwrk-area and @eq:fwrk-deficit hold for continuous piecewise $C^1$ $z$, with Green's theorem of N2 (@thm:green-general) for the area.
:::

::: solution exr:fwrk-wirtinger-neumann
Put $F(x) = f(|x|)$ on $[-\pi, \pi]$ and extend with period $2\pi$. The two halves agree at $0$, and the values at $\pm\pi$ are both $f(\pi)$. So $F$ is continuous on $\mathbb{T}$ and piecewise $C^1$, with a possible corner at $0$ and at $\pi$. Its mean is $\frac1\pi \int_0^\pi f = 0$. The integrals of $F^2$ and $(F')^2$ over $[-\pi, \pi]$ are twice those of $f^2$ and $(f')^2$ over $[0, \pi]$, and @thm:fwrk-wirtinger gives the inequality. In the case of equality $F = a \cos x + b \sin x$, and $F$ is even, so $b = 0$ and $f = a \cos x$. With zero ends the constant is also $1$, but the extremal function is $\sin x$. On $[0, \pi]$ the functions $\cos nx$ are the eigenfunctions for the conditions $f'(0) = f'(\pi) = 0$, and the mean condition removes $\cos 0x$.
:::

::: solution exr:fwrk-squares
1. Let $x_n = n^2 \alpha$ and $h \ge 1$. Then $x_{n+h} - x_n = 2h\alpha \, n + h^2 \alpha$. The number $2h\alpha$ is irrational, so $2h\alpha \, n$ is uniformly distributed modulo $1$ by @thm:fwrk-equidistribution. By part 2 of @chk:fwrk-weyl, so is its shift by $h^2 \alpha$. Van der Corput's theorem gives the claim.
2. Let $P(d)$ say: for every real polynomial $p$ of degree $d$ with an irrational leading coefficient, $p(n)$ is uniformly distributed modulo $1$. Base case $d = 1$: $p(n) = \alpha n + \beta$, which is uniformly distributed by @thm:fwrk-equidistribution and part 2 of @chk:fwrk-weyl, as in part 1. Step: assume $P(d)$, and let $p$ have degree $d + 1$ and the leading coefficient $\alpha$. For $h \ge 1$, $p(n + h) - p(n)$ is a polynomial in $n$ of degree $d$ with the leading coefficient $(d + 1) h \alpha$, which is irrational. By $P(d)$ these differences are uniformly distributed, and van der Corput's theorem gives $P(d + 1)$.
:::

::: solution exr:fwrk-log
The fractional part of $\log n$ lies in $[0, \frac12)$ exactly when $e^j \le n < e^{j + 1/2}$ for an integer $j \ge 0$. This interval contains $e^{j + 1/2} - e^j + r_j$ integers, with $|r_j| \le 1$.

1. For $N = \lfloor e^M \rfloor$ the intervals with $j = 0, \dots, M - 1$ count, since $N < e^M$. So $c(N) = (\sqrt e - 1) \frac{e^M - 1}{e - 1} + O(M)$, and $N = e^M + O(1)$. Hence $c(N)/N \to \frac{\sqrt e - 1}{e - 1} = \frac{1}{1 + \sqrt e} = 0.37754$.
2. For $N = \lfloor e^{M + 1/2} \rfloor$ the intervals with $j = 0, \dots, M$ count, the last up to an error $O(1)$. So $c(N) = (\sqrt e - 1) \frac{e^{M+1} - 1}{e - 1} + O(M)$, and $c(N)/N \to \frac{(\sqrt e - 1) \sqrt e}{e - 1} = \frac{\sqrt e}{1 + \sqrt e} = 0.62246$. The two limits differ, so $c(N)/N$ has no limit, and in particular not the limit $\frac12$.
:::

::: solution exr:fwrk-energy
1. By @thm:fser-convolution, $u(\cdot, t)$ has the coefficients $e^{-n^2 t} \hat f(n)$. By Parseval's identity, $\lVert u(\cdot, t) - \hat f(0) \rVert_2^2 = \sum_{n \ne 0} e^{-2n^2 t} |\hat f(n)|^2 \le e^{-2t} \sum_{n \ne 0} |\hat f(n)|^2 = e^{-2t} \lVert f - \hat f(0) \rVert_2^2$.
2. $\lVert u(\cdot, t) \rVert_2^2 = \sum_n e^{-2n^2 t} |\hat f(n)|^2$. For $t \ge t_0 > 0$ the derivatives $-2n^2 e^{-2n^2 t} |\hat f(n)|^2$ are bounded by the summable $2n^2 e^{-2n^2 t_0} \lVert f \rVert_2^2$. So the series of the derivatives converges uniformly by @thm:weierstrass-m-test, and @thm:uniform-limit-derivative allows term by term differentiation, and the derivative is $-2 \sum n^2 e^{-2n^2 t} |\hat f(n)|^2 = -2 \lVert u_\theta \rVert_2^2$. Let $v = u - \hat f(0)$. It has mean $0$ and $v_\theta = u_\theta$, and $\lVert v \rVert_2^2 = \lVert u \rVert_2^2 - |\hat f(0)|^2$. Wirtinger's inequality gives $\frac{d}{dt} \lVert v \rVert_2^2 = -2 \lVert v_\theta \rVert_2^2 \le -2 \lVert v \rVert_2^2$. So $e^{2t} \lVert v(\cdot, t) \rVert_2^2$ decreases on $(0, \infty)$. As $s \to 0$, $\lVert v(\cdot, s) \rVert_2^2 = \sum_{n \ne 0} e^{-2n^2 s} |\hat f(n)|^2 \to \lVert f - \hat f(0) \rVert_2^2$ by monotone convergence, which gives part 1.
:::

::: solution exr:fwrk-block
The proof of @thm:fwrk-nowhere shows $T_{b^n - 1} * g = s_n$ for every $n \ge 0$. For $n \ge 1$ the difference is $s_n - s_{n-1} = a^n \cos(b^n \theta)$. In general, convolving term by term, $T_N * g = \sum_k a^k \hat T_N(b^k) \cos(b^k \theta)$. By @eq:fwrk-vallee-poussin, $\hat T_N(b^k)$ is $1$ for $b^k \le N + 1$, is $0$ for $b^k \ge 2N + 2$, and lies strictly between $0$ and $1$ for $N + 1 < b^k < 2N + 2$. If no power of $b$ lies in $(N + 1, 2N + 2)$, then $T_N * g = s_m$ with $b^m \le N + 1 < b^{m+1}$. If $b^k$ lies there, the coefficient of $T_N * g$ at $b^k$ is $\frac12 a^k \hat T_N(b^k)$. It is neither $0$ nor $\frac12 a^k$, so by @thm:fser-uniqueness $T_N * g$ is no partial sum.
:::

::: solution exr:fwrk-discrete-wirtinger
1. Let $\omega = e^{2\pi i/n}$ and $X_m = \sum_{k} x_k \omega^{-km}$ for $m = 0, \dots, n - 1$. The discrete Parseval identity reads $\sum_k |x_k|^2 = \frac1n \sum_m |X_m|^2$, and $X_0 = \sum_k x_k = 0$. The differences $y_k = x_{k+1} - x_k$ have $Y_m = (\omega^m - 1) X_m$, and $|\omega^m - 1|^2 = 4 \sin^2 \frac{\pi m}{n}$. For $1 \le m \le n - 1$ this is at least $4 \sin^2 \frac{\pi}{n}$, so $\sum_k y_k^2 = \frac1n \sum_{m \ge 1} 4 \sin^2 \frac{\pi m}{n} |X_m|^2 \ge 4 \sin^2 \frac{\pi}{n} \sum_k x_k^2$. Equality holds exactly when $X_m = 0$ for $m \ne 1, n - 1$, that is $x_k = a \cos \frac{2\pi k}{n} + b \sin \frac{2\pi k}{n}$.
2. Put $h = \frac{2\pi}{n}$, and subtract the mean $\bar x$ of the $x_k$, which tends to the mean $0$ of $f$. Then $\sum (x_{k+1} - x_k)^2$ is close to $h \int f'^2$, and $4 \sin^2 \frac{\pi}{n} \sum (x_k - \bar x)^2$ is close to $h^2 \cdot \frac1h \int f^2$. Divide by $h$ and let $n \to \infty$: $\int f'^2 \ge \int f^2$, since $4 \sin^2(\pi/n)/h^2 \to 1$.
:::

::: solution exr:fwrk-stability
1. For an integer $n \ge 2$, $n(n - 1) \ge 2 \cdot 1$. For $n \le -1$, $n(n - 1) = |n| (|n| + 1) \ge 2$. By @eq:fwrk-deficit, $\sum_{n \ne 0, 1} |c_n|^2 \le \frac12 \sum_n (n^2 - n) |c_n|^2 = \frac{L^2 - 4\pi A}{8\pi^2}$.
2. $\frac{1}{n(n - 1)} = \frac{1}{n - 1} - \frac1n$, and the sum over $n \ge 2$ telescopes to $1$. For $n = -m \le -1$, $\frac{1}{n(n - 1)} = \frac{1}{m(m + 1)}$, and the sum over $m \ge 1$ is also $1$.
3. By the Cauchy-Schwarz inequality and parts 1 and 2,
$$ \sum_{n \ne 0, 1} |c_n| \le \Big( \sum_{n \ne 0, 1} (n^2 - n) |c_n|^2 \Big)^{1/2} \Big( \sum_{n \ne 0, 1} \frac{1}{n^2 - n} \Big)^{1/2} = \Big( \frac{L^2 - 4\pi A}{4\pi^2} \Big)^{1/2} \sqrt2 . $$
So the coefficients of $z$ are summable, and $z$ is the sum of its series by @thm:fser-absolute-convergence. Hence $|z(\theta) - c_0 - c_1 e^{i\theta}| \le \sum_{n \ne 0, 1} |c_n| \le \frac{1}{2\pi} \sqrt{2 (L^2 - 4\pi A)}$.
:::

::: solution exr:fwrk-two-dimensions
1. The proof of @thm:fwrk-weyl-criterion carries over. Boxes imply continuous functions of period $1$ in each variable, by uniform continuity and step functions on a grid of boxes. Continuous functions imply waves. For waves to continuous functions, the products $K_N(x, y) = F_N(2\pi x) F_N(2\pi y)$ are nonnegative with mean $1$ over $[0, 1)^2$, and their mass outside a neighbourhood of $(0, 0)$ tends to $0$. So $K_N * f \to f$ uniformly, as in the proof of @thm:fejr-good-kernel, and $K_N * f$ is a trigonometric polynomial in two variables. For continuous functions to boxes, squeeze the indicator of $[a, b) \times [c, d)$ between the products $g_-(x) h_-(y)$ and $g_+(x) h_+(y)$ of the one-dimensional functions of the proof, all with values in $[0, 1]$.
2. If $(k, l) \ne (0, 0)$, then $k\alpha + l\beta$ is irrational, since otherwise $1$, $\alpha$, $\beta$ would be dependent. The averages of $e^{2\pi i n (k\alpha + l\beta)}$ are geometric and tend to $0$ by @eq:fwrk-geometric.
3. With $k = 1$ and $l = -1$, $n\sqrt2 - n(\sqrt2 + 1) = -n$ is an integer, so every term is $1$ and the averages are $1$. The points lie on the line $y = x$ modulo $1$.
:::

::: solution exr:fwrk-backward
1. The coefficients $a_n(t)$ of $u(\cdot, t)$ must satisfy $a_n' = n^2 a_n$, since $-u_{\theta\theta}$ has the coefficients $n^2 a_n$. With $a_n(0) = \hat f(n)$ this gives $a_n(t) = e^{n^2 t} \hat f(n)$.
2. $|f_N| \le \frac1N$, so $f_N \to 0$ uniformly. The backward solution is $\frac1N e^{N^2 t} \cos N\theta$, with the largest value $\frac1N e^{N^2}$ at $t = 1$. Small changes of the data cause huge changes of the solution.
3. Let $g = u(\cdot, T)$. By part 1, $\hat g(n) = e^{n^2 T} \hat f(n)$, and $|\hat g(n)| \le \lVert g \rVert_2$ by Bessel's inequality. So $|\hat f(n)| \le \lVert g \rVert_2 e^{-n^2 T}$. Then $\sum |n|^k |\hat f(n)| < \infty$ for every $k$. So $f$, a continuous initial temperature, is the sum of its series by @thm:fser-absolute-convergence, and by @thm:uniform-limit-derivative the series can be differentiated term by term any number of times. For $|\theta|$ the coefficients $-\frac{2}{\pi n^2}$ for odd $n$ are not $O(e^{-n^2 T})$, and indeed $|\theta|$ has no derivative at $0$.
:::

::: solution exr:fwrk-weyl-differencing
1. Expand $\big| \sum_n u_n \big|^2 = \sum_{n, m} u_n \overline{u_m}$. The terms with $n = m$ give $\sum |u_n|^2 \le N$. The terms with $n - m = h \ne 0$ give $\sum_{h=1}^{N-1} 2 \operatorname{Re} \sum_{m=1}^{N-h} u_{m+h} \overline{u_m}$, and each real part is at most the absolute value.
2. $u_{n+h} \overline{u_n} = e^{2\pi i k ((n + h)^2 - n^2) \alpha} = e^{2\pi i k h^2 \alpha} r^n$ with $r = e^{4\pi i k h \alpha}$. The inner sum has at most $N$ terms of absolute value $1$. Since $r \ne 1$ it is at most $\frac{2}{|1 - r|} = \frac{1}{|\sin 2\pi k h \alpha|}$.
3. Let $0 < \delta \le 1$ and $c = \frac1\pi \arcsin \delta$. Then $|\sin 2\pi k h \alpha| < \delta$ exactly when the fractional part of $2kh\alpha$ lies in $[0, c) \cup (1 - c, 1)$, up to the endpoints. By @thm:fwrk-equidistribution for the irrational $2k\alpha$, the proportion of such $h \le N$ tends to $2c$, which tends to $0$ with $\delta$. Bound the bad $h$ by $N$ and the others by $\frac1\delta$. Part 1 gives $\frac{1}{N^2} \big| \sum_{n \le N} u_n \big|^2 \le \frac1N + 2 \cdot \frac{\#\{\text{bad } h\}}{N} + \frac{2}{N\delta}$. The upper limit is at most $4c$ for every $\delta$, so the averages tend to $0$, and @thm:fwrk-weyl-criterion applies.
:::

::: solution exr:fwrk-hurwitz
1. The speed is $\frac{L}{2\pi}$, so $\frac{1}{2\pi} \int (x'^2 + y'^2) = \frac{L^2}{4\pi^2}$. Parseval's identity for real series gives $\frac{1}{2\pi} \int x'^2 = \frac12 \sum n^2 (a_n^2 + b_n^2)$, and the same for $y'$. For the area, $A = \int x y' \, d\theta$ by @prop:area-line-integral. The function $y'$ has the coefficients $n d_n$ of $\cos n\theta$ and $-n c_n$ of $\sin n\theta$, and the polarized identity gives $\frac{1}{2\pi} \int x y' = \frac12 \sum n (a_n d_n - b_n c_n)$.
2. Expand the right side. The squares give $n^2 (a_n^2 + b_n^2) - 2n (a_n d_n - b_n c_n) + c_n^2 + d_n^2$, and the last term adds $(n^2 - 1)(c_n^2 + d_n^2)$. The sum is $n^2 (a_n^2 + b_n^2 + c_n^2 + d_n^2) - 2n (a_n d_n - b_n c_n)$, and part 1 gives $L^2 - 4\pi A$.
3. Equality forces $c_n = d_n = 0$ for $n \ge 2$, then $a_n = b_n = 0$ for $n \ge 2$, and $d_1 = a_1$, $c_1 = -b_1$. Then $x = \frac{a_0}{2} + a_1 \cos\theta + b_1 \sin\theta$ and $y = \frac{c_0}{2} - b_1 \cos\theta + a_1 \sin\theta$, a circle. In @eq:fwrk-deficit the same conditions read $c_n = 0$ for $n \ne 0, 1$. The complex form needs one term per $n$, the real form three squares.
:::

::: solution exr:fwrk-counts-compute
1. The counts are $501$ and $500002$. The integer test of Section 4.4 counts the $n$ for which $\lfloor 2n\sqrt2 \rfloor = \lfloor \sqrt{8n^2} \rfloor$ is even, with an exact integer square root, and gives the same numbers.
2. The discrepancies are $0.0147186$, $0.0016944$, $0.000264698$, $3.17697 \cdot 10^{-5}$ and $3.76123 \cdot 10^{-6}$. The values of $N D_N / \log N$ are $0.3196$, $0.2453$, $0.2874$, $0.2759$ and $0.2722$. They stay bounded: for $\sqrt2$, with the continued fraction $[1; 2, 2, \dots]$, the discrepancy is of order $\log N / N$ [@kuipers1974, Chapter 2].
:::

::: solution exr:fwrk-lean
The lemma of Mathlib gives the coefficient of $f$ with the boundary term $f(b) - f(a)$. The hypothesis $f(b) = f(a)$ removes it, and `field_simp` clears the denominators, using $n \ne 0$ and $\pi \ne 0$.

```lean
import Mathlib.Analysis.Fourier.AddCircle

open Complex Real Set MeasureTheory
open scoped Interval

example {a b : ℝ} (hab : a < b) {f f' : ℝ → ℂ} {n : ℤ} (hn : n ≠ 0)
    (hf : ∀ x, x ∈ [[a, b]] → HasDerivAt f (f' x) x)
    (hf' : IntervalIntegrable f' volume a b) (hper : f b = f a) :
    fourierCoeffOn hab f n = (b - a) / (2 * π * I * n) * fourierCoeffOn hab f' n := by
  have hn' : (n : ℂ) ≠ 0 := Int.cast_ne_zero.mpr hn
  have hpi : (π : ℂ) ≠ 0 := ofReal_ne_zero.mpr pi_ne_zero
  rw [fourierCoeffOn_of_hasDerivAt hab hn hf hf', hper, sub_self, mul_zero, zero_sub]
  field_simp
```

For $b - a = 2\pi$ the factor is $\frac{1}{in}$, which is the rule $\widehat{f'}(n) = in \hat f(n)$ solved for $\hat f(n)$. The code was checked with Lean 4.36.0 and Mathlib.
:::
