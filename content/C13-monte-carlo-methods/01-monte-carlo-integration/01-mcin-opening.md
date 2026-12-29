---
title: Areas from random points
---

Throw points at random into the unit square and count the points that land in the quarter disc $x^2 + y^2 \le 1$. The fraction of hits estimates the area of the quarter disc. This is the oldest Monte Carlo method, and it already shows the two facts that drive this volume. The error falls slowly, like $n^{-1/2}$. It does not care about the dimension.

## Points in a square

In this section, and only here, the letter $\pi$ is the number $3.14159\ldots$, the area of the unit disc. Everywhere else in the volume $\pi$ names the law that we sample.

Let $U = (U_1, U_2)$ be uniform on $[0, 1]^2$, and let $Y = 1$ if $U_1^2 + U_2^2 \le 1$ and $Y = 0$ otherwise. Then $\mathbb{E} Y = \mathbb{P}(Y = 1)$ is the area of the quarter disc, $p = \pi/4 = 0.785398$. Take $n$ independent copies $Y_1, \dots, Y_n$ and their [[sample-mean|sample mean]] $\bar{Y}_n$. Then $4 \bar{Y}_n$ estimates $\pi$.

@fig:mcin-opening shows 1000 such points. The program in examples/C13/mcint ran with the seed $(2026, 1)$ of the PCG generator of Go, and gave this table. The last column is $4\sigma/\sqrt{n}$, where $\sigma^2 = p(1 - p) = 0.168548$ is the [[variance|variance]] of one $Y_i$. It is the root mean square error of $4\bar{Y}_n$.

| $n$ | $\bar{Y}_n$ | $4\bar{Y}_n$ | error $\lvert 4\bar{Y}_n - \pi \rvert$ | $4\sigma/\sqrt{n}$ |
| --- | --- | --- | --- | --- |
| $10^2$ | $0.72$ | $2.88$ | $0.262$ | $0.164$ |
| $10^4$ | $0.7860$ | $3.1440$ | $0.0024$ | $0.0164$ |
| $10^6$ | $0.784976$ | $3.139904$ | $0.0017$ | $0.0016$ |

Two things stand out. First, the error is random. At $n = 10^4$ we were lucky: the error was about $0.15$ times its typical size $4\sigma/\sqrt{n}$, and nearly as small as at $n = 10^6$. Second, the typical error falls by a factor of 10 when $n$ grows by a factor of 100. One more correct digit costs 100 times more points. With a million points we get about three digits of $\pi$, and a computer can get many more digits in other ways.

So the method is a poor way to compute $\pi$. Its power lies elsewhere.

## Many dimensions

Now let $d \ge 1$ and integrate over the cube $[0, 1]^d$ the function

