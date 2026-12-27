---
title: Saturation, and slow convergence
---

## A method with a limit

The error of the Bernstein polynomials has the size $\frac1n$ for $x^2$, and no smaller size for any function that is not linear (@exr:jkbn-bernstein-saturation). The means of Fejér show the same effect. Let $\sigma_n f = \frac{1}{n+1} \sum_{k=0}^n S_k f$ be the mean of the partial sums of the Fourier series (@def:fejr-cesaro-mean). It is a function of $\mathcal{T}_n$, and $\sigma_n f \to f$ uniformly (@thm:fejr-fejer).

::: proposition prop:jkbn-saturation (Saturation of the Fejér means) {lean="none: Mathlib has the convergence of the Fejér means and no rate; the proof comes with the Lean file of the volume"}
Let $f$ be continuous of period $2\pi$.

1. If $\lVert \sigma_n f - f \rVert = o(\frac1n)$ for $n \to \infty$, then $f$ is constant.
2. If $\sum_{k \in \mathbb{Z}} |k| \, |\hat f(k)| < \infty$, then $\lVert \sigma_n f - f \rVert \le \frac{1}{n+1} \sum_{k \in \mathbb{Z}} |k| \, |\hat f(k)|$.
:::

::: proof
The mean $\sigma_n f$ has the Fourier coefficients $(1 - \frac{|k|}{n+1}) \hat f(k)$ for $|k| \le n$ and 0 for $|k| > n$.

1. Let $k \ne 0$ and $n \ge |k|$. The Fourier coefficient of $\sigma_n f - f$ at $k$ is $-\frac{|k|}{n+1} \hat f(k)$, and it is at most $\lVert \sigma_n f - f \rVert$ in absolute value. So $|k| \, |\hat f(k)| \le (n+1) \lVert \sigma_n f - f \rVert \to 0$, and $\hat f(k) = 0$. A continuous function is determined by its Fourier coefficients (@thm:ltwo-parseval-fejer). So $f$ is the constant $\hat f(0)$.
2. The condition implies $\sum |\hat f(k)| < \infty$. So $f$ is the sum of its Fourier series (@thm:fser-absolute-convergence), and we add the absolute values of the coefficients of $\sigma_n f - f$. They are $\frac{|k|}{n+1} |\hat f(k)|$ for $|k| \le n$, and $|\hat f(k)| \le \frac{|k|}{n+1} |\hat f(k)|$ for $|k| > n$.
:::

Part 2 holds for example for each $f$ with two continuous derivatives. Then $f''$ has the coefficients $c_k = -k^2 \hat f(k)$, and $|k| \, |\hat f(k)| = \frac{|c_k|}{|k|} \le \frac12 \big( |c_k|^2 + \frac{1}{k^2} \big)$ for $k \ne 0$. The sum over $k$ is finite by Parseval's formula (@thm:ltwo-parseval-fejer). For $f(t) = \cos t$ the error is $\frac{1}{n+1}$, and $E_n^*(f) = 0$ for $n \ge 1$.

::: definition def:jkbn-saturation (Saturation) {lean="none: Mathlib has no notion of saturation; the definition comes with the Lean file of the volume"}
Let $A_1, A_2, \dots$ be linear maps from a space of continuous functions to itself, and let $\phi_n > 0$ with $\phi_n \to 0$. The sequence is *saturated* with the order $\phi_n$ if two things hold.

1. If $\lVert A_n f - f \rVert = o(\phi_n)$, then $A_n f = f$ for all $n$.
2. There is an $f$ with $\lVert A_n f - f \rVert = O(\phi_n)$ and $A_n f \ne f$ for some $n$.

The **saturation class** is the set of all $f$ with $\lVert A_n f - f \rVert = O(\phi_n)$.
:::

So the means of Fejér are saturated with the order $\frac1n$. Their saturation class contains all functions with two continuous derivatives. The Bernstein polynomials are saturated with the order $\frac1n$ too. If $n(B_n f - f) \to 0$ uniformly, then $f$ is linear (@exr:jkbn-bernstein-saturation), and $B_n f = f$ for linear $f$.

The best approximation has no saturation: $E_n^*(f)$ can tend to 0 as fast as we like, for example for trigonometric polynomials. So a simple linear method can lose against the best approximation exactly for the smoothest functions.

## Slow convergence

In the other direction there is no limit at all.

::: theorem thm:jkbn-lethargy (Bernstein's lethargy theorem) {lean="none: Mathlib has no such theorem; the proof comes with the Lean file of the volume"}
Let $\varepsilon_0, \varepsilon_1, \dots$ be positive numbers with $\varepsilon_n \to 0$. There is an $f \in C[-1, 1]$ with $E_n(f) \ge \varepsilon_n$ for all $n \ge 0$.
:::

This is the **lethargy theorem**.

::: proof
Let $\varepsilon_n' = \sup_{j \ge n} \varepsilon_j$. These numbers do not increase, they tend to 0, and $\varepsilon_n' \ge \varepsilon_n$. Let
$$ a_0 = \varepsilon_0' - \varepsilon_1' , \qquad a_k = \varepsilon_{3^{k-1}}' - \varepsilon_{3^k}' \quad (k \ge 1) , \qquad f = \sum_{k=0}^\infty a_k T_{3^k} . $$
Then $a_k \ge 0$ and $\sum a_k = \varepsilon_0'$. Since $|T_{3^k}| \le 1$ on $[-1, 1]$, the series converges uniformly, and $f$ is continuous.

*The value of $E_n(f)$.* Let $m \ge 0$ be the least integer with $3^m > n$, and let $p = \sum_{k < m} a_k T_{3^k} \in \mathcal{P}_n$. Let $x_j = \cos \frac{j\pi}{3^m}$ for $0 \le j \le 3^m$. For $k \ge m$ the number $3^{k-m}$ is odd, so $T_{3^k}(x_j) = \cos (3^{k-m} j \pi) = (-1)^j$. Therefore
$$ (f - p)(x_j) = (-1)^j \sum_{k \ge m} a_k . $$
There are $3^m + 1 \ge n + 2$ such points. So $E_n(f) \ge \sum_{k \ge m} a_k$ by @prop:chba-lower-bound, and $p$ shows that equality holds.

*The bound.* For $n = 0$ we have $m = 0$ and $E_0(f) = \varepsilon_0'$. For $n \ge 1$ we have $m \ge 1$ and $E_n(f) = \varepsilon_{3^{m-1}}' \ge \varepsilon_n'$, since $3^{m-1} \le n$.
:::

Weierstrass's theorem says that $E_n(f) \to 0$ for each continuous $f$. The lethargy theorem says that nothing more is true for all of them. By Jackson's theorem such a slow $f$ has a modulus of continuity that also tends to 0 slowly.

::: example ex:jkbn-slow (A slow function)
Take $\varepsilon_n = \frac{1}{\ln(n + 3)}$. Then $E_n(f) \ge \frac{1}{\ln (n + 3)}$ for all $n$. To get an error of $0.05$ one needs $\ln(n + 3) \ge 20$, so a degree of at least $4.8 \cdot 10^8$.
:::

::: check chk:jkbn-saturation
1. For which $f$ is $\lVert \sigma_n f - f \rVert \le \frac{1}{n^2}$ for all $n \ge 1$?
2. Why does the proof of @thm:jkbn-lethargy use the powers of 3 and not the powers of 2?
:::
