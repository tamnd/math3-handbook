---
title: Term by term differentiation and integration
---

Differentiate the geometric series one term at a time:
$$ \frac{d}{dx} \bigl(1 + x + x^2 + x^3 + \cdots\bigr) \overset{?}{=} 1 + 2x + 3x^2 + \cdots . $$
The left side is the derivative of $1/(1 - x)$, which is $1/(1 - x)^2$ by @thm:derivative-rules. The right side is $\sum (n + 1) x^n$, which has the sum $1/(1 - x)^2$ for $|x| < 1$ by @ex:ser-cauchy-geometric. The rule fails for general series of functions (Chapter 14), but for power series it works inside the radius.

We call $\sum_{n=1}^\infty n c_n x^{n-1}$ the derived series of $\sum_{n=0}^\infty c_n x^n$; it is the series of the derivatives of the terms. The integrated series $\sum_{n=0}^\infty c_n x^{n+1}/(n + 1)$ is the series of the antiderivatives of the terms that vanish at 0.

::: lemma lem:ps-derived-radius (The same radius)
A power series, its derived series and its integrated series have the same radius of convergence.
:::

::: proof
For $x \ne 0$ the derived series is $\frac1x \sum n c_n x^n$, and the integrated series is $x \sum c_n x^n/(n + 1)$. So it is enough to compare the radii of $\sum c_n x^n$, $\sum n c_n x^n$ and $\sum c_n x^n/(n + 1)$. By @thm:cauchy-hadamard we compare
$$ \rho = \limsup \sqrt[n]{|c_n|} , \qquad \limsup \sqrt[n]{n} \sqrt[n]{|c_n|} , \qquad \limsup \frac{\sqrt[n]{|c_n|}}{\sqrt[n]{n + 1}} . $$
Here $\sqrt[n]{n} \to 1$ by @prop:seq-nth-root-n, and $\sqrt[n]{n + 1} \to 1$, since $\sqrt[n]{n} \le \sqrt[n]{n + 1} \le \sqrt[n]{2} \sqrt[n]{n}$ and $\sqrt[n]{2} \to 1$ by @prop:seq-root-of-constant.

It remains to prove: if $u_n \ge 0$ and $v_n \to 1$, then $\limsup u_n v_n = \limsup u_n = \rho$. Let $0 < \varepsilon < 1$. From some index on, $(1 - \varepsilon) u_n \le u_n v_n \le (1 + \varepsilon) u_n$, so $(1 - \varepsilon)\rho \le \limsup u_n v_n \le (1 + \varepsilon)\rho$ when $\rho < \infty$, and $\varepsilon$ is arbitrary. When $\rho = \infty$, the left inequality shows that both are $\infty$.
:::

::: lean lem:ps-derived-radius
:::

::: theorem thm:power-series-differentiable (Term by term differentiation)
Let $f(x) = \sum_{n=0}^\infty c_n x^n$ have the radius of convergence $R > 0$. Then $f$ is differentiable on $(-R, R)$, and
$$ f'(x) = \sum_{n=1}^\infty n c_n x^{n-1} \qquad\text{for } |x| < R , $$ {#eq:ps-derivative}
where the derived series has the same radius $R$.
:::

::: proof
Fix $x_0$ with $|x_0| < R$, and pick $r$ with $|x_0| < r < R$. The derivative of the partial sum $s_N(x) = \sum_{n=0}^N c_n x^n$ is the partial sum $s_N'$ of the derived series. This series has the radius $R$ by @lem:ps-derived-radius, so by @thm:ps-uniform the $s_N'$ converge uniformly on $[-r, r]$ to its sum $g$. Also $s_N(0) = c_0$ converges. So @thm:uniform-limit-derivative gives that $f = \lim s_N$ is differentiable on $[-r, r]$ with $f' = g$. Since $x_0$ lies inside $(-r, r)$, this is the derivative of $f$ at $x_0$.
:::

::: lean thm:power-series-differentiable
:::

The derived series is again a power series with the radius $R$, so the theorem applies to it again.

