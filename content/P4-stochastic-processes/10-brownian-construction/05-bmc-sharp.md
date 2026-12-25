---
title: The exponent 1/2 is sharp
---

The moments of the increments cannot give an order of $\frac12$ or more. This is not a weakness of the method. The quadratic variation of P3 forbids the orders above $\frac12$, on each interval, however short.

::: proposition prop:bmc-not-holder (No order above 1/2) {lean="none: the proof needs the sums of squared increments and a Borel-Cantelli argument, a long proof that is not in Lean yet"}
Let $B$ be a Brownian motion. Almost surely there are no interval $[a, b]$ with $0 \le a < b$ and no $\gamma > \frac12$ such that the path of $B$ is Hölder continuous of order $\gamma$ on $[a, b]$.
:::

::: proof
Fix rational numbers $0 \le a < b$, and put
$$ Q_n = \sum_{k=1}^{2^n} \big(B_{t_k} - B_{t_{k-1}}\big)^2 , \qquad t_k = a + k (b - a) 2^{-n} . $$
The process $W_t = B_{a+t} - B_a$ is a Brownian motion (@thm:brown-invariance). The $Q_n$ are its sums of squares on $[0, b - a]$ along partitions with the mesh $(b - a) 2^{-n}$, and these meshes have a finite sum. So $Q_n \to b - a$ almost surely (@thm:brown-quadratic-variation). Let $\Omega_{a,b}$ be an event of probability $1$ on which this holds, and let $\Omega_0$ be the intersection of the $\Omega_{a,b}$ over all rational pairs. It has probability $1$, since the pairs are countable.

Let $\omega \in \Omega_0$, and suppose that the path is Hölder continuous on some interval $[a', b']$ of the order $\gamma > \frac12$ with the constant $L$. Choose rational $a < b$ in $[a', b']$. Then
$$ Q_n \le 2^n \, L^2 \big((b - a) 2^{-n}\big)^{2\gamma} = L^2 (b - a)^{2\gamma} \, 2^{-n (2\gamma - 1)} \to 0 . $$
But $Q_n \to b - a > 0$, a contradiction.
:::

The event $\Omega_0$ was fixed before the interval, the order and the constant. This matters: there are uncountably many intervals, and a null set for each of them would prove nothing.

@fig:bmc-quadratic shows the two effects. The sums of squares settle near the length of the interval, although each square tends to $0$. A path of an order $\gamma > \frac12$ would pull them down to $0$.

::: figure fig:bmc-quadratic {fig=p4-bmc-quadratic width=1.0 panels=2}
The sums of squared steps on dyadic grids. (a) The sums $Q_n$ over $[0, 1]$ for five simulated paths with $2^{16}$ steps, from the numpy seeds $1$ to $5$, against $n$. At $n = 16$ all five lie between $0.991$ and $0.999$. (b) The sums over $[0, t]$ as functions of $t$ for the path of seed $1$, on the grids with $n = 4$ and $n = 12$. The dashed line is $t$.
:::

::: example ex:bmc-orders (What the sum of squares does not see)
Let $X_t = \int_0^t B_s \, ds$. Its paths have the continuous derivative $B$, so they are Lipschitz on each $[0, T]$. For the same reason they have the quadratic variation $0$. So the sum of squares sees the difference between $B$ and the smoother process $X$, but it does not tell $X$ from a constant.
:::

What happens at the order $\frac12$ itself? In @fig:bmc-holder the quotient for $\gamma = 0.5$ still grows. The largest of the $2^n$ independent steps of level $n$ has the size $2^{-n/2} \sqrt{2 n \ln 2}$ about, so $2^{n/2} M_n$ grows like $\sqrt{n}$. The next result turns this into a proof.

::: proposition prop:bmc-half (The order 1/2 fails too) {lean="none: the proof needs a block argument on dyadic increments, a long argument that is not in Lean yet"}
Almost surely the path of $B$ is on no interval of positive length Hölder continuous of order $\frac12$.
:::

::: proof
As above, one interval $[a, b]$ with rational ends is enough, and by the shift and the scaling of @thm:brown-invariance we take $[0, 1]$. Let $L > 0$. The variables $Z_{n,k} = 2^{n/2} (B_{(k+1) 2^{-n}} - B_{k 2^{-n}})$, $0 \le k < 2^n$, are independent with the law $N(0, 1)$. Put $q = \mathbb{P}(\lvert Z_{n,k} \rvert \le L) < 1$. If the path is Hölder continuous of order $\frac12$ with the constant $L$, then $\lvert Z_{n,k} \rvert \le L$ for all $n$ and $k$. For each $n$ this has a probability of at most $q^{2^n}$, which tends to $0$. So it has the probability $0$, and the union over $L = 1, 2, \ldots$ is a null set.
:::

Both results are about whole intervals and say nothing about a single time. Chapter 11 finds the exact size of the largest step, and @exr:bmc-paley1933 shows that at no time at all is the path of an order above $\frac12$.

::: check chk:bmc-sharp
1. A path is Hölder continuous of order $\frac34$ on $[0, 1]$. Bound the sum of its squared steps on the grid $D_n$.
2. Why does @prop:bmc-not-holder imply that almost no path is continuously differentiable on an interval?
3. In the proof of @prop:bmc-half, where is the independence of the steps used?
:::
