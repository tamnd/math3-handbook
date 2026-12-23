---
title: Ergodic systems
---

In an ergodic system the mean over time, along almost every orbit, is the mean over space.

::: corollary cor:bkh-time-space (Time mean and space mean)
For a system $(X, \mathcal{B}, \mu, T)$ the following are equivalent.

1. The system is ergodic.
2. For each $f \in L^1(\mu)$ we have $A_N f \to \int f \, d\mu$ almost everywhere.
3. For all $A, B \in \mathcal{B}$ we have $\frac1N \sum_{n=0}^{N-1} \mu(T^{-n}A \cap B) \to \mu(A) \mu(B)$.
:::

::: proof
If the system is ergodic, 2 follows from @thm:bkh-birkhoff and part 4 of @lem:bkh-invariant. Let 2 hold, and take $f = 1_A$. Then $1_B \cdot A_N 1_A \to 1_B \, \mu(A)$ almost everywhere. The functions are bounded by $1$, and integration gives 3. Let 3 hold and let $T^{-1}A = A$. With $B = A$ we get $\mu(A) = \mu(A)^2$.
:::

For $f = 1_A$ part 2 says that almost every orbit spends the share $\mu(A)$ of its time in $A$. Poincaré's theorem (@thm:prc-poincare) says only that the orbit comes back.

## Normal numbers

Let $b \ge 2$. A number $x \in [0, 1)$ has the digits $d_n = \lfloor b \, T_b^{n-1} x \rfloor$ for $n \ge 1$, where $T_b x = bx \bmod 1$.

::: definition def:bkh-normal (Normal number)
The number $x$ is a **normal number** in base $b$ if each word $w$ of $k \ge 1$ digits appears with the frequency $b^{-k}$:
$$ \lim_{N \to \infty} \frac1N \, \# \{ 1 \le n \le N : d_n d_{n+1} \cdots d_{n+k-1} = w \} = b^{-k} . $$ {#eq:bkh-normal}
:::

::: corollary cor:bkh-normal (Almost every number is normal)
Let $b \ge 2$. Almost every $x \in [0, 1)$ is normal in base $b$.
:::

::: proof
The map $T_b$ keeps $m$. It is ergodic: the function $(x_0, x_1, \dots) \mapsto \sum_i x_i b^{-i-1}$ makes $([0, 1), m, T_b)$ a factor of the Bernoulli shift with the vector $(\frac1b, \dots, \frac1b)$. This shift is ergodic (@prop:mps-bernoulli-ergodic), and so is each factor (@exr:mps-factor-ergodic).

Let $w = w_1 \cdots w_k$ and $u = \sum_{i=1}^{k} w_i b^{-i}$. The digits of $x$ start with $w$ exactly if $x$ lies in the interval $J_w = [u, u + b^{-k})$. So the number in @eq:bkh-normal is $S_N 1_{J_w}(x)$. By @cor:bkh-time-space the limit is $m(J_w) = b^{-k}$ outside a null set $Z_w$. There are countably many words, and the union of the sets $Z_w$ is a null set.
:::

No rational number is normal in any base. Its digits have a period $p$ from some place on. So at most $p$ words of each length $k$ have a positive frequency, and there are $b^k > p$ words if $k$ is large. The theorem says that almost every number is normal and does not name one. The table in @sec:bkh-opening does not show that $\sqrt2 - 1$ is normal in base $2$, not even that the digit $1$ has a frequency.

## Independent and stationary sequences

::: corollary cor:bkh-strong-law (Strong law of large numbers)
Let $Y_0, Y_1, \dots$ be independent real random variables with the same law and $\mathbb{E}[\lvert Y_0 \rvert] < \infty$. Then $\frac1N \sum_{n=0}^{N-1} Y_n \to \mathbb{E}[Y_0]$ almost surely.
:::

