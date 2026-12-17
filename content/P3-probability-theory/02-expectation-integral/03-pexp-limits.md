---
title: Limits and expectations
---

The opening example had $X_n \to 0$ almost surely and $\mathbb{E}[X_n] = 1$ for each $n$. A simulation with many paths shows both facts at once, and it also shows a third fact: the means converge, but to $1$ and not to the mean $0$ of the limit. In the limit, mass is lost, and no mass is gained.

::: example ex:pexp-spike-paths (The spikes on many paths)
Draw $20\,000$ values of $U$, with seed $20$, and look at the spike $X_n = n \, \mathbf{1}\{U < 1/n\}$ on each path. The table gives the fraction of paths with $X_n > \frac12$, the sample mean of $X_n$, and the fraction of paths with $X_k = 0$ for each $k$ from $n$ to $4n$.

| $n$ | $\mathbb{P}(X_n > \frac12)$ | mean of $X_n$ | $X_k = 0$ on $[n, 4n]$ |
| --- | --- | --- | --- |
| $16$ | $0.0652$ | $1.0432$ | $0.9348$ |
| $64$ | $0.0151$ | $0.9664$ | $0.9849$ |
| $256$ | $0.0037$ | $0.9600$ | $0.9962$ |

The first column falls like $1/n$, and the last column rises to $1$, so almost every path is $0$ from some index on. The sample mean stays near $1$. The few paths where $X_n \neq 0$ carry all of the mean, with the large value $n$.
:::

## The three convergence theorems

N6 proves three theorems that exchange a limit and an integral. On a probability space they read as follows. Let $X_1, X_2, \ldots$ and $X$ be random variables.

- Monotone convergence (@thm:mct-monotone). If $0 \le X_1 \le X_2 \le \cdots$ and $X_n \to X$ almost surely, then $\mathbb{E}[X_n] \to \mathbb{E}[X]$ in $[0, \infty]$.
- Fatou's lemma (@thm:mct-fatou). If $X_n \ge 0$, then $\mathbb{E}[\liminf_n X_n] \le \liminf_n \mathbb{E}[X_n]$.
- Dominated convergence (@thm:mct-dominated). If $X_n \to X$ almost surely and $|X_n| \le Y$ for each $n$ with $\mathbb{E}[Y] < \infty$, then $\mathbb{E}|X_n - X| \to 0$, and so $\mathbb{E}[X_n] \to \mathbb{E}[X]$.

Fatou's lemma explains the third fact of @ex:pexp-spike-paths. For $X_n \ge 0$ with $X_n \to X$ almost surely, the mean of the limit is at most the lower limit of the means. Mass can escape in the limit, and it cannot appear. The spikes have no dominating $Y$ with a finite mean: the smallest candidate is $\sup_n X_n$, and it is about $1/U$, with $\mathbb{E}[1/U] = \infty$.

Monotone convergence gives the expectation of a series of nonnegative terms, $\mathbb{E}\big[\sum_n X_n\big] = \sum_n \mathbb{E}[X_n]$ (N6, @prop:mct-series). With it we can prove a strong form of Wald's identity of P1 (@thm:wald-identity). The new form needs no moment of $N$, and the terms need not be independent of $N$, only of the event that they are used.

