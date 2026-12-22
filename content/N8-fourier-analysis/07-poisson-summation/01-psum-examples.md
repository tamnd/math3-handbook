---
title: A sum by an integral
---

Begin with a function whose transform is known. By @ex:ftr-four, the Cauchy density $\frac{1}{\pi(1 + x^2)}$ has the transform $e^{-2\pi|\xi|}$. So $f(x) = \frac{1}{1 + x^2}$ has the transform $\hat f(\xi) = \pi e^{-2\pi|\xi|}$. Compare the sums of $f$ and of $\hat f$ over the integers.

| $N$ | $\sum_{\lvert n \rvert \le N} f(n)$ | $K$ | $\sum_{\lvert k \rvert \le K} \hat f(k)$ |
| --- | --- | --- | --- |
| 10 | 2.9635856 | 0 | 3.1415927 |
| 100 | 3.1334484 | 1 | 3.1533261 |
| 1000 | 3.1513491 | 2 | 3.1533481 |

The left column creeps up, with an error close to $\frac2N$. The right column is a geometric series, and its sum is
$$ \pi \Big( 1 + 2 \sum_{k=1}^{\infty} e^{-2\pi k} \Big) = \pi \, \frac{1 + e^{-2\pi}}{1 - e^{-2\pi}} = \pi \coth \pi = 3.1533481 . $$
Section 7.3 proves that the left column tends to the same number.

The second example is the Gaussian $f(x) = e^{-x^2}$. It is $e^{-\pi \delta x^2}$ with $\delta = \frac1\pi$, so @thm:ftr-gaussian gives $\hat f(\xi) = \sqrt\pi \, e^{-\pi^2 \xi^2}$. The two sums are
$$ \sum_{n \in \mathbb{Z}} e^{-n^2} = 1.7726372, \qquad \sqrt\pi \sum_{k \in \mathbb{Z}} e^{-\pi^2 k^2} = \sqrt\pi \, \big( 1 + 2 e^{-\pi^2} + \cdots \big) = 1.7726372 . $$
The term $k = 0$ on the right is $\sqrt\pi = 1.7724539$. It is already right to one part in $9000$, since the two terms $k = \pm 1$ add the relative amount $2 e^{-\pi^2} = 0.000103$ and the others add less than $10^{-16}$.

## Why the two sums could agree

The term $k = 0$ on the right is $\hat f(0) = \int_{-\infty}^{\infty} f(x) \, dx$. On the left, $\sum_n f(n)$ is the sum of the areas of rectangles of width $1$ and heights $f(n)$, a Riemann sum with step $1$ for the same integral. So the integral is the first guess for the sum, and the terms with $k \ne 0$ correct the error of the Riemann sum.

A term with $k \ne 0$ is $\hat f(k) = \int f(x) e^{-2\pi i k x} \, dx$, the part of $f$ that oscillates with a whole number of periods between two integers. The points $n \in \mathbb{Z}$ cannot see this oscillation, since $e^{-2\pi i k n} = 1$ for every $n$. To them the wave of frequency $k$ looks like the constant $1$. This is why every integer frequency enters the sum with the same weight.

The rest of the chapter makes this precise and uses it.

- Section 7.2 builds from $f$ the function $\sum_n f(x + n)$ of period $1$ and finds its Fourier coefficients.
- Section 7.3 evaluates its Fourier series at $x = 0$. This is the Poisson summation formula, on $\mathbb{R}$ and then for lattices in $\mathbb{R}^n$.
- Sections 7.4 and 7.5 apply it to Gaussians with a real and with a complex parameter: the theta function, the zeta function and Gauss sums.
- Section 7.6 exchanges the roles of $f$ and $\hat f$. When $\hat f$ vanishes outside an interval, the samples $f(n)$ determine $f$.
- Section 7.7 compares the formula with its discrete form in numerical analysis.

A reader who wants the sampling theorem first can go from Section 7.3 to Section 7.6.

::: check chk:psum-examples
1. Find $\hat f$ for $f(x) = e^{-2\pi|x|}$, and write down the two sums that should agree.
2. For $f(x) = e^{-\pi x^2}$ the two sums are the same series. Compute it to six decimals.
3. Let $f$ be the indicator of $(-\frac12, \frac12)$. Compute $\sum_n f(n)$ and $\sum_k \hat f(k)$.
:::
