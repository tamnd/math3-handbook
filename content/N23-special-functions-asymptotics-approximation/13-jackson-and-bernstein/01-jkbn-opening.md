---
title: How fast does it go?
---

## The rate of the Bernstein polynomials

N1 proves Weierstrass's theorem with the [[bernstein-polynomial|Bernstein polynomials]]. For $f \in C[0, 1]$ and $n \ge 1$,
$$ B_n f(x) = \sum_{k=0}^n f \Big( \frac kn \Big) \, b_{n,k}(x) , \qquad b_{n,k}(x) = \binom nk x^k (1 - x)^{n-k} . $$
Then $B_n f \to f$ uniformly (@thm:weierstrass-approximation). How large must $n$ be for a given error? As in N1, we test $f(x) = |x - \frac12|$, here with even $n$ (@fig:jkbn-bernstein).

::: figure fig:jkbn-bernstein {fig=n23-jkbn-bernstein width=0.72}
The function $f(x) = |x - \frac12|$ on $[0, 1]$ and its Bernstein polynomials $B_n f$ for $n = 4$ (dotted), $16$ (dashed) and $64$ (solid). All of them touch $f$ at the ends, and the error is largest at $\frac12$. Its values there are $0.1875$, $0.0982$ and $0.0497$.
:::

The largest error is at $x = \frac12$, and there it is $2^{-n-1} \binom{n}{n/2}$ (@exr:jkbn-convex).

| $n$ | $4$ | $16$ | $64$ | $256$ |
| --- | --- | --- | --- | --- |
| $\lVert B_n f - f \rVert$ | $0.1875$ | $0.0981903$ | $0.0496734$ | $0.0249096$ |

To halve the error we must take $n$ four times as large. So the error has the size $n^{-1/2}$. The best polynomials do better: the best one of degree 16 has the error $0.00873$ on $[0, 1]$. This is half of $E_{16}(|x|)$, because $[0, 1]$ has half the length of $[-1, 1]$.

Two theorems explain the table. Let $\omega(f, \delta)$ be the [[modulus-of-continuity]] of $f$, that is, the largest value of $|f(x) - f(y)|$ for $|x - y| \le \delta$ (@def:mcont-modulus).

::: theorem thm:jkbn-popoviciu (Popoviciu) {lean="none: Mathlib has the uniform convergence as bernsteinApproximation_uniform and no rate; the proof comes with the Lean file of the volume"}
Let $f \in C[0, 1]$ and $n \ge 1$. Then $|B_n f(x) - f(x)| \le \frac32 \, \omega \big( f, n^{-1/2} \big)$ for all $x \in [0, 1]$.
:::

::: proof
Let $\delta = n^{-1/2}$ and $x, y \in [0, 1]$. We cut the interval between $x$ and $y$ into $m$ equal parts, where $m$ is the least integer with $m \ge 1$ and $m \delta \ge |y - x|$. Then $m \le 1 + \sqrt n \, |y - x|$, and $f$ changes by at most $\omega(f, \delta)$ on each part. So $|f(y) - f(x)| \le (1 + \sqrt n \, |y - x|) \, \omega(f, \delta)$. We take $y = \frac kn$, multiply by $b_{n,k}(x) \ge 0$ and add. Since $\sum_k b_{n,k}(x) = 1$,
$$ |B_n f(x) - f(x)| \le \Big( 1 + \sqrt n \sum_{k=0}^n \Big| \frac kn - x \Big| \, b_{n,k}(x) \Big) \, \omega(f, \delta) . $$
By the inequality of Cauchy and Schwarz and @lem:fs-bernstein-moments the sum is at most
$$ \Big( \sum_{k=0}^n \Big( \frac kn - x \Big)^2 b_{n,k}(x) \Big)^{1/2} = \Big( \frac{x (1 - x)}{n} \Big)^{1/2} \le \frac{1}{2 \sqrt n} . $$
:::

For $|x - \frac12|$ the theorem gives the bound $\frac32 n^{-1/2}$, and the true error is about $0.4 \, n^{-1/2}$. A smoother function does better, but only up to a limit.

