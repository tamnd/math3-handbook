---
title: Closed curves and equal steps
---

On a closed curve all functions of the parameter $t$ have the period $2\pi$. For such functions the simplest rule is the best one: $N$ equal steps with equal weights,
$$ T_N f = \frac{2\pi}{N} \sum_{j=0}^{N-1} f \Big( \frac{2\pi j}{N} \Big) \approx \int_0^{2\pi} f(t) \, dt . $$ {#eq:nyst-equal}
It is the trapezoid rule, since the two end values are the same. The theory of @sec:nyst-convergence holds without a change for the space of continuous functions with the period $2\pi$. The ends of the interval played no role there.

## One integral

By @prop:num-trapezoid-expansion the trapezoid rule has the leading error $\frac{h^2}{12} \big( f'(b) - f'(a) \big)$. For a periodic function this is 0, and more terms of this kind are 0 too. The Fourier series shows the whole error at once.

::: theorem thm:nyst-periodic (Equal steps for periodic functions) {lean="none: the library has no trapezoid rule for periodic functions"}
Let $f$ be continuous with the period $2\pi$.

1. Let $f$ have $p \ge 2$ continuous derivatives. Then
$$ \Big| T_N f - \int_0^{2\pi} f(t) \, dt \Big| \le \frac{4 \pi \, \zeta(p)}{N^p} \, \max |f^{(p)}| . $$
2. Let $a > 0$. Suppose that $f$ extends to a holomorphic function in the strip $|\operatorname{Im} t| < a$ with $|f| \le M$ there. Then
$$ \Big| T_N f - \int_0^{2\pi} f(t) \, dt \Big| \le \frac{4 \pi M}{e^{aN} - 1} . $$ {#eq:nyst-periodic-bound}
:::

::: proof
Let $c_m = \frac{1}{2\pi} \int_0^{2\pi} f(t) e^{-imt} \, dt$. In both parts we shall see that $\sum |c_m| < \infty$. Then $f(t) = \sum_m c_m e^{imt}$, and we may apply $T_N$ to each term. The sum of the $N$ numbers $e^{2\pi i m j / N}$ is $N$ if $N$ divides $m$, and 0 otherwise. So $T_N e^{imt}$ is $2\pi$ or 0, and
$$ T_N f - \int_0^{2\pi} f(t) \, dt = 2\pi \sum_{l \ne 0} c_{lN} . $$ {#eq:nyst-aliasing}
The term $l = 0$ is the integral.

*Part 1.* With $p$ integrations by parts $|c_m| \le |m|^{-p} \max |f^{(p)}|$ for $m \ne 0$. The right side of @eq:nyst-aliasing is at most $2\pi \cdot 2 \sum_{l \ge 1} (lN)^{-p} \max |f^{(p)}|$.

*Part 2.* The extension also has the period $2\pi$, because $f(t + 2\pi) - f(t)$ is holomorphic in the strip and 0 for real $t$. Let $0 < b < a$ and $m > 0$. We move the path of integration from the real axis to $\operatorname{Im} t = -b$. The two vertical parts of the rectangle cancel, since the integrand is periodic. On the new path $|e^{-imt}| = e^{-mb}$. So $|c_m| \le M e^{-mb}$, and for $m < 0$ the path $\operatorname{Im} t = b$ gives $|c_m| \le M e^{-|m| b}$. This holds for all $b < a$, so $|c_m| \le M e^{-|m| a}$. The right side of @eq:nyst-aliasing is at most $4\pi M \sum_{l \ge 1} e^{-alN}$, and this geometric series is @eq:nyst-periodic-bound.
:::

The formula @eq:nyst-aliasing is the periodic form of @prop:cif-trapezoid-error, where the same aliasing occurs for a circle. The article [@trefethen2014] follows this rule through many parts of analysis, with its history. The bound has the right size, as the next example shows.

::: example ex:nyst-strip (The kernel at one point)
Let $f(t) = \frac{1}{5 - 3 \cos t}$. The denominator is 0 for $\cos t = \frac53$, that is for $e^{it} = 3$ or $e^{it} = \frac13$. So the poles nearest to the real axis are $\pm i \log 3$, and $a$ can be each number below $\log 3$. The geometric series gives
$$ f(t) = \frac14 \sum_{m \in \mathbb{Z}} 3^{-|m|} e^{imt} , \qquad T_N f - \frac\pi2 = \frac\pi2 \cdot \frac{2}{3^N - 1} = \frac{\pi}{3^N - 1} . $$
For $N = 20$ the error is $9.0 \cdot 10^{-10}$. Each new node divides the error by 3. @fig:nyst-strip shows the strip with its poles.
:::

::: figure fig:nyst-strip {fig=n24-nyst-strip width=0.95}
Left: the strip $|\operatorname{Im} t| < \log 3$ of the function $\frac{1}{5 - 3 \cos t}$ over three periods, with its poles. Right: the errors of the equation on the ellipse against $N$, for the density $\varphi$ and for the value of the potential at $(.5, .3)$. The slopes of the dashed lines belong to the widths $\log 3$ and $.370$.
:::

## The equation on a curve

::: corollary cor:nyst-closed-curve (Nyström's method with equal steps) {lean="none: the library has no quadrature rules for integral equations"}
Let $k(t, \tau)$ be continuous with the period $2\pi$ in both variables, and suppose that $\varphi = K\varphi$ has only the solution 0. Let $\varphi = g + K\varphi$ with a continuous periodic $g$, and let $\varphi_N$ be the solution of Nyström's method with $N$ equal steps. The bounds hold for all $N \ge N_0$ with a number $C$ that does not depend on $N$.

1. If $k$ and $g$ have $p \ge 2$ continuous derivatives, then $\lVert \varphi_N - \varphi \rVert \le C N^{-p}$.
2. Let $g$, $k(\cdot, \tau)$ and $k(t, \cdot)$ extend to holomorphic functions in the strip $|\operatorname{Im} t| < a$ for all real $t$, $\tau$, with a common bound, and let $k$ be continuous on the strip times $\mathbb{R}$. Then $\lVert \varphi_N - \varphi \rVert \le C e^{-aN}$.
3. Suppose also that a continuous periodic function $d$ extends to a bounded holomorphic function in the strip $|\operatorname{Im} t| < a'$ with $a' \le a$. Then $\big| T_N(d \varphi_N) - \int_0^{2\pi} d(t) \varphi(t) \, dt \big| \le C e^{-a'N}$.
:::

::: proof
In part 1 we can differentiate $\varphi = g + K\varphi$ under the integral sign, so $\varphi$ has $p$ continuous derivatives. In part 2 the integral $\int_0^{2\pi} k(t, \tau) \varphi(\tau) \, d\tau$ exists for all $t$ in the strip. It is a bounded holomorphic function of $t$ by Morera's theorem (@thm:cif-morera). So $\varphi$ extends to the strip too. In both parts @thm:nyst-periodic bounds the error of the rule for all functions $\tau \mapsto k(t, \tau) \varphi(\tau)$ at once, and @thm:nyst-anselone gives parts 1 and 2. For large $N$ we have used $\frac{1}{e^{aN} - 1} \le 2 e^{-aN}$. In part 3 we write
$$ T_N(d \varphi_N) - \int_0^{2\pi} d \varphi \, dt = T_N \big( d (\varphi_N - \varphi) \big) + \Big( T_N(d \varphi) - \int_0^{2\pi} d \varphi \, dt \Big) . $$
The first term is at most $2\pi \max |d| \, \lVert \varphi_N - \varphi \rVert$, and the second one has the bound of the strip $|\operatorname{Im} t| < a'$.
:::

This proves that @alg:layr-dirichlet for the Dirichlet problem converges, and how fast. Its equation $(K - \frac12) \varphi = f$ is $\varphi = 2K\varphi - 2f$, and it has exactly one solution by @thm:layr-dirichlet. If $\gamma$ has $p + 2$ continuous derivatives, then the kernel has $p$. To see this near the diagonal, divide the numerator and the denominator of the kernel by $(t - \tau)^2$ and write both quotients with Taylor's formula. The denominator is then not 0, since $\gamma' \ne 0$.

::: example ex:nyst-ellipse (The ellipse of Section 5.1)
The kernel @eq:layr-ellipse-kernel of the ellipse with the half axes $A > B$ has a pole where $\cos(t + \tau) = \frac{A^2 + B^2}{A^2 - B^2}$. This means $e^{\pm i(t + \tau)} = \frac{A + B}{A - B}$. So
$$ a = \log \frac{A + B}{A - B} $$
is the width for the kernel. For $A = 2$ and $B = 1$ it is $\log 3$. For a circle the kernel is constant, and there is no limit from it. A flat ellipse with $B \to 0$ has the width $a \approx \frac{2B}{A}$, and it needs $N$ in proportion to $\frac AB$.

The data of @sec:layr-opening are $f = e^{x_1} \cos x_2$ on the curve. This is an entire function of $t$, so it does not make the strip smaller. The density $\varphi$ should have an error of about $C \cdot 3^{-N}$. The table has the largest error at 256 equally spaced parameters. The solution with 64 nodes stands for $\varphi$, and $\max |\varphi| = 11.1$.

| $N$ | 8 | 12 | 16 | 20 | 24 | 28 |
| --- | --- | --- | --- | --- | --- | --- |
| error of $\varphi_N$ | $2.8 \cdot 10^{-2}$ | $3.8 \cdot 10^{-4}$ | $4.7 \cdot 10^{-6}$ | $5.9 \cdot 10^{-8}$ | $7.3 \cdot 10^{-10}$ | $9.1 \cdot 10^{-12}$ |

Four new nodes divide the error by about 80, and $3^4 = 81$.

At an inner point $x = (x_1, x_2)$ the last step integrates $\varphi$ against the kernel $\frac{(x - y) \cdot n(y)}{2\pi |x - y|^2}$. Let $z = x_1 + i x_2$. The denominator is 0 for complex $t$ with $2 \cos t + i \sin t = z$, or with the same equation for $\overline{z}$. With $w = e^{it}$ this is
$$ \tfrac32 w^2 - z w + \tfrac12 = 0 , \qquad a' = \min \big| \log |w| \big| . $$ {#eq:nyst-inner-width}
For the point $(.5, .3)$ the width is $a' = .370$, and for $(1.9, 0)$ it is $.112$. So the density has 11 right digits for $N = 28$, but the potential at $(.5, .3)$ needs $N = 64$ for this. The errors of the table in @sec:layr-opening are $3.8 \cdot 10^{-6}$ for $N = 32$ and $1.6 \cdot 10^{-11}$ for $N = 64$. The numbers $e^{-.370N}$ are $7.2 \cdot 10^{-6}$ and $5.2 \cdot 10^{-11}$. The poles are not on the imaginary axis here, so the error also changes its sign in an irregular way. At $(1.9, 0)$ the errors for $N = 64$ and $N = 128$ give the factor $e^{-.112}$ for each node. Both agree with @eq:nyst-inner-width.
:::

The condition number of the matrix for the ellipse is $3.33$ in the maximum norm for all $N$ from 16 to 64. So the system does not get worse when $N$ grows.

The width is the smaller one of the widths of the kernel and of the data. If $f(x) = \log |x - p|$ with a point $p$ outside the ellipse, then $f$ has a singularity where $\gamma(t) = p$ for a complex $t$, and @eq:nyst-inner-width with $z = p_1 + ip_2$ gives its distance. A point $p$ close to the curve makes the strip narrow, as an inner point does.

In practice nobody computes the width first. A program takes $N$, $2N$, $4N$ and so on until two results agree. If the error is $C e^{-aN}$, then the difference between the results for $N$ and $2N$ is almost the whole error of the first one. The second one has about two times as many right digits. For a curve with corners this test shows slow convergence, and @sec:nyst-logarithm has better nodes for it.

::: check chk:nyst-periodic
1. For which $m$ does the rule with $N = 8$ steps integrate $\cos mt$ exactly?
2. How many nodes give an error below $10^{-12}$ for $f(t) = \frac{1}{5 - 3 \cos t}$?
3. The ellipse has the half axes 10 and 1. Find the width $a$ of the kernel and the factor by which one more node divides the error of the density.
:::
