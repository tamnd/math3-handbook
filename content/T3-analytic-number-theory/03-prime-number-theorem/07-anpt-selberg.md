---
title: A proof without complex numbers
---

The statement $\psi(x) \sim x$ has no complex number in it. For fifty years every proof used the zeta function near the line $\sigma = 1$. In 1949 Selberg and Erdős published proofs that do not [@selberg1949; @erdos1949]. They start from a formula for primes and products of two primes together.

## A sum that is calm

Give each prime $p$ the weight $\log^2 p$, and give each product $pq$ of two primes the weight $\log p \log q$ for each order of the factors. So $6 = 2 \cdot 3 = 3 \cdot 2$ has the weight $2 \log 2 \log 3$, and $4 = 2 \cdot 2$ has the weight $\log^2 2$. Up to $x = 10$ the primes give $\log^2 2 + \log^2 3 + \log^2 5 + \log^2 7 = 8.064$. The pairs with $pq \le 10$ are $(2, 2)$, $(2, 3)$, $(3, 2)$, $(2, 5)$, $(5, 2)$ and $(3, 3)$, and they give $5.442$. For larger $x$ a program finds the following.

| $x$ | $\sum_{p \le x} \log^2 p$ | $\sum_{pq \le x} \log p \log q$ | sum | $2x \log x$ | $\frac1x \cdot$ difference |
| --- | --- | --- | --- | --- | --- |
| $10^2$ | 309.1 | 177.3 | 486.4 | 921.0 | $-4.3466$ |
| $10^3$ | 5 687.0 | 3 552.4 | 9 239.4 | 13 815.5 | $-4.5761$ |
| $10^4$ | 81 399.4 | 56 378.0 | 137 777.4 | 184 206.8 | $-4.6429$ |
| $10^5$ | 1 048 435.9 | 788 240.5 | 1 836 676.3 | 2 302 585.1 | $-4.6591$ |
| $10^6$ | 12 796 869.5 | 10 168 349.2 | 22 965 218.7 | 27 631 021.1 | $-4.6658$ |

The last column stays bounded. So the sum is $2x \log x$ with an error of the size $x$, and this is a sharper statement than $\psi(x) \sim x$: the main term is larger than the error by a factor $\log x$, and we do not need to know how the primes are spread.

::: figure fig:anpt-selberg {fig=t3-anpt-selberg width=1}
Left: the weight $\log^2 p$ at each prime (solid bars) and the weight at each product of two primes (dashed bars with a dot), for $n \le 60$. Right: the sum of the weights up to $x$, divided by $x$. The thick curve is the sum of all weights, the thin one belongs to the primes and the dotted one to the products. The dashed line is $2 \log x$.
:::

