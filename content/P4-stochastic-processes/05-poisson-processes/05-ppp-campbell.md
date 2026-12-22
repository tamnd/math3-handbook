---
title: Marking and Campbell's theorem
---

An earthquake has a time and a magnitude, and a claim to an insurer has a time and a size. Attach to each point $X_i$ a random mark $Y_i$ in a second Polish space $M$. The law of the mark may depend on the place of the point, through a probability kernel $K$ from $S$ to $M$ (@def:cexp-kernel).

::: theorem thm:ppp-marking (Marking theorem)
Let $N$ be a Poisson point process on $S$ with the points $X_i$ and the intensity $\Lambda$. Suppose that, given $\kappa, X_1, X_2, \ldots$, the marks $Y_1, Y_2, \ldots$ are conditionally independent and $Y_i$ has the law $K(X_i, \cdot)$. Then the pairs $(X_i, Y_i)$ form a Poisson point process on $S \times M$ with the intensity $\hat\Lambda$ given by
$$ \hat\Lambda(A \times B) = \int_A K(x, B) \, \Lambda(dx) . $$ {#eq:ppp-marked-intensity}
If $K(x, \cdot) = \nu$ for each $x$, then $\hat\Lambda = \Lambda \otimes \nu$.
:::

::: proof
For a Borel set $C \subseteq S \times M$ let $\hat\Lambda(C) = \int K(x, \{y : (x, y) \in C\}) \, \Lambda(dx)$. This is a measure, it satisfies @eq:ppp-marked-intensity, and it is σ-finite, since $\hat\Lambda(S_n \times M) = \Lambda(S_n)$. For measurable $g \ge 0$ on $S \times M$ the integral is $\int g \, d\hat\Lambda = \int \int g(x, y) \, K(x, dy) \, \Lambda(dx)$, first for indicators, then for simple functions and by monotone convergence for all $g \ge 0$.

Let $\hat N$ be the point process of the pairs, and put $e^{-F(x)} = \int e^{-g(x, y)} \, K(x, dy) \in [0, 1]$, with $F(x) = \infty$ when the integral is $0$. Given the points, the marks are independent, so
$$ \mathbb{E}\Big[\exp\Big(-\int g \, d\hat N\Big) \Bigm| \kappa, X_1, X_2, \ldots\Big] = \prod_{i=1}^{\kappa} e^{-F(X_i)} = \exp\Big(-\int F \, dN\Big) . $$
For $\kappa = \infty$ use the finite products and dominated convergence. By @eq:ppp-laplace,
$$ L_{\hat N}(g) = \exp\Big(-\int (1 - e^{-F(x)}) \, \Lambda(dx)\Big) = \exp\Big(-\int \int (1 - e^{-g(x, y)}) \, K(x, dy) \, \Lambda(dx)\Big) = \exp\Big(-\int (1 - e^{-g}) \, d\hat\Lambda\Big) . $$
By @prop:ppp-laplace, $\hat N$ is a Poisson point process with the intensity $\hat\Lambda$.
:::

A process with such marks is a **marked Poisson process**. Thinning is the case $M = \{0, 1\}$. Marks for a given kernel exist by @thm:kext-ionescu-tulcea. Its first term is the whole sequence $(\kappa, X_1, X_2, \ldots)$, an element of a Polish space $D$. The next terms are $Y_1, Y_2, \ldots$ in $M$, and the state space is the disjoint union of $D$ and $M$.

::: example ex:ppp-quake-marks (Magnitudes as marks)
Take the earthquakes of the opening as points in time with the magnitudes as marks. Suppose that the marks are independent of the times with one law $\nu$. Of the $457$ earthquakes $30$ have a magnitude of $8$ or more, so estimate $\nu([8, \infty)) = 30/457$. By @thm:ppp-marking the intensity of the great earthquakes in time is $\frac{457}{30} \cdot \frac{30}{457} = 1$ a year, and they are independent of the smaller ones. A year has no great earthquake with the probability $e^{-1} = 0.368$. So we expect $11.0$ such years in $30$, and the catalogue has $9$. @fig:ppp-marks shows the marks as heights.
:::

::: figure fig:ppp-marks {fig=p4-ppp-marks width=1.0 panels=2}
Points in time with marks as heights. (a) A simulated Poisson process of rate $2$ on $[0, 20]$ with independent exponential marks of mean $1$, from numpy seed $4$. (b) The $457$ earthquakes with their magnitudes. The $30$ of magnitude $8$ or more are the larger dots.
:::

## Sums over the points

A marked process is often used through a sum: the total of the claims, or the light of all the stars at one place. **Campbell's theorem** gives the law of such a sum.

::: theorem thm:ppp-campbell (Campbell's theorem)
Let $N$ be a point process on $S$ with the intensity $\Lambda$ and the points $X_i$, and let $f \colon S \to \mathbb{R}$ be measurable.

1. If $f \ge 0$ or $\int \lvert f \rvert \, d\Lambda < \infty$, then $\mathbb{E}\big[\sum_i f(X_i)\big] = \int f \, d\Lambda$. In the second case the sum converges absolutely almost surely.

Let $N$ also be a Poisson point process with a σ-finite $\Lambda$.

2. If $f$ and $g$ are integrable and square integrable for $\Lambda$, then
$$ \operatorname{Var}\Big(\sum_i f(X_i)\Big) = \int f^2 \, d\Lambda , \qquad \operatorname{Cov}\Big(\sum_i f(X_i), \sum_i g(X_i)\Big) = \int f g \, d\Lambda . $$
3. If $\int \min(\lvert f \rvert, 1) \, d\Lambda < \infty$, the sum converges absolutely almost surely, and for each real $\theta$
$$ \mathbb{E}\Big[\exp\Big(i \theta \sum_i f(X_i)\Big)\Big] = \exp\Big(\int (e^{i \theta f} - 1) \, d\Lambda\Big) . $$ {#eq:ppp-campbell-chf}
If the integral is infinite, then $\sum_i \lvert f(X_i) \rvert = \infty$ almost surely.
4. If $f \ge 0$, then $\mathbb{E}\big[\exp(-\sum_i f(X_i))\big] = \exp\big(-\int (1 - e^{-f}) \, d\Lambda\big)$.
:::

::: proof
Part 4 is @prop:ppp-laplace, and it is in the statement to have the formulas in one place.

*Part 1.* For $f = \mathbf{1}_A$ this is the definition of $\Lambda$. It extends to simple $f \ge 0$ by linearity, and to all $f \ge 0$ by monotone convergence, inside and outside the expectation. If $\int \lvert f \rvert \, d\Lambda < \infty$, then $\sum_i \lvert f(X_i) \rvert$ has a finite mean, so it is finite almost surely. Subtract the formulas for $f^+$ and $f^-$.

*Part 2.* Let first $f = \sum_j a_j \mathbf{1}_{A_j} \ge 0$ be simple with disjoint $A_j$ of finite mass. The counts $N(A_j)$ are independent with the variances $\Lambda(A_j)$, so the variance of $\sum_j a_j N(A_j)$ is $\sum_j a_j^2 \Lambda(A_j) = \int f^2 \, d\Lambda$. With part 1,
$$ \mathbb{E}\Big[\Big(\int f \, dN\Big)^2\Big] = \int f^2 \, d\Lambda + \Big(\int f \, d\Lambda\Big)^2 . $$
For a general $f \ge 0$ take simple $f_n \uparrow f$. Each positive value of $f_n$ is taken on a set of finite mass, since $f$ is integrable. Both sides converge by monotone convergence, which proves the formula for $f$. For a real $f$, the sets $\{f > 0\}$ and $\{f < 0\}$ are disjoint. So $\int f^+ \, dN$ and $\int f^- \, dN$ are independent by @prop:ppp-restriction, and the variance of their difference is $\int (f^+)^2 \, d\Lambda + \int (f^-)^2 \, d\Lambda = \int f^2 \, d\Lambda$. The covariance follows from $\operatorname{Cov}(U, V) = \frac14 (\operatorname{Var}(U + V) - \operatorname{Var}(U - V))$.

*Part 3, convergence.* Let $W = \sum_i \lvert f(X_i) \rvert \in [0, \infty]$. As $\theta \downarrow 0$ we have $e^{-\theta W} \to \mathbf{1}\{W < \infty\}$, so by @eq:ppp-laplace and dominated convergence
$$ \mathbb{P}(W < \infty) = \lim_{\theta \downarrow 0} \exp\Big(-\int (1 - e^{-\theta \lvert f \rvert}) \, d\Lambda\Big) . $$
For $0 < \theta \le 1$ and $a \ge 0$ we have $1 - e^{-\theta a} \le \min(a, 1)$. If $\int \min(\lvert f \rvert, 1) \, d\Lambda < \infty$, dominated convergence gives the limit $e^0 = 1$. On the other hand $1 - e^{-\theta a} \ge (1 - e^{-\theta}) \min(a, 1)$: for $a \ge 1$ this is clear, and for $a \le 1$ the left side is concave in $a$, with equality at $a = 0$ and $a = 1$. So if $\int \min(\lvert f \rvert, 1) \, d\Lambda = \infty$, the right side is $0$ for each $\theta$.

*Part 3, the characteristic function.* Let $f = \sum_j a_j \mathbf{1}_{A_j}$ be simple with disjoint $A_j$ of finite mass. By @prop:chf-table and independence, the left side of @eq:ppp-campbell-chf is $\prod_j \exp(\Lambda(A_j)(e^{i \theta a_j} - 1))$, which is the right side. For a general $f$ take simple $f_n \to f$ with $\lvert f_n \rvert \le \lvert f \rvert$. The sets where $f_n$ takes a nonzero value have finite mass, since $\int \min(\lvert f_n \rvert, 1) \, d\Lambda < \infty$. On the event $W < \infty$, $\sum_i f_n(X_i) \to \sum_i f(X_i)$ by dominated convergence for sums. So the left sides converge. On the right, $\lvert e^{i \theta f_n} - 1 \rvert \le \min(2, \lvert \theta f_n \rvert) \le (2 + \lvert \theta \rvert) \min(\lvert f \rvert, 1)$, and dominated convergence applies again.
:::

::: example ex:ppp-shot-noise (Shot noise)
Electrons arrive at an electrode at the points $X_i$ of a homogeneous Poisson process of rate $\lambda$ on $\mathbb{R}$. An electron that arrives at the time $x$ adds the current $h(t - x)$ at the time $t$, with $h(s) = 0$ for $s < 0$. The total current is
$$ I(t) = \sum_i h(t - X_i) . $$
If $h$ is integrable and square integrable, @thm:ppp-campbell with $f(x) = h(t - x)$ gives
$$ \mathbb{E}[I(t)] = \lambda \int_0^\infty h(s) \, ds , \quad \operatorname{Var}(I(t)) = \lambda \int_0^\infty h(s)^2 \, ds , \quad \operatorname{Cov}(I(t), I(t + u)) = \lambda \int_0^\infty h(s) h(s + u) \, ds $$
for $u \ge 0$. For $h(s) = e^{-s}$, $s \ge 0$, and $\lambda = 5$ these are $5$, $2.5$ and $2.5 e^{-u}$. The Go function `ShotNoise` simulates $(I(0), I(1))$ in $10^4$ runs with seed $3$, with the electrons from the time $-20$ on. The mean is $5.034$, the variance $2.480$ and the covariance $0.913$, against $5$, $2.5$ and $0.920$. @fig:ppp-shot-noise shows a path.
:::

::: figure fig:ppp-shot-noise {fig=p4-ppp-shot-noise width=1.0}
Simulated shot noise with $h(s) = e^{-s}$ and the rate $5$, from numpy seed $6$. The ticks are the arrivals. The current jumps by $1$ at each arrival and decays between them. The dashed line is the mean $5$, and the band is one standard deviation $\sqrt{2.5}$ on each side.
:::

The fluctuations of $I$ relative to its mean are of the order $1/\sqrt{\lambda}$. With $h$ known, the mean and the variance of a measured current give the rate and the size of one jump: for jumps of the size $q$ the mean is $q \lambda \int h$ and the variance is $q^2 \lambda \int h^2$, so their ratio gives $q$.

::: check chk:ppp-campbell
1. In @ex:ppp-shot-noise let the $i$th electron add $Y_i h(t - X_i)$, with independent marks $Y_i$ of the law $\nu$. Find the mean and the variance of the current.
2. Let $N$ be homogeneous of rate $1$ on $[1, \infty)$. For which $a > 0$ is $\sum_i X_i^{-a}$ finite almost surely? For which $a$ has it a finite mean?
3. Does part 2 of @thm:ppp-campbell hold for the process of $n$ independent points of @ex:ppp-binomial-process?
:::
