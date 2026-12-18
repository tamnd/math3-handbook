---
title: Exchangeable events and the Hewitt-Savage law
---

Kolmogorov's law covers the events that do not see the first terms of a sequence. Some events see each term and still have the probability $0$ or $1$. The random walk $S_n = X_1 + \cdots + X_n$ is the main example: whether it comes back to $0$ infinitely often depends on each step, but not on the order of the first steps.

::: example ex:indep-walk-returns (Returns of a random walk)
Let the steps $X_n$ be $+1$ with probability $p$ and $-1$ with probability $1 - p$, independent. The program runs $10000$ walks of $10^4$ steps each, and it records whether each walk comes back to $0$ at some time, and whether it comes back at some time at or after step $1000$.

For $p = 0.6$ with seed $6$, the fraction of walks that come back to $0$ at least once is $0.7955$, near the exact value $1 - |2p - 1| = 0.8$ for the infinite walk. The fraction that come back at or after step $1000$ is $0$, and the mean number of returns is $3.91$, near the exact value $1/|2p - 1| - 1 = 4$. For $p = \frac12$ with seed $7$, the fraction that come back at least once is $0.9918$, the fraction that come back at or after step $1000$ is $0.7978$, and the mean number of returns is $77.96$. The exact mean for $10^4$ steps is $\sum_{k \le 5000} \mathbb{P}(S_{2k} = 0) = 78.79$, and it grows like $\sqrt{n}$.

The event "the walk comes back to $0$ infinitely often" looks like an event of probability $0$ for $p = 0.6$ and of probability $1$ for $p = \frac12$. It is not a tail event of the steps: change $X_1$ from $+1$ to $-1$, and all the later sums move by $2$. If the walk visits $0$ infinitely often, the new walk visits $-2$ infinitely often, and it need not visit $0$ at all. So Kolmogorov's law does not apply.
:::

```go file=examples/P3/zeroone/zeroone.go region=walk
var e, l, r int
for range m {
    s, first, last := 0, 0, 0
    for t := 1; t <= n; t++ {
        if rng.Float64() < p {
            s++
        } else {
            s--
        }
        if s == 0 {
            r++
            last = t
            if first == 0 {
                first = t
            }
        }
    }
    if first > 0 {
        e++
    }
    if last >= k {
        l++
    }
}
return float64(e) / float64(m), float64(l) / float64(m), float64(r) / float64(m)
```

A permutation of the first $n$ steps does not change $S_m$ for $m \ge n$. So it does not change the event $\{S_m = 0 \text{ for infinitely many } m\}$. The right class of events is the class of events that do not change under such permutations.

@fig:indep-exchange shows such a permutation and the sums under it.

::: figure fig:indep-exchange {fig=p3-indep-exchange width=1.0}
A finite permutation of a sequence. Above, the steps $X_1, \ldots, X_{12}$ of a walk with seed $2$ and the sums $S_n$ under them. Below, the same steps after the permutation that reverses the places $1$ to $5$. The sums $S_n$ with $n \ge 5$ do not change, so events such as $\{S_n = 0 \text{ infinitely often}\}$ do not change.
:::

## Exchangeable events

A finite permutation of $\mathbb{N} = \{1, 2, \ldots\}$ is a bijection $\pi$ of $\mathbb{N}$ with $\pi(i) = i$ for all $i$ outside a finite set. It acts on sequences by $(x \circ \pi)_i = x_{\pi(i)}$.

::: definition def:indep-exchangeable (The exchangeable σ-algebra)
Let $X = (X_1, X_2, \ldots)$ be a sequence of real random variables, a random element of $\mathbb{R}^{\mathbb{N}}$ with the product σ-algebra. A set $B$ of the product σ-algebra is symmetric when $x \circ \pi \in B$ exactly when $x \in B$, for each finite permutation $\pi$ and each $x \in \mathbb{R}^{\mathbb{N}}$. An event $\{X \in B\}$ with a symmetric set $B$ is an exchangeable event. These events form the **exchangeable σ-algebra** of $X$.
:::

The symmetric sets form a σ-algebra, since the conditions are kept under complements and countable unions. So the exchangeable events form a σ-algebra. Each tail event is exchangeable. Indeed, for each $n$ a tail event $A$ has the form $\{X \in B_n\}$ with $B_n$ in $\sigma(x_{n+1}, x_{n+2}, \ldots)$, the σ-algebra of the coordinates after $n$. The set $B_n$ can change with $n$, so let $B = \limsup_n B_n$. Then $A = \limsup_n \{X \in B_n\} = \{X \in B\}$, and $B = \limsup_{n \ge m} B_n$ is in $\sigma(x_{m+1}, x_{m+2}, \ldots)$ for each $m$. A finite permutation $\pi$ fixes all places after some $m$, and $B$ depends only on these places. So $x \circ \pi \in B$ exactly when $x \in B$.

