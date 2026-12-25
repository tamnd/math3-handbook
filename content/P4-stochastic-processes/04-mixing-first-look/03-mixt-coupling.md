---
title: Coupling two copies
---

A [[coupling]] of two laws puts them on one probability space (@def:coupling). Here we couple whole paths. A coupling of the chain from $x$ and $y$ is a pair of processes $(X_t, Y_t)$ on one probability space. Both are chains with the matrix $P$, $(X_t)$ from $x$ and $(Y_t)$ from $y$. The two may depend on each other in any way. Let
$$ T_{x, y} = \min \{ t \ge 0 : X_s = Y_s \text{ for all } s \ge t \} $$
be the time from which on they agree, with $T_{x, y} = \infty$ if there is none.

::: theorem thm:mixt-coupling-bound (The coupling bound) {lean="none: this library has the coupling inequality for two laws, but not the coupling of the chain"}
Suppose that for each pair $x, y$ of states there is a coupling of the chain from $x$ and $y$. Then
$$ d(t) \le \bar d(t) \le \max_{x, y \in S} \mathbb{P}(T_{x, y} > t) . $$
:::

::: proof
The pair $(X_t, Y_t)$ is a coupling of the laws $P^t(x, \cdot)$ and $P^t(y, \cdot)$. The coupling inequality of P1 (@lem:coupling-inequality) gives $d_{TV}(P^t(x, \cdot), P^t(y, \cdot)) \le \mathbb{P}(X_t \ne Y_t)$. If $X_t \ne Y_t$, then $T_{x, y} > t$. Take the maximum over $x$ and $y$, and use $d(t) \le \bar d(t)$.
:::

A coupling is usually built step by step: a rule moves the pair, and each of the two moves by $P$ if we look at it by itself. The rule may let the two walks move together once they have met. Then $T_{x, y}$ is the first time with $X_t = Y_t$. The theorem turns the analysis of a matrix into the design of a rule, and a good rule makes the two copies meet fast.

## The cycle

::: proposition prop:mixt-cycle (The lazy walk on the cycle) {lean="none: the lower and upper bounds for the cycle need the coupling time of two walks, which is not in Lean yet"}
Let $n \ge 3$. The lazy walk on $\mathbb{Z}_n$ has $d(t) \le \frac{n^2}{4t}$ for each $t \ge 1$, and so $t_{\mathrm{mix}}(\frac14) \le n^2$. For $n \ge 5$ also $t_{\mathrm{mix}}(\frac14) > \frac{n^2}{64}$.
:::

::: proof
Plan: in the coupling exactly one walk moves in each step (@fig:mixt-cycle-coupling), so their difference is a simple random walk. For the lower bound we show that the walk cannot have gone far.

*Upper bound.* Let the walks be at different states. A fair coin chooses the walk that moves, and a second fair coin its direction. The other walk stays. Each walk moves with probability $\frac12$ and then in each direction with probability $\frac12$, so each is a lazy walk. After the first meeting they move together.

Let $k \in \{1, \ldots, n - 1\}$ be the distance from $x$ to $y$ counted in the positive direction. The difference $D_t$ of the two walks changes by $+1$ or $-1$ in each step, with probability $\frac12$ each, and they meet when it reaches $0$ or $n$. So $T_{x, y}$ is the length of the fair gambler's game from $k$ with the ends $0$ and $n$. Its mean is $k(n - k) \le \frac{n^2}{4}$ (@prop:gamblers-ruin). Markov's inequality gives $\mathbb{P}(T_{x, y} > t) \le \frac{n^2}{4t}$, and @thm:mixt-coupling-bound applies. For $t = n^2$ the bound is $\frac14$.

*Lower bound.* Write $X_t = S_t \bmod n$ with a lazy walk $S_t$ on $\mathbb{Z}$ from $0$. Its steps have the mean $0$ and the variance $\frac12$, so $\operatorname{Var}(S_t) = \frac t2$. Let $A$ be the set of the states $y \bmod n$ with $|y| < \frac n4$. A check of $n = 4m + r$ for $r = 0, 1, 2, 3$ shows that $A$ has at most $\frac{n + 1}{2}$ elements. If $X_t \notin A$, then $|S_t| \ge \frac n4$, and by Chebyshev's inequality
$$ \mathbb{P}_0(X_t \notin A) \le \frac{t/2}{(n/4)^2} = \frac{8t}{n^2} . $$
So for $t \le \frac{n^2}{64}$ we get
$$ d(t) \ge P^t(0, A) - \pi(A) \ge 1 - \frac{8t}{n^2} - \frac{n + 1}{2n} \ge \frac38 - \frac{1}{2n} . $$
This is larger than $\frac14$ for $n \ge 5$.
:::

