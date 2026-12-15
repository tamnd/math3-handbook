---
title: Solutions
---

## Check yourself

::: answer chk:ps-radius
1. The ratio of the coefficients is $\frac{(n + 1)^2}{3 n^2} \to \tfrac13$, so $R = 3$ by @prop:ps-ratio-radius.
2. $R = 2$. At $x = 4$ the series $\sum \frac1n$ diverges, and at $x = 0$ the series $\sum \frac{(-1)^n}{n}$ converges, so the interval is $[0, 4)$.
3. No, by @lem:ps-domination.
:::

::: answer chk:ps-uniform
1. $\bigl|\frac{x^4}{1 - x}\bigr| \le \frac{0.2^4}{0.8} = 0.002$.
2. On $[-\tfrac12, \tfrac12]$, $|x^n/n| \le 2^{-n}$, and the M-test (@thm:weierstrass-m-test) gives uniform convergence. On $[-1, 0]$ the terms alternate and decrease in size, so by @eq:ser-alternating-bound the tail after $n$ terms is at most $1/(n + 1)$, and the convergence is uniform.
3. It gives uniform convergence on $[-r, r]$ only for $r < 1$, and no such interval contains $-1$. Part 2 with @thm:uniform-limit-continuous gives the continuity.
:::

::: answer chk:ps-termwise
1. $\frac{2}{(1 - x)^3} = \sum_{n=0}^\infty (n + 2)(n + 1) x^n$ for $|x| < 1$.
2. By @eq:ps-coefficient, $f^{(5)}(0) = 5! \, c_5 = 120 \cdot 36 = 4320$.
3. $\frac{1}{1 - t^2} = \sum t^{2n}$ for $|t| < 1$, and @prop:ps-integrate gives $\sum_{n=0}^\infty \frac{x^{2n+1}}{2n + 1}$.
:::

::: answer chk:ps-taylor-series
1. $\frac{1}{2 - x} = \sum_{n=0}^\infty \frac{x^n}{2^{n+1}}$ with the radius 2, by @cor:ps-uniqueness.
2. The derivatives at 1 are $1, 3, 6, 6$, so $x^3 = 1 + 3(x - 1) + 3(x - 1)^2 + (x - 1)^3$.
3. $f = 0$, by @thm:taylor-series-converges with $M = 1$ and $K = 2$.
:::

::: answer chk:ps-binomial
1. $(1 + x)^{1/3} = 1 + \frac{x}{3} - \frac{x^2}{9} + \frac{5 x^3}{81} - \cdots$.
2. $(1 + u)^{-1/2} = 1 - \frac{u}{2} + \frac{3 u^2}{8} - \cdots$. With $u = -x^2$ this gives $1 + \frac{x^2}{2} + \frac{3 x^4}{8} + \cdots$ for $|x| < 1$.
3. The point 9 is outside the radius 1. Write $\sqrt{10} = 3 \sqrt{1 + 1/9}$ and use the series at $x = \frac19$.
:::

::: answer chk:ps-abel
1. $\sum 1$ diverges, and $\frac{1}{1 - x} \to \infty$.
2. The limit is $\frac12$, and $\sum (-1)^n$ diverges.
3. The loop runs while $2k + 1 \le 110/\log_{10} 5 \approx 157.4$, so $K_5 = 79$ terms.
:::

::: answer chk:ps-product
1. The coefficient of $x^n$ is the number of even $k \le n$, which is $1, 1, 2, 2$ for $n = 0, 1, 2, 3$.
2. $e_n = e_{n-1} - e_{n-2}$ gives $1, 1, 0, -1$.
3. The radius is at least 2 by @prop:ps-product. It can be larger: $\frac{1 - x/3}{1 - x/2}$ and $\frac{1 - x/2}{1 - x/3}$ have the radii 2 and 3, and their product is 1.
:::

## Exercises

::: solution exr:ps-radii
1. The ratio of the coefficients is $\frac{n}{3(n + 1)} \to \frac13$, so $R = 3$.
2. $\frac{c_{n+1}}{c_n} = \frac{n^n}{(n + 1)^n} = \frac{1}{(1 + 1/n)^n} \to \frac1e$, so $R = e$.
3. The series is the geometric series $\sum (x^3/8)^n$. It converges exactly when $|x^3| < 8$, that is $|x| < 2$, so $R = 2$.
4. For $x \ne 0$ the ratio of the absolute values of two terms is $\frac{x^2}{(2n + 2)(2n + 3)} \to 0$, so @thm:ratio-test gives $R = \infty$.
:::

::: solution exr:ps-interval-ends
1. $R = 1$ with the centre $-1$. At $x = 0$ the series $\sum 1/\sqrt n$ diverges by @prop:p-series, and at $x = -2$ the series $\sum (-1)^n/\sqrt n$ converges by @thm:alternating-series-test. The interval is $[-2, 0)$.
2. $R = 1$, and at $x = \pm 1$ the terms $n (\pm 1)^n$ do not tend to 0. The interval is $(-1, 1)$.
3. $R = 4$, and at $x = \pm 4$ the series is $\sum (\pm 1)^n/n^2$, which converges absolutely. The interval is $[-4, 4]$.
:::