$$ f(x) = \prod_{j=1}^{d} \frac{e^{x_j}}{e - 1} , \qquad \theta = \int_{[0,1]^d} f(x) \, dx = 1 . $$ {#eq:mcin-exp-product}

The integral is 1 because each factor has the integral $\int_0^1 e^{t} \, dt / (e - 1) = 1$. We give each method a budget of $n$ values of $f$. The midpoint rule uses $k^d \le n$ of them, with the largest such $k$.

- Monte Carlo takes $n$ independent uniform points $U_1, \dots, U_n$ in the cube and returns $\frac{1}{n} \sum_i f(U_i)$.
- The product [[midpoint-rule|midpoint rule]] cuts the cube into $k^d$ small cubes of side $1/k$, with $k$ the largest integer with $k^d \le n$. It returns the mean of $f$ at the $k^d$ centres.

For the midpoint rule we know the error exactly. In one variable, the mean of $e^t$ at the points $(2i - 1)h$ with $h = 1/(2k)$ is a geometric sum, and it equals $(e - 1) h / \sinh h$. The rule in $d$ variables is the product of these rules, so its error is $1 - (h/\sinh h)^d$. For Monte Carlo, the table gives the error of one run, with the seed $(11, 10d + i)$ for the $i$-th column, $i = 0, 1, 2$. The root mean square error $\sigma_d/\sqrt{n}$ is in parentheses; here $\sigma_d^2 = 1.081977^d - 1$ is the variance of $f(U)$.

| $d$ | method | $n = 10^2$ | $n = 10^4$ | $n = 10^6$ |
| --- | --- | --- | --- | --- |
| 1 | Monte Carlo | $2.1 \cdot 10^{-2}$ $(2.9 \cdot 10^{-2})$ | $2.0 \cdot 10^{-4}$ $(2.9 \cdot 10^{-3})$ | $3.1 \cdot 10^{-4}$ $(2.9 \cdot 10^{-4})$ |
| 1 | midpoint | $4.2 \cdot 10^{-6}$ | $4.2 \cdot 10^{-10}$ | $4.2 \cdot 10^{-14}$ |
| 2 | Monte Carlo | $1.2 \cdot 10^{-3}$ $(4.1 \cdot 10^{-2})$ | $1.1 \cdot 10^{-3}$ $(4.1 \cdot 10^{-3})$ | $1.3 \cdot 10^{-4}$ $(4.1 \cdot 10^{-4})$ |
| 2 | midpoint | $8.3 \cdot 10^{-4}$ | $8.3 \cdot 10^{-6}$ | $8.3 \cdot 10^{-8}$ |
| 5 | Monte Carlo | $4.0 \cdot 10^{-2}$ $(6.9 \cdot 10^{-2})$ | $1.5 \cdot 10^{-2}$ $(6.9 \cdot 10^{-3})$ | $1.5 \cdot 10^{-4}$ $(6.9 \cdot 10^{-4})$ |
| 5 | midpoint | $5.1 \cdot 10^{-2}$ ($k = 2$) | $5.8 \cdot 10^{-3}$ ($k = 6$) | $9.3 \cdot 10^{-4}$ ($k = 15$) |
| 10 | Monte Carlo | $1.4 \cdot 10^{-2}$ $(1.1 \cdot 10^{-1})$ | $4.7 \cdot 10^{-3}$ $(1.1 \cdot 10^{-2})$ | $4.2 \cdot 10^{-4}$ $(1.1 \cdot 10^{-3})$ |
| 10 | midpoint | $3.4 \cdot 10^{-1}$ ($k = 1$) | $9.9 \cdot 10^{-2}$ ($k = 2$) | $4.5 \cdot 10^{-2}$ ($k = 3$) |

In one variable the midpoint rule wins by many digits. Its error is of order $k^{-2} = n^{-2}$. In $d$ variables it is still of order $k^{-2}$, but now $k = n^{1/d}$, so the error is of order $n^{-2/d}$. In ten variables a million values give only three points on each axis, and the error is $4.5 \cdot 10^{-2}$. The Monte Carlo error has the order $n^{-1/2}$ in every dimension, and only the constant $\sigma_d$ grows. @fig:mcin-error-decay shows the two orders on log scales.

::: figure fig:mcin-error-decay {fig=c13-mcin-error-decay width=0.9}
The error against the number $n$ of values of $f$, for the integrand @eq:mcin-exp-product, on log scales. The straight lines are the root mean square errors $\sigma_d/\sqrt{n}$ of Monte Carlo for $d = 1$, $2$ and $10$; they all have the slope $-1/2$. The marked points are the exact errors of the product midpoint rule at $n = k^d$. They fall with the slope $-2$ for $d = 1$, $-1$ for $d = 2$, and $-1/5$ for $d = 10$.
:::

We chose this integrand with care. The integrand $\prod_j (1 + (x_j - 1/2)/j)$ of the stock of examples (see How to use this book) is a polynomial of degree 1 in each variable. Every product midpoint rule integrates it exactly, so it cannot show the error of the rule.

## The question of this volume

The table asks two questions, and this volume answers them.

1. Why does the Monte Carlo error decay like $n^{-1/2}$ in every dimension? @sec:mcin-crude and @sec:mcin-clt give the answer: the error is a mean of $n$ independent terms, and its size is $\sigma/\sqrt{n}$ by the variance of a sum. @sec:mcin-dimension proves that no deterministic rule can beat the order $n^{-1/d}$ on all functions with a Lipschitz constant 1.
2. How can the error be made smaller? The rate $n^{-1/2}$ is the best that a linear random rule can do on the functions with variance at most 1 (@sec:mcin-randomized). So the later chapters attack the constant $\sigma$, and they use more structure of $f$.

The rest of this chapter makes the first answer exact. It gives intervals with a known coverage, bounds for a fixed $n$, and a rule that says when to stop.

::: check chk:mcin-opening

1. With $n = 10^4$ points, what is the typical error of $4\bar{Y}_n$ as an estimate of $\pi$? How many points give a typical error of $10^{-4}$?
2. The product midpoint rule in $d = 6$ dimensions uses $10^6$ points. How many points lie on each axis?
3. Why does the midpoint rule integrate $\prod_j (1 + (x_j - 1/2)/j)$ exactly?
:::