::: corollary cor:ps-smooth (Power series are smooth)
Let $f(x) = \sum c_n x^n$ have the radius $R > 0$. Then $f$ has derivatives of all orders on $(-R, R)$, so it is of the class $C^k$ for every $k$ (@def:class-ck), and
$$ f^{(k)}(x) = \sum_{n=k}^\infty n(n - 1) \cdots (n - k + 1) \, c_n x^{n-k} . $$
In particular $f^{(k)}(0) = k! \, c_k$, that is
$$ c_k = \frac{f^{(k)}(0)}{k!} \qquad\text{for } k = 0, 1, 2, \dots $$ {#eq:ps-coefficient}
:::

::: proof
Induction on $k$ with @thm:power-series-differentiable. Each $f^{(k)}$ is differentiable, so it is continuous. At $x = 0$ only the term with $n = k$ is not zero, and it is $k!\, c_k$.
:::

::: lean cor:ps-smooth
:::

::: corollary cor:ps-uniqueness (Uniqueness of coefficients)
If $\sum a_n x^n$ and $\sum b_n x^n$ converge and have the same sum on an interval $(-\delta, \delta)$ with $\delta > 0$, then $a_n = b_n$ for all $n$.
:::

::: proof
The common sum $f$ has $a_n = f^{(n)}(0)/n! = b_n$ by @eq:ps-coefficient. The derivatives at 0 use only the values of $f$ near 0.
:::

::: lean cor:ps-uniqueness
:::

Uniqueness means that each way to find a power series for a function gives the same coefficients. Integration term by term follows from differentiation.

::: proposition prop:ps-integrate (Term by term integration)
Let $f(x) = \sum c_n x^n$ have the radius $R > 0$. For $|x| < R$,
$$ \int_0^x f(t) \, dt = \sum_{n=0}^\infty \frac{c_n}{n + 1} x^{n+1} . $$
:::

::: proof
Let $F$ be the sum of the integrated series. It has the radius $R$ by @lem:ps-derived-radius, and its derived series is $\sum c_n x^n$, so $F' = f$ on $(-R, R)$ by @thm:power-series-differentiable. The function $f$ is continuous, and @thm:ftc-second gives $\int_0^x f = F(x) - F(0) = F(x)$.
:::

::: lean prop:ps-integrate
:::

@thm:uniform-limit-integral gives a second proof. Integration of the geometric series gives two new series.

::: example ex:ps-log-arctan (Two series by integration)
1. For $|t| < 1$, @prop:ser-geometric gives $\frac{1}{1 + t} = \sum_{n=0}^\infty (-1)^n t^n$. Integrate from 0 to $x$ with @prop:ps-integrate, and shift the index:
$$ L(x) = \int_0^x \frac{dt}{1 + t} = \sum_{n=1}^\infty \frac{(-1)^{n+1}}{n} x^n = x - \frac{x^2}{2} + \frac{x^3}{3} - \cdots \qquad\text{for } |x| < 1 . $$ {#eq:ps-log-series}
Chapter 16 shows that $L(x) = \ln(1 + x)$.
2. In the same way, $\frac{1}{1 + t^2} = \sum (-1)^n t^{2n}$ for $|t| < 1$ gives
$$ A(x) = \int_0^x \frac{dt}{1 + t^2} = \sum_{n=0}^\infty \frac{(-1)^n}{2n + 1} x^{2n+1} = x - \frac{x^3}{3} + \frac{x^5}{5} - \cdots \qquad\text{for } |x| < 1 . $$ {#eq:ps-arctan-series}
Chapter 16 shows that $A(x) = \arctan x$.
:::

@fig:ps-termwise draws the derived series of the geometric series.

::: figure fig:ps-termwise {fig=n1-termwise-derivative width=1}
Term by term differentiation of the geometric series. (a) $f(x) = 1/(1 - x)$ and its partial sums $s_4$ and $s_8$. (b) $f'(x) = 1/(1 - x)^2$ and the derivatives $s_4'$ and $s_8'$, which are the partial sums of the derived series. Both converge on $(-1, 1)$; the derivatives approach more slowly near the ends.
:::

The series @eq:ps-log-series at $x = -\frac12$ gives a fast series for $\ln 2$, since $L(-\tfrac12) = \ln \tfrac12 = -\ln 2$:
$$ \ln 2 = \sum_{n=1}^\infty \frac{1}{n \, 2^n} = \frac12 + \frac18 + \frac{1}{24} + \cdots . $$

::: example ex:ps-ln2 (Ten terms for ln 2)
The tail after $N$ terms is
$$ \sum_{n > N} \frac{1}{n \, 2^n} \le \frac{1}{N + 1} \sum_{n > N} \frac{1}{2^n} = \frac{1}{(N + 1) \, 2^N} . $$
For $N = 10$ the partial sum is $0.693064856\dots$ and the bound is $8.88 \times 10^{-5}$. Since $\ln 2 = 0.693147180\dots$, the error is $8.23 \times 10^{-5}$, close to the bound. Twenty terms give an error below $4.6 \times 10^{-8}$.
:::

::: pitfall pit:ps-termwise-ends
At the end points a series and its derived series can differ. The series $\sum x^n/n^2$ converges on $[-1, 1]$, but its derived series $\sum x^{n-1}/n$ diverges at $x = 1$. Integration can add an end point: $\sum (-1)^n x^n$ diverges at $x = 1$, but @eq:ps-log-series converges there. Also note the index: the derived series starts at $n = 1$.
:::

::: check chk:ps-termwise
1. Differentiate $\sum_{n=0}^\infty x^n$ twice to find a power series for $2/(1 - x)^3$.
2. Find $f^{(5)}(0)$ for $f(x) = \sum_{n=0}^\infty (n + 1)^2 x^n$.
3. Find a power series for $\int_0^x \frac{dt}{1 - t^2}$ on $(-1, 1)$.
:::