::: proof
Let $\mu$ be the law of the sequence $(Y_n)$ on the space of real sequences $y = (y_0, y_1, \dots)$. The shift $(\sigma y)_n = y_{n+1}$ keeps $\mu$, because $(Y_{n+1})$ has the same law as $(Y_n)$. If $\sigma^{-1}A = A$, then $A = \sigma^{-n}A$ depends on $y_n, y_{n+1}, \dots$ only, for each $n$. So $A$ is a tail event and has the measure $0$ or $1$ (@thm:indep-kolmogorov-01). The system is ergodic. The function $f(y) = y_0$ is integrable, and $S_N f(y) = y_0 + \dots + y_{N-1}$. So the averages converge to $\int f \, d\mu = \mathbb{E}[Y_0]$ for $\mu$-almost every $y$, that is, almost surely.
:::

The proof uses the independence and the common law only for one fact: the law of the whole sequence is invariant and ergodic under the shift. A stationary sequence is a sequence of random variables whose law on the space of sequences is invariant under the shift. For each stationary sequence with $\mathbb{E}[\lvert Y_0 \rvert] < \infty$ the averages converge almost surely, to $\mathbb{E}[Y_0 \mid \mathcal{I}]$. An example is a Markov chain that starts with its stationary law. A sequence with $Y_n = Y_0$ for all $n$ shows that the limit can be random.

The mean must be finite. If $f \ge 0$ and $\int f \, d\mu = \infty$ in an ergodic system, then $A_N f \to \infty$ almost everywhere (@exr:bkh-infinite). For example, the averages of $\frac1x$ under the doubling map tend to $\infty$. Along the exact orbit (@alg:mps-exact-orbit) that starts next to $0.1$ they are $2.09$, $6.31$ and $260.65$ for $N = 10^2$, $10^4$ and $10^6$, and $20.01$ for $N = 10^8$. One point at the distance $8.3 \cdot 10^{-9}$ from $0$ and the steps after it, which double the distance, make most of the third number. The growth to $\infty$ goes in jumps.

## The logistic map

::: example ex:bkh-logistic (The exponent of the logistic map)
Let $Tx = 4x(1 - x)$ with the invariant density $\rho$ of @ex:mps-logistic. The system is ergodic, since it is a copy of the tent map, and the tent map is ergodic (@chk:mps-ergodic). So the orbit of almost every $x$ has the density $\rho$: the share of the time in an interval $J$ is $\int_J \rho \, dm$. A null set for $\rho \, dm$ is a null set for $m$, since $\rho > 0$.

The chain rule gives $\log \lvert (T^N)'(x) \rvert = S_N f(x)$ with $f(x) = \log \lvert 4 - 8x \rvert$. So the [[lyapunov-exponent|Lyapunov exponent]] of $x$ is the limit of $A_N f(x)$. We need no integral to find it. Since $1 - Tx = (1 - 2x)^2$ and $T^2x = 4 \, Tx \, (1 - Tx)$,
$$ \log \lvert 4 - 8x \rvert = \log 2 + \tfrac12 \log \frac{T^2 x}{Tx} = \log 2 + h(Tx) - h(x) , \qquad h(x) = \tfrac12 \log Tx . $$ {#eq:bkh-logistic}
So $f - \log 2$ is a coboundary, and $A_N f(x) = \log 2 + \frac1N \big( h(T^N x) - h(x) \big)$. The function $h$ is integrable for $\rho \, dm$, since $\int \lvert \log x \rvert \, \rho(x) \, dx < \infty$ and $T$ keeps this measure. Hence $\int f \rho \, dm = \log 2$, and the exponent is $\log 2 = 0.6931\ldots$ for almost every $x$.
:::

@fig:bkh-logistic shows how fast this happens.

::: figure fig:bkh-logistic {fig=n16-bkh-logistic width=0.95}
The averages of $\log \lvert 4 - 8x \rvert$ along ten orbits of the logistic map. The dashed line is $\log 2$. The jumps down are visits near $x = \frac12$, and the next steps repair them.
:::

Almost every point is not each point. At the fixed point $x = 0$ the function is $\log 4$ at all times. The fixed point $x = \frac34$ has the exponent $\log 2$, but its orbit does not have the density $\rho$.

::: check chk:bkh-ergodic
1. In the Bernoulli shift of $(\frac12, \frac12)$, how often does the word $11$ appear in almost every sequence? How often does it appear at even places?
2. Which share of the time does almost every orbit of the logistic map spend in $[0, \frac14)$?
3. Is a number whose binary digits are $01$ repeated normal in base $4$?
:::