So the mixing time of the cycle is of the order $n^2$. The reason is visible in both halves: a random walk needs about $r^2$ steps to go the distance $r$. For $n = 20$ the proposition gives $6.25 < t_{\mathrm{mix}}(\frac14) \le 400$, and the true value was 38. For $n = 10, 20, 40, 80$ the program finds 10, 38, 152 and 608, so the ratio to $n^2$ is close to $0.095$. The constants of the proof are poor, but the order is right.

::: figure fig:mixt-cycle-coupling {fig=p4-mixt-cycle-coupling width=1.0 panels=2}
The coupling of the proof for $n = 20$, simulated from the states $0$ and $10$. In (a) one walk at a time moves, and after 116 steps they meet and go on together. In (b) the difference $D_t$ is a simple random walk that stops at $0$ or $20$. Its mean time is $10 \cdot 10 = 100$.
:::

## The hypercube

The lazy walk on the hypercube $\{0, 1\}^n$ stays with probability $\frac12$ and else flips one coordinate, chosen uniformly from the $n$ coordinates. There is a better way to say the same:

> Pick a coordinate uniformly, and replace its value by a fair random bit.

The new bit differs from the old one with probability $\frac12$, so each neighbour is reached with probability $\frac{1}{2n}$. The stationary law is uniform on the $2^n$ states.

::: proposition prop:mixt-hypercube (The lazy walk on the hypercube) {lean="none: the proof needs a coupling of the walk on the hypercube with the coupon collector time, which is not in Lean yet"}
For the lazy walk on $\{0, 1\}^n$ and $t \ge 0$,
$$ d(t) \le n \Big( 1 - \frac1n \Big)^t \le n e^{-t/n} . $$
So $t_{\mathrm{mix}}(\varepsilon) \le \lceil n \log n + n \log \frac1\varepsilon \rceil$.
:::

::: proof
Couple the walks from $x$ and $y$ by the same choices: in each step both pick the same coordinate and put the same random bit there. Each of them is a lazy walk. Once a coordinate has been picked, the two walks agree in it for ever. Let $\tau$ be the first time at which all $n$ coordinates have been picked. Then $T_{x, y} \le \tau$. The probability that a given coordinate is not picked in $t$ steps is $(1 - \frac1n)^t$. By the union bound (@thm:union-bound), $\mathbb{P}(\tau > t) \le n (1 - \frac1n)^t \le n e^{-t/n}$. This is at most $\varepsilon$ for $t \ge n \log n + n \log \frac1\varepsilon$.
:::

The time $\tau$ is the time of the coupon collector of D1, with the coordinates as coupons (@fig:mixt-hypercube). Its mean is $n (1 + \frac12 + \cdots + \frac1n)$ (@prop:coupon-collector), about $n \log n$. For $n = 20$ the bound is $t_{\mathrm{mix}}(\frac14) \le 88$, for a chain with about a million states. The true value is 39, computed from the number of ones of the state. From the start $0$ the law of $X_t$ depends only on this number, so a chain on $\{0, \ldots, n\}$ is enough.

::: figure fig:mixt-hypercube {fig=p4-mixt-hypercube width=1.0}
A simulated lazy walk on $\{0, 1\}^8$ from the state $0$. The columns are the times. In each step the framed coordinate gets a fair bit. The shaded coordinates have been picked at least once. At the time $\tau = 20$ the last one is picked, and the state is then a list of 8 fair bits.
:::

::: pitfall pit:mixt-coupling-upper (A slow coupling does not prove slow mixing)
The theorem bounds $d(t)$ from above. If two copies meet late, the chain may be slow, or the rule may be poor. Take two independent copies of the walk on $\{0, 1\}^{20}$ from uniform starts. At each time they agree with probability $2^{-20}$, so by the union bound they have met before the time 500000 with probability less than $\frac12$. But the chain mixes in 39 steps. A lower bound needs an event that the chain cannot have reached, like the set $A$ on the cycle.
:::

::: check chk:mixt-coupling
1. Is it enough for the theorem that $X_t = Y_t$ holds at one time $t$, if the walks may part again?
2. In the coupling on the hypercube the walks start from $x$ and $y$ that differ in $m$ coordinates. Improve the bound on $\mathbb{P}(T_{x, y} > t)$.
3. How many steps are enough for $d(t) \le 0.01$ on $\{0, 1\}^{100}$?
:::
