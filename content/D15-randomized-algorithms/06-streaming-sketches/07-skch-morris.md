---
title: Approximate counting
---

The simplest stream question is its length $N$. An exact counter up to $N$ needs $\lceil \log_2(N+1) \rceil$ bits (@exr:skch-exact-count). In 1978 Robert Morris described an approximate counter with $O(\log\log N)$ bits [@morris1978]. This chapter uses its form with base $2$: the register grows by $1$ with a probability that halves each time the register grows. In this section $n$ is the number of items counted so far, and $X_n$ is the state after $n$ items.

::: algorithm alg:skch-morris (The Morris counter)
The state is an integer $X \ge 0$.

1. Start with $X = 0$.
2. For each item: with probability $2^{-X}$, add $1$ to $X$; otherwise leave $X$ unchanged.
3. At the end, report $2^X - 1$.
:::

This is a **Morris counter**. The coin of step 2 asks whether $X$ fair bits are all $0$; in the code below a random number below $2^x$ plays this part.

```go file=examples/D15/sketch/sketch.go region=morris
// MorrisStep adds 1 to the counter x with probability 2^-x (for x < 63).
func MorrisStep(x int, r *rand.Rand) int {
    if x < 63 && r.Uint64N(uint64(1)<<x) == 0 {
        return x + 1
    }
    return x
}
```

The first item always raises $X$ from $0$ to $1$. The second raises it to $2$ with probability $1/2$. After $n$ items, $X_n$ has a law on $\{1, \dots, n\}$ for $n \ge 1$, and the chapter code computes it exactly with rational numbers. For $n = 8$ it is
$$
\begin{aligned}
    &\mathbb{P}(X_8 = 1) = \tfrac{1}{128}, \quad
    \mathbb{P}(X_8 = 2) = \tfrac{2059}{8192}, \quad
    \mathbb{P}(X_8 = 3) = \tfrac{137277}{262144}, \\
    &\mathbb{P}(X_8 = 4) = \tfrac{832211}{4194304}, \quad
    \mathbb{P}(X_8 = 5) = \tfrac{614269}{33554432},
    \end{aligned}
$$
and $\mathbb{P}(X_8 \ge 6) = 15211/2^{25}$, below $0.00046$. The report $2^{X_8} - 1$ has the mean $8$ exactly. @fig:skch-morris shows the law.

::: figure fig:skch-morris {fig=d15-skch-morris width=0.85}
Left: the exact law of the Morris counter $X_8$ after $8$ items; the values $6$, $7$ and $8$ have probabilities too small to see. Right: the mean of the report $2^{X_n} - 1$, which is exactly $n$, with the band of one standard deviation $\sqrt{n(n-1)/2}$, for $n = 1, \dots, 30$.
:::

::: proposition prop:skch-morris (Mean and variance of the Morris counter) {lean="none: planned for Math3/D15/Ch06Streaming.lean, which is not written yet; an exercise checks one step"}
Let $X_n$ be the state of @alg:skch-morris after $n$ items. Then
$$
\mathbb{E}\bigl[2^{X_n} - 1\bigr] = n, \qquad
    \mathrm{Var}\bigl(2^{X_n} - 1\bigr) = \frac{n(n-1)}{2} .
$$
For every $\lambda > 0$, $\mathbb{P}\bigl(X_n \ge \log_2(n+1) + \lambda\bigr) \le 2^{-\lambda}$.
:::

::: proof
Let $\psi$ be a function on the integers. Given $X_n = x$, the next state is $x + 1$ with probability $2^{-x}$ and $x$ otherwise. By @thm:total-probability, $X_{n+1}$ has the law
$$
\mathbb{E}\,\psi(X_{n+1}) = \sum_x \mathbb{P}(X_n = x)
    \bigl((1 - 2^{-x})\,\psi(x) + 2^{-x} \psi(x+1)\bigr) .
$$
For $\psi(x) = 2^x$ the bracket is $2^x - 1 + 2 = 2^x + 1$. For $\psi(x) = 4^x$ it is $4^x - 2^x + 4 \cdot 2^x = 4^x + 3 \cdot 2^x$. Hence
$$
\mathbb{E}\,2^{X_{n+1}} = \mathbb{E}\,2^{X_n} + 1, \qquad
    \mathbb{E}\,4^{X_{n+1}}
    = \mathbb{E}\,4^{X_n} + 3\,\mathbb{E}\,2^{X_n} .
$$
Since $X_0 = 0$, induction on $n$ gives $\mathbb{E}\,2^{X_n} = n + 1$. Then the second recursion gives
$$
\mathbb{E}\,4^{X_n} = 1 + 3\sum_{j=0}^{n-1} (j + 1)
    = 1 + \frac{3n(n+1)}{2} .
$$
So $\mathrm{Var}(2^{X_n}) = 1 + \frac{3n(n+1)}{2} - (n+1)^2 = \frac{n(n-1)}{2}$, and subtracting $1$ does not change the variance.

For the tail, $X_n \ge \log_2(n+1) + \lambda$ means $2^{X_n} \ge 2^\lambda(n+1)$. By Markov's inequality (@thm:markov-inequality) this has probability at most $\mathbb{E}\,2^{X_n}/(2^\lambda(n+1)) = 2^{-\lambda}$.
:::

For $n = 8$ the proposition gives $\mathbb{E}\,2^{X_8} = 9$, $\mathbb{E}\,4^{X_8} = 109$ and the variance $28$, and the exact law above agrees. The tests of the chapter check the mean and the variance from the exact laws for all $n \le 30$.

The memory follows from the tail bound. With probability at least $1 - 2^{-\lambda}$ the state $X_n$ is an integer below $\log_2(n+1) + \lambda$, so it fits in $\lceil \log_2(\log_2(n+1) + \lambda + 1) \rceil$ bits. This is $\log_2\log_2 n + O(1)$ bits for a fixed $\lambda$. For $n = 2^{32}$ and $\lambda = 10$, it is $6$ bits. With $\lambda = \log_2 n$, the probability is at least $1 - 1/n$, and the state is below $2\log_2(n + 1)$, which still takes $\log_2\log_2 n + O(1)$ bits.

One counter has a standard deviation of about $n/\sqrt{2}$, so its report is often off by a constant factor. Run $\ell$ independent counters and take the mean $A$ of their reports. Then $\mathrm{Var}A = n(n-1)/(2\ell) \le n^2/(2\ell)$, and by Chebyshev's inequality $\mathbb{P}(|A - n| > \varepsilon n) \le 1/(2\ell\varepsilon^2)$. This is at most $1/4$ for $\ell \ge 2/\varepsilon^2$. The median of $g$ such means, with $g \ge 8\ln(1/\delta)$ odd, is within $\varepsilon n$ with probability at least $1 - \delta$, by @prop:bins-median-trick. A counter with base $1 + a$ in place of $2$ gives another trade between memory and accuracy (@exr:skch-base).

::: check chk:skch-morris

1. Give the law of $X_2$, and check that $\mathbb{E}\,2^{X_2} = 3$.
2. How many counters does the mean need for $\varepsilon = 0.1$ before the median trick?
3. Why can $X_n$ never exceed $n$?
:::
