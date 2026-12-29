---
title: Uses of the strong law
---

The strong law turns a long run of one experiment into a fixed number. This section shows four places where that number is the answer. They are the rate of a stream of events, the shape of a law, the information in a source, and the size of the swings of a random walk.

## Renewal counts

::: example ex:slaw-renewal-gamma (A machine with spare parts)
A part fails after a random time and is replaced at once by a new one. Let the lifetimes $T_1, T_2, \ldots$ be i.i.d. with the gamma law of shape $2$ and the mean $\mu = 2$, a sum of two exponential times with the mean $1$. Let $N_t$ be the number of replacements by the time $t$. With the seed $10$, the program prints:

| $t$ | $10$ | $10^2$ | $10^3$ | $10^4$ | $10^5$ |
| --- | --- | --- | --- | --- | --- |
| $N_t / t$ | $0.4000$ | $0.4500$ | $0.5230$ | $0.5020$ | $0.4989$ |

The rate tends to $1/\mu = 0.5$. With exponential lifetimes of the mean $1$ and the seed $21$, the rates are $1.0000$, $0.8000$, $0.9460$, $0.9812$ and $0.9979$, and they tend to $1$. @fig:slaw-renewal draws $N_t / t$ for the gamma lifetimes.
:::

::: figure fig:slaw-renewal {fig=p3-slaw-renewal width=1.0 panels=2}
Renewal counts with gamma lifetimes of shape $2$ and the mean $2$. (a) The count $N_t$ for $t \le 20$ as a staircase, with a tick at each replacement time. (b) The rate $N_t / t$ against $\log_{10} t$ for five seeded paths, with the line $1/\mu = 0.5$ (dashed).
:::

::: proposition prop:slaw-renewal (Renewal counts)
Let $T_1, T_2, \ldots$ be i.i.d. and positive, with the finite mean $\mu$. Let $S_n = T_1 + \cdots + T_n$ and $N_t = \max\{n \ge 0 : S_n \le t\}$, with $S_0 = 0$. Then
$$ \frac{N_t}{t} \to \frac{1}{\mu} \quad \text{almost surely, as } t \to \infty . $$
:::

::: proof
By @prop:slaw-iid-truncation, $S_n / n \to \mu$ on an event $E$ of probability $1$. Fix a point of $E$. Since $\mu > 0$, $S_n \to \infty$, so $N_t$ is finite. Each $S_n$ is finite, so $N_t \ge n$ once $t \ge S_n$, and $N_t \to \infty$. By the definition of $N_t$,
$$ S_{N_t} \le t < S_{N_t + 1} , \quad \text{so} \quad \frac{S_{N_t}}{N_t} \le \frac{t}{N_t} < \frac{S_{N_t + 1}}{N_t + 1} \cdot \frac{N_t + 1}{N_t} $$
for $N_t \ge 1$. Both ends tend to $\mu$, since $N_t \to \infty$ through the whole numbers. So $t / N_t \to \mu$.
:::

::: lean prop:slaw-renewal
:::

The rate $1/\mu$ needs no other property of the law of $T_1$. The study of $N_t$ beyond its rate is renewal theory, which P4 develops.

## The empirical distribution function

Let $X_1, X_2, \ldots$ be i.i.d. with the distribution function $F$. The empirical distribution function of the first $n$ values is
$$ F_n(x) = \frac1n \, \#\{k \le n : X_k \le x\} . $$
For each fixed $x$, the indicators $\mathbf{1}\{X_k \le x\}$ are i.i.d. with the mean $F(x)$, so $F_n(x) \to F(x)$ almost surely. The theorem below makes this uniform in $x$.

::: example ex:slaw-glivenko-uniform (Uniform samples)
Take $F(x) = x$ on $[0, 1]$ and let $D_n = \sup_x |F_n(x) - F(x)|$. With the seed $6$ the program gives:

| $n$ | $10$ | $10^2$ | $10^3$ | $10^4$ |
| --- | --- | --- | --- | --- |
| $D_n$ | $0.1860$ | $0.0608$ | $0.0186$ | $0.0084$ |
| $\sqrt{n} \, D_n$ | $0.588$ | $0.608$ | $0.587$ | $0.841$ |

The distance tends to $0$, and $\sqrt{n} \, D_n$ stays of the order $1$. So $D_n$ is of the order $1/\sqrt{n}$. @fig:slaw-glivenko draws $F_n$ and $F$ for three values of $n$.
:::

::: figure fig:slaw-glivenko {fig=p3-slaw-glivenko width=1.0 panels=3}
Empirical distribution functions $F_n$ (steps) of uniform samples against $F(x) = x$ (dashed), for $n = 10$, $100$ and $1000$ in the panels (a), (b) and (c). A vertical bar marks the point where $\lvert F_n - F \rvert$ is largest, and the panel title gives that largest gap $D_n$.
:::