::: proposition prop:pexp-random-sum (Wald's identity for nonnegative terms)
Let $X_1, X_2, \ldots \ge 0$ be random variables with one common mean $\mu \in [0, \infty]$, and let $N$ be a random variable with values in $\{0, 1, 2, \ldots\}$. Suppose that for each $i \ge 1$, $X_i$ is independent of the event $\{N \ge i\}$. Then
$$ \mathbb{E}\Big[\sum_{i=1}^N X_i\Big] = \mu \, \mathbb{E}[N] \quad \text{in } [0, \infty] , $$
with the rule $0 \cdot \infty = 0$.
:::

::: proof
Write the random sum as a series of nonnegative terms, $\sum_{i=1}^N X_i = \sum_{i \ge 1} X_i \mathbf{1}\{N \ge i\}$. By monotone convergence for series and by independence (@thm:expectation-product-independent, in the form for nonnegative variables),
$$ \mathbb{E}\Big[\sum_{i=1}^N X_i\Big] = \sum_{i \ge 1} \mathbb{E}\big[X_i \mathbf{1}\{N \ge i\}\big] = \mu \sum_{i \ge 1} \mathbb{P}(N \ge i) = \mu \, \mathbb{E}[N] , $$
where the last step is the tail formula for a variable with integer values (@prop:tail-formula).
:::

The condition holds when $N$ is independent of the whole sequence, as in P1. It also holds when the $X_i$ are independent and the decision $N \ge i$, to use the term $X_i$, depends only on $X_1, \ldots, X_{i-1}$. Then $N$ is a stopping time, the subject of Chapter 10. For $N$ Poisson with mean $3$ and $X_i$ exponential with mean $1$, $200\,000$ runs with seed $6$ give the mean $2.9996$ of the random sum, and the exact value is $3$.

## How much mass escapes

The spikes lose all of their mean in the limit. The next proposition measures the loss for each sequence. It splits $X_n$ at a level $K$ into a bounded part, which dominated convergence controls, and the part above $K$.

::: proposition prop:pexp-escape (The mass that escapes)
Let $X_n \ge 0$ and $X_n \to X$ almost surely, with $\mathbb{E}[X] < \infty$. Then
$$ \limsup_{n \to \infty} \mathbb{E}[X_n] - \mathbb{E}[X] = \lim_{K \to \infty} \limsup_{n \to \infty} \mathbb{E}\big[(X_n - K)^+\big] , $$
in $[0, \infty]$, and the limit in $K$ exists because the expression is nonincreasing in $K$. In particular $\mathbb{E}[X_n] \to \mathbb{E}[X]$ if and only if the right side is $0$.
:::

::: proof
For each $K > 0$, $X_n = \min(X_n, K) + (X_n - K)^+$. The bounded part tends to $\min(X, K)$ almost surely and is dominated by the constant $K$, so $\mathbb{E}[\min(X_n, K)] \to \mathbb{E}[\min(X, K)]$. Hence
$$ \limsup_n \mathbb{E}[X_n] = \mathbb{E}[\min(X, K)] + \limsup_n \mathbb{E}\big[(X_n - K)^+\big] . $$
As $K \to \infty$, $\mathbb{E}[\min(X, K)] \uparrow \mathbb{E}[X]$ by monotone convergence, and $\mathbb{E}[X] < \infty$. So the second term converges to $\limsup_n \mathbb{E}[X_n] - \mathbb{E}[X]$, and it is nonincreasing in $K$ because $(x - K)^+$ is. The left side is $\ge 0$ by Fatou's lemma. If the right side is $0$, then $\limsup_n \mathbb{E}[X_n] = \mathbb{E}[X] \le \liminf_n \mathbb{E}[X_n]$, again by Fatou's lemma, so the means converge.
:::

For the spikes and $n > K$, $\mathbb{E}[(X_n - K)^+] = (n - K)/n \to 1$, so the escaped mass is $1$ for each $K$, which is $\limsup \mathbb{E}[X_n] - \mathbb{E}[X] = 1 - 0$. Since $x \mathbf{1}\{x > 2K\} \le 2 (x - K)^+ \le 2x \mathbf{1}\{x > K\}$ for $x \ge 0$, the escape is $0$ exactly when the tail means $\mathbb{E}[X_n \mathbf{1}\{X_n > K\}]$ are small for large $K$ and large $n$. The next section turns this into a property of a family, uniform integrability.

::: pitfall pit:pexp-fatou-direction (Fatou's inequality has one direction)
Fatou's lemma needs $X_n \ge 0$, or a lower bound by one integrable variable. For $X_n = -n \, \mathbf{1}\{U < 1/n\}$, $\liminf_n X_n = 0$ almost surely, so $\mathbb{E}[\liminf_n X_n] = 0 > -1 = \liminf_n \mathbb{E}[X_n]$. The mass that escapes to $-\infty$ makes the inequality fail.
:::

::: check chk:pexp-limits
1. Let $X_n = n^2 \, \mathbf{1}\{U < 1/n\}$. Find the almost sure limit and $\mathbb{E}[X_n]$. Which convergence theorem fails, and why?
2. Let $N$ be geometric on $\{1, 2, \ldots\}$ with mean $4$ and let each $X_i$ be uniform on $[0, 1]$, independent of $N$. Find the mean of $X_1 + \cdots + X_N$.
3. For the spikes, compute $\mathbb{E}[X_n \mathbf{1}\{X_n > K\}]$ for $n > K$ and for $n \le K$.
:::
