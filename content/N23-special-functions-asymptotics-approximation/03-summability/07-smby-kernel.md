---
title: Means with a cutoff function
---

## The theorem

Abel's means are $\sum a_n e^{-n \varepsilon}$, with $x = e^{-\varepsilon}$. The Cesàro means are $\sum a_n \max(0, 1 - n \varepsilon)$, with $\varepsilon = \frac{1}{N + 1}$. In both cases we multiply the terms by a function of $n \varepsilon$ that starts with the value 1 and goes to 0. For small $\varepsilon$ the first terms are almost unchanged, and the far terms are cut off. Which functions may we take? They must not oscillate too much.

A function $\varphi \colon [0, \infty) \to \mathbb{R}$ has [[bounded-variation]] on $[0, \infty)$ if there is a number $V$ with $V_0^b(\varphi) \le V$ for all $b > 0$, in the sense of @def:bv-variation. Then $\sum_{n \ge 0} |\varphi(t_n) - \varphi(t_{n+1})| \le V$ for all $0 \le t_0 \le t_1 \le \cdots$

::: theorem thm:smby-cutoff-regular (Means with a cutoff function) {lean="none: Mathlib has no summability methods for divergent series"}
Let $\varphi \colon [0, \infty) \to \mathbb{R}$ have bounded variation. Let $\varphi$ be continuous at 0 with $\varphi(0) = 1$, and let $\varphi(t) \to 0$ as $t \to \infty$. If $\sum a_n$ converges with the sum $s$, then $\sum_{n \ge 0} a_n \varphi(n \varepsilon)$ converges for each $\varepsilon > 0$, and
$$ \lim_{\varepsilon \to 0+} \sum_{n=0}^{\infty} a_n \, \varphi(n \varepsilon) = s . $$ {#eq:smby-cutoff-limit}
:::

::: proof
Let $\varepsilon > 0$. With $a_n = s_n - s_{n-1}$ and $s_{-1} = 0$, summation by parts gives
$$ \sum_{n=0}^{N} a_n \varphi(n \varepsilon) = s_N \, \varphi(N \varepsilon) + \sum_{n=0}^{N-1} s_n \, w_n(\varepsilon) , \qquad w_n(\varepsilon) = \varphi(n \varepsilon) - \varphi((n + 1) \varepsilon) . $$
As $N \to \infty$, the first part tends to 0, because $(s_N)$ is bounded. The sum on the right converges absolutely, because $\sum_n |w_n(\varepsilon)| \le V$. So the series on the left converges, and
$$ \sum_{n=0}^{\infty} a_n \, \varphi(n \varepsilon) = \sum_{n=0}^{\infty} s_n \, w_n(\varepsilon) . $$
Now let $\varepsilon_m \to 0$ be a sequence of positive numbers. We check the conditions of @thm:smby-silverman-toeplitz for the matrix $(w_n(\varepsilon_m))_{m, n}$. The absolute row sums are at most $V$. The row sums telescope to $\varphi(0) - \lim_{t \to \infty} \varphi(t) = 1$. For fixed $n$ both $\varphi(n \varepsilon_m)$ and $\varphi((n + 1) \varepsilon_m)$ tend to $\varphi(0)$, since $\varphi$ is continuous at 0, so $w_n(\varepsilon_m) \to 0$. Hence the matrix is regular, and the limit is $s$ for each sequence $(\varepsilon_m)$.
:::

The convergence of $\sum a_n \varphi(n \varepsilon)$ for $\varepsilon > 0$ need not be absolute. For $\varphi(t) = \frac{1}{\ln(e + t)}$ and $a_n = \frac{(-1)^n}{n + 1}$ the absolute values have a divergent sum, like $\sum \frac{1}{n \ln n}$.

## Four classical functions

@fig:smby-cutoffs shows four functions that satisfy the conditions.

1. *Abel.* $\varphi(t) = e^{-t}$ decreases from 1 to 0, so its variation is 1.
2. *Riesz.* $\varphi(t) = \max(0, 1 - t)^k$ with $k > 0$. This function decreases from 1 to 0 too, so its variation is 1. For $0 < k < 1$ its derivative is not bounded near $t = 1$, but this does not matter. The means $\sum_{n < 1/\varepsilon} (1 - n \varepsilon)^k a_n$ are the Riesz means of order $k$. By a theorem of Marcel Riesz they sum the same series as the method $(C, k)$. We do not prove this, see [@hardy1949].
3. *Lambert.* $\varphi(t) = \frac{t}{e^t - 1}$ with $\varphi(0) = 1$. The derivative has the numerator $e^t - 1 - t e^t$. This is 0 at $t = 0$, and its derivative is $-t e^t < 0$, so $\varphi$ decreases from 1 to 0, and the variation is 1.
4. *Riemann.* $\varphi(t) = \big( \frac{\sin t}{t} \big)^2$ with $\varphi(0) = 1$. It is not monotone. On $[0, 1]$ it has a continuous derivative, so its variation there is finite. For $t \ge 1$ we have
$$ |\varphi'(t)| = \Big| \frac{2 \sin t \cos t}{t^2} - \frac{2 \sin^2 t}{t^3} \Big| \le \frac{4}{t^2} , $$
and the variation on $[1, \infty)$ is at most $\int_1^\infty 4 t^{-2} \, dt = 4$. By @prop:bv-additive the whole variation is finite.

::: figure fig:smby-cutoffs {fig=n23-smby-cutoffs width=0.85}
Four functions $\varphi$ on $[0, 7]$: Abel's $e^{-t}$, the function $\max(0, 1 - t)^k$ of Riesz with $k = \frac12$, Lambert's $\frac{t}{e^t - 1}$ and Riemann's $\big( \frac{\sin t}{t} \big)^2$. All have the value 1 at $t = 0$ and tend to 0.
:::

The third method has its own name. If $\sum_{n \ge 1} a_n \frac{n \varepsilon}{e^{n \varepsilon} - 1}$ converges for each $\varepsilon > 0$ and tends to $s$ as $\varepsilon \to 0+$, then $\sum_{n \ge 1} a_n$ is summable to $s$ by **Lambert summability**. With $x = e^{-\varepsilon}$ the factor is $\varepsilon \frac{n x^n}{1 - x^n}$, so a Lambert series appears:
$$ \sum_{n=1}^{\infty} n a_n \frac{x^n}{1 - x^n} = \sum_{m=1}^{\infty} \Big( \sum_{d | m} d \, a_d \Big) x^m . $$ {#eq:smby-lambert-series}
If the left side converges for each $x \in (0, 1)$, then $n a_n x^n \to 0$ for each such $x$, so the double series converges absolutely. The inner sum is over the divisors of $m$, and this is why the method belongs to number theory. In @exr:smby-lambert it sums $\sum \frac{\mu(n)}{n}$, and Chapter 4 uses it for a proof of the prime number theorem. Riemann's function comes from the second difference quotient of a trigonometric series that is integrated twice.

::: pitfall pit:smby-sinc (One power of sin t/t is not enough)
The function $\varphi(t) = \frac{\sin t}{t}$ does not have bounded variation. On $[m \pi, (m + 1) \pi]$ with $m \ge 1$ it starts and ends with 0, and at the middle $|\varphi| = \frac{1}{(m + 1/2) \pi}$. So the variation is at least $\sum_m \frac{2}{(m + 1/2) \pi} = \infty$.

The theorem is false for this $\varphi$. Take $\varepsilon = \frac\pi2$. Then $\varphi(n \varepsilon)$ is $\frac{2}{\pi n}$ for $n = 4j + 1$, it is $-\frac{2}{\pi n}$ for $n = 4j + 3$, and it is 0 for even $n \ge 2$. Let $a_{4j+1} = \frac{1}{\ln j}$ and $a_{4j+3} = -\frac{1}{\ln j}$ for $j \ge 2$, and let the other terms be 0. Then $\sum a_n$ converges with the sum 0. But $\sum a_n \varphi(n \varepsilon) = \frac2\pi \sum_{j \ge 2} \frac{1}{\ln j} \big( \frac{1}{4j + 1} + \frac{1}{4j + 3} \big) = \infty$.
:::

## An example with a jump

::: example ex:smby-jump (Riesz means of a Fourier series at a jump)
Let $f$ have the period $2\pi$, with $f = 1$ on $(0, 1)$ and $f = 0$ on $(1, 2\pi)$. At the jump $\theta = 0$ its Fourier series is
$$ \frac{1}{2\pi} + \frac1\pi \sum_{n=1}^{\infty} \frac{\sin n}{n} = \frac{1}{2\pi} + \frac1\pi \cdot \frac{\pi - 1}{2} = \frac12 , $$
the mean of the one-sided limits $0$ and $1$. The table has the partial sum up to $n = N$ and the Riesz means with $\varepsilon = \frac1N$.

| $N$ | partial sum | $k = \frac12$ | $k = 1$ | $k = 2$ |
| --- | --- | --- | --- | --- |
| 20 | $0.50057$ | $0.48906$ | $0.48469$ | $0.47091$ |
| 100 | $0.49670$ | $0.49852$ | $0.49710$ | $0.49417$ |
| 1000 | $0.49997$ | $0.49984$ | $0.49971$ | $0.49942$ |

All columns tend to $\frac12$, as @thm:smby-cutoff-regular says. For $k = 1$ and $k = 2$ the errors of the means are close to $0.29 \, \frac kN$. So for a convergent series a mean is often less exact than the partial sum. Its value is that it converges also where the partial sums do not. For each bounded integrable $f$ of period $2\pi$ with one-sided limits at $\theta$, Fejér's theorem gives the limit of the means with $k = 1$ (@thm:fejr-fejer). The partial sums can diverge there, even for a continuous $f$.
:::

::: check chk:smby-kernel
1. Which condition of @thm:smby-cutoff-regular fails for $\varphi(t) = \cos t$? And for $\varphi(t) = 1$ at $t = 0$, $\varphi(t) = 0$ for $t > 0$?
2. Is $\varphi(t) = e^{-t^2}$ allowed? What does the method give for $\sum_{n \ge 0} (-1)^n$ at $\varepsilon = 1$, to three decimals?
3. Write $\sum_{n=0}^{N} \big( 1 - \frac{n}{N + 1} \big) a_n$ as a mean of partial sums.
:::