::: proposition prop:slaw-glivenko-cantelli (Glivenko-Cantelli)
Let $X_1, X_2, \ldots$ be i.i.d. with the distribution function $F$. Then
$$ D_n = \sup_{x \in \mathbb{R}} |F_n(x) - F(x)| \to 0 \quad \text{almost surely.} $$
:::

::: proof
Write $F(x-) = \mathbb{P}(X_1 < x)$ and $F_n(x-)$ for the fraction of the $X_k$ with $X_k < x$. For each fixed $x$, the strong law (@prop:slaw-iid-truncation) for the indicators $\mathbf{1}\{X_k \le x\}$ and $\mathbf{1}\{X_k < x\}$ gives $F_n(x) \to F(x)$ and $F_n(x-) \to F(x-)$ almost surely.

Fix a whole number $m \ge 2$. For $j = 1, \ldots, m - 1$ let $x_j = \inf\{x : F(x) \ge j/m\}$, and put $x_0 = -\infty$ and $x_m = \infty$, with $F_n$ and $F$ equal to $0$ at $-\infty$, and $F_n(\infty-) = F(\infty-) = 1$. Each $x_j$ with $1 \le j \le m - 1$ is a real number, since $F$ tends to $0$ and $1$ at the ends. Since $F$ is continuous from the right, $F(x_j) \ge j/m$. For $x < x_{j+1}$ we have $F(x) < (j+1)/m$, so $F(x_{j+1}-) \le (j+1)/m$. Hence
$$ F(x_{j+1}-) - F(x_j) \le \frac1m \quad \text{for } j = 0, \ldots, m - 1 . $$
Let $x_j \le x < x_{j+1}$. Both $F_n$ and $F$ increase, so
$$ F_n(x) - F(x) \le F_n(x_{j+1}-) - F(x_j) \le F_n(x_{j+1}-) - F(x_{j+1}-) + \frac1m , $$
$$ F_n(x) - F(x) \ge F_n(x_j) - F(x_{j+1}-) \ge F_n(x_j) - F(x_j) - \frac1m . $$
So $D_n \le R_{n,m} + 1/m$, where $R_{n,m}$ is the largest of the numbers $|F_n(x_j) - F(x_j)|$ and $|F_n(x_j-) - F(x_j-)|$ for $1 \le j \le m - 1$. The ends $j = 0$ and $j = m$ add nothing, since $F_n$ and $F$ agree there. These are finitely many points, so $R_{n,m} \to 0$ almost surely, and $\limsup_n D_n \le 1/m$ almost surely. Intersect the events for $m = 2, 3, \ldots$.
:::

::: lean prop:slaw-glivenko-cantelli
:::

The supremum in $D_n$ is over all real $x$, but it is easy to compute. For a continuous $F$ and the sorted values $X_{(1)} \le \cdots \le X_{(n)}$, the gap is largest at a jump of $F_n$ or immediately before it. So
$$ D_n = \max_{1 \le i \le n} \max\Big( \frac{i}{n} - F(X_{(i)}), \; F(X_{(i)}) - \frac{i-1}{n} \Big) . $$
@alg:slaw-glivenko computes this.

::: algorithm alg:slaw-glivenko (The sup distance of an empirical law) {lean="none: checked by the Go tests"}
Sort the sample, then take the largest gap before and after each jump.

```go file=examples/P3/series/series.go region=glivenko
ys := append([]float64(nil), xs...)
sort.Float64s(ys)
n := float64(len(ys))
d := 0.0
for i, y := range ys {
    f := F(y)
    d = max(d, float64(i+1)/n-f, f-float64(i)/n) // after and before the jump
}
return d
```
:::

## The entropy of a source

::: example ex:slaw-entropy (A biased bit source)
A source sends independent bits, each $1$ with the probability $p = 0.2$. A message $x_1 \cdots x_n$ with $k$ ones has the probability $p(x_1 \cdots x_n) = 0.2^k \, 0.8^{n-k}$. Its information per bit is
$$ -\frac1n \log_2 p(X_1 \cdots X_n) = -\frac1n \sum_{i \le n} \log_2 p(X_i) , $$
an average of i.i.d. terms with the mean
$$ H = -0.2 \log_2 0.2 - 0.8 \log_2 0.8 = 0.7219 . $$
With the seed $20$ the program prints the averages $1.3219$, $0.7019$, $0.7519$, $0.7273$, $0.7236$ and $0.7216$ at $n = 10, 10^2, \ldots, 10^6$. By the strong law they tend to $H$ almost surely.
:::

The number $H$ is the entropy of the source. The example has a consequence for messages. Fix $\delta > 0$, and call a message typical when its information per bit is within $\delta$ of $H$. Each typical message has a probability between $2^{-n(H + \delta)}$ and $2^{-n(H - \delta)}$. The strong law, and already the weak law, gives that a long message is typical with a probability near $1$. Since the probabilities of the typical messages add up to at most $1$, there are at most $2^{n(H + \delta)}$ of them. So about $nH$ bits suffice to name a long message, not $n$. For $p = 0.2$ this saves more than a quarter of the bits. This is the start of Shannon's theory of coding.