The exchangeable σ-algebra is larger. Here are exchangeable events that are not tail events:

1. $\{S_n = 0 \text{ for infinitely many } n\}$, and $\{S_n > 0 \text{ for infinitely many } n\}$;
2. $\{\limsup_n S_n > 0\}$, and the variable $\limsup_n S_n$;
3. $\{S_n \in C \text{ for infinitely many } n\}$ for a bounded Borel set $C$ such as $[-1, 1]$.

In each case a permutation of the first $k$ places does not change $S_n$ for $n \ge k$.

## The Hewitt-Savage 0-1 law

The proof approximates an exchangeable event by an event of the first $n$ steps. The next lemma says that each event of $\sigma(X_1, X_2, \ldots)$ has such approximations.

::: lemma lem:indep-approximation (Approximation by a finite part)
Let $\mathcal{F}_1 \subseteq \mathcal{F}_2 \subseteq \cdots$ be σ-algebras, and let $A \in \sigma\big(\bigcup_n \mathcal{F}_n\big)$. For each $\varepsilon > 0$ there are $n$ and $A_n \in \mathcal{F}_n$ with $\mathbb{P}(A \mathbin{\triangle} A_n) < \varepsilon$.
:::

::: proof
Let $\mathcal{G}$ be the class of the events $A$ with this property. It contains each $\mathcal{F}_n$, with $A_n = A$. We show that $\mathcal{G}$ is a σ-algebra, and then $\mathcal{G}$ contains $\sigma\big(\bigcup_n \mathcal{F}_n\big)$.

It contains $\Omega$. It is closed under complements, since $A^c \mathbin{\triangle} A_n^c = A \mathbin{\triangle} A_n$. Let $A^{(1)}, A^{(2)}, \ldots$ be in $\mathcal{G}$, with the union $A$. By continuity, there is $K$ with $\mathbb{P}\big(A \setminus \bigcup_{k \le K} A^{(k)}\big) < \varepsilon / 2$. For each $k \le K$ take $n_k$ and $B_k \in \mathcal{F}_{n_k}$ with $\mathbb{P}(A^{(k)} \mathbin{\triangle} B_k) < \varepsilon / (2K)$. Put $n = \max_k n_k$ and $B = \bigcup_{k \le K} B_k \in \mathcal{F}_n$. A point of $A \mathbin{\triangle} B$ lies in $A \setminus \bigcup_{k \le K} A^{(k)}$ or in some $A^{(k)} \mathbin{\triangle} B_k$, so $\mathbb{P}(A \mathbin{\triangle} B) < \varepsilon / 2 + K \cdot \varepsilon / (2K) = \varepsilon$.
:::

Now we can prove the **Hewitt-Savage 0-1 law**, the 0-1 law for exchangeable events.

::: theorem thm:indep-hewitt-savage (Hewitt-Savage 0-1 law)
Let $X_1, X_2, \ldots$ be independent and identically distributed. Then each exchangeable event has the probability $0$ or $1$.
:::

::: proof
Let $A = \{X \in B\}$ with a symmetric set $B$. We show that $A$ is independent of itself, up to an error that tends to $0$.

1. By @lem:indep-approximation with $\mathcal{F}_n = \sigma(X_1, \ldots, X_n)$, there are Borel sets $C_n \subseteq \mathbb{R}^n$ such that the events $A_n = \{(X_1, \ldots, X_n) \in C_n\}$ satisfy $\varepsilon_n = \mathbb{P}(A \mathbin{\triangle} A_n) \to 0$.
2. Let $\pi_n$ be the finite permutation that exchanges the places $1, \ldots, n$ with the places $n + 1, \ldots, 2n$: $\pi_n(i) = i + n$ and $\pi_n(i + n) = i$ for $i \le n$. Put $A'_n = \{(X_{n+1}, \ldots, X_{2n}) \in C_n\}$. The sequences $X$ and $X \circ \pi_n$ have the same law, since both are i.i.d. sequences with the same law of each term (@thm:pspace-law-unique). The set $B$ is symmetric, so $\{X \circ \pi_n \in B\} = A$. So
$$ \mathbb{P}(A \mathbin{\triangle} A'_n) = \mathbb{P}\big( \{X \circ \pi_n \in B\} \mathbin{\triangle} \{(X \circ \pi_n)_{1..n} \in C_n\} \big) = \mathbb{P}\big( \{X \in B\} \mathbin{\triangle} \{X_{1..n} \in C_n\} \big) = \varepsilon_n , $$
where the middle step uses that the event is the same function of $X \circ \pi_n$ as the right side is of $X$.
3. The events $A_n$ and $A'_n$ use the disjoint blocks $\{1, \ldots, n\}$ and $\{n + 1, \ldots, 2n\}$, so they are independent by @thm:indep-grouping, and they have the same probability. So $\mathbb{P}(A_n \cap A'_n) = \mathbb{P}(A_n)^2$.
4. Now $|\mathbb{P}(A) - \mathbb{P}(A_n)| \le \varepsilon_n$ and $|\mathbb{P}(A) - \mathbb{P}(A_n \cap A'_n)| \le \mathbb{P}(A \mathbin{\triangle} A_n) + \mathbb{P}(A \mathbin{\triangle} A'_n) = 2 \varepsilon_n$. Let $n \to \infty$ in step 3: $\mathbb{P}(A) = \mathbb{P}(A)^2$.
:::

