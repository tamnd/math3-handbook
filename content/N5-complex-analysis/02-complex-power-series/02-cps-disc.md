---
title: The disc of convergence
---

A [[power-series]] with centre $c \in \mathbb{C}$ is a series
$$ \sum_{n=0}^{\infty} a_n (z - c)^n = a_0 + a_1 (z - c) + a_2 (z - c)^2 + \cdots $$ {#eq:cps-power-series}
with complex coefficients $a_n$ and a complex variable $z$. N1 found the set where a real power series converges: an interval about the centre, with a length given by the formula of Cauchy and Hadamard (@thm:cauchy-hadamard). In the plane the interval becomes a disc, and the proof is the same.

## The theorem of Cauchy and Hadamard

Recall that $\limsup x_n$ of a sequence $x_n \ge 0$ is the largest limit of a subsequence. If $\rho = \limsup x_n$ is finite, then for each $q > \rho$ we have $x_n < q$ for all large $n$, and for each $q < \rho$ we have $x_n > q$ for infinitely many $n$ (@prop:limsup-characterization).

::: theorem thm:cps-cauchy-hadamard (Cauchy-Hadamard formula)
Let $\rho = \limsup_{n \to \infty} |a_n|^{1/n}$, and let $R = 1/\rho$, with $1/0 = \infty$ and $1/\infty = 0$.

1. If $|z - c| < R$, the series @eq:cps-power-series converges absolutely.
2. If $|z - c| > R$, the terms of the series do not tend to $0$, and the series diverges.
3. For each $r$ with $0 \le r < R$ the series converges uniformly on the closed disc $|z - c| \le r$.
:::

::: proof
Take $c = 0$. Let $0 \le r < R$, and choose $s$ with $r < s < R$. Then $1/s > \rho$, so $|a_n|^{1/n} < 1/s$ for all $n \ge N$, that is $|a_n| < s^{-n}$. For $|z| \le r$ and $n \ge N$ this gives
$$ |a_n z^n| \le \left( \frac{r}{s} \right)^n , $$
and $\sum (r/s)^n$ is a convergent geometric series. The M-test (@prop:cps-m-test), applied to the terms with $n \ge N$, gives absolute convergence at each point and uniform convergence on $|z| \le r$. Each $z$ with $|z| < R$ lies in such a disc, so parts 1 and 3 follow.

Let $|z| > R$. Then $1/|z| < \rho$, so $|a_n|^{1/n} > 1/|z|$ for infinitely many $n$. For these $n$ we have $|a_n z^n| > 1$. So the terms do not tend to $0$, and the series diverges.
:::

::: lean thm:cps-cauchy-hadamard
:::

::: definition def:cps-disc-of-convergence (Disc of convergence)
The number $R \in [0, \infty]$ of @thm:cps-cauchy-hadamard is the [[radius-of-convergence]] of the power series @eq:cps-power-series. The open disc $D(c, R) = \{ z : |z - c| < R \}$ is its **disc of convergence**. It is the whole plane if $R = \infty$, and it is empty if $R = 0$. The circle $|z - c| = R$ is the circle of convergence.
:::

::: lean def:cps-disc-of-convergence
:::

The theorem says nothing about the points of the circle of convergence (@ex:cps-boundary). When the ratios of the coefficients converge, they give the radius without a limit superior. If $a_n \ne 0$ for large $n$ and $|a_n/a_{n+1}| \to L$, then $R = L$, by the same argument as in N1 (@prop:ps-ratio-radius).

::: example ex:cps-radii (Radii of convergence)
1. The series $\sum z^n/n!$ has $|a_n/a_{n+1}| = n + 1 \to \infty$, so $R = \infty$.
2. The series $\sum (2i)^n z^n/(n + 1)$ has $|a_n|^{1/n} = 2/(n + 1)^{1/n} \to 2$, so $R = 1/2$.
3. The series $\sum z^{n^2}$ has $a_n = 1$ when $n$ is a square and $a_n = 0$ otherwise. The ratios are not defined, but $\limsup |a_n|^{1/n} = 1$, so $R = 1$.
:::

## Why real series stop

The function $1/(1 + x^2)$ is smooth on the real line, but its series about $0$ converges only for $|x| < 1$. The complex variable explains why.

::: example ex:cps-disc (The disc of $1/(1 + z^2)$)
For $|z| < 1$ the geometric series in $-z^2$ gives
$$ \frac{1}{1 + z^2} = \sum_{n=0}^{\infty} (-1)^n z^{2n} = 1 - z^2 + z^4 - \cdots . $$
The coefficients are $a_{2n} = (-1)^n$ and $a_{2n+1} = 0$, so $\limsup |a_n|^{1/n} = 1$, and the radius is $1$. The function is not bounded near $z = \pm i$, while the sum of a power series is continuous on its disc (@pit:cps-uniform-open). So the disc cannot reach $\pm i$, at the distance $1$ from the centre.
:::

@fig:cps-disc shows this disc.

::: figure fig:cps-disc {fig=n5-cps-disc width=0.45}
The disc of convergence of the series of $1/(1 + z^2)$ about $0$. Its radius is $1$, the distance from $0$ to the points $\pm i$ where the function is not defined. The real series converges on the part $(-1, 1)$ of the disc on the real axis.
:::

## On the circle of convergence

::: example ex:cps-boundary (Three series on the unit circle)
1. The geometric series $\sum z^n$ diverges at each point of the circle, since its terms have modulus $1$.
2. The series $\sum_{n \ge 1} z^n/n^2$ converges absolutely and uniformly on the closed disc, by the M-test with $M_n = 1/n^2$.
3. The series $\sum_{n \ge 1} z^n/n$ diverges at $z = 1$, where it is the harmonic series. It converges at each other point of the circle.
:::

::: proof
We prove part 3. Let $|z| = 1$ with $z \ne 1$, and let $S_k = z + z^2 + \dots + z^k = z(1 - z^k)/(1 - z)$, so that $|S_k| \le 2/|1 - z|$. Summation by parts, with $z^k = S_k - S_{k-1}$, gives for $1 \le m < n$
$$ \sum_{k=m}^{n} \frac{z^k}{k} = \frac{S_n}{n} - \frac{S_{m-1}}{m} + \sum_{k=m}^{n-1} S_k \left( \frac{1}{k} - \frac{1}{k + 1} \right) . $$
The differences $1/k - 1/(k + 1)$ are positive and add up to $1/m - 1/n$. So the modulus of the sum is at most
$$ \frac{2}{|1 - z|} \left( \frac{1}{n} + \frac{1}{m} + \frac{1}{m} - \frac{1}{n} \right) = \frac{4}{m \, |1 - z|} . $$
This tends to $0$ as $m \to \infty$, and the Cauchy criterion gives convergence.
:::

The bound gives uniform convergence on each arc of the circle that stays away from $1$. @sec:cps-logarithm shows that the sum inside the disc is $-\operatorname{Log}(1 - z)$, and the theorem of Abel in N1 (@thm:abel) gives the same value on the circle.

@fig:cps-boundary shows the partial sums at three points. Each new term has modulus $1/n$ and turns by the angle of $z$. So the partial sums move along a spiral that winds round the limit and closes in on it.

::: figure fig:cps-boundary {fig=n5-cps-boundary width=0.65}
The first 60 partial sums of $\sum z^n/n$ at three points of the unit circle, joined in order, and their limits $-\operatorname{Log}(1 - z)$ (dots). At $z = -1$ the sums jump back and forth on the real axis about $-\ln 2 = -0.693$. At $z = i$ they turn about $-0.347 + 0.785i$, and at $z = e^{2\pi i/3}$ about $-0.549 + 0.524i$. At $z = 1$ the sums are the harmonic numbers, which grow without bound.
:::

## Estimating the radius

The limit superior depends only on the tail of the sequence, so no program can find the radius from a finite list of coefficients. It can only estimate it.

::: algorithm alg:cps-radius (Estimate of the radius of convergence)
1. given the coefficients $a_0, a_1, \dots, a_N$
2. for each $n$ with $N/2 \le n \le N$ and $a_n \ne 0$, compute $|a_n|^{-1/n} = \exp(-\ln |a_n| / n)$
3. set the root estimate to the least of these numbers
4. for each $n$ with $N/2 \le n < N$ and $a_n, a_{n+1} \ne 0$, compute the ratio $|a_n/a_{n+1}|$
5. set the ratio estimate to the last ratio, and the spread to the largest ratio minus the least
6. return the two estimates and the spread
:::

For $a_n = n$ and $N = 100$ the root estimate is $50^{-1/50} = 0.925$ and the ratio estimate is $0.99$, against the radius $1$.

::: check chk:cps-disc
1. Find the radius of convergence of $\sum_{n \ge 0} \frac{(3 + 4i)^n}{n^2 + 1} z^n$.
2. The series $\sum a_n z^n$ has radius $2$. What is the radius of $\sum a_n z^{2n}$?
3. Does the series $\sum_{n \ge 1} z^n/n$ converge at $z = -i$?
:::
