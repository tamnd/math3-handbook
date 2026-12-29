---
title: The lemmas of Borel and Cantelli
---

The two lemmas of Borel and Cantelli of P1 decide whether infinitely many of a sequence of events happen. The first lemma needs no independence. The second one needs mutual independence in P1, and this section shows that pairwise independence is enough, and even less. The example is the one of the opening: long runs of heads.

::: example ex:indep-run-events (Runs that start at $n$)
Toss a fair coin forever. For $c > 0$ and $n \ge 2$ put $r_n = \lceil c \log_2 n \rceil$, and let $A_n$ be the event that the tosses $n, n + 1, \ldots, n + r_n - 1$ are all heads: a run of at least $r_n$ heads starts at $n$. Put $A_1 = \varnothing$. Then $\mathbb{P}(A_n) = 2^{-r_n}$, and
$$ n^{-c} / 2 \le 2^{-r_n} \le n^{-c} . $$
So $\sum_n \mathbb{P}(A_n)$ is finite for $c > 1$ and infinite for $c \le 1$.

On one sequence of tosses with seed $5$, the program counts the $n$ in $[2, N]$ for which $A_n$ happens, and it compares the count with its mean $\sum_{n \le N} 2^{-r_n}$.

| $N$ | count, $c = 0.8$ | mean, $c = 0.8$ | count, $c = 1.2$ | mean, $c = 1.2$ |
| --- | --- | --- | --- | --- |
| $10^2$ | $5$ | $5.19$ | $2$ | $1.88$ |
| $10^3$ | $18$ | $10.62$ | $6$ | $2.40$ |
| $10^4$ | $30$ | $18.81$ | $6$ | $2.74$ |
| $10^5$ | $34$ | $32.15$ | $6$ | $2.95$ |
| $10^6$ | $43$ | $53.69$ | $6$ | $3.08$ |
| $10^7$ | $82$ | $86.33$ | $6$ | $3.16$ |

For $c = 1.2$ the count stops at $6$ after $N = 1000$, and the mean converges. For $c = 0.8$ the count keeps growing, near its mean, which grows like $N^{0.2}$.
:::

@fig:indep-runs draws the two counts against $\log_2 N$, with their means.

::: figure fig:indep-runs {fig=p3-indep-runs width=0.8}
The number of $n \le N$ for which a run of $r_n = \lceil c \log_2 n \rceil$ heads starts at $n$, against $\log_2 N$, for $c = 0.8$ and $c = 1.2$. The tosses come from the generator of Python with seed $5$, so they differ from the tosses of the table. The dashed curves are the means $\sum_{n \le N} 2^{-r_n}$. For $c = 0.8$ the count follows its mean upwards. For $c = 1.2$ the count stops after a few events.
:::

For $c > 1$ the first lemma explains the table. P1 proved it, @thm:borel-cantelli-first, and N6 has it for each measure (@prop:mct-borel-cantelli): if $\sum_n \mathbb{P}(A_n) < \infty$, then $\mathbb{P}(\limsup_n A_n) = 0$. The proof is one line. The number of events that happen is $N_\infty = \sum_n \mathbf{1}_{A_n}$, and by monotone convergence $\mathbb{E}[N_\infty] = \sum_n \mathbb{P}(A_n) < \infty$, so $N_\infty < \infty$ almost surely.

For $c \le 1$ the series diverges, but the second lemma of P1 does not apply: the events $A_n$ and $A_{n+1}$ use overlapping tosses, and they are not independent. The two events of @pit:indep-overlap overlap in the same way.

## The second lemma with less independence

The proof of the second lemma in P1 uses the product rule for infinitely many events. The next proof uses only means and variances, through Chebyshev's inequality. Let $N_n = \sum_{k \le n} \mathbf{1}_{A_k}$ be the number of the events $A_1, \ldots, A_n$ that happen, and let $m_n = \mathbb{E}[N_n] = \sum_{k \le n} \mathbb{P}(A_k)$.

::: theorem thm:indep-borel-cantelli-pairwise (The second lemma for pairwise independent events)
1. Suppose that $m_n \to \infty$ and $\operatorname{Var}(N_n) / m_n^2 \to 0$. Then $N_n / m_n \to 1$ in probability, and $\mathbb{P}(\limsup_n A_n) = 1$.
2. If the events $A_n$ are pairwise independent and $\sum_n \mathbb{P}(A_n) = \infty$, then $\operatorname{Var}(N_n) \le m_n$, and so $\mathbb{P}(\limsup_n A_n) = 1$.
:::

