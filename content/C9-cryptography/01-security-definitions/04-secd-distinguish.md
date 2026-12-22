---
title: Telling two laws apart
---

## Telling two laws apart {#sec:secd-distinguish}

A machine should make pads of fair bits, but each of its bits is 1 with probability $0.6$. You get a tape of 100 bits, either from this machine or from a fair coin. You say "machine" when the tape has 56 ones or more. How often are you right, and can another rule do better?

::: definition def:secd-distinguisher (Distinguisher)
Let $X$ and $Y$ be random variables with values in a finite set $S$. A **distinguisher** $\mathcal{D}$ is a probabilistic algorithm that gets one element of $S$ and returns a bit. It knows the laws of $X$ and $Y$, and it sees one value of one of them. Its own random choices are independent of this value. Its advantage is
$$ \mathrm{Adv}(\mathcal{D}) = \lvert \Pr[\mathcal{D}(X) = 1] - \Pr[\mathcal{D}(Y) = 1] \rvert . $$ {#eq:secd-distinguisher}
:::

This is the form with two worlds. By @prop:secd-two-forms, whoever guesses the world with $\mathcal{D}$ has half of this number as advantage.

::: proposition prop:secd-tv-optimal (The best distinguisher)
The largest advantage of a distinguisher between $X$ and $Y$ is the total variation distance
$$ \Delta(X, Y) = \frac12 \sum_{x \in S} \lvert \Pr[X = x] - \Pr[Y = x] \rvert . $$ {#eq:secd-tv}
It is reached by the distinguisher that returns 1 exactly on the set $B = \{x : \Pr[X = x] > \Pr[Y = x]\}$.
:::

::: proof
Put $d(x) = \Pr[X = x] - \Pr[Y = x]$ and $r(x) = \Pr[\mathcal{D}(x) = 1]$. The choices of $\mathcal{D}$ are independent of its input, so
$$ \Pr[\mathcal{D}(X) = 1] - \Pr[\mathcal{D}(Y) = 1] = \sum_{x \in S} r(x)\, d(x) . $$
Since $0 \le r(x) \le 1$, this sum is at most $\sum_{x \in B} d(x)$, which is $\Delta(X, Y)$ by @prop:markov-tv-formula. It is at least the sum of the negative $d(x)$. All $d(x)$ have the sum 0, so that sum is $-\Delta(X, Y)$. This bounds every advantage by $\Delta(X, Y)$. For $r = 1$ on $B$ and $r = 0$ elsewhere the first bound is an equality.
:::

::: algorithm alg:secd-distinguish (The best distinguisher of two finite laws)
1. input: the probabilities $p(x)$ of $X$ and $q(x)$ of $Y$ for all $x \in S$
2. $B := \emptyset$ and $\delta := 0$
3. for each $x \in S$:
4. $\quad$ if $p(x) > q(x)$, put $x$ into $B$ and add $p(x) - q(x)$ to $\delta$
5. return $B$ and $\delta$, where the distinguisher answers 1 on $B$ and its advantage is $\delta = \Delta(X, Y)$
:::

```go file=examples/C9/games/games.go region=distinguish
// Best returns the set where the law p is larger than the law q, and
// the advantage p(set) - q(set) of the adversary that says 1 on it.
func Best(p, q []float64) (set []bool, advantage float64) {
    set = make([]bool, len(p))
    for x := range p {
        if p[x] > q[x] {
            set[x] = true
            advantage += p[x] - q[x]
        }
    }
    return set, advantage
}
```

::: example ex:secd-biased (The biased pad)
Let $X$ be $n$ independent bits with $\Pr[1] = 0.6$, and let $Y$ be $n$ fair bits. A word with $j$ ones has the probabilities $0.6^j\, 0.4^{n - j}$ and $2^{-n}$. So $B$ depends on $j$ only: it holds the words with many ones. For $n = 10$ it is the set of words with 6 ones or more, shown in @fig:secd-tv. For $n = 100$ it starts at 56 ones, so your rule was the best one. The distances are $0.1$ for one bit, $0.256150$ for 10 bits and $0.685472$ for 100 bits. If both sources are equally likely, 100 bits let you guess right with probability $1/2 + 0.685472/2 = 0.842736$.

Use the biased bits as a pad for one bit. The ciphertext of 0 is 1 with probability $0.6$, and the ciphertext of 1 is 1 with probability $0.4$. The difference is $0.2$ and the advantage in the one-message game is $0.1$.
:::

::: figure fig:secd-tv {fig=c9-secd-tv width=0.86}
The number of ones among 10 bits, with the law $P$ for $\Pr[1] = 0.6$ and $U$ for fair bits. The best distinguisher says 1 on the shaded side, from 6 ones on, where the biased law is larger. Its advantage $0.256150$ is the sum of the differences there.
:::

::: proposition prop:secd-tv-map (A map never raises the distance)
Let $f$ be a map from $S$ to a finite set $T$, which may use random choices independent of $X$ and $Y$. Then $\Delta(f(X), f(Y)) \le \Delta(X, Y)$.
:::

The reason is short: whoever tells $f(X)$ from $f(Y)$ can also tell $X$ from $Y$, by applying $f$ first. The proof is @exr:secd-tv-map. So no later computation can add to what a sample shows.

In @fig:secd-biased the distance of the biased pad grows with the length. How fast can such a distance grow? Replace the bits one by one, and look at the laws in between.

::: figure fig:secd-biased {fig=c9-secd-biased width=0.86}
The distance of the biased pad from uniform against the number $n$ of bits. It passes $1/2$ at 45 bits and is $0.685472$ at 100. The steep dashed line is the bound $0.1\,n$ from @eq:secd-product.
:::

::: theorem thm:secd-hybrid (The hybrid argument)
Let $H_0, H_1, \ldots, H_k$ with $k \ge 1$ be random variables with values in $S$, and let $\mathcal{D}$ be a distinguisher. Put $\delta_i = \Pr[\mathcal{D}(H_i) = 1] - \Pr[\mathcal{D}(H_{i-1}) = 1]$ and $\delta = \Pr[\mathcal{D}(H_k) = 1] - \Pr[\mathcal{D}(H_0) = 1]$.

1. There is an $i$ with $1 \le i \le k$ and $\lvert \delta_i \rvert \ge \lvert \delta \rvert / k$.
2. If $I$ is uniform on $\{1, \ldots, k\}$ and independent of everything else, then $\Pr[\mathcal{D}(H_I) = 1] - \Pr[\mathcal{D}(H_{I-1}) = 1] = \delta / k$.
:::

::: proof
The sum $\delta_1 + \cdots + \delta_k$ telescopes to $\delta$. So $\lvert \delta \rvert \le \sum_i \lvert \delta_i \rvert$, and if each $\lvert \delta_i \rvert$ were below $\lvert \delta \rvert / k$, the sum would be below $\lvert \delta \rvert$. This proves 1. By the law of total probability the left side of 2 is $\frac1k \sum_i \delta_i = \delta/k$.
:::

The $H_i$ are called hybrids, and a proof with them is a **hybrid argument**. Part 1 does not say which step is good for $\mathcal{D}$. Part 2 needs no such knowledge, and the next result uses it.

::: corollary cor:secd-many-samples (Many samples)
Let $X$ and $Y$ be random variables that an algorithm can sample. Let $\mathcal{D}$ be a distinguisher between $k$ independent copies of $X$ and $k$ independent copies of $Y$. Then there is a distinguisher $\mathcal{B}$ between $X$ and $Y$ with $\mathrm{Adv}(\mathcal{B}) = \mathrm{Adv}(\mathcal{D})/k$. It runs $\mathcal{D}$ one time and draws $k - 1$ samples. In particular
$$ \Delta\bigl((X_1, \ldots, X_k), (Y_1, \ldots, Y_k)\bigr) \le k\, \Delta(X, Y) . $$ {#eq:secd-product}
:::

::: proof
Let $H_i = (X_1, \ldots, X_i, Y_{i+1}, \ldots, Y_k)$ with independent entries. Then $H_k$ holds copies of $X$ only and $H_0$ copies of $Y$ only. On the input $z$, $\mathcal{B}$ draws $I$ uniformly from $\{1, \ldots, k\}$ and returns $\mathcal{D}(X_1, \ldots, X_{I-1}, z, Y_{I+1}, \ldots, Y_k)$, where it samples the other entries itself. If $z$ is a copy of $X$, the input of $\mathcal{D}$ has the law of $H_I$. If $z$ is a copy of $Y$, it has the law of $H_{I-1}$. Part 2 of @thm:secd-hybrid gives $\mathrm{Adv}(\mathcal{B}) = \lvert \delta \rvert / k = \mathrm{Adv}(\mathcal{D})/k$. For the best $\mathcal{D}$, @prop:secd-tv-optimal turns this into @eq:secd-product.
:::

::: example ex:secd-hybrid (Three steps)
Take $k = 3$ with a biased bit $X$ and a fair bit $Y$, and let $\mathcal{D}$ say 1 on two ones or more. The probabilities of the answer 1 on $H_0, \ldots, H_3$ are $0.5$, $0.55$, $0.6$ and $0.648$, as in @fig:secd-hybrid. The steps are $0.05$, $0.05$ and $0.048$, and their sum is $0.148$. So $\mathcal{B}$ has advantage $0.148/3$, about $0.0493$. The best distinguisher of one bit has $0.1$.
:::

::: figure fig:secd-hybrid {fig=c9-secd-hybrid width=0.95}
The chain of hybrids for three bits. In $H_i$ the first $i$ bits are biased and the others are fair. The number under each hybrid is the probability that $\mathcal{D}$ says 1, and each arrow carries the difference of its two ends.
:::

::: pitfall pit:secd-hybrid-sampling (The hybrids must be easy to sample)
$\mathcal{B}$ builds the other $k - 1$ entries itself. If a law depends on a secret that $\mathcal{B}$ does not have, this step fails, and the hybrid argument proves nothing. Two ciphertexts under one hidden key are of this sort (@exr:secd-one-not-two).
:::

::: check chk:secd-distinguish
1. Find $\Delta(X, Y)$ for $X$ uniform on $\{1, 2, 3, 4\}$ and $Y$ uniform on $\{1, 2, 3\}$, and a best distinguisher.
2. The hybrid bound for the biased pad with 10 bits is $10 \cdot 0.1 = 1$. What is the true distance, and why is this no contradiction?
3. A distinguisher has advantage $2^{-20}$ between $2^{10}$ copies of $X$ and of $Y$. What does @cor:secd-many-samples give for one copy?
:::
