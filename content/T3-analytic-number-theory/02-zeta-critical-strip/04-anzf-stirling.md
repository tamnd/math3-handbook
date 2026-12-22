---
title: Stirling's formula in the plane
---

The factor $X(s)$ contains gamma functions, so we must know the size of $\Gamma(z)$ far from the real axis. N1 has Stirling's formula for the numbers $n!$ (@thm:stirling). Does the same expression work for complex $z$? Let
$$ S(z) = \big( z - \tfrac12 \big) \log z - z + \tfrac12 \log 2\pi . $$ {#eq:anzf-stirling-main}
The table shows the distance from $\log \Gamma(z)$ to $S(z)$.

| $z$ | $1$ | $10$ | $1 + 5i$ | $\frac12 + 10i$ | $-3 + 3i$ | $-10 + 10i$ |
|---|---|---|---|---|---|---|
| $\lvert \log\Gamma(z) - S(z) \rvert$ | $0.08106$ | $0.00833$ | $0.01636$ | $0.00833$ | $0.01964$ | $0.00589$ |
| $1/(12 \lvert z \rvert)$ | $0.08333$ | $0.00833$ | $0.01634$ | $0.00832$ | $0.01964$ | $0.00589$ |

The error is close to $\frac{1}{12|z|}$ in all directions of the table, also to the left of the imaginary axis. It cannot stay so on the negative real axis, where $\Gamma$ has poles. So a theorem must keep $z$ away from this ray.

## Which logarithm

The plane without $(-\infty, 0]$ is simply connected, and $\Gamma$ has no zero and no pole there. By @cor:cint-log-simply-connected it has a holomorphic logarithm. We write $\log \Gamma(z)$ for the one that is real for $z > 0$.

::: pitfall pit:anzf-log-gamma (Two logarithms)
$\log\Gamma(z)$ is not the principal value of the logarithm of the number $\Gamma(z)$. The imaginary part of $\log \Gamma(\frac12 + 10i)$ is $13.03$, and the principal value has an imaginary part in $(-\pi, \pi]$. The function $\log \Gamma$ is continuous on the cut plane, and the principal value jumps each time $\Gamma(z)$ crosses the negative real axis.
:::

## The theorem

::: theorem thm:anzf-stirling (Stirling's formula in the plane)
For $z$ in the plane without $(-\infty, 0]$,
$$ \log \Gamma(z) = \big( z - \tfrac12 \big) \log z - z + \tfrac12 \log 2\pi + R(z) , \qquad R(z) = \frac12 \int_0^\infty \frac{\{x\} - \{x\}^2}{(x + z)^2} \, dx . $$ {#eq:anzf-stirling}
Let $0 < \delta \le \pi$. If $z \neq 0$ and $|\arg z| \le \pi - \delta$, then
$$ |R(z)| \le \frac{1}{12 \, |z| \sin^2(\delta/2)} . $$ {#eq:anzf-stirling-bound}
:::

This is **Stirling's formula in the plane**. For $z > 0$ take $\delta = \pi$, and the bound is $\frac{1}{12z}$. For $\operatorname{Re} z > 0$ take $\delta = \frac\pi2$, and it is $\frac{1}{6|z|}$. The bound grows as $\delta \to 0$, so a fixed constant holds only in a fixed sector (@fig:anzf-stirling).

::: figure fig:anzf-stirling {fig=t3-anzf-stirling width=0.95}
Left: the sector $|\arg z| \le \pi - \delta$ for $\delta = \frac\pi6$ and three rays in it. Right: $|z| \cdot |R(z)|$ on the rays with $\arg z = 0$ (solid), $\frac\pi2$ (dashed) and $\frac{5\pi}{6}$ (dotted). All three tend to $\frac1{12}$, the thin line, and the last one starts far above it.
:::

::: proof
The plan is to take the logarithm in Gauss's product and to compute the sum in it by the Euler-Maclaurin formula.

*Step 1: a finite form.* Let $L_n(z) = \log n! + z \log n - \sum_{j = 0}^n \log(z + j)$. By @eq:gz-gauss, $e^{L_n(z)} \to \Gamma(z)$. Use @eq:anzf-euler-maclaurin with $m = 2$ for $f(x) = \log(x + z)$ on $[0, n]$. Since $f'(x) = \frac{1}{x + z}$ and $f''(x) = -\frac{1}{(x + z)^2}$, the terms with $B_2$ and $\tilde B_2$ are
$$ \frac{1}{12} \Big( \frac{1}{n + z} - \frac1z \Big) + \frac12 \int_0^n \frac{\tilde B_2(x)}{(x + z)^2} \, dx = - \frac12 \int_0^n \frac{\frac16 - \tilde B_2(x)}{(x + z)^2} \, dx = - R_n(z) , $$
where $R_n(z) = \frac12 \int_0^n \frac{\{x\} - \{x\}^2}{(x + z)^2} \, dx$. The integral of $f$ is $(n + z) \log(n + z) - n - z \log z$. So
$$ \sum_{j = 0}^n \log(z + j) = \big( n + z + \tfrac12 \big) \log(n + z) - n - \big( z - \tfrac12 \big) \log z - R_n(z) . $$

*Step 2: the limit.* By @thm:stirling, $\log n! = (n + \frac12) \log n - n + \frac12 \log 2\pi + o(1)$. Hence
$$ L_n(z) = \big( z - \tfrac12 \big) \log z + \tfrac12 \log 2\pi + R_n(z) - \big( n + z + \tfrac12 \big) \log\big( 1 + \tfrac zn \big) + o(1) . $$
As $n \to \infty$ the product before $o(1)$ tends to $z$. So $L_n(z)$ tends to $L(z) = S(z) + R(z)$, and $e^{L(z)} = \Gamma(z)$.

*Step 3: the branch.* The integral $R(z)$ converges uniformly on compact subsets of the cut plane, so $L$ is continuous. The difference $L(z) - \log \Gamma(z)$ is continuous and its values are multiples of $2\pi i$. For $z > 0$ both functions are real, so the difference is $0$ there, and then it is $0$ in the whole cut plane.

*Step 4: the bound.* Let $r = |z|$ and $x \ge 0$. Since $\cos(\arg z) \ge -\cos \delta$,
$$ |x + z|^2 \ge x^2 + r^2 - 2xr \cos \delta = (x + r)^2 - 4xr \cos^2 \tfrac\delta2 \ge (x + r)^2 \sin^2 \tfrac\delta2 , $$
where the last step uses $4xr \le (x + r)^2$. So $|R(z)| \sin^2 \frac\delta2 \le \frac12 \int_0^\infty \big( \frac16 - \tilde B_2(x) \big) \frac{dx}{(x + r)^2}$. By Step 3 of the proof of @thm:anzf-zeta-em, with the decreasing convex function $g(x) = (x + r)^{-2}$, the part with $\tilde B_2$ has an integral $\ge 0$. So the right side is at most $\frac{1}{12} \int_0^\infty \frac{dx}{(x + r)^2} = \frac{1}{12r}$.
:::

Differentiate @eq:anzf-stirling under the integral. The bound of Step 4 gives $|R'(z)| \le \frac14 \int_0^\infty \frac{dx}{|x + z|^3} = O_\delta(|z|^{-2})$, so in the same sector, for $|z| \ge 1$,
$$ \frac{\Gamma'}{\Gamma}(z) = \log z - \frac{1}{2z} + O_\delta\Big( \frac{1}{|z|^2} \Big) . $$ {#eq:anzf-digamma}

::: remark rem:anzf-stirling-series (More terms)
The same proof with $m = 2K + 2$ in place of $2$ gives the terms $\sum_{k = 1}^K \frac{B_{2k}}{2k (2k - 1) z^{2k - 1}}$ after $S(z)$. The error is then at most $\frac{|B_{2K + 2}|}{(2K + 2)(2K + 1) |z|^{2K + 1}} \sin^{-2K - 2} \frac\delta2$. The programs of this chapter use $K = 10$ after a shift of $z$ to $\operatorname{Re} z \ge 12$.
:::

## The size on vertical lines

::: corollary cor:anzf-gamma-size (Size of the gamma function)
Let $a < b$. For $a \le \sigma \le b$ and $|t| \ge 1$,
$$ |\Gamma(\sigma + it)| = \sqrt{2\pi} \, |t|^{\sigma - 1/2} \, e^{-\pi|t|/2} \Big( 1 + O\Big( \frac{1}{|t|} \Big) \Big) , $$ {#eq:anzf-gamma-size}
with a constant that depends only on $a$ and $b$.
:::

::: proof
Since $\Gamma(\bar z) = \overline{\Gamma(z)}$, let $t \ge 1$. All $z = \sigma + it$ of the statement are in one sector $|\arg z| \le \pi - \delta$, where $\delta$ depends on $a$. So $R(z) = O(\frac1t)$. The real part of $S(z)$ is
$$ \big( \sigma - \tfrac12 \big) \log |z| - t \arg z - \sigma + \tfrac12 \log 2\pi . $$
Here $\log|z| = \log t + O(\frac{1}{t^2})$, and $\arg z = \frac\pi2 - \arctan\frac\sigma t = \frac\pi2 - \frac\sigma t + O(\frac{1}{t^3})$. So $-t \arg z - \sigma = -\frac{\pi t}{2} + O(\frac{1}{t^2})$. Take the exponential.
:::

::: example ex:anzf-gamma-ten (A value of the gamma function)
At $z = \frac12 + 10i$ the formula gives $\sqrt{2\pi} \, e^{-5\pi} = 3.7775 \cdot 10^{-7}$. By @exr:gz-gamma-critical the exact value is $\sqrt{\pi/\cosh 10\pi}$, which has the same digits. On other lines the error is visible. At $\sigma = 2$ the quotient of $|\Gamma(2 + it)|$ and the main term is $1.0198$ for $t = 5$ and $1.0002$ for $t = 50$.
:::

::: proposition prop:anzf-factor-size (Size of the factor)
Let $a < b$. For $a \le \sigma \le b$ and $|t| \ge 1$,
$$ |X(\sigma + it)| = \Big( \frac{|t|}{2\pi} \Big)^{1/2 - \sigma} \Big( 1 + O\Big( \frac{1}{|t|} \Big) \Big) , $$ {#eq:anzf-factor-size}
with a constant that depends only on $a$ and $b$. On the critical line $|X(\frac12 + it)| = 1$.
:::

::: proof
Let $|t| \ge 2$ and use @eq:anzf-factor-symmetric. By @eq:anzf-gamma-size at $\frac{1 - s}{2}$ and $\frac s2$, whose imaginary parts have the size $\frac{|t|}{2}$, the constants and the exponentials cancel. What is left is $\pi^{\sigma - 1/2} \big( \frac{|t|}{2} \big)^{\frac{1 - \sigma}{2} - \frac\sigma2} = \big( \frac{|t|}{2\pi} \big)^{1/2 - \sigma}$, times $1 + O(\frac{1}{|t|})$. For $1 \le |t| \le 2$ both sides are continuous and positive on a compact set, so their quotient is bounded. The last sentence is @exr:anzf-factor-line.
:::

This explains the third column of the first table: $|\zeta(-1 + it)|$ is $(\frac{t}{2\pi})^{3/2}$ times a number between $0.65$ and $1.65$, up to the factor $1 + O(\frac1t)$. @fig:anzf-factor shows the factor on three lines.

::: figure fig:anzf-factor {fig=t3-anzf-factor width=0.8}
$|X(\sigma + it)|$ for $1 \le t \le 100$ on the lines $\sigma = -\frac12$ (solid), $\sigma = \frac12$ (dashed, equal to $1$) and $\sigma = \frac32$ (dotted), with logarithmic scales. The slopes are $1$, $0$ and $-1$.
:::

::: check chk:anzf-stirling
1. What is the size of $\Gamma(3 + 100i)$, and how many zeros follow the decimal point?
2. Why does @eq:anzf-stirling-bound say nothing at $z = -2.5$?
3. On which vertical lines does $|X(s)|$ tend to $0$ as $t \to \infty$?
:::
