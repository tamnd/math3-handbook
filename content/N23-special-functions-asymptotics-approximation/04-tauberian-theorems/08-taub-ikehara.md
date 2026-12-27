---
title: The theorem of Wiener and Ikehara
---

## From a Laplace transform to a function

In the last section the prime numbers entered through factorials. There is a more direct way from $\zeta$ to $\psi$, and it works for many arithmetic functions. We know a function $S$ only through its Laplace transform, and the transform has a pole. We want the growth of $S$.

::: theorem thm:taub-wiener-ikehara (Wiener-Ikehara theorem) {lean="none: Mathlib has the form for Dirichlet series, WienerIkehara.tendsto_sum_div, with a bound for the sums as a hypothesis"}
Let $S \colon [0, \infty) \to [0, \infty)$ be nondecreasing, and let $f(s) = \int_0^\infty S(t) e^{-st} \, dt$ converge for $\operatorname{Re} s > 1$. Let $c \ge 0$. Suppose that for each $\lambda > 0$ the functions
$$ \tau \mapsto f(1 + \sigma + i\tau) - \frac{c}{\sigma + i\tau} , \qquad \sigma > 0 , $$
converge uniformly on $|\tau| \le \lambda$ as $\sigma \to 0+$. Then $e^{-t} S(t) \to c$ as $t \to \infty$.
:::

::: proof
The plan has four lines. Let $h(t) = e^{-t} S(t)$ for $t \ge 0$ and $h(t) = 0$ for $t < 0$.

- The hypothesis and the lemma of Riemann and Lebesgue give $(F_\lambda * h)(x) \to c$ for each kernel $F_\lambda$ of @def:taub-fejer-kernel.
- The mean $F_1 * h$ is bounded, and $S$ is nondecreasing. So $h$ is bounded.
- For the same reason $h$ is slowly decreasing.
- Pitt's theorem for the family of all $F_\lambda$ gives $h(x) \to c$.