The law needs one law for all the terms. In step 2 the permutation must not change the law of the sequence. @exr:indep-hewitt-savage-iid gives independent terms with different laws and an exchangeable event of probability $\frac12$.

## The random walk

::: proposition prop:indep-walk-return-01 (Zero-one laws for a random walk)
Let $S_n = X_1 + \cdots + X_n$ with i.i.d. real steps $X_n$.

1. $\mathbb{P}(S_n = 0 \text{ for infinitely many } n)$ is $0$ or $1$.
2. $\limsup_n S_n$ is almost surely a constant $c \in [-\infty, \infty]$. If $X_1$ is not almost surely $0$, then $c = +\infty$ or $c = -\infty$.
3. If $X_1$ has a symmetric law, $X_1$ and $-X_1$ with the same law, and $X_1$ is not almost surely $0$, then $\limsup_n S_n = +\infty$ and $\liminf_n S_n = -\infty$ almost surely.
:::

::: proof
Part 1 and the first claim of part 2 are @thm:indep-hewitt-savage, with @prop:indep-tail-constant for the exchangeable σ-algebra in place of the tail σ-algebra. Its proof uses only that each event $\{Y \le y\}$ has the probability $0$ or $1$.

For the second claim of part 2, write $S_n = X_1 + S'_n$ with $S'_n = X_2 + \cdots + X_n$. The sequence $(X_2, X_3, \ldots)$ has the same law as $(X_1, X_2, \ldots)$, so $\limsup_n S'_n = c$ almost surely as well. If $c$ is finite, then $c = \limsup_n S_n = X_1 + c$, and $X_1 = 0$ almost surely. So $c$ is not finite.

For part 3, the walk $-S_n$ has steps with the same law, so $\limsup_n (-S_n) = -\liminf_n S_n$ has the same constant value $c$. If $c = -\infty$, then $\liminf_n S_n = +\infty$, which is larger than $\limsup_n S_n = -\infty$. That is impossible, so $c = +\infty$, and $\liminf_n S_n = -c = -\infty$.
:::

For the [[simple-random-walk]] with steps $\pm 1$, part 3 says that the walk goes above each level and below each level infinitely often. A walk with steps $\pm 1$ cannot jump over $0$, so it visits $0$ infinitely often, with probability $1$. This is the recurrence of the walk of P1, Chapter 12, with a proof that does not count paths. For $p = 0.6$, the strong law gives $S_n / n \to 0.2$, so $S_n \to \infty$ and the walk visits $0$ only finitely often.

::: pitfall pit:indep-ever-returns (Not every question about a walk has the answer 0 or 1)
The event "the walk comes back to $0$ at least once" has the probability $0.8$ for $p = 0.6$, as in @ex:indep-walk-returns. It is not exchangeable. The steps $+1, -1, +1, +1, +1, \ldots$, with $+1$ from place $3$ on, give a walk that is back at $0$ at time $2$. Exchange the places $2$ and $3$: the steps $+1, +1, -1, +1, +1, \ldots$ give the sums $1, 2, 1, 2, 3, \ldots$, and the walk never comes back. The 0-1 laws say nothing about this event.
:::

::: check chk:indep-hewitt-savage
1. Is $\{S_n = 0 \text{ for some } n \ge 100\}$ an exchangeable event? Is $\{S_n = 0 \text{ for infinitely many } n\}$ one?
2. Let the steps be uniform on $\{-1, 0, 1\}$. What does @prop:indep-walk-return-01 say about $\limsup_n S_n$?
3. In step 2 of the proof of @thm:indep-hewitt-savage, why must the permutation exchange whole blocks, and not only move the place $1$ to the place $n + 1$?
:::
