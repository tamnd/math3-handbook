---
title: Uses of the integral
---

This section uses the Riemann-Stieltjes integral in three ways. It writes the mean of a random quantity as one integral, whatever its distribution. It turns sums into integrals by parts. And it proves a second mean value theorem, which bounds oscillating integrals.

## Means of random quantities

In probability, a random quantity $X$ has the distribution function $F(x) = \Pr(X \le x)$. The function $F$ is increasing, it is continuous from the right, and it jumps by $\Pr(X = x)$ at each $x$ with $\Pr(X = x) > 0$. Suppose that $X$ takes its values in $[a, b]$, and choose $a' < a$, so that $F(a') = 0$ and a jump at $a$ lies inside the interval. The mean of a function $g(X)$ is
$$ \mathrm{E}\, g(X) = \int_{a'}^{b} g(x) \, dF(x) , $$ {#eq:bv-mean}
for $g$ continuous. The sum $\sum g(t_i) \Delta F_i$ weights a value near $t_i$ with the probability $\Pr(x_{i-1} < X \le x_i)$ that $X$ falls into the piece, which is the meaning of a mean.

The two cases of probability books are the two cases of @sec:bv-stieltjes. If $X$ takes the values $y_1, \dots, y_k$ with the probabilities $q_1, \dots, q_k$, then $F$ is a step function, and @prop:bv-step-integrator gives $\mathrm{E}\, g(X) = \sum_j g(y_j) q_j$. If $F$ has a continuous derivative $\rho$, the density of $X$, then @prop:bv-smooth-integrator gives $\mathrm{E}\, g(X) = \int g(x) \rho(x) \, dx$. One integral covers both cases and the mixtures between them.

::: example ex:bv-mixed-distribution (A mixed distribution)
Toss a fair coin. On heads let $X = 0$, and on tails let $X$ be a point of $[0, 1]$ chosen at random with the uniform density. Then $F(x) = 0$ for $x < 0$, $F(x) = \frac12 (1 + x)$ for $0 \le x < 1$ and $F(x) = 1$ for $x \ge 1$ (@fig:bv-distribution). On $[-1, 1]$ the integrator $F$ is the sum of the step function $\frac12 \mathbb{1}_{[0, 1]}$ and the function $\frac12 \max(0, x)$. This second function is not smooth at $0$, so we split the interval there with @prop:bv-rs-additive. With the step part we get
$$ \mathrm{E}\, X = \int_{-1}^{1} x \, dF = 0 \cdot \tfrac12 + \int_0^1 x \cdot \tfrac12 \, dx = \tfrac14 , \qquad \mathrm{E}\, X^2 = \int_0^1 x^2 \cdot \tfrac12 \, dx = \tfrac16 . $$
:::

::: figure fig:bv-distribution {fig=n3-bv-distribution width=0.7}
The distribution function $F$ of @ex:bv-mixed-distribution. It jumps by $\frac12$ at $0$, the probability of heads, and then rises with the slope $\frac12$ to $1$ at $x = 1$. The filled dot shows that $F$ is continuous from the right.
:::

The program `stieltjes` of @alg:bv-rs-sum computes the sums for $\mathrm{E}\, X$ and $\mathrm{E}\, X^2$ with $30000$ equal pieces on $[-1, 2]$. With left tags, midpoint tags and right tags, they lie within $10^{-4}$ of $\frac14$ and $\frac16$ (@exr:bv-compute).

## Summation by parts

Abel's summation by parts is integration by parts with a step integrator.

::: proposition prop:bv-abel-summation (Abel's summation formula)
Let $a_1, a_2, \dots$ be real numbers, let $A(x) = \sum_{n \le x} a_n$, and let $f$ have a continuous derivative on $[1, N]$. Then
$$ \sum_{n = 1}^{N} a_n f(n) = A(N) f(N) - \int_1^N A(x) f'(x) \, dx . $$ {#eq:bv-abel}
:::

::: proof
The function $A$ is a step function on $[1, N]$ with the jump $a_n$ at each integer $n \ge 2$. By @prop:bv-step-integrator, $\int_1^N f \, dA = \sum_{n = 2}^{N} a_n f(n)$, since the convention $A(1^-) = A(1)$ drops the jump at $1$. By @thm:bv-parts and $A(1) = a_1$,
$$ \sum_{n = 2}^{N} a_n f(n) = A(N) f(N) - a_1 f(1) - \int_1^N A \, df . $$
The step function $A$ is Riemann integrable, so @prop:bv-smooth-integrator gives $\int_1^N A \, df = \int_1^N A f' \, dx$. Add $a_1 f(1)$ to both sides.
:::

::: lean prop:bv-abel-summation
:::

::: example ex:bv-harmonic (The harmonic numbers)
Take $a_n = 1$ and $f(x) = 1/x$. Then $A(x) = \lfloor x \rfloor$, and with $\{x\} = x - \lfloor x \rfloor$ the formula @eq:bv-abel gives
$$ H_N = \sum_{n = 1}^{N} \frac1n = 1 + \int_1^N \frac{\lfloor x \rfloor}{x^2} \, dx = 1 + \ln N - \int_1^N \frac{\{x\}}{x^2} \, dx . $$
Since $0 \le \{x\}/x^2 \le 1/x^2$, the last integral increases to a limit as $N \to \infty$, and the tail beyond $N$ is at most $\int_N^\infty x^{-2} \, dx = 1/N$. So
$$ 0 \le H_N - \ln N - \gamma \le \frac1N , \qquad \gamma = 1 - \int_1^\infty \frac{\{x\}}{x^2} \, dx . $$
This is Euler's constant of @cor:euler-constant, now with a formula and an error bound. The numbers give $H_{10} - \ln 10 = 0.6264$ and $\gamma = 0.5772$, and the difference $0.0492$ is below $\frac1{10}$.
:::

## The second mean value theorem

N1 proved that $\int_a^b f g = f(\xi) \int_a^b g$ for continuous $f$ and $g \ge 0$ (@prop:ri-weighted-mean-value). The second mean value theorem drops the sign condition on $g$ and asks instead that $f$ be monotone.

::: proposition prop:bv-second-mean-value (Second mean value theorem)
Let $f$ be monotone on $[a, b]$, and let $g$ be continuous. Then there is $\xi \in [a, b]$ with
$$ \int_a^b f g \, dx = f(a) \int_a^\xi g \, dx + f(b) \int_\xi^b g \, dx . $$ {#eq:bv-second-mean-value}
:::

::: proof
Let $f$ be increasing first, and let $G(x) = \int_a^x g$, which has the continuous derivative $g$ (@cor:ftc-continuous). The function $f$ is integrable by @thm:monotone-integrable, so @prop:bv-smooth-integrator and @thm:bv-parts give
$$ \int_a^b f g \, dx = \int_a^b f \, dG = f(b) G(b) - \int_a^b G \, df . $$
By part 3 of @prop:bv-rs-bound there is $\xi$ with $\int_a^b G \, df = G(\xi) (f(b) - f(a))$. Then the right side is $f(a) G(\xi) + f(b) (G(b) - G(\xi))$, which is @eq:bv-second-mean-value. For a decreasing $f$, apply this to $-f$ and multiply by $-1$.
:::

For example, let $1 \le a < b$. The function $1/x$ is decreasing, and each integral of $\sin$ over an interval lies in $[-2, 2]$. So
$$ \Big| \int_a^b \frac{\sin x}{x} \, dx \Big| = \Big| \frac1a \int_a^\xi \sin x \, dx + \frac1b \int_\xi^b \sin x \, dx \Big| \le \frac{2}{a} + \frac{2}{b} \le \frac{4}{a} . $$
The bound tends to $0$ as $a \to \infty$, so the improper integral $\int_1^\infty \sin(x)/x \, dx$ converges by the Cauchy criterion, although $\int_1^\infty |\sin(x)|/x \, dx$ diverges.

::: check chk:bv-uses
1. A die shows $1, \dots, 6$ with equal probabilities. Write its distribution function $F$, and compute $\int_0^6 x \, dF$.
2. Use @eq:bv-abel with $a_n = (-1)^{n+1}$ to show that $\sum_{n = 1}^{N} (-1)^{n+1}/n$ differs from $\int_1^N A(x)/x^2 \, dx$ by at most $1/N$, where $A(x)$ is $1$ or $0$.
3. Check @eq:bv-second-mean-value for $f(x) = x$ and $g = 1$ on $[0, 1]$, and find $\xi$.
:::