## The rate of the strong law

For fair signs the strong law says $S_n / n \to 0$. How large is $S_n$ itself? For each fixed $n$, Chebyshev's inequality makes $|S_n|$ of the order $\sqrt{n}$ with a high probability. Over all $n$ at once, the path keeps returning to larger values, and the size of these swings is a little larger than $\sqrt{n}$.

::: example ex:slaw-lil-ratios (Swings of a random walk)
For fair signs the program prints $S_n / \sqrt{2 n \log \log n}$ at $n = 10^2, 10^3, \ldots, 10^7$:

| seed | $10^2$ | $10^3$ | $10^4$ | $10^5$ | $10^6$ | $10^7$ |
| --- | --- | --- | --- | --- | --- | --- |
| $11$ | $-0.916$ | $0.129$ | $-0.778$ | $-0.383$ | $0.014$ | $-0.002$ |
| $12$ | $-0.801$ | $0.064$ | $-0.427$ | $-1.047$ | $0.571$ | $0.775$ |
| $13$ | $-0.229$ | $-0.354$ | $-0.351$ | $0.037$ | $0.175$ | $0.286$ |

The ratios stay between about $-1$ and $1$. One value, $-1.047$, is a little outside. The theorem below allows this: for each $\varepsilon > 0$, only the values beyond $1 + \varepsilon$ in size must stop after a finite time. @fig:slaw-lil draws ten paths of the ratio.
:::

::: figure fig:slaw-lil {fig=p3-slaw-lil width=1.0}
The ratio $S_n / \sqrt{2 n \log \log n}$ for ten seeded paths of fair signs, against $\log_{10} n$ for $n$ from $10^2$ to $10^6$, with the lines $\pm 1$ (dashed). Most of the time the paths stay inside the band. Several cross $\pm 1$ for a while, which the theorem allows at finite $n$.
:::

::: proposition prop:slaw-lil (Law of the iterated logarithm) {lean="none: the book states the law here without a proof, and Mathlib does not have it"}
Let $X_1, X_2, \ldots$ be i.i.d. with the mean $0$ and the variance $\sigma^2 \in (0, \infty)$. Then, almost surely,
$$ \limsup_{n \to \infty} \frac{S_n}{\sqrt{2 \sigma^2 n \log \log n}} = 1 , \qquad \liminf_{n \to \infty} \frac{S_n}{\sqrt{2 \sigma^2 n \log \log n}} = -1 . $$
:::

This is the **law of the iterated logarithm**. Khinchin proved it for fair signs in 1924, and Hartman and Wintner proved it for all i.i.d. sequences with a finite variance in 1941. We state it without a proof. The proof joins the maximal inequality of @sec:slaw-maximal with sharp bounds for the tails of $S_n$, and P4 gives it through Brownian motion. In the terms of the strong law, it says that $S_n / n$ is of the size $\sqrt{2 \sigma^2 \log \log n / n}$ along the best times, and not larger.

The factor $\log \log n$ grows so slowly that a simulation cannot see it: for $n = 10^7$ we have $\log \log n = 2.78$. The ratios in @ex:slaw-lil-ratios agree with the theorem but cannot confirm it. The theorem is about every scale at once, and a computer sees only a few.

## The empirical law in statistics {#sec:slaw-link-p2 link=P2}

In P2, the [[empirical-distribution-function|empirical distribution function]] is the first estimate of an unknown law, and the [[glivenko-cantelli-theorem|Glivenko-Cantelli theorem]] says that it is uniformly close to the law for large samples. @prop:slaw-glivenko-cantelli proves this theorem from the strong law. The size $1/\sqrt{n}$ of @ex:slaw-glivenko-uniform is the next question. Kolmogorov found the law of $\sqrt{n} \, D_n$ for large $n$, and P2 uses it for a test of fit.

A [[consistent-estimator|consistent estimator]] is an estimator that tends to the true value. When it tends almost surely, the strong law is often the reason. The sample mean is an average of i.i.d. terms, and so is the sample second moment. The sample variance is a continuous function of the two, so it tends to $\sigma^2$ almost surely whenever $\mathbb{E}[X_1^2] < \infty$. The method of moments of P2 is consistent in this sense for the same reason.

::: check chk:slaw-uses
1. A bus comes every $T_k$ minutes, with i.i.d. $T_k$ uniform on $[5, 15]$. About how many buses come in $1000$ hours?
2. For a sample from a law with an atom at $0$, is $F_n(0-) \to F(0-)$ needed in the proof of @prop:slaw-glivenko-cantelli, or does $F_n(0) \to F(0)$ suffice?
3. A source sends the letters $a$, $b$ and $c$ independently with the probabilities $\frac12$, $\frac14$ and $\frac14$. What is its entropy $H$ in bits per letter?
:::