::: solution exr:ps-coefficients
1. $f(x) = \sum (-1)^n x^{2n}$ for $|x| < 1$. The coefficient of $x^3$ is 0, so $f'''(0) = 0$. The coefficient of $x^{10}$ is $(-1)^5 = -1$, so $f^{(10)}(0) = -10! = -3628800$.
2. $g(x) = \sum_{n \ge 2} x^n$ for $|x| < 1$. The coefficient of $x^5$ is 1, so $g^{(5)}(0) = 5! = 120$.
:::

::: solution exr:ps-differentiate-geometric
1. By @thm:power-series-differentiable, $\sum_{n \ge 1} n x^{n-1} = \frac{1}{(1 - x)^2}$. Multiply by $x$, and put $x = \frac12$.
2. Differentiate $\sum n x^n = \frac{x}{(1 - x)^2}$:
$$ \sum_{n \ge 1} n^2 x^{n-1} = \frac{(1 - x)^2 + 2x(1 - x)}{(1 - x)^4} = \frac{1 + x}{(1 - x)^3} . $$
Multiply by $x$. At $x = \frac12$ the sum is $\frac{(1/2)(3/2)}{1/8} = 6$.
:::

::: solution exr:ps-artanh
1. $L(-x) = -\sum \frac{x^n}{n}$, so $L(x) - L(-x) = \sum \frac{(-1)^{n+1} + 1}{n} x^n$, whose coefficient is $\frac2n$ for odd $n$ and 0 for even $n$.
2. $L(\frac13) - L(-\frac13) = \ln \frac43 - \ln \frac23 = \ln 2$.
3. Each term is at most $\frac19$ of the term before, so the tail is at most the first omitted term times $1 + \frac19 + \frac{1}{81} + \dots = \frac98$. The bound is $1.02 \times 10^{-10}$ for $N = 9$ and $1.02 \times 10^{-11}$ for $N = 10$, so 10 terms suffice. Their sum is $0.6931471805498\ldots$, with the error $1.01 \times 10^{-11}$. The 20 terms of @ex:ps-ln2 give only $4.6 \times 10^{-8}$, because that series has the ratio $\frac12$.
:::

::: solution exr:ps-ratio-not-enough
1. For even $n$, $\frac{c_{n+1}}{c_n} = \frac{1}{3^n} \to 0$. For odd $n$, $\frac{c_{n+1}}{c_n} = 3^{n+1} \to \infty$. So the ratios have no limit.
2. $\sqrt[n]{c_n}$ is 3 for even $n$ and 1 for odd $n$, so $R = \frac13$.
3. At $x = \pm \frac13$ the terms with an even $n$ are 1, so the series diverges at both end points.
:::

::: solution exr:ps-cube-root
1. $\bigl(\frac54\bigr)^3 \cdot \frac{128}{125} = \frac{125}{64} \cdot \frac{128}{125} = 2$.
2. The coefficients are $1, \frac13, -\frac19, \frac{5}{81}, -\frac{10}{243}$, and the next two are $\frac{22}{729}$ and $-\frac{154}{6561}$. Since $\binom{1/3}{n+1} = \binom{1/3}{n} \cdot \frac{1/3 - n}{n + 1}$, and the factor is negative with absolute value less than 1 for $n \ge 1$, the terms alternate and decrease. By @thm:alternating-series-test the error is at most the first omitted term.
3. Let $S_n$ be the sum of the terms up to $x^n$. The error of $\frac54 S_n$ is at most $\frac54 \bigl|\binom{1/3}{n+1}\bigr| x^{n+1}$. This is $3.0 \times 10^{-10}$ for $n = 4$ and $5.6 \times 10^{-12}$ for $n = 5$. So six terms suffice, and
$$ \frac54 S_5 = \frac{23069843443}{18310546875} = 1.2599210499003\ldots , $$
with the true error $5.5 \times 10^{-12}$.
:::

::: solution exr:ps-ode
1. By @thm:power-series-differentiable and @cor:ps-uniqueness, $y' = y$ means $(n + 1) c_{n+1} = c_n$. With $c_0 = 1$ this gives $c_n = \frac{1}{n!}$, with $R = \infty$, and this series is a solution.
2. $y'' = -y$ means $c_{n+2} = -\frac{c_n}{(n + 2)(n + 1)}$. This gives $c_{2k+1} = \frac{(-1)^k}{(2k + 1)!}$ and $c_{2k} = 0$ in the first case, and $c_{2k} = \frac{(-1)^k}{(2k)!}$ and $c_{2k+1} = 0$ in the second, both with $R = \infty$.
:::

::: solution exr:ps-machin
1. The function returns $(K_5, K_{239}, E) = (14, 4, 260)$ for $n = 10$, $(79, 23, 1376)$ for $n = 100$ and $(722, 212, 12420)$ for $n = 1000$. The loop stops when $t = \lfloor S/m^{2k+1} \rfloor = 0$, that is at the least $k$ with $m^{2k+1} > S$, so $2K_m + 1 \approx (n + g)/\log_{10} m$. For $n = 1000$ and $g = 10$ this predicts $1010/1.398 \approx 722.5$ and $1010/4.757 \approx 212.3$.
2. $E = 16(K_5 + 1) + 4(K_{239} + 1)$ grows like $12(n + g)$, about $1.2 \times 10^7$ for $n = 10^6$, so $E/10^g \approx 10^{-3}$. Step 9 fails only if the $g$ digits after digit $n$ are within $E$ of a multiple of $10^g$, which is rare. Then `Pi` returns `ErrUndecided`, and a larger $g$ decides.
3. The terms $b_k = \frac{1}{2k + 1}$ are convex, so the tails $R_K = b_K - b_{K+1} + \cdots$ decrease, and $R_K + R_{K+1} = b_K$ gives $R_K \ge \frac{b_K}{2}$. The error of $K$ terms is at least $\frac{2}{2K + 1}$, so 1000 digits need $K > 10^{1000}$.
:::

::: solution exr:ps-fibonacci
1. $\frac{F_{n+2}}{F_{n+1}} \to \varphi$, so $R = \frac{1}{\varphi}$ by @prop:ps-ratio-radius.
2. The zeros of $1 - x - x^2$ are $\frac{-1 \pm \sqrt 5}{2}$, that is $0.618\ldots$ and $-1.618\ldots$, and $\frac{\sqrt 5 - 1}{2} = \frac{2}{1 + \sqrt 5} = \frac{1}{\varphi}$. By @ex:ps-fibonacci the sum is $\frac{1}{1 - x - x^2}$ for $|x| < \frac{1}{\varphi}$. If the series converged at $\frac{1}{\varphi}$ with the sum $s$, then, as the terms are positive, $\frac{1}{1 - x - x^2} \le s$ for $0 < x < \frac{1}{\varphi}$. But $1 - x - x^2 \to 0^+$ as $x \to \frac{1}{\varphi}$.
:::

::: hint exr:ps-binomial-end
1. Use $\binom{1/2}{n+1} = \binom{1/2}{n} \frac{1/2 - n}{n + 1}$ and $\bigl|\binom{1/2}{n}\bigr| \le \frac{1}{2n}$, then @thm:alternating-series-test and @thm:abel. 2. For $0 < y < 1$, $\sum_{n=1}^N \bigl|\binom{1/2}{n}\bigr| y^n \le 1 - \sqrt{1 - y} \le 1$, so the partial sums at $x = -1$ decrease and stay at least 0. Then use @thm:abel.
:::

::: hint exr:ps-log2-direct
$\frac{1}{1 + t} = \sum_{k=0}^{n-1} (-t)^k + \frac{(-t)^n}{1 + t}$. Integration over $[0, 1]$ gives $\ln 2 = \sum_{k=0}^{n-1} \frac{(-1)^k}{k + 1} + (-1)^n \int_0^1 \frac{t^n}{1 + t} \, dt$, and $0 \le \int_0^1 \frac{t^n}{1 + t} \, dt \le \int_0^1 t^n \, dt = \frac{1}{n + 1}$.
:::

::: hint exr:ps-recenter
Expand $(a + h)^n$ by the binomial theorem. The double series of absolute values sums to $\sum |c_n| (|a| + |h|)^n < \infty$, so it can be summed in either order [@knopp1990]. Then apply @cor:ps-smooth to $h \mapsto f(a + h)$.
:::

::: hint exr:ps-harmonic-product
1. Compare with $\sum x^n$ and $\sum n x^n$. 2. The sum is $\frac{\ln 2}{1/2} = 2 \ln 2 \approx 1.3863$. 3. With $H_0 = 0$, the coefficients of $(1 - x) \sum H_n x^n$ are $H_n - H_{n-1} = \frac1n$. So $(1 - x) \sum H_n x^n = \sum_{n \ge 1} \frac{x^n}{n}$, whose derivative is $\frac{1}{1 - x}$. Compare with the derivative of $-\ln(1 - x)$ and use @prop:zero-derivative-constant.
:::

::: hint exr:ps-tauber
Let $s_N = \sum_{n \le N} c_n$. Then $s_N - f(x) = \sum_{n \le N} c_n (1 - x^n) - \sum_{n > N} c_n x^n$. Use $1 - x^n \le n(1 - x)$ for the first sum and $|c_n| \le \varepsilon/n$ for large $n$ in the second, and put $x = 1 - \frac1N$. The mean $\frac1N \sum_{n \le N} n |c_n|$ tends to 0 because $n c_n \to 0$. For the second part let $c_n = \frac1n$ when $n$ is a square and $c_n = 0$ otherwise.
:::
