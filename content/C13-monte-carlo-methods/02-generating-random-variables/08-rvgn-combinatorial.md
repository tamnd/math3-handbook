---
title: Permutations, subsets and Poisson points
---

Some targets are not numbers. A test may need a random order of $n$ items, a random sample of $k$ records from a long file, or the random times of a Poisson process. Each has a short exact method, and each method has a wrong variant that looks right.

## Random integers and shuffles

Every combinatorial sampler needs an integer uniform on $\{0, \dots, n - 1\}$. The function Below of our package takes words $B$ and keeps the first one with $B \ge t$, where $t = 2^{64} \bmod n$. It returns $B \bmod n$. The kept words form the set $\{t, \dots, 2^{64} - 1\}$, whose size $2^{64} - t$ is a multiple of $n$. So each residue holds the same number of kept words, and the result is exactly uniform by @thm:rejection-correct. A word is kept with a probability above $\frac12$.

::: proposition prop:rvgn-fisher-yates (The Fisher-Yates shuffle) {lean="none: planned for Math3/C13/Ch02Sampling.lean, which is not written yet"}
Let $a_0, \dots, a_{n-1}$ be distinct. For $i = n - 1, n - 2, \dots, 1$, draw $J_i$ uniform on $\{0, \dots, i\}$, independent of the earlier draws, and swap $a_i$ with $a_{J_i}$. Then each of the $n!$ orders of the items comes out with the probability $1 / n!$.
:::

::: proof
The tuple $(J_{n-1}, \dots, J_1)$ takes $n (n - 1) \cdots 2 = n!$ values, each with the probability $1 / n!$. We show that different tuples give different orders. Position $n - 1$ is not touched after the first step, so the last item of the output is the item that stood at position $J_{n-1}$ at the start. So the output fixes $J_{n-1}$. The remaining steps shuffle the first $n - 1$ positions, and by induction on $n$ the output fixes $J_{n-2}, \dots, J_1$. An injective map between two sets of $n!$ elements is a bijection, so each order comes from exactly one tuple.
:::

This is the form of Durstenfeld [@durstenfeld1964]. It uses $n - 1$ random integers and $n - 1$ swaps. With seed $91$, our code turns $(1, 2, 3, 4, 5)$ into $(5, 2, 3, 1, 4)$.

```go file=examples/C13/rng/shuffle.go region=shuffle
// Shuffle puts a in a uniform random order by the Fisher-Yates method in
// the form of Durstenfeld (1964). It returns the number of calls to Below,
// which is len(a) - 1.
func Shuffle(s Source, a []int) int {
    calls := 0
    for i := len(a) - 1; i >= 1; i-- {
        j := int(Below(s, uint64(i+1)))
        calls++
        a[i], a[j] = a[j], a[i]
    }
    return calls
}
```

::: pitfall pit:rvgn-naive-shuffle (Swapping with any position)
A common variant swaps $a_i$ with $a_J$ for $J$ uniform on all of $\{0, \dots, n - 1\}$, at every step $i = 0, \dots, n - 1$. It has $n^n$ equally likely tuples. For $n = 3$ these are $27$ tuples for $6$ orders, and $27$ is not a multiple of $6$, so the orders cannot be equally likely. The same count condemns $B \bmod n$ without the rejection step of Below when $n$ does not divide $2^{64}$.
:::

## Reservoir sampling

A stream $x_0, x_1, \dots$ passes once, and its length $n$ is not known in advance. We want a uniform subset of $k$ items, with memory for $k$ items.

::: proposition prop:rvgn-reservoir (Reservoir sampling) {lean="none: planned for Math3/C13/Ch02Sampling.lean, which is not written yet"}
Keep $x_0, \dots, x_{k-1}$ in $k$ slots. For each later item $x_t$, draw $J$ uniform on $\{0, \dots, t\}$, independent of the past, and put $x_t$ into slot $J$ if $J < k$. Then for every $t \ge k - 1$, the set in the slots after item $t$ is uniform among the $\binom{t+1}{k}$ subsets of size $k$ of $\{x_0, \dots, x_t\}$. The expected number of replacements for a stream of length $n$ is $\sum_{s = k+1}^{n} k / s$.
:::

::: proof
Induction on $t$. For $t = k - 1$ there is one subset. Let the claim hold for $t$, and let $S$ be a subset of size $k$ of $\{x_0, \dots, x_{t+1}\}$. Put $m = t + 2$, the number of items seen.

If $x_{t+1} \notin S$, the slots hold $S$ exactly when they held $S$ before and $J \ge k$. This has the probability $\binom{m-1}{k}^{-1} \frac{m - k}{m} = \binom{m}{k}^{-1}$.

