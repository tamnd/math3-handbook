---
title: Uniform convergence on smaller intervals
---

For the geometric series the error of the partial sum $s_n(x) = 1 + x + \dots + x^n$ is
$$ \frac{1}{1 - x} - s_n(x) = \frac{x^{n+1}}{1 - x} \qquad\text{for } |x| < 1 . $$
On $[-\tfrac12, \tfrac12]$ the error is at most $(\tfrac12)^{n+1}/(1 - \tfrac12) = 2^{-n}$ at every point, so one $n$ serves the whole interval. On $(-1, 1)$ no $n$ serves: as $x \to 1$ the error tends to $\infty$ for each fixed $n$. In the words of Chapter 14, the partial sums converge uniformly on $[-\tfrac12, \tfrac12]$ but not on $(-1, 1)$.

The same holds for every power series: uniform convergence on each closed interval $[-r, r]$ with $r < R$.

::: theorem thm:ps-uniform (Uniform convergence inside the radius)
Let $\sum c_n x^n$ have the radius of convergence $R > 0$ and the sum $f$ on $(-R, R)$, and let $0 < r < R$.

1. The partial sums $s_n(x) = \sum_{k=0}^n c_k x^k$ converge to $f$ uniformly on $[-r, r]$, and
$$ |f(x) - s_n(x)| \le \sum_{k=n+1}^\infty |c_k| r^k \qquad\text{for } |x| \le r . $$ {#eq:ps-tail-bound}
2. The function $f$ is continuous on $(-R, R)$.
:::

::: proof
For part 1, put $M_k = |c_k| r^k$. For $|x| \le r$ we have $|c_k x^k| \le M_k$. The series $\sum M_k$ converges, since $r < R$ and the series converges absolutely at $x = r$ by @prop:ps-radius. The Weierstrass M-test (@thm:weierstrass-m-test) gives uniform convergence on $[-r, r]$. The bound @eq:ps-tail-bound follows from $|f(x) - s_n(x)| = \bigl|\sum_{k > n} c_k x^k\bigr| \le \sum_{k > n} M_k$.

For part 2, let $|x_0| < R$ and pick $r$ with $|x_0| < r < R$. Each $s_n$ is a polynomial, so it is continuous. By part 1 and @thm:uniform-limit-continuous, $f$ is continuous on $[-r, r]$. Since $x_0$ lies inside $(-r, r)$, the function $f$ is continuous at $x_0$ as a function on $(-R, R)$.
:::

::: lean thm:ps-uniform
:::

Continuity holds at one point at a time, so uniform convergence near each point is enough.

::: example ex:ps-uniform-examples (Uniform convergence and its failure)
1. $\sum x^n/n^2$ has $R = 1$, and $|x^n/n^2| \le 1/n^2$ on $[-1, 1]$. The M-test gives uniform convergence on $[-1, 1]$, so the sum is continuous there.
2. $\sum x^n$ has $R = 1$, and it does not converge uniformly on $(-1, 1)$: for each $n$, the error $x^{n+1}/(1 - x)$ is larger than 1 at points near 1.
:::

The bound @eq:ps-tail-bound is a stopping rule: if the tail of $\sum |c_k| r^k$ is below the tolerance, then $s_n$ is within the tolerance of $f$ on all of $[-r, r]$.

::: example ex:ps-exp-terms (How many terms on an interval)
How many terms of $E(x) = \sum_{k=0}^\infty x^k/k!$ give an error at most $10^{-6}$ for all $x \in [-1, 1]$? Chapter 16 shows that $E(x) = e^x$.

Take $r = 1$ in @eq:ps-tail-bound. For $k \ge n + 1$ we have $k! \ge (n + 1)! \, (n + 2)^{k - n - 1}$, so the tail is at most a geometric series:
$$ \sum_{k=n+1}^\infty \frac{1}{k!} \le \frac{1}{(n + 1)!} \Bigl(1 + \frac{1}{n + 2} + \frac{1}{(n + 2)^2} + \cdots\Bigr) = \frac{1}{(n + 1)!} \cdot \frac{n + 2}{n + 1} . $$
For $n = 8$ the bound is $3.06 \times 10^{-6}$, too large, and for $n = 9$ it is $3.03 \times 10^{-7}$. So $s_9$, a polynomial of degree 9, is within $10^{-6}$ of $E$ on all of $[-1, 1]$. The geometric series needs $n = 20$ on $[-\tfrac12, \tfrac12]$, but $n = 152$ on $[-0.9, 0.9]$.
:::

::: pitfall pit:ps-uniform-closed
Uniform convergence on $[-r, r]$ for every $r < R$ is weaker than uniform convergence on $(-R, R)$. It gives continuity, but the terms needed for a tolerance can grow without bound as $r \to R$.
:::

::: check chk:ps-uniform
1. Give a bound for $\bigl|\frac{1}{1 - x} - (1 + x + x^2 + x^3)\bigr|$ on $[-0.2, 0.2]$.
2. Does $\sum x^n/n$ converge uniformly on $[-\tfrac12, \tfrac12]$? On $[-1, 0]$? Use the M-test for the first; for the second, use the bound @eq:ser-alternating-bound of the alternating series test.
3. Why does @thm:ps-uniform not prove that the sum of $\sum x^n/n$ is continuous at $x = -1$?
:::
