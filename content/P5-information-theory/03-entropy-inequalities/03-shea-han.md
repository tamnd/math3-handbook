---
title: Han's inequality
---

In the opening, three pairs of variables held twice the entropy of the triple. For $n$ variables, leave out one variable at a time. Each variable is then in $n - 1$ of the $n$ shorter lists.

We write $X_{\setminus i}$ for $X_{[n] \setminus \{i\}}$, the list of all variables except $X_i$.

::: theorem thm:shea-han (Han's inequality) {lean="none: not in Mathlib"}
Let $n \ge 1$, and let $X_1, \ldots, X_n$ have values in finite alphabets. Then
$$ (n - 1) \, H(X_1, \ldots, X_n) \le \sum_{i=1}^n H(X_{\setminus i}) . $$ {#eq:shea-han}
:::

This is **Han's inequality**. For $n = 1$ both sides are 0. For $n = 2$ it is subadditivity.

::: proof
Fix $i$, and use part 2 of @thm:shea-submodular for $S = [i]$ and $T = [n] \setminus \{i\}$. The union is $[n]$ and the intersection is $[i - 1]$, so
$$ H(X_{[n]}) + H(X_{[i-1]}) \le H(X_{[i]}) + H(X_{\setminus i}) . $$
Add these $n$ inequalities. The sum of $H(X_{[i]}) - H(X_{[i-1]})$ over $i = 1, \ldots, n$ is $H(X_{[n]}) - H(X_\emptyset) = H(X_{[n]})$. So $n H(X_{[n]}) \le H(X_{[n]}) + \sum_i H(X_{\setminus i})$.
:::

::: example ex:shea-han-numbers (The three bits)
In @ex:shea-table the three pairs have the entropy 1.5 each, and $2 \cdot 2 \le 4.5$. For the bits $X_1$, $X_2$ and $X_1 + X_2$ modulo 2, each pair has the entropy 2 and so has the triple. Then $2 \cdot 2 \le 6$. If the three bits are independent and fair, both sides are 6.
:::

## Averages over all sets of one size

Han's inequality compares the sets of size $n$ with those of size $n - 1$. The same step works between any two neighbouring sizes. For $k = 1, \ldots, n$ let
$$ h_k = \frac1k \cdot \frac1{\binom nk} \sum_{|S| = k} H(X_S) , \qquad g_k = \frac1k \cdot \frac1{\binom nk} \sum_{|S| = k} H(X_S \mid X_{[n] \setminus S}) . $$ {#eq:shea-averages}
The sums run over all sets $S \subseteq [n]$ with $k$ elements. So $h_k$ is the mean entropy *per variable* of a random set of $k$ variables. The number $g_k$ is the same mean if all the other variables are known. For $k = n$ nothing else is left to know, and $h_n = g_n = \frac1n H(X_1, \ldots, X_n)$.

::: theorem thm:shea-han-averages (Averages over sets) {lean="none: not in Mathlib"}
Let $X_1, \ldots, X_n$ have values in finite alphabets. Then
$$ g_1 \le g_2 \le \cdots \le g_n = \frac{H(X_1, \ldots, X_n)}n = h_n \le h_{n-1} \le \cdots \le h_1 . $$
:::

::: proof
Let $1 \le k < n$. We compare the sets of size $k$ with those of size $k + 1$.

*The numbers $h_k$.* Let $W$ have $k + 1$ elements. Han's inequality for the variables $X_i$ with $i \in W$ says $k H(X_W) \le \sum_{i \in W} H(X_{W \setminus \{i\}})$. Add this over all such $W$. A set $S$ of size $k$ arises as $W \setminus \{i\}$ exactly $n - k$ times, once for each $i$ outside $S$. So
$$ k \sum_{|W| = k+1} H(X_W) \le (n - k) \sum_{|S| = k} H(X_S) . $$
By @eq:shea-averages the left side is $k (k + 1) \binom n{k+1} h_{k+1}$, and the right side is $(n - k) \, k \binom nk h_k$. The factors $(k + 1) \binom n{k+1}$ and $(n - k) \binom nk$ are equal: both count the pairs of a set $W$ and an element $i \in W$. Hence $h_{k+1} \le h_k$.

*The numbers $g_k$.* Let $W$ have $k + 1$ elements, and let $Z = X_{[n] \setminus W}$. For $i \in W$ the chain rule gives $H(X_{W \setminus \{i\}} \mid X_i, Z) = H(X_W \mid Z) - H(X_i \mid Z)$. Add this over $i \in W$. Subadditivity with a condition is stated for two variables after @cor:entr-subadditivity, and induction gives it for more. It says $\sum_{i \in W} H(X_i \mid Z) \ge H(X_W \mid Z)$. So
$$ \sum_{i \in W} H(X_{W \setminus \{i\}} \mid X_i, Z) \le (k + 1) H(X_W \mid Z) - H(X_W \mid Z) = k H(X_W \mid Z) . $$
The condition $(X_i, Z)$ is the list of all variables outside $W \setminus \{i\}$. Add over all $W$ and count as before. This gives $(n - k) \, k \binom nk g_k \le k (k + 1) \binom n{k+1} g_{k+1}$, and so $g_k \le g_{k+1}$.
:::

::: example ex:shea-averages (Two tables)
For @ex:shea-table, $h_1 = \frac13(0.811 + 1 + 0.811) = 0.874$, $h_2 = \frac12 \cdot 1.5 = 0.75$ and $h_3 = \frac23 = 0.667$. From above, the numbers fall to $H(X_1, X_2, X_3)/3$. From below, $g_1 = 2 - 1.5 = 0.5$, and $g_2 = \frac12 \cdot \frac13 (1.189 + 1 + 1.189) = 0.563$, and $g_3 = 0.667$.

@fig:shea-averages shows $h_k$ and $g_k$ for two laws of four bits. In the second one, three bits are fair and independent, and the fourth is their sum modulo 2. Every three of the four bits look like independent fair bits, and among the numbers $h_k$ only $h_4 = 0.75$ shows that they are not.
:::

::: figure fig:shea-averages {fig=p5-shea-averages width=1.0 panels=2}
The averages $h_k$ (filled dots) and $g_k$ (open dots) for four bits. Left: a uniform word from $0000$, $0001$, $0011$, $0111$, $1111$. Right: three independent fair bits and their sum modulo 2. In both panels the two lines meet at $k = 4$, at the value $H(X_1, \ldots, X_4)/4$.
:::

What do the averages say about a file? Cut a text into blocks, and let $X_i$ be the letter at place $i$ of a random block. If you may keep only $k$ of the $n$ places, chosen at random, you keep at least the part $\frac kn$ of the entropy on average, since $k h_k \ge \frac kn H(X_1, \ldots, X_n)$. If you lose $k$ random places, then what you lose, given what you still have, is $k g_k \le \frac kn H(X_1, \ldots, X_n)$ on average.

The function `Averages` in `examples/P5/shearer` computes $h_k$ from the list `h` of the entropies $H(X_S)$. The function `SubsetEntropies` gives `h` from a table of a law, where the bits of the number `s` mark the elements of $S$.

```go file=examples/P5/shearer/shearer.go region=averages
// Averages returns h_1, ..., h_n: the mean of H(X_S) over the sets S with k
// elements, divided by k. The number h[s] is the entropy of the set s.
func Averages(h []float64) []float64 {
    n := bits.Len(uint(len(h))) - 1
    sum := make([]float64, n+1)
    sets := make([]float64, n+1)
    for s, value := range h {
        k := bits.OnesCount(uint(s))
        sum[k] += value
        sets[k]++
    }
    for k := 1; k <= n; k++ {
        sum[k] /= sets[k] * float64(k)
    }
    return sum[1:]
}
```

::: check chk:shea-han
1. Four variables have $H(X_{\setminus i}) = 3$ for each $i$. How large can $H(X_1, \ldots, X_4)$ be?
2. Let $X_1 = X_2$ be a fair bit, and let $X_3$ be another fair bit, independent of $X_1$. Find $h_1, h_2, h_3$ and $g_1, g_2, g_3$.
3. Suppose that $h_1 = h_n$. What does this say about the variables?
:::