If $x_{t+1} \in S$, the slots before held $S \setminus \{x_{t+1}\}$ and one item $y \notin S$, with $m - k$ choices of $y$, and $J$ was the slot of $y$. This has the probability $(m - k) \binom{m-1}{k}^{-1} \frac{1}{m} = \binom{m}{k}^{-1}$.

Item $x_t$ replaces an item with the probability $k / (t + 1)$, and the sum over $t = k, \dots, n - 1$ gives the count.
:::

The count is $k (H_n - H_k)$ with the harmonic numbers $H_n$, close to $k \log(n / k)$. For $n = 10^6$ and $k = 10$ it is $114.6376$, against $k \log(n/k) = 115.1293$. Vitter calls this method Algorithm R and gives faster methods that skip items [@vitter1985].

```go file=examples/C13/rng/shuffle.go region=reservoir
// Reservoir returns a uniform k-subset of the stream 0, 1, ..., n-1, seen
// once in order (Algorithm R in Vitter (1985)), and the number of
// replacements in the reservoir.
func Reservoir(s Source, n, k int) ([]int, int) {
    r := make([]int, 0, k)
    repl := 0
    for t := 0; t < n; t++ {
        if t < k {
            r = append(r, t)
            continue
        }
        j := int(Below(s, uint64(t+1))) // uniform on 0..t
        if j < k {
            r[j] = t
            repl++
        }
    }
    return r, repl
}
```

## Poisson processes on a line

P3 defines the Poisson process by its counts (@def:mkv-poisson-process), builds it from exponential gaps in @eq:mkv-gaps, and runs two samplers in @alg:mkv-poisson. We state them with proofs, and we write $\rho$ for its rate, since $\lambda$ is Lebesgue measure here.

::: proposition prop:rvgn-poisson-process (Two samplers of a Poisson process) {lean="none: planned for Math3/C13/Ch02Sampling.lean, which is not written yet"}
Let $\rho > 0$ and $T > 0$.

1. Let $E_1, E_2, \dots$ be independent $\operatorname{Exp}(1)$ and $T_j = (E_1 + \dots + E_j) / \rho$. The points $T_j \le T$ are the points in $[0, T]$ of a Poisson process of rate $\rho$.
2. Let $N \sim \operatorname{Poisson}(\rho T)$, and given $N = n$, let $U_1, \dots, U_n$ be independent and uniform on $[0, T]$. The sorted values $U_{(1)} < \dots < U_{(N)}$ have the same joint law with $N$ as the points of part 1 with their number.
:::

::: proof
1. The gaps $E_j / \rho$ are independent $\operatorname{Exp}(\rho)$. So the counting process @eq:mkv-gaps is a Poisson process of rate $\rho$ by @thm:mkv-poisson-increments.
2. In part 1 the number of points in $[0, T]$ is $\operatorname{Poisson}(\rho T)$. Given that it equals $n$, the points have the law of $n$ independent uniform points of $[0, T]$ in increasing order, by @prop:mkv-order-statistics. This is the law in part 2.
:::

The first sampler walks along the line. The second fixes the count first, so it suits a window $[0, T]$ given in advance. In the plane, @prop:ppp-conditional of P4 gives the same split for a Poisson point process on a bounded set: a Poisson count, and then independent points. @exr:rvgn-ppp-disc uses it on a disc.

::: example ex:rvgn-poisson-points (Rate 2 on [0, 3])
With $\rho = 2$, $T = 3$ and seed $92$, the gap sampler returns five points: $0.4768$, $1.7670$, $2.0207$, $2.5517$ and $2.9365$. The same generator then runs the second sampler $200\,000$ times. The mean count is $5.9954 \pm 0.0055$, against $\rho T = 6$.
:::

::: figure fig:rvgn-poisson {fig=c13-rvgn-poisson width=0.9}
(a) The counting path $N_t$ of the five points of @ex:rvgn-poisson-points, built from exponential gaps. (b) Counts in $[0, 3]$ for $10^4$ runs of the uniform sampler with $\rho = 2$, against the $\operatorname{Poisson}(6)$ probabilities.
:::

::: check chk:rvgn-combinatorial

1. How many words does Below use on average for $n = 3$?
2. In reservoir sampling with $k = 1$, what is the chance that the slot holds $x_0$ at the end of a stream of length $n$?
3. Take $T = 1$ and $N = 2$ in part 2 of @prop:rvgn-poisson-process. What is the density of the first point?
:::
