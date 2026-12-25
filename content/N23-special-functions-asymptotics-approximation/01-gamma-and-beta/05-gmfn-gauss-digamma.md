---
title: The digamma function at rational points
---

## Gauss's theorem

At $z = \frac12$ the series of the digamma function has the value $-\gamma - 2 \ln 2$ (@ex:gmfn-digamma-values). Gauss showed that $\psi$ has a finite formula at every rational number. By $\psi(z + 1) = \psi(z) + \frac1z$ it is enough to know $\psi(\frac pq)$ for $0 < p < q$.

::: theorem thm:gmfn-gauss-digamma (Gauss) {lean="none: Mathlib has the values at 1, at one half and at the integers, and not this theorem"}
Let $p$ and $q$ be integers with $0 < p < q$. Then
$$ \psi \Big( \frac pq \Big) = -\gamma - \ln q - \frac\pi2 \cot \frac{\pi p}{q} + \frac12 \sum_{k=1}^{q-1} \cos \frac{2\pi k p}{q} \, \ln \Big( 2 - 2 \cos \frac{2\pi k}{q} \Big) . $$ {#eq:gmfn-gauss-digamma}
:::

This is **Gauss's digamma theorem**. The plan is as follows. The number $\psi(\frac pq) + \gamma$ is the sum of a series. We put powers of $y$ into this series, and for $y < 1$ we may split it into two series. Both are logarithms: the first one directly, and the second one with the help of the $q$-th roots of unity. The limit $y \to 1$ then exists term by term. At the end we take the real part.

::: proof
Let $\omega = e^{2\pi i/q}$. By @eq:gmfn-digamma-shifted with $z = \frac pq$,
$$ \psi \Big( \frac pq \Big) + \gamma = \sum_{n=0}^{\infty} c_n , \qquad c_n = \frac{1}{n + 1} - \frac{q}{qn + p} . $$

*A power series.* For $0 < y < 1$ let $A(y) = \sum_{n \ge 0} c_n y^{qn + p}$. This is $y^p$ times a power series in $x = y^q$, and $\sum c_n$ converges. So Abel's theorem (@thm:abel) gives $A(y) \to \psi(\frac pq) + \gamma$ as $y \to 1^-$.

*The two parts for $y < 1$.* The series of the logarithm gives for the first part
$$ \sum_{n=0}^{\infty} \frac{y^{qn + p}}{n + 1} = y^{p - q} \sum_{n=1}^{\infty} \frac{y^{qn}}{n} = -y^{p - q} \ln (1 - y^q) . $$
The second part is $\sum \frac{q}{j} y^j$ over all $j \ge 1$ with $j \equiv p$ modulo $q$. The sum $\sum_{k=0}^{q-1} \omega^{k(j - p)}$ is $q$ for these $j$ and 0 for the others, so
$$ \sum_{n=0}^{\infty} \frac{q \, y^{qn + p}}{qn + p} = \sum_{j=1}^{\infty} \frac{y^j}{j} \sum_{k=0}^{q-1} \omega^{k(j - p)} = \sum_{k=0}^{q-1} \omega^{-kp} \sum_{j=1}^{\infty} \frac{(\omega^k y)^j}{j} = -\sum_{k=0}^{q-1} \omega^{-kp} \operatorname{Log}(1 - \omega^k y) , $$
by @prop:cps-log-series. The sum over $k$ is finite, so we may exchange the two sums. We write the term with $k = 0$ separately:
$$ A(y) = -y^{p - q} \ln (1 - y^q) + \ln (1 - y) + \sum_{k=1}^{q-1} \omega^{-kp} \operatorname{Log}(1 - \omega^k y) . $$

*The limit.* The first two terms are $-\ln \frac{1 - y^q}{1 - y} + (1 - y^{p - q}) \ln (1 - y^q)$. As $y \to 1^-$, the quotient tends to $q$. The factor $1 - y^{p - q}$ is at most a constant times $1 - y^q$, so the second term tends to 0. For $1 \le k \le q - 1$ the number $1 - \omega^k$ has a positive real part, and $\operatorname{Log}$ is continuous there. Hence
$$ \psi \Big( \frac pq \Big) = -\gamma - \ln q + \sum_{k=1}^{q-1} \omega^{-kp} \operatorname{Log}(1 - \omega^k) . $$ {#eq:gmfn-gauss-complex}

*The real part.* For $0 < \theta < 2\pi$ we have $1 - e^{i\theta} = 2 \sin \frac\theta2 \, e^{i(\theta - \pi)/2}$, and $\frac{\theta - \pi}{2}$ is in $(-\frac\pi2, \frac\pi2)$. So $\operatorname{Log}(1 - e^{i\theta}) = \ln (2 \sin \frac\theta2) + \frac{i(\theta - \pi)}{2}$. With $\theta = \frac{2\pi k}{q}$, the real part of the term number $k$ in @eq:gmfn-gauss-complex is
$$ \cos \frac{2\pi k p}{q} \, \ln \Big( 2 \sin \frac{\pi k}{q} \Big) + \sin \frac{2\pi k p}{q} \Big( \frac{\pi k}{q} - \frac\pi2 \Big) . $$
Since $4 \sin^2 \frac{\pi k}{q} = 2 - 2 \cos \frac{2\pi k}{q}$, the first summand is the term in the theorem.

For the second summand put $\rho = \omega^p$. Since $0 < p < q$, $\rho \ne 1$ and $\rho^q = 1$. So $\sum_{k=1}^{q-1} \rho^k = -1$, and
$$ (\rho - 1) \sum_{k=1}^{q-1} k \rho^k = (q - 1) \rho^q - \sum_{k=1}^{q-1} \rho^k = q , \qquad \sum_{k=1}^{q-1} k \rho^k = \frac{q}{\rho - 1} = -\frac q2 - \frac{iq}{2} \cot \frac{\pi p}{q} . $$
The imaginary parts are $\sum_k \sin \frac{2\pi kp}{q} = 0$ and $\sum_k k \sin \frac{2\pi kp}{q} = -\frac q2 \cot \frac{\pi p}{q}$. So the sum of the second summands is $\frac\pi q \cdot \big( -\frac q2 \cot \frac{\pi p}{q} \big) = -\frac\pi2 \cot \frac{\pi p}{q}$.
:::

::: example ex:gmfn-gauss-thirds (One third and one fourth)
For $q = 3$ and $p = 1$, both cosines $\cos \frac{2\pi}{3}$ and $\cos \frac{4\pi}{3}$ are $-\frac12$, and both logarithms are $\ln 3$. So
$$ \psi \big( \tfrac13 \big) = -\gamma - \ln 3 - \frac{\pi}{2 \sqrt3} - \frac12 \ln 3 = -\gamma - \frac{\pi}{2\sqrt3} - \frac32 \ln 3 = -3.1320337800 . $$
For $q = 4$ and $p = 1$ the cosines are $0, -1, 0$, and the logarithm for $k = 2$ is $\ln 4$. So
$$ \psi \big( \tfrac14 \big) = -\gamma - \ln 4 - \frac\pi2 - \frac12 \ln 4 = -\gamma - \frac\pi2 - 3 \ln 2 = -4.2274535334 . $$
For $q = 7$ and $p = 2$ the sum has six terms, and a program gives $\psi(\frac27) = -3.6855180$.
:::

## Series with rational terms

A convergent series $\sum \frac{P(n)}{Q(n)}$ with polynomials $P$ and $Q$ is a sum of partial fractions. If the zeros of $Q$ are simple, then the digamma function gives its value.

::: corollary cor:gmfn-rational-series (Sums of rational functions) {lean="none: Mathlib has no summation of rational functions by the digamma function"}
Let $b_1, \dots, b_r$ be complex numbers that are different from each other and not in $\{0, -1, -2, \dots\}$. Let $c_1, \dots, c_r$ be complex numbers with $\sum_i c_i = 0$. Then
$$ \sum_{n=0}^{\infty} \sum_{i=1}^{r} \frac{c_i}{n + b_i} = -\sum_{i=1}^{r} c_i \, \psi(b_i) , $$ {#eq:gmfn-rational-series}
and the series over $n$ converges absolutely.
:::

::: proof
Since $\sum_i c_i = 0$, the term number $n$ is $\sum_i c_i \big( \frac{1}{n + b_i} - \frac{1}{n + 1} \big)$. For each $i$ the series of $\frac{1}{n + b_i} - \frac{1}{n + 1}$ converges absolutely, and its sum is $-(\psi(b_i) + \gamma)$ by @eq:gmfn-digamma-shifted. We multiply by $c_i$ and add over $i$. The numbers $c_i \gamma$ add up to 0.
:::

If all $b_i$ are rational, then @thm:gmfn-gauss-digamma turns the sum into a finite expression with $\pi$ and with logarithms. Euler's constant cancels. If $Q$ has zeros of a higher order, then the partial fractions $\frac{1}{(n + b)^{m+1}}$ give values of the [[polygamma-function|polygamma functions]] by @eq:gmfn-polygamma.

::: example ex:gmfn-rational-series (Two series)
1. The partial fractions are $\frac{1}{(3n + 1)(3n + 2)} = \frac13 \big( \frac{1}{n + 1/3} - \frac{1}{n + 2/3} \big)$. The reflection formula @eq:gmfn-digamma-reflection gives
$$ \sum_{n=0}^{\infty} \frac{1}{(3n + 1)(3n + 2)} = \frac{\psi(\frac23) - \psi(\frac13)}{3} = \frac\pi3 \cot \frac\pi3 = \frac{\pi}{3\sqrt3} = 0.6045997881 . $$
2. For a double zero we compute $\frac{1}{(n + 1)^2 (2n + 1)} = \frac{2}{n + 1/2} - \frac{2}{n + 1} - \frac{1}{(n + 1)^2}$. So
$$ \sum_{n=0}^{\infty} \frac{1}{(n + 1)^2 (2n + 1)} = 2 \big( \psi(1) - \psi(\tfrac12) \big) - \psi'(1) = 4 \ln 2 - \frac{\pi^2}{6} = 1.1276547 . $$
:::

::: check chk:gmfn-gauss-digamma
1. Compute $\psi(\frac34)$ from $\psi(\frac14)$ without the theorem.
2. Check @eq:gmfn-gauss-digamma for $q = 2$ and $p = 1$.
3. Can $\sum_{n \ge 0} \frac{1}{n + 1/3}$ be computed with @cor:gmfn-rational-series?
:::