::: theorem thm:anpt-selberg (Selberg's symmetry formula)
For $x \ge 2$
$$ \sum_{p \le x} \log^2 p + \sum_{pq \le x} \log p \log q = 2x \log x + O(x) . $$ {#eq:anpt-selberg}
The second sum runs over all ordered pairs $(p, q)$ of primes with $pq \le x$. A pair with $p = q$ counts once.
:::

This is **Selberg's symmetry formula**. The proof looks at a function whose sum over the divisors is $\log^2$:
$$ \Lambda_2(n) = \Lambda(n) \log n + \sum_{ab = n} \Lambda(a) \Lambda(b) , \qquad \sum_{d \mid n} \Lambda_2(d) = \log^2 n . $$ {#eq:anpt-lambda-two}
To see the second formula, multiply $\log n = \sum_{d \mid n} \Lambda(d)$ by $\log n = \log d + \log \frac nd$. The part with $\log d$ is $\sum_{d \mid n} \Lambda(d) \log d$. In the other part $\log \frac nd = \sum_{e \mid n/d} \Lambda(e)$, so it is the sum of $\Lambda(d) \Lambda(e)$ over all $d, e$ with $de \mid n$.

So $\Lambda_2 = \mu * \log^2$ by Möbius inversion. A sum over $\mu(d)$ is hard to control. But if we subtract from $\log^2$ a function $h$ with nearly the same sums, then the rest is so small that the trivial bound $\lvert \mu(d) \rvert \le 1$ is enough. We choose $h$ such that $\mu * h$ is a simple function.

::: proof
*Step 1. Two functions with the same sums.* For $y \ge 1$ we compare $\sum_{n \le y} \log^2 n$ with an integral. The function $\log^2$ increases, so
$$ \sum_{n \le y} \log^2 n = y \log^2 y - 2y \log y + 2y + O(\log^2 2y) . $$ {#eq:anpt-log-squares}
Now let $h(n) = \tau(n) \log n - 2\gamma\, \tau(n) + 4\gamma^2$. By @thm:ands-divisor $D(t) = \sum_{n \le t} \tau(n) = t \log t + (2\gamma - 1)\, t + O(\sqrt t)$. Partial summation gives
$$ \sum_{n \le y} \tau(n) \log n = D(y) \log y - \int_1^y \frac{D(t)}{t}\, dt = y \log^2 y + (2\gamma - 2)\, y \log y + (2 - 2\gamma)\, y + O(\sqrt y \log 2y) . $$
Here $\int_1^y (\log t + 2\gamma - 1)\, dt = y \log y + (2\gamma - 2)\, y + O(1)$. We subtract $2\gamma D(y)$ and add $4\gamma^2 y$. The coefficient of $y \log y$ becomes $2\gamma - 2 - 2\gamma = -2$. The coefficient of $y$ becomes $2 - 2\gamma - 2\gamma(2\gamma - 1) + 4\gamma^2 = 2$. So the sum of $h$ has the same main terms as @eq:anpt-log-squares, and
$$ \Delta(y) = \sum_{n \le y} \big( \log^2 n - h(n) \big) = O(\sqrt y \log 2y) = O(y^{3/4}) \qquad (y \ge 1) . $$ {#eq:anpt-delta}

*Step 2. Möbius inversion.* We have $\tau(n) \log n = 2 \sum_{d \mid n} \log d$, because the divisors $d$ and $\frac nd$ form pairs. So $h = \mathbf{1} * k$ with $k(n) = 2 \log n - 2\gamma + 4\gamma^2 \varepsilon(n)$. Then $\Lambda_2 - k = \mu * (\log^2 - h)$, and
$$ \Big\lvert \sum_{n \le x} (\Lambda_2(n) - k(n)) \Big\rvert = \Big\lvert \sum_{d \le x} \mu(d)\, \Delta\Big( \frac xd \Big) \Big\rvert \le C \sum_{d \le x} \Big( \frac xd \Big)^{3/4} \le 4C x , $$
since $\sum_{d \le x} d^{-3/4} \le \int_0^x t^{-3/4}\, dt = 4 x^{1/4}$. By @eq:ands-log-factorial $\sum_{n \le x} k(n) = 2x \log x + O(x)$ for $x \ge 2$. So
$$ \sum_{n \le x} \Lambda(n) \log n + \sum_{ab \le x} \Lambda(a) \Lambda(b) = 2x \log x + O(x) . $$ {#eq:anpt-selberg-lambda}

*Step 3. Take away the prime powers.* In the first sum the terms $n = p^j$ with $j \ge 2$ add at most $(\psi(x) - \theta(x)) \log x \le 8 \sqrt x \log x = O(x)$, by @eq:anpt-psi-theta. In the second sum we take away the pairs in which $a$ or $b$ is a power $p^j$ with $j \ge 2$. With $\psi(y) \le 4y$ for $y \ge 1$ they add at most
$$ 2 \sum_p \sum_{j \ge 2} \log p\; \psi\Big( \frac{x}{p^j} \Big) \le 8x \sum_p \sum_{j \ge 2} \frac{\log p}{p^j} = 8x \sum_p \frac{\log p}{p(p - 1)} = O(x) . $$
What is left is @eq:anpt-selberg.
:::

The pairs with $p = q$ play no role: they add at most $\pi(\sqrt x) \log^2 \sqrt x = O(\sqrt x \log x)$. But a pair $(p, q)$ with $p \ne q$ must count twice, and without this the main term changes.

::: remark rem:anpt-selberg-series
Why is this formula easy and $\psi(x) \sim x$ hard? The Dirichlet series of $\Lambda_2$ is $\frac{\zeta''(s)}{\zeta(s)}$. At $s = 1$ it has a double pole, and this gives $2x \log x$. A simple zero of $\zeta(s)$ on the line $\sigma = 1$ would give only a simple pole, so a term of the size $x$. The formula has room for such a term in its error, and so its proof does not need to know that there is no zero.
:::

## How the proof ends

For primes alone the formula has the following form. By partial summation $\sum_{p \le x} \log^2 p = \theta(x) \log x - \int_2^x \frac{\theta(t)}{t}\, dt = \theta(x) \log x + O(x)$. So
$$ \theta(x) \log x + \sum_{p \le x} \log p\; \theta\Big( \frac xp \Big) = 2x \log x + O(x) . $$ {#eq:anpt-selberg-theta}
If $\theta(x)$ is too large, then the values $\theta(\frac xp)$ must be too small in the mean, and the other way round. This is the symmetry.

::: proposition prop:anpt-selberg-limits (The two limits)
Let $\alpha = \liminf \frac{\theta(x)}{x}$ and $\beta = \limsup \frac{\theta(x)}{x}$ for $x \to \infty$. Then $\alpha + \beta = 2$.
:::

::: proof
Let $\varepsilon > 0$ and choose $X$ with $\theta(y) \ge (\alpha - \varepsilon) y$ for $y \ge X$. By @thm:ands-mertens $\sum_{p \le x/X} \frac{\log p}{p} = \log x + O_\varepsilon(1)$. So the sum in @eq:anpt-selberg-theta is at least $(\alpha - \varepsilon)\, x \log x + O_\varepsilon(x)$. Divide the formula by $x \log x$, and let $x$ run through a sequence with $\frac{\theta(x)}{x} \to \beta$. We get $\beta + \alpha - \varepsilon \le 2$.

For the other direction let $\theta(y) \le (\beta + \varepsilon) y$ for $y \ge X$. The primes with $\frac xX < p \le x$ add at most $4x \sum \frac{\log p}{p} = O_\varepsilon(x)$. With a sequence for which $\frac{\theta(x)}{x} \to \alpha$ we get $\alpha + \beta + \varepsilon \ge 2$.
:::

If the limit exists, it is 1, as we know. But the proposition does not say that $\alpha = \beta$. This last step is the hard one, and it needs more than the symmetry. In the introduction of his paper Selberg tells how it was found. Erdős proved with the formula that for each $\delta > 0$ and large $x$ there are more than $K(\delta) \frac{x}{\log x}$ primes between $x$ and $x + \delta x$. With this result Selberg deduced $\alpha = \beta$. So the first proof used the work of both. The paper then gives a second way, which does not use the result of Erdős.

The second way works with $R(x) = \theta(x) - x$. From @eq:anpt-selberg-theta Selberg gets that $\lvert R(x) \rvert$ is at most a mean of the values $\lvert R(\frac xn) \rvert\, \frac nx \cdot x$ over all $n \le x$, up to a small error. The mean has the weights $\frac{1}{n \log x}$. Then he shows that $R$ is small on many intervals: $\frac{R(x)}{x}$ changes slowly, and its integral is bounded, so it cannot stay away from 0 with one sign. This makes the mean smaller than the largest value. If $\limsup \frac{\lvert R(x) \rvert}{x}$ were positive, then it would be smaller than itself. In @exr:anpt-elementary you do this in full, for $\psi$ in place of $\theta$.

::: check chk:anpt-selberg
1. Compute $\Lambda_2(n)$ for $n = 1, 2, 4, 6, 30$, and check @eq:anpt-lambda-two for $n = 6$.
2. For which $n$ is $\Lambda_2(n) \ne 0$?
3. The function $\log^2$ and the function $h$ of the proof have nearly the same sums. Compare $h(1)$ and $h(2)$ with $\log^2 1$ and $\log^2 2$. Are the functions near each other at each $n$?
:::