::: theorem thm:jkbn-voronovskaya (Voronovskaya) {lean="none: Mathlib has no asymptotic formula for Bernstein polynomials; the proof comes with the Lean file of the volume"}
Let $f$ be bounded on $[0, 1]$, and suppose that $f''(x)$ exists at a point $x \in [0, 1]$. Then
$$ \lim_{n \to \infty} n \big( B_n f(x) - f(x) \big) = \frac{x (1 - x)}{2} f''(x) . $$
:::

::: proof
Let $X = x(1 - x)$. If $x$ is 0 or 1, then $B_n f(x) = f(x)$, and both sides are 0. Let $0 < x < 1$.

*Moments.* Let $\mu_m = \sum_k (k - nx)^m \, b_{n,k}(x)$. By @lem:fs-bernstein-moments we have $\mu_0 = 1$, $\mu_1 = 0$ and $\mu_2 = nX$. Since $X \, b_{n,k}'(x) = (k - nx) \, b_{n,k}(x)$, a derivative of the sum gives $\mu_{m+1} = X (\mu_m' + n m \, \mu_{m-1})$. So
$$ \mu_3 = nX (1 - 2x) , \qquad \mu_4 = 3 n^2 X^2 + nX (1 - 6X) \le n^2 , $$
because $X \le \frac14$.

*Taylor's formula.* Since $f''(x)$ exists, @thm:taylor-peano gives
$$ f(y) = f(x) + f'(x) (y - x) + \tfrac12 f''(x) (y - x)^2 + r(y) (y - x)^2 , \qquad r(y) \to 0 \ \text{ for } y \to x . $$
We put $r(x) = 0$. The function $r$ is small near $x$. Away from $x$ it is bounded because $f$ is. So $|r| \le R$ on $[0, 1]$ for some $R$. We put $y = \frac kn$, multiply by $b_{n,k}(x)$ and add:
$$ n \big( B_n f(x) - f(x) \big) = \frac X2 f''(x) + n \sum_{k=0}^n r \Big( \frac kn \Big) \Big( \frac kn - x \Big)^2 b_{n,k}(x) . $$

*The last sum.* Let $\varepsilon > 0$, and choose $\delta > 0$ with $|r(y)| \le \varepsilon$ for $|y - x| \le \delta$. The terms with $|\frac kn - x| \le \delta$ give at most $\varepsilon n \cdot \frac{\mu_2}{n^2} \le \varepsilon$. In the other terms $(\frac kn - x)^2 \le \delta^{-2} (\frac kn - x)^4$. So they give at most $n R \, \delta^{-2} \, \frac{\mu_4}{n^4} \le \frac{R}{n \delta^2}$, which tends to 0.
:::

::: example ex:jkbn-voronovskaya (The exponential function at $\frac12$)
For $f(x) = e^x$ we have $B_n f(x) = (1 - x + x e^{1/n})^n$ by the binomial theorem. The numbers $n (B_n f(\frac12) - e^{1/2})$ are $0.207297$ for $n = 10$ and $0.206218$ for $n = 100$. The limit is $\frac18 \sqrt e = 0.206090$.
:::

So the error of $B_n f$ is of the size $\frac1n$ even for a polynomial like $x^2$. No smoothness gives more.

## What we ask

The Bernstein polynomials are one method. We now ask what is possible at all, and we use the numbers $E_n(f)$ of the best approximation.

1. *Direct theorems.* If $f$ has some smoothness, how fast must $E_n(f)$ tend to 0?
2. *Inverse theorems.* If $E_n(f)$ tends to 0 at some rate, how smooth must $f$ be?

For functions of period $2\pi$ and trigonometric polynomials the two answers fit together exactly. The direct theorems have their name from Jackson [@jackson1912], and the inverse theorems from Bernstein. We begin with good measures of smoothness.

::: check chk:jkbn-opening
1. The error of $B_n f$ for $|x - \frac12|$ is $0.0249$ at $n = 256$. About which $n$ gives $0.001$?
2. Voronovskaya's theorem has the factor $x(1 - x)$. What does this say about the error near the ends?
:::
