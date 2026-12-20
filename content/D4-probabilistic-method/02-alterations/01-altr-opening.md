---
title: Ramsey numbers by deletion
---

Color each edge of $K_n$ red or blue, each color with probability $1/2$, independently of the other edges. Erdős used this random coloring to prove $R(k, k) > 2^{k/2}$ for $k \ge 3$ (@thm:erdos-lower-bound). His argument asks that the mean number of [[monochromatic|monochromatic]] copies of $K_k$ is less than 1. We now allow a larger mean and repair the coloring afterwards.

::: theorem thm:altr-ramsey-deletion (Ramsey numbers by deletion)
For all integers $n \ge 1$ and $k \ge 2$,
$$ R(k, k) > n - \binom{n}{k} 2^{1 - \binom{k}{2}} . $$ {#eq:altr-ramsey-deletion}
:::

::: proof
Take the random coloring of $K_n$. For a set $S$ of $k$ vertices, let $X_S$ be the [[indicator-variable|indicator]] of the event that all edges inside $S$ have the same color. The set $S$ spans $\binom{k}{2}$ edges. They are all red with probability $2^{-\binom{k}{2}}$, and all blue with the same probability, so $\mathbb{E}[X_S] = 2^{1 - \binom{k}{2}}$. Let $X$ be the sum of the $X_S$ over all $k$-sets. By linearity of expectation (@thm:linearity-expectation-finite),
$$ \mathbb{E}[X] = \binom{n}{k} 2^{1 - \binom{k}{2}} . $$
A random variable takes a value at most its mean with a positive probability, so we can fix a coloring with $X \le \mathbb{E}[X]$.

Now remove one vertex from each monochromatic $k$-set of this coloring. At most $X$ vertices go, so at least $n - X$ vertices remain. Each monochromatic $k$-set has lost a vertex, so the coloring of the complete graph on the remaining vertices has no monochromatic $K_k$. By the definition of $R(k, k)$, this gives $R(k, k) > n - X \ge n - \mathbb{E}[X]$.
:::

The proof has two steps. First, a random object has a few bad parts on average. Second, a change after the random choice removes the bad parts, and the mean bounds the cost of the change. This is the **deletion method**, also called the [method of alterations]{.idx}. In the first moment method of Chapter 1 the second step is empty: the mean of the bad parts is less than 1, so some object has none.

## How large is the bound?

The right side of @eq:altr-ramsey-deletion is a function of $n$. For small $n$ the subtracted mean is tiny and the bound is almost $n$. For large $n$ the mean grows like $n^k$ and the bound becomes negative. @fig:altr-ramsey-bound shows the function for $k = 10$.

::: figure fig:altr-ramsey-bound {fig=d4-altr-ramsey-bound width=1}
The bound $n - \binom{n}{10} 2^{-44}$ of @thm:altr-ramsey-deletion for $k = 10$. Its maximum is $115.1$, at $n = 127$. The dashed line marks $n = 100$, the largest $n$ at which the mean number of monochromatic $K_{10}$ is less than 1.
:::

::: example ex:altr-ramsey-k10 (The case $k = 10$)
For $k = 10$ the mean number of monochromatic $K_{10}$ is $\binom{n}{10} 2^{-44}$. It is $0.98$ for $n = 100$ and more than 1 for $n = 101$, so the first moment method gives $R(10, 10) > 100$. The bound of @thm:altr-ramsey-deletion is largest at $n = 127$. There the mean is $11.9$, and the bound is $127 - 11.9 = 115.1$. So $R(10, 10) \ge 116$. A random coloring of $K_{127}$ has about 12 bad sets on average. The deletion removes about 12 vertices, and the 27 extra vertices more than pay for them. Erdős's bound $2^{k/2}$ gives only $R(10, 10) > 32$.
:::

For large $k$ the best $n$ gives a bound larger by a factor $\sqrt{2}$ than the first moment method.

::: corollary cor:altr-ramsey-asymptotic (Order of the bound)
As $k \to \infty$,
$$ R(k, k) > (1 + o(1)) \frac{k \, 2^{k/2}}{e} . $$
:::

::: proof
Let $k \ge 3$, and let $n_0 > 0$ be the real number with
$$ n_0^{k - 1} = (k - 1)! \, 2^{\binom{k}{2} - 1} . $$ {#eq:altr-n0}
Since $\binom{n}{k} \le n^k / k!$, the mean in @eq:altr-ramsey-deletion is at most $n^k 2^{1 - \binom{k}{2}} / k!$. This grows with $n$, and at $n = n_0$ it equals $n_0 / k$ by @eq:altr-n0. Take $n = \lfloor n_0 \rfloor$. Then the mean is at most $n_0 / k$, and @thm:altr-ramsey-deletion gives
$$ R(k, k) > n - \frac{n_0}{k} \ge n_0 \left( 1 - \frac{1}{k} \right) - 1 . $$
The series $e^m = \sum_j m^j / j!$ has the term $m^m / m!$, so $m! \ge (m / e)^m$. With $m = k - 1$ and $\binom{k}{2} - 1 = (k - 1) k / 2 - 1$, @eq:altr-n0 gives
$$ n_0 \ge \frac{k - 1}{e} \, 2^{k/2} \, 2^{-1/(k - 1)} . $$
Both $(k - 1)(1 - 1/k)/k$ and $2^{-1/(k - 1)}$ tend to 1, and $1 / (k \, 2^{k/2})$ tends to 0. So $R(k, k) > (1 + o(1)) k \, 2^{k/2} / e$.
:::

The first moment method needs a mean less than 1. Chapter 1 shows that this gives $R(k, k) > (1 + o(1)) k \, 2^{k/2} / (e \sqrt{2})$. The deletion gains the factor $\sqrt{2}$, and the local lemma of Chapter 5 gains a second factor $\sqrt{2}$. No method known today improves the base $\sqrt{2}$ of the exponential term.

## The repair as a program

The proof turns into a program. It colors at random, lists the monochromatic $k$-sets, and removes a vertex from each set that still has all its vertices.

::: algorithm alg:altr-ramsey-repair (Repair of a random coloring)
1. color each edge of $K_n$ red or blue, each with probability $1/2$, independently
2. for each $k$-set $S$ in lexicographic order: if $S$ is monochromatic and no vertex of $S$ is removed, remove the largest vertex of $S$
3. return the vertices that are not removed
:::

The program `RamseyRepair` in `examples/D4/deletion` follows these steps. It tests all $\binom{n}{k}$ sets, so it suits small $k$.

```go file=examples/D4/deletion/deletion.go region=ramsey-repair
color = RandomColoring(n, rng)
deleted := make([]bool, n)
subsets(n, k, func(s []int) {
    if !Monochromatic(color, s) {
        return
    }
    bad++
    for _, v := range s {
        if deleted[v] {
            return // this k-set has lost a vertex already
        }
    }
    deleted[s[k-1]] = true
})
for v := 0; v < n; v++ {
    if !deleted[v] {
        kept = append(kept, v)
    }
}
return color, kept, bad
```

The test of the program checks ten seeds with $n = 10$ and $k = 4$, where the bound $10 - 210/32 \approx 3.4$ of @thm:altr-ramsey-deletion is positive. Each time the kept vertices span no monochromatic $K_4$, and at least $n - X$ vertices are kept. The program removes at most one vertex for each bad set, and it removes none when an earlier removal has hit the set.

::: check chk:altr-opening
1. Why does the proof fix a coloring with $X \le \mathbb{E}[X]$, and not a coloring with $X = 0$?
2. Two monochromatic $k$-sets share a vertex. How many vertices must the repair step remove for them?
3. For $k = 4$, find the $n$ that makes $n - \binom{n}{4} / 32$ largest, and the bound on $R(4, 4)$ that it gives.
:::