::: proof
For part 1, Chebyshev's inequality (@thm:chebyshev-inequality) gives for each $\varepsilon > 0$
$$ \mathbb{P}\big( |N_n - m_n| \ge \varepsilon m_n \big) \le \frac{\operatorname{Var}(N_n)}{\varepsilon^2 m_n^2} \to 0 , $$
and this is $N_n / m_n \to 1$ in probability. Let $N_\infty = \lim_n N_n$ be the number of all the events that happen, so $\limsup_n A_n = \{N_\infty = \infty\}$. Fix $K$. For each $n$ with $m_n \ge 2K$, the event $\{N_n \ge m_n / 2\}$ is contained in $\{N_\infty \ge K\}$. So
$$ \mathbb{P}(N_\infty \ge K) \ge \mathbb{P}(N_n \ge m_n / 2) \ge 1 - \frac{4 \operatorname{Var}(N_n)}{m_n^2} \to 1 , $$
and $\mathbb{P}(N_\infty \ge K) = 1$ for each $K$. The events $\{N_\infty \ge K\}$ decrease to $\{N_\infty = \infty\}$ as $K \to \infty$, so this event has the probability $1$.

For part 2, the indicators $\mathbf{1}_{A_k}$ are pairwise independent, so by @prop:indep-variance-pairwise
$$ \operatorname{Var}(N_n) = \sum_{k \le n} \mathbb{P}(A_k) \big(1 - \mathbb{P}(A_k)\big) \le m_n . $$
So $\operatorname{Var}(N_n) / m_n^2 \le 1 / m_n \to 0$, and part 1 applies.
:::

::: lean thm:indep-borel-cantelli-pairwise
:::

Part 1 does not need any independence; it needs only that the count $N_n$ is close to its mean. In @ex:indep-run-events the program computes the exact variance of the count for $c = 0.8$. The ratio $\operatorname{Var}(N_n) / m_n^2$ is $0.228$ at $n = 10^3$, $0.141$ at $n = 10^4$ and $0.087$ at $n = 10^5$, and it falls to $0$. The next proposition proves this.

::: proposition prop:indep-runs-io (Runs of length $c \log_2 n$)
Let $A_n$ be the events of @ex:indep-run-events. With probability $1$, infinitely many $A_n$ happen for $c < 1$, and only finitely many for $c > 1$.
:::

::: proof
For $c > 1$, $\sum_n \mathbb{P}(A_n) \le \sum_n n^{-c} < \infty$, and @thm:borel-cantelli-first applies.

Let $c < 1$. The event $A_k$ depends on the tosses in the window $[k, k + r_k - 1]$. For $j, k \le n$ the lengths are at most $r_n$, so two windows with $|j - k| \ge r_n$ are disjoint. Then $A_j$ and $A_k$ are independent by @thm:indep-grouping, and $\operatorname{Cov}(\mathbf{1}_{A_j}, \mathbf{1}_{A_k}) = 0$. For the other pairs, $\operatorname{Cov}(\mathbf{1}_{A_j}, \mathbf{1}_{A_k}) \le \mathbb{P}(A_j \cap A_k) \le \mathbb{P}(A_k)$. For each $k$ there are at most $2 r_n - 1$ indices $j$ with $|j - k| < r_n$, so
$$ \operatorname{Var}(N_n) = \sum_{j, k \le n} \operatorname{Cov}(\mathbf{1}_{A_j}, \mathbf{1}_{A_k}) \le (2 r_n - 1) \, m_n . $$
The mean grows like a power of $n$: $m_n \ge \frac12 \sum_{k=2}^{n} k^{-c} \ge \frac12 \int_2^{n} t^{-c} \, dt$, which is at least a constant times $n^{1-c}$ for large $n$. And $r_n \le c \log_2 n + 1$. So $\operatorname{Var}(N_n) / m_n^2 \le (2 r_n - 1) / m_n \to 0$, and part 1 of @thm:indep-borel-cantelli-pairwise applies.
:::

::: lean prop:indep-runs-io
:::

## The longest run

Let $L_n$ be the length of the longest run of heads in the first $n$ tosses. The opening figure suggests that $L_n$ is close to $\log_2 n$. The two lemmas prove it.

::: proposition prop:indep-longest-run (The longest run of heads)
For fair tosses, $L_n / \log_2 n \to 1$ almost surely.
:::

::: proof
Fix $\varepsilon \in (0, 1)$.

The upper bound. Suppose that $L_n \ge (1 + \varepsilon) \log_2 n$ for infinitely many $n$. For each such $n$, a run of at least $\lceil (1 + \varepsilon) \log_2 n \rceil$ heads starts at some place $k_n \le n$. Since $\log_2 k_n \le \log_2 n$, the event $A_{k_n}$ of @ex:indep-run-events with $c = 1 + \varepsilon$ happens. The runs get longer as $n$ grows, and a run that starts at a fixed place is finite with probability $1$. So infinitely many distinct places $k_n$ appear, and infinitely many $A_k$ happen. By @prop:indep-runs-io this has the probability $0$. So $\limsup_n L_n / \log_2 n \le 1 + \varepsilon$ almost surely.