*Step 1. For each $\lambda > 0$, $(F_\lambda * h)(x)$ is finite and tends to $c$ as $x \to \infty$.* For $\sigma > 0$ the function $h(t) e^{-\sigma t}$ is integrable, because $h \ge 0$ and $f(1 + \sigma)$ is finite. Let
$$ G_\sigma(\xi) = f(1 + \sigma + 2\pi i \xi) - \frac{c}{\sigma + 2\pi i \xi} = \int_0^\infty (h(t) - c) \, e^{-\sigma t} e^{-2\pi i t \xi} \, dt . $$
The kernel satisfies $F_\lambda(x) = \int_{-\lambda}^{\lambda} \hat F_\lambda(\xi) e^{2\pi i x \xi} \, d\xi$ by inversion (@thm:ftr-inversion). We insert this for $F_\lambda(x - t)$ and change the order of integration (@thm:fub-fubini). This is allowed, because $|h(t) - c| e^{-\sigma t}$ is integrable and $\hat F_\lambda$ is bounded on a finite interval. So
$$ \int_0^\infty F_\lambda(x - t) (h(t) - c) \, e^{-\sigma t} \, dt = \int_{-\lambda}^{\lambda} \hat F_\lambda(\xi) \, e^{2\pi i x \xi} \, G_\sigma(\xi) \, d\xi . $$ {#eq:taub-ikehara-identity}
Now $\sigma \to 0+$ with fixed $x$. On $[-\lambda, \lambda]$ the continuous functions $G_\sigma$ converge uniformly to a function $G$, so $G$ is continuous, and the right side tends to $J_\lambda(x) = \int_{-\lambda}^{\lambda} \hat F_\lambda(\xi) e^{2\pi i x \xi} G(\xi) \, d\xi$. The left side is a difference of two integrals, with $F_\lambda(x - t) h(t) e^{-\sigma t}$ and with $c F_\lambda(x - t) e^{-\sigma t}$. Both integrands are $\ge 0$ and increase as $\sigma$ decreases. By monotone convergence (@thm:mct-monotone) the two integrals tend to $(F_\lambda * h)(x)$ and to $c \int_0^\infty F_\lambda(x - t) \, dt \le c$. The second limit is finite, and the difference has the finite limit $J_\lambda(x)$. So the first limit is finite too, and
$$ (F_\lambda * h)(x) = c \int_{-\infty}^{x} F_\lambda(y) \, dy + J_\lambda(x) . $$ {#eq:taub-ikehara-mean}
As $x \to \infty$ the first term tends to $c$, because $F_\lambda$ has the integral 1. The second term tends to 0 by @thm:ftr-riemann-lebesgue, applied to the integrable function that is $\hat F_\lambda G$ on $[-\lambda, \lambda]$ and 0 outside.

*Step 2. The function $h$ is bounded.* Since $S$ is nondecreasing, $h(t) \ge e^{-(t - x)} h(x)$ for $0 \le x \le t$. So $h(t) \ge e^{-1} h(x)$ for $x \le t \le x + 1$. With $b = \int_{-1/2}^{1/2} F_1(y) \, dy > 0$ and $F_1 \ge 0$,
$$ (F_1 * h) \big( x + \tfrac12 \big) \ge \int_x^{x+1} F_1 \big( x + \tfrac12 - t \big) h(t) \, dt \ge \frac{b}{e} \, h(x) . $$
By @eq:taub-ikehara-mean the left side is at most $c + \int_{-1}^{1} |G(\xi)| \, d\xi$. So $h \le M$ for some constant $M$.

*Step 3. The function $h$ is slowly decreasing.* For $0 \le x \le y$ we have $h(y) - h(x) \ge -(1 - e^{-(y - x)}) h(x) \ge -M (y - x)$.

*Step 4.* The function $h$ is measurable, because $S$ is monotone. We use condition 2 of @thm:taub-pitt with $\mathcal{K} = \{F_\lambda : \lambda > 0\}$. For each $\xi$ a kernel with $\lambda > |\xi|$ has $\hat F_\lambda(\xi) > 0$. By step 1, $(F_\lambda * h)(x) \to c = c \, \hat F_\lambda(0)$ for each $\lambda$. So $h(x) \to c$.
:::

This is the **Wiener-Ikehara theorem**. The value of $S$ at a jump does not matter, since the proof uses only that $S$ is nondecreasing.

How much of Wiener's theorem did we use? Only the family form, and only for the kernels $F_\lambda$. For this family the division is easy. Let $g \in L^1(\mathbb{R})$ with $\hat g = 0$ outside $[-A, A]$, where $A > 0$. Then $\hat V_A = 1$ on this interval, so
$$ g = V_A * g = F_{2A} * (2g) - F_A * g . $$
This replaces the whole of @lem:taub-division, and there is no geometric series and no cover. So the theorem of Wiener and Ikehara is easier than Wiener's theorem. In @sec:taub-prime we had only one kernel $K$, and the general lemma was needed.

## Dirichlet series

::: corollary cor:taub-ikehara-dirichlet (The form for Dirichlet series) {lean="none: the theorem WienerIkehara.tendsto_sum_div of Mathlib assumes in addition a bound for the sums"}
Let $a_n \ge 0$ for $n \ge 1$, let $F(s) = \sum_{n \ge 1} a_n n^{-s}$ converge for $\operatorname{Re} s > 1$, and let $c$ be a number such that $F(s) - \frac{c}{s - 1}$ extends to a continuous function on $\operatorname{Re} s \ge 1$. Then $c \ge 0$ and
$$ \frac1x \sum_{n \le x} a_n \to c \qquad (x \to \infty) . $$
:::

::: proof
For real $s > 1$ we have $F(s) \ge 0$ and $(s - 1) F(s) \to c$ as $s \to 1+$, so $c \ge 0$. Let $S(t) = \sum_{n \le e^t} a_n$ for $t \ge 0$. The series $F(s)$ converges absolutely for $\operatorname{Re} s > 1$, because $a_n \ge 0$ and $|n^{-s}| = n^{-\operatorname{Re} s}$. By @thm:fub-fubini,
$$ f(s) = \int_0^\infty S(t) e^{-st} \, dt = \sum_{n=1}^{\infty} a_n \int_{\ln n}^{\infty} e^{-st} \, dt = \frac{F(s)}{s} \qquad (\operatorname{Re} s > 1) . $$
Let $H$ be the continuous extension of $F(s) - \frac{c}{s - 1}$. Then
$$ f(s) - \frac{c}{s - 1} = \frac1s \Big( F(s) - \frac{c}{s - 1} \Big) - \frac cs = \frac{H(s) - c}{s} . $$
The right side is continuous for $\operatorname{Re} s \ge 1$. So it is uniformly continuous on the compact set $1 \le \operatorname{Re} s \le 2$, $|\operatorname{Im} s| \le \lambda$, and this gives the uniform convergence in @thm:taub-wiener-ikehara. Hence $e^{-t} S(t) \to c$, and we put $x = e^t$.
:::

::: example ex:taub-ikehara-primes (The prime number theorem again)
Let $a_n = \Lambda(n)$. For $\operatorname{Re} s > 1$ we multiply the absolutely convergent series $\zeta(s)$ and $\sum \Lambda(n) n^{-s}$. By $\sum_{d \mid m} \Lambda(d) = \ln m$ the product is $\sum (\ln m) \, m^{-s} = -\zeta'(s)$. So $F(s) = -\frac{\zeta'(s)}{\zeta(s)}$. By @thm:gz-zeta-continuation, $\zeta(s) = \frac{E(s)}{s - 1}$ with a function $E$ that is holomorphic for $\operatorname{Re} s > 0$, and $E(1) = 1$. By @thm:gz-euler-product and @thm:gz-no-zeros-line, $E$ has no zero with $\operatorname{Re} s \ge 1$. Therefore
$$ F(s) - \frac{1}{s - 1} = - \frac{E'(s)}{E(s)} $$
is continuous for $\operatorname{Re} s \ge 1$, and @cor:taub-ikehara-dirichlet gives $\psi(x)/x \to 1$. The facts about $\zeta$ are the same as in @sec:taub-prime.
:::

::: example ex:taub-squarefree (Squarefree numbers)
Let $a_n = 1$ if $n$ is squarefree, that is, if no square larger than 1 divides $n$, and $a_n = 0$ otherwise. Each integer $n \ge 1$ is in exactly one way a product $n = m^2 q$ with $q$ squarefree. So $\zeta(s) = \zeta(2s) F(s)$ and
$$ F(s) = \frac{\zeta(s)}{\zeta(2s)} \qquad (\operatorname{Re} s > 1) . $$
For $\operatorname{Re} s \ge 1$ the function $\zeta(2s)$ is holomorphic and has no zero. So $F(s) - \frac{c}{s - 1}$ has a continuous extension for $c = \frac{1}{\zeta(2)} = \frac{6}{\pi^2} = 0.607927$. The number of squarefree $n \le x$ is asymptotic to $\frac{6}{\pi^2} x$. Up to $10^2$, $10^4$ and $10^6$ there are $61$, $6083$ and $607926$ of them. Here the line $\operatorname{Re} s = 1$ has no pole apart from the point 1 for a simple reason, and we do not need @thm:gz-no-zeros-line.
:::

::: example ex:taub-divisors (A double pole)
Let $d(n)$ be the number of divisors of $n$. Then $\sum d(n) n^{-s} = \zeta(s)^2$ for $\operatorname{Re} s > 1$, and this has a double pole at 1. For each $c$ the product of $\zeta(s)^2 - \frac{c}{s - 1}$ with $s - 1$ is not bounded near 1, so there is no continuous extension. The corollary does not apply. In fact the mean $\frac1x \sum_{n \le x} d(n)$ has no finite limit, and it grows like $\ln x$. For $x = 10^6$ it is $13.97003$. The approximation $\ln x + 2\gamma - 1$ gives $13.96994$, where $\gamma$ is Euler's constant. Chapter 11 of this volume treats sums with poles of higher order.
:::

::: pitfall pit:taub-whole-line (The point 1 is not enough)
The hypothesis is about the whole line $\operatorname{Re} s = 1$. Let $a_n = 1 + \cos(\ln n) \ge 0$. Then $F(s) = \zeta(s) + \frac12 \zeta(s - i) + \frac12 \zeta(s + i)$. Near $s = 1$ the function $F(s) - \frac{1}{s - 1}$ is holomorphic, but $F$ has poles at $1 + i$ and $1 - i$ too. The means do not converge: a comparison of the sum with an integral gives
$$ \frac1x \sum_{n \le x} a_n = 1 + \frac{\cos(\ln x) + \sin(\ln x)}{2} + O \Big( \frac{\ln 2x}{x} \Big) , \qquad x \ge 1 . $$
A zero of $\zeta$ at $1 + i \tau$ would have an effect of this kind on the prime numbers.
:::

::: check chk:taub-ikehara
1. Let $a_n = 1$ if $n$ is a square and $a_n = 0$ otherwise. What are $F(s)$ and $c$, and what does @cor:taub-ikehara-dirichlet say?
2. Where in step 1 of the proof of @thm:taub-wiener-ikehara do we use that $F_\lambda \ge 0$?
3. Let $S(t) = \lfloor e^t \rfloor$. Find $f(s)$ and check the hypothesis with $c = 1$.
:::
