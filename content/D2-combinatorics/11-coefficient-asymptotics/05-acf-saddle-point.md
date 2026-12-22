---
title: The saddle point method
---

## The coefficient as an integral {#sec:acf-saddle-point-link link=N1}

This section links the chapter to the integrals and the [[power-series|power series]] of N1. The saddle point bound of @sec:acf-saddle-bound is too large by a factor that grows like a power of $n$. An integral finds the missing factor. Let $A(z) = \sum a_k z^k$ have the radius $R > 0$, and let $0 < r < R$. On the circle $z = r e^{i\theta}$,
$$ a_n = \frac{1}{2\pi} \int_{-\pi}^{\pi} \frac{A(r e^{i\theta})}{r^n e^{i n \theta}} \, d\theta . $$ {#eq:acf-cauchy}
To see this, expand $A(r e^{i\theta}) = \sum_k a_k r^k e^{i k \theta}$. The series converges uniformly in $\theta$, since its terms are bounded by $\lvert a_k \rvert r^k$ and $\sum \lvert a_k \rvert r^k$ converges, so it can be integrated term by term. The integral of $e^{i(k - n)\theta}$ over $[-\pi, \pi]$ is $2\pi$ for $k = n$ and 0 otherwise, which leaves $a_n$. In complex analysis @eq:acf-cauchy is Cauchy's formula for the coefficients, the integral of $A(z)/z^{n+1}$ around the circle divided by $2\pi i$.

The formula holds for every $r$, and the choice of $r$ decides whether it is useful. For nonnegative $a_k$ the integrand has the absolute value at most $A(r)/r^n$, which gives @thm:acf-saddle-bound again. At the saddle point $r = r_n$ the integrand has a sharp peak at $\theta = 0$, and the integral is close to the integral of a Gaussian. @fig:acf-saddle-surface shows the absolute value $\lvert e^z / z^{n+1} \rvert$ for $n = 5$. Along the real axis it has a minimum at $z = n + 1 = 6$, and along the circle through this point it has a maximum. So the point is a saddle point of the surface. The integral along the circle crosses the pass at its lowest point, and almost all of its value comes from near the pass. To estimate a coefficient by the integral over the circle through the saddle point is the **saddle point method**.

::: figure fig:acf-saddle-surface {fig=d2-acf-saddle-surface width=0.9}
The surface $\lvert e^z / z^6 \rvert$ over the right half plane near the real axis, cut off at a fixed height. Along the real axis the height has a minimum at $z = 6$, the coloured point, and along the circle $\lvert z \rvert = 6$, drawn on the surface, it has a maximum there. The circle crosses the pass between the two high regions.
:::

## The Gaussian approximation

Let $a_k \ge 0$, and put $f(s) = \log A(e^s)$ for real $s < \log R$. With $r = e^s$, the functions of @sec:acf-saddle-bound are the derivatives
$$ f'(s) = \frac{r A'(r)}{A(r)} = a(r), \qquad f''(s) = r \, a'(r) = b(r) . $$
The integrand of @eq:acf-cauchy is $\exp\bigl(f(s + i\theta) - n(s + i\theta)\bigr)$, and Taylor's formula in $\theta$ gives
$$ f(s + i\theta) - n (s + i \theta) = f(s) - n s + i \bigl( a(r) - n \bigr) \theta - \frac{b(r)}{2} \theta^2 + O(\theta^3) . $$
At the saddle point $a(r) = n$, the linear term is 0, and for small $\theta$ the integrand is close to $\bigl(A(r)/r^n\bigr) e^{-b \theta^2/2}$. The Gaussian integral $\int_{-\infty}^{\infty} e^{-b\theta^2/2} \, d\theta = \sqrt{2\pi / b}$ of N1 then predicts
$$ a_n \approx \frac{A(r_n)}{r_n^n \sqrt{2\pi \, b(r_n)}} . $$ {#eq:acf-saddle-estimate}
Compared with the saddle point bound, the estimate divides by $\sqrt{2 \pi b(r_n)}$. Recall from @eq:acf-saddle-variance that $b(r)$ is a variance. The weights $a_k r^k / A(r)$ form a distribution of $k$ with the mean $n$, and the estimate says that it puts the mass $1/\sqrt{2\pi b}$ on its mean, as a normal distribution with the variance $b$ does. This is the local form of the central limit theorem of P1.

The prediction holds when the peak is narrow and the rest of the circle contributes little. W. K. Hayman found the conditions in 1956 [@hayman1956].

::: theorem thm:acf-saddle-point (Hayman's saddle point theorem) {lean="none: Hayman's theorem, long"}
Let $A(z) = \sum a_k z^k$ have the radius $R$ with $0 < R \le \infty$ and $A(r) > 0$ for $r$ near $R$. Suppose that there is a function $\delta(r)$ with $0 < \delta(r) < \pi$ such that, as $r \to R$:

1. $b(r) \to \infty$;
2. $A(r e^{i\theta}) \sim A(r) \, e^{i \theta a(r) - \theta^2 b(r)/2}$ uniformly for $\lvert \theta \rvert \le \delta(r)$;
3. $A(r e^{i\theta}) \sqrt{b(r)} / A(r) \to 0$ uniformly for $\delta(r) \le \lvert \theta \rvert \le \pi$.

Then @eq:acf-saddle-estimate holds with $\sim$ in place of $\approx$, where $r_n$ solves $a(r_n) = n$.
:::

A function with these properties is called [admissible]{.idx} in the sense of Hayman. We state the theorem without proof, and [@flajolet2009, Section VIII.5] proves it. Hayman also proved that $e^z$ is admissible, that $e^{A(z)}$ is admissible when $A$ is, and that $e^{P(z)}$ is admissible for a real polynomial $P$ when the coefficients of $e^{P(z)}$ are eventually positive. This covers the three examples below. For $e^z$ the conditions are easy to check, and the proof of the general case follows the same lines.

::: corollary cor:acf-stirling (Stirling's formula)
$n! \sim \sqrt{2\pi n} \, (n/e)^n$.
:::

::: proof
For $A(z) = e^z$, $a(r) = b(r) = r$ and $r_n = n$, and @eq:acf-cauchy reads
$$ \frac{1}{n!} = \frac{e^n}{n^n} \cdot \frac{1}{2\pi} \int_{-\pi}^{\pi} e^{n g(\theta)} \, d\theta , \qquad g(\theta) = e^{i\theta} - 1 - i\theta . $$
By Taylor's formula $g(\theta) = -\theta^2/2 + E(\theta)$ with $\lvert E(\theta) \rvert \le \lvert \theta \rvert^3 / 6$, and the real part of $g$ is $\cos\theta - 1 \le -2\theta^2/\pi^2$ for $\lvert \theta \rvert \le \pi$. Split the integral at $\lvert \theta \rvert = \delta = n^{-2/5}$. For $\lvert \theta \rvert \le \delta$, $n \lvert E(\theta) \rvert \le n^{-1/5}/6$, so the integrand is $e^{-n\theta^2/2} \bigl(1 + O(n^{-1/5})\bigr)$. The integral of $e^{-n\theta^2/2}$ over $\lvert \theta \rvert \le \delta$ differs from $\sqrt{2\pi/n}$ by less than $2\sqrt{2\pi/n} \, e^{-n^{1/5}/2}$, by the bound $e^{-x^2/2}$ for the mass of a standard normal beyond $x$, here with $x = \delta \sqrt n = n^{1/10}$. For $\delta \le \lvert \theta \rvert \le \pi$ the integrand is at most $e^{-2 n^{1/5}/\pi^2}$, which is $o(1/\sqrt n)$. So the integral is $\sqrt{2\pi/n} \, (1 + o(1))$, and $1/n! \sim e^n / \bigl(n^n \sqrt{2\pi n}\bigr)$.
:::

::: lean cor:acf-stirling
:::

N1 proves the same formula with Wallis's product (@thm:stirling). Here it is the simplest case of a general method. @fig:acf-gaussian shows the integrand and its Gaussian. The saddle point bound $n! \ge (n/e)^n$ is the formula without its factor $\sqrt{2\pi n}$, and the ratio $n!/\bigl(\sqrt{2\pi n}(n/e)^n\bigr)$ is $1.0168$ for $n = 5$ and $1.0084$ for $n = 10$.

::: figure fig:acf-gaussian {fig=d2-acf-gaussian width=0.9}
The absolute value $e^{n(\cos\theta - 1)}$ of the integrand for $e^z$ on the circle $\lvert z \rvert = n$, divided by its value at $\theta = 0$, for $n = 5$ and $n = 30$, with the Gaussians $e^{-n\theta^2/2}$ dashed. The peak narrows like $1/\sqrt n$, and for $n = 30$ the two curves are hard to tell apart.
:::

::: example ex:acf-bell (The Bell numbers)
For $e^{e^z - 1}$, $a(r) = r e^r$ and $b(r) = r (1 + r) e^r$. With $r_n e^{r_n} = n$,
$$ B_n \sim n! \, \frac{e^{e^{r_n} - 1}}{r_n^n \sqrt{2\pi n (1 + r_n)}} . $$
This is the formula of L. Moser and M. Wyman [@moserwyman1955]. It is $1.0268$ times $B_{10}$, $1.0072$ times $B_{50}$ and $1.0041$ times $B_{100}$. The saddle point $r_n$ is close to $\log n - \log\log n$, and the formula shows that $\log B_n = n \log n - n \log \log n - n + o(n)$.
:::

::: example ex:acf-involutions (Involutions)
The [[involution|involutions]] of $[n]$ have the exponential generating function $e^{z + z^2/2}$ (@eq:lbl-involutions). Here $a(r) = r + r^2$ and $b(r) = r + 2r^2$, and the saddle point solves $r + r^2 = n$. The estimate @eq:acf-saddle-estimate, times $n!$, is $1.0141$ times $t_{10} = 9496$ and $1.0016$ times $t_{100}$. Expanding it in $n$ gives the closed form $t_n \sim (n/e)^{n/2} e^{\sqrt n} / (\sqrt 2 \, e^{1/4})$, in @exr:acf-involutions.
:::

The saddle point is the solution of one equation in one unknown, and Newton's method finds it. The function $s \mapsto \log a(e^s)$ increases with the derivative $b(e^s)/a(e^s)$, and it grows slowly, so Newton's method on the equation $\log a(e^s) = \log n$ in $s = \log r$ converges from a rough start. It reads as follows.

::: algorithm alg:acf-saddle (The saddle point by Newton's method)
1. input: $n$, the functions $\log A$, $a$ and $b$, a start $s_0$
2. $s \gets s_0$
3. repeat until $\lvert \log a(e^s) - \log n \rvert < 10^{-14}$:
4. | $s \gets s - \bigl(\log a(e^s) - \log n\bigr) \, a(e^s) / b(e^s)$
5. $r \gets e^s$
6. return $\log A(r) - n \log r - \tfrac12 \log\bigl(2\pi b(r)\bigr)$, the logarithm of @eq:acf-saddle-estimate
:::

The function `SaddleLog` in `examples/D2/asymptotics` runs it. It works with logarithms, since $r^n$ overflows a `float64` for the Bell numbers beyond $n = 464$:

```go file=examples/D2/asymptotics/saddle.go region=saddle
s, logn := s0, math.Log(float64(n))
for range 200 {
    r = math.Exp(s)
    g := math.Log(f.Mean(r)) - logn
    if math.Abs(g) < 1e-14 {
        break
    }
    s -= g * f.Mean(r) / f.Var(r) // the derivative of log a(e^s) is b/a
}
r = math.Exp(s)
est = f.LogA(r) - float64(n)*s - 0.5*math.Log(2*math.Pi*f.Var(r))
```

::: check chk:acf-saddle-point-link
1. For $A(z) = e^{2z}$, find $r_n$ and $b(r_n)$, and check that @eq:acf-saddle-estimate gives $2^n/n!$ up to Stirling's formula.
2. Find the saddle point estimate of $B_5 = 52$, with $r_5 \approx 1.3267$.
3. Why does @eq:acf-saddle-estimate fail for $A(z) = 1/(1 - z)$? Which condition of @thm:acf-saddle-point fails?
:::
