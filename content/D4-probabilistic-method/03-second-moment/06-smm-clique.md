---
title: The clique number of a random graph
---

The [[clique|clique number]] $\omega(G)$ of a graph $G$ is the largest size of a clique in $G$ (@def:col-clique-independent). Erdős's lower bound for Ramsey numbers (@thm:erdos-lower-bound) says that $G(n, 1/2)$ has no clique of size $2 \log_2 n$ with a positive probability. The second moment shows that the clique number of $G(n, 1/2)$ takes one of two values whp.

## The mean number of cliques

Let $G = G(n, 1/2)$, and let $X_k$ be the number of cliques of size $k$ in $G$. A $k$-set is a clique with probability $2^{-\binom{k}{2}}$, so
$$ f(k) = \mathbb{E} X_k = \binom{n}{k} \, 2^{-\binom{k}{2}} . $$ {#eq:smm-clique-f}
Let $k_0 = k_0(n)$ be the largest $k$ with $f(k) \ge 1$. @fig:smm-clique-f shows $\log_2 f(k)$ for $n = 1000$. The value at $k_0 = 15$ is $f(15) = 16.96$, and the next value is $f(16) = 0.032$.

::: figure fig:smm-clique-f {fig=d4-smm-clique-f width=1}
The mean number $f(k)$ of cliques of size $k$ in $G(1000, 1/2)$, on the scale $\log_2$, for $k = 1, \dots, 21$. The maximum is at $k = 7$. The last $k$ with $f(k) \ge 1$ is $k_0 = 15$. The dashed line marks $2 \log_2 1000 = 19.93$.
:::

::: proposition prop:smm-clique-k0 (The point where the mean falls below 1) {lean="none: real estimates of `f(k)` near `2 log_2 n`; the proof is long"}
1. For $1 \le k < n$,
$$ \frac{f(k + 1)}{f(k)} = \frac{n - k}{(k + 1) \, 2^k} . $$ {#eq:smm-clique-ratio}
If $k \ge \frac32 \log_2 n$, this ratio is at most $n^{-1/2}$.
2. For $n \ge 16$,
$$ 2 \log_2 n - 2 \log_2 \log_2 n - 2 < k_0 < 2 \log_2 n + 1 . $$
:::

::: proof
1. We have $\binom{n}{k + 1} / \binom{n}{k} = (n - k)/(k + 1)$ and $\binom{k + 1}{2} - \binom{k}{2} = k$. If $2^k \ge n^{3/2}$, the ratio is at most $n / n^{3/2} = n^{-1/2}$.

2. For the upper bound, $\binom{n}{k} \le n^k / k!$ gives $f(k) \le (n \, 2^{-(k - 1)/2})^k / k!$. If $k \ge 2 \log_2 n + 1$, then $n \, 2^{-(k - 1)/2} \le 1$ and $f(k) \le 1/k! < 1$. So $k_0 < 2 \log_2 n + 1$.

For the lower bound, let $k = \lfloor 2 \log_2 n - 2 \log_2 \log_2 n - 1 \rfloor$, which is at least 3 for $n \ge 16$. Then $\binom{n}{k} \ge (n/k)^k$ gives $f(k) \ge (n / (k \, 2^{(k - 1)/2}))^k$. Here $\log_2 k \le 1 + \log_2 \log_2 n$, since $k \le 2 \log_2 n$, and $(k - 1)/2 \le \log_2 n - \log_2 \log_2 n - 1$. So $\log_2 (k \, 2^{(k - 1)/2}) \le \log_2 n$, and $f(k) \ge 1$. Hence $k_0 \ge k > 2 \log_2 n - 2 \log_2 \log_2 n - 2$.
:::

A finer computation gives $k_0 = 2 \log_2 n - 2 \log_2 \log_2 n + O(1)$ (@exr:smm-clique-k0). For $n = 100$, 200 and 1000 we get $k_0 = 9$, 11 and 15, while $2 \log_2 n$ is $13.3$, $15.3$ and $19.9$.

By the first moment, $\mathbb{P}(\omega(G) \ge k) = \mathbb{P}(X_k > 0) \le f(k)$. Part 1 says that $f$ falls by a factor at least $\sqrt{n}$ at each step near $k_0$. So $f(k_0 + 2) \le n^{-1/2}$, and $\omega(G) \le k_0 + 1$ whp. The lower bound needs the second moment.

## The second moment of the clique count

::: lemma lem:smm-clique-variance (The variance of the clique count) {lean="none: the variance of the clique count in `G(n, 1/2)`; the proof is long"}
For all large $n$ and each $k$ with $\frac32 \log_2 n \le k \le 2 \log_2 n + 1$,
$$ \mathbb{P}(\omega(G) < k) = \mathbb{P}(X_k = 0) \le \frac{2}{f(k)} + \frac{4 k^4}{n} . $$ {#eq:smm-clique-lemma}
:::

::: proof
We use @prop:smm-variance-indicators. Let $S \sim T$ when $S \ne T$ and $\lvert S \cap T \rvert \ge 2$. Two $k$-sets that share $i$ vertices span $2 \binom{k}{2} - \binom{i}{2}$ edges. There are $\binom{n}{k} \binom{k}{i} \binom{n - k}{k - i}$ ordered pairs with $\lvert S \cap T \rvert = i$. With $\mu = f(k)$ and $\mu^2 = \binom{n}{k}^2 2^{-2\binom{k}{2}}$, we get
$$ \frac{\Delta}{\mu^2} = \sum_{i = 2}^{k - 1} h(i) , \qquad h(i) = \frac{\binom{k}{i} \binom{n - k}{k - i}}{\binom{n}{k}} \, 2^{\binom{i}{2}} . $$
Take $n$ so large that $n - k \ge n/2$, $2 k^2 n^{-1/2} \le 1/2$ and $\sqrt{2} \, k \, n^{-1/8} \le 1/2$ for all $k \le 2 \log_2 n + 1$.

Small overlaps, $2 \le i \le k/2$. We have $\binom{k}{i} \le k^i / i!$, and $\binom{n - k}{k - i} / \binom{n}{k} \le \binom{n}{k - i} / \binom{n}{k} \le (k/(n - k))^i$. Since $i \le k/2 \le \log_2 n + \frac12$, we have $2^{(i - 1)/2} \le n^{1/2}$. So
$$ h(i) \le \frac{1}{i!} \Bigl( \frac{k^2 \, 2^{(i - 1)/2}}{n - k} \Bigr)^i \le \frac{b^i}{i!} , \qquad b = 2 k^2 n^{-1/2} \le \frac12 . $$
The sum over $i \ge 2$ is at most $b^2 e^b / 2 \le b^2 = 4k^4 / n$.

Large overlaps, $k/2 < i \le k - 1$. Put $j = k - i$, so $1 \le j < k/2$. Here $\binom{k}{i} = \binom{k}{j}$, and $\binom{k}{2} - \binom{k - j}{2} = j (2k - j - 1)/2$. Since $\binom{n}{k} 2^{-\binom{k}{2}} = f(k)$,
$$ h(i) = \frac{\binom{k}{j} \binom{n - k}{j}}{f(k)} \, 2^{-j (2k - j - 1)/2} \le \frac{1}{j! \, f(k)} \bigl( k n \, 2^{-(2k - j - 1)/2} \bigr)^j . $$
From $j < k/2$ we get $2k - j - 1 > \frac32 k - 1$, and from $k \ge \frac32 \log_2 n$ we get $2^{-3k/4} \le n^{-9/8}$. So the base is at most $\sqrt{2} \, k \, n \cdot n^{-9/8} = \sqrt{2} \, k \, n^{-1/8} = c \le \frac12$. The sum over $j \ge 1$ is at most $(e^c - 1)/f(k) \le 1/f(k)$.

Together, $\Delta / \mu^2 \le 1/f(k) + 4k^4/n$. With $1/\mu = 1/f(k)$, @prop:smm-variance-indicators gives @eq:smm-clique-lemma.
:::

Pairs with a small overlap are almost independent, and they cost $O(k^4/n)$. Pairs with a large overlap are strongly dependent, but they are few.

## Two values

::: theorem thm:smm-clique-two-point (Two-point concentration of the clique number) {lean="none: rests on lem:smm-clique-variance"}
For all large $n$ there is an integer $k \in \{k_0 - 1, k_0\}$ such that
$$ \mathbb{P}\bigl( \omega(G(n, 1/2)) \in \{k, k + 1\} \bigr) \ge 1 - 3 n^{-1/4} - \frac{4 (2 \log_2 n + 1)^4}{n} . $$
In particular, $\omega(G(n, 1/2)) / (2 \log_2 n) \to 1$ in probability.
:::

::: proof
By @prop:smm-clique-k0, $k_0 - 1 \ge \frac32 \log_2 n$ and $k_0 \le 2 \log_2 n + 1$ for large $n$. So @lem:smm-clique-variance applies to $k_0 - 1$ and to $k_0$, and part 1 of @prop:smm-clique-k0 applies at $k_0 - 1$, $k_0$ and $k_0 + 1$. We use $\mathbb{P}(\omega \ge m) \le f(m)$ for each $m$. There are two cases.

If $f(k_0 + 1) \le n^{-1/4}$, take $k = k_0 - 1$. Then $\mathbb{P}(\omega \ge k_0 + 1) \le n^{-1/4}$. Also $f(k_0 - 1) \ge n^{1/2} f(k_0) \ge n^{1/2}$, so the lemma gives $\mathbb{P}(\omega < k_0 - 1) \le 2 n^{-1/2} + 4 (k_0 - 1)^4 / n$.

If $f(k_0 + 1) > n^{-1/4}$, take $k = k_0$. Then $f(k_0) \ge n^{1/2} f(k_0 + 1) > n^{1/4}$, so the lemma gives $\mathbb{P}(\omega < k_0) \le 2 n^{-1/4} + 4 k_0^4 / n$. Also $f(k_0 + 2) \le n^{-1/2} f(k_0 + 1) < n^{-1/2}$, since $f(k_0 + 1) < 1$. So $\mathbb{P}(\omega \ge k_0 + 2) < n^{-1/2}$.

In both cases the two errors add up to at most $3 n^{-1/4} + 4 (2 \log_2 n + 1)^4 / n$. The last claim follows from $k_0 = 2 \log_2 n - O(\log \log n)$.
:::

A random variable that takes one of two values whp shows **two-point concentration**. The clique number has it although its mean grows like $2 \log_2 n$.

For most $n$ the two values reduce to one. Call $n$ good when $f(k_0) \ge \ln n$ and $f(k_0 + 1) \le 1 / \ln n$.

::: corollary cor:smm-clique-one-value (One value for most $n$) {lean="none: rests on thm:smm-clique-two-point"}
For all large good $n$,
$$ \mathbb{P}\bigl( \omega(G(n, 1/2)) = k_0 \bigr) \ge 1 - \frac{3}{\ln n} - \frac{4 (2 \log_2 n + 1)^4}{n} . $$
The number of $n \le N$ that are not good is $O(N \ln \ln N / \ln N)$.
:::

::: proof
For good $n$, the first moment gives $\mathbb{P}(\omega \ge k_0 + 1) \le f(k_0 + 1) \le 1/\ln n$, and @lem:smm-clique-variance gives $\mathbb{P}(\omega < k_0) \le 2/\ln n + 4 k_0^4 / n$.

For the count, write $f_n$ for $f$ and $L = \ln N$, and consider $\sqrt{N} \le n \le N$. By @prop:smm-clique-k0, $k_0(n) \ge \frac12 \log_2 N$ for these $n$ when $N$ is large, so all $k$ below satisfy $k \ge 2 \ln L$ and $k \ge \log_2 L$. If $n$ is not good, then $1/L \le f_n(k) \le L$ for $k = k_0(n)$ or $k = k_0(n) + 1$. Fix $k$, and let $I_k$ be the set of $n$ with $1/L \le f_n(k) \le L$. From $f_{n+1}(k)/f_n(k) = (n + 1)/(n + 1 - k)$, the value $f_n(k)$ grows with $n$, so $I_k$ is an interval $\{a, \dots, a + m\}$. Its logarithm grows by $-\ln(1 - k/(n + 1)) \ge k/(n + 1)$ at each step, and by at most $2 \ln L$ in all. So $k \ln((a + m + 1)/(a + 1)) \le 2 \ln L$, and $m \le (a + 1)(e^{2 \ln L / k} - 1) \le 4 (a + 1) \ln L / k$, since $e^x - 1 \le 2x$ for $0 \le x \le 1$.

Next we bound $a$. From $f_a(k) \le L$ and $\binom{a}{k} \ge (a/k)^k$ we get $a \le k \, 2^{(k - 1)/2} L^{1/k} \le 2 k \, 2^{(k - 1)/2}$. So $\lvert I_k \rvert = m + 1 \le 12 \cdot 2^{(k - 1)/2} \ln L + 1 \le 12 \cdot 2^{k/2} \ln L$. The relevant $k$ are at most $k_1 = k_0(N) + 1$, since $f_N(k) < N^{-1/2} < 1/L$ for $k \ge k_0(N) + 2$ by part 1 of @prop:smm-clique-k0. Also $f_N(k_0(N)) \ge 1$ with $\binom{N}{k} \le (eN/k)^k$ gives $2^{(k_0(N) - 1)/2} \le e N / k_0(N)$. The sum of $12 \cdot 2^{k/2} \ln L$ over $k \le k_1$ is a geometric sum, at most $4 \cdot 12 \cdot 2^{k_1/2} \ln L \le 96 e N \ln L / k_0(N)$. Since $k_0(N) \ge \log_2 N$ for large $N$, and $n < \sqrt{N}$ adds at most $\sqrt{N}$, the count is $O(N \ln \ln N / \ln N)$.
:::

The numbers of @fig:smm-clique-f show the corollary at work. For $n = 1000$, $f(15) = 16.96 \ge \ln 1000$ and $f(16) = 0.032 \le 1/\ln 1000$, so $n = 1000$ is good. The bounds of the proof are weak at this size, but the exact second moment gives $\mathbb{P}(X_{15} = 0) \le \operatorname{Var} X_{15} / f(15)^2 = 0.178$. With $\mathbb{P}(\omega \ge 16) \le 0.032$, we get $\mathbb{P}(\omega(G(1000, 1/2)) = 15) \ge 0.79$.

## Computing the clique number

A branch and bound search finds the exact clique number of graphs with a few hundred vertices.

::: algorithm alg:smm-clique-number (Clique number by branch and bound)
1. let $R$ be empty, let $P$ be all vertices, and let the best size be 0
2. color $P$ greedily, so that each color class is an independent set, and order $P$ by color
3. take the vertices $v$ of $P$ from the last color down; if $\lvert R \rvert$ plus the color of $v$ is at most the best size, stop this branch
4. else search with $R \cup \{v\}$ and the neighbors of $v$ in $P$, then remove $v$ from $P$
5. when $P$ is empty, compare $\lvert R \rvert$ with the best size
:::

A clique meets each color class at most once, so the colors bound the clique size that a branch can reach. The program `CliqueNumber` follows these steps with sets of bits.

```go file=examples/D4/secondmoment/secondmoment.go region=clique-number
order, colors := colorSort(g, p)
for i := len(order) - 1; i >= 0; i-- {
    if size+colors[i] <= best {
        return
    }
    v := order[i]
    q := and(p, g.adj[v])
    if count(q) == 0 {
        best = max(best, size+1)
    } else {
        grow(size+1, q)
    }
    p[v/64] &^= 1 << (v % 64)
}
```

The test checks the program against a search over all subsets on 30 small random graphs. It also checks the [[paley-graph|Paley graphs]] (@def:srg-paley-graph) on 13 and 17 vertices, whose clique number is 3. @fig:smm-clique shows the clique numbers of 100 samples of $G(200, 1/2)$, drawn by a Python program with seed 6. Here $k_0 = 11$, with $f(11) = 10.76$ and $f(12) = 0.083$, so $n = 200$ is good, and 94 of the 100 graphs have $\omega = 11$.

::: figure fig:smm-clique {fig=d4-smm-clique width=0.6}
The clique numbers of 100 sampled graphs $G(200, 1/2)$: 4 have $\omega = 10$, 94 have $\omega = 11$ and 2 have $\omega = 12$ (seed 6).
:::

::: check chk:smm-clique
1. Use @eq:smm-clique-ratio to compute $f(10)$ from $f(9) = 27.68$ for $n = 100$.
2. In the proof of @lem:smm-clique-variance, why are the pairs with $\lvert S \cap T \rvert \le 1$ left out of $\Delta$?
3. Why does @thm:smm-clique-two-point give the two values of $\alpha(G(n, 1/2))$ too?
:::