The lower bound. Let $\ell = \lceil (1 - \varepsilon) \log_2 n \rceil$, and cut the first $n$ tosses into $\lfloor n / \ell \rfloor$ disjoint blocks of length $\ell$. If $L_n < \ell$, no block is all heads. The blocks are independent by @thm:indep-grouping, so
$$ \mathbb{P}(L_n < \ell) \le (1 - 2^{-\ell})^{\lfloor n/\ell \rfloor} \le \exp\big( - 2^{-\ell} \lfloor n/\ell \rfloor \big) . $$
Now $2^{-\ell} \ge n^{-(1 - \varepsilon)} / 2$ and $\lfloor n/\ell \rfloor \ge n / (2\ell)$ for large $n$, so the exponent is at most $-n^{\varepsilon} / (4\ell)$. Since $\ell \le \log_2 n + 1$, these bounds have a finite sum over $n$. By @thm:borel-cantelli-first, $L_n \ge (1 - \varepsilon) \log_2 n$ for all large $n$, almost surely.

Take $\varepsilon = 1/j$ for $j = 2, 3, \ldots$; a countable intersection of events of probability $1$ has probability $1$.
:::

::: lean prop:indep-longest-run
:::

::: algorithm alg:indep-longest-run (The longest run of heads) {lean="none: checked by the Go tests"}
Input: tosses $x_1, \ldots, x_n$, each a head or a tail.

1. Put $\mathit{best} = 0$ and $\mathit{cur} = 0$.
2. For $i$ from $1$ to $n$: if $x_i$ is a head, add $1$ to $\mathit{cur}$ and put $\mathit{best} = \max(\mathit{best}, \mathit{cur})$; else put $\mathit{cur} = 0$.
3. Return $\mathit{best}$.

The exact law of $L_n$ comes from the place of the first tail. Let $q_n = \mathbb{P}(L_n < m)$. Then $q_n = 1$ for $n < m$, and $q_n = \sum_{j=1}^{m} 2^{-j} q_{n-j}$ for $n \ge m$: the first tail is at place $j \le m$, after $j - 1$ heads, with the probability $2^{-j}$.
:::

```go file=examples/P3/zeroone/zeroone.go region=longest
best, cur := 0, 0
for _, h := range xs {
    if h {
        cur++ // the run that ends here grows by one
        best = max(best, cur)
    } else {
        cur = 0 // a tail ends the run
    }
}
return best
```

```go file=examples/P3/zeroone/zeroone.go region=norun
if m <= 0 {
    return 0
}
q := make([]float64, n+1)
for i := 0; i <= n; i++ {
    if i < m {
        q[i] = 1 // too short for a run of m heads
        continue
    }
    s, w := 0.0, 0.5
    for j := 1; j <= m; j++ {
        s += w * q[i-j] // j-1 heads, then the first tail at place j
        w /= 2
    }
    q[i] = s
}
return q[n]
```

::: example ex:indep-longest-run-numbers (The longest run in numbers)
The program checks the recursion against a count of all $2^n$ sequences for $n \le 16$. For $n = 100$ the exact mean is $\mathbb{E}[L_{100}] = 5.9918$, and $20000$ simulated sequences with seed $1$ give the mean $5.9989$. The exact means for $n = 10, 100, 1000$ are $2.80$, $5.99$ and $9.30$, while $\log_2 n$ is $3.32$, $6.64$ and $9.97$. For $n = 2^{20}$ the mean is $19.33$, $\mathbb{P}(L_n \ge 23) = 0.061$ and $\mathbb{P}(L_n \le 17) = 0.135$. The mean is close to $\log_2 n - \frac23$, and the spread does not grow with $n$.

On three long sequences the program finds these values of $L_n$:

| $n$ | seed $2$ | seed $3$ | seed $4$ | $\log_2 n$ |
| --- | --- | --- | --- | --- |
| $10^3$ | $10$ | $8$ | $9$ | $9.97$ |
| $10^4$ | $11$ | $12$ | $10$ | $13.29$ |
| $10^5$ | $17$ | $18$ | $18$ | $16.61$ |
| $10^6$ | $20$ | $18$ | $19$ | $19.93$ |
| $10^7$ | $32$ | $23$ | $22$ | $23.25$ |

The sequence with seed $2$ has a run of $32$ heads that ends at toss $4506908$. By the union bound, $\mathbb{P}(L_{10^7} \ge 32) \le 10^7 \cdot 2^{-32} \approx 0.002$, so this is a rare event, and it does not contradict the proposition. The ratio $L_n / \log_2 n$ tends to $1$, while $L_n - \log_2 n$ keeps a spread of a few units for each $n$.
:::

::: check chk:indep-borel-cantelli
1. Let $A_n$ be independent with $\mathbb{P}(A_n) = 1/(n \log n)$ for $n \ge 2$. Do infinitely many happen?
2. In part 1 of @thm:indep-borel-cantelli-pairwise, take $A_n = A$ for all $n$, with $\mathbb{P}(A) = \frac12$. Compute $m_n$ and $\operatorname{Var}(N_n) / m_n^2$. Which hypothesis fails?
3. About how long is the longest run of heads in $10^9$ fair tosses?
:::
