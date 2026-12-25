---
title: Excedances and the fundamental bijection
---

The statistics so far read the one-line word of $w$. An excedance compares $w_i$ with $i$, so it reads $w$ as a map. This section shows that the number of excedances has the Eulerian distribution. The tool is a bijection of Foata that turns the cycles of a permutation into a word, and the same bijection takes cycles to records.

## Excedances

::: definition def:pst-excedance (Excedance)
An **excedance** of $w \in S_n$ is a place $i$ with $w_i > i$. We write $\operatorname{exc}(w)$ for the number of excedances of $w$. A place $i$ with $w_i < i$ is a [deficiency]{.idx}.
:::

::: lean def:pst-excedance
:::

In the cycles of $w$, an excedance is a step $i \to w(i)$ that goes up, and a deficiency a step that goes down. A cycle of length $\ell \ge 2$ has at least one step up and one step down, and a fixed point has neither. For $n = 3$, the identity has no excedance, $132$, $213$, $321$ and $312$ have one, and $231$ has two: $w_1 = 2 > 1$ and $w_2 = 3 > 2$. So $\operatorname{exc}$ has the distribution $1, 4, 1$ on $S_3$, the row $A(3, k)$ of @sec:pst-eulerian. Also, $i$ is a deficiency of $w$ exactly when $w_i$ is an excedance of $w^{-1}$, since $w^{-1}(w_i) = i > w_i$. So the number of deficiencies of $w$ is $\operatorname{exc}(w^{-1})$.

## The fundamental bijection

By @thm:cycle-decomposition-unique, $w$ is a product of disjoint cycles in exactly one way, up to the order of the cycles and the first element of each. Fix the order: write each cycle with its largest element first, and put the cycles in increasing order of their largest elements. This is the [standard form]{.idx} of $w$. Then erase the parentheses. Foata's **fundamental bijection** is the map $w \mapsto \hat{w}$ from $w$ to the word that remains [@foata1970].

For $w = 3612574$ the cycles are $1 \to 3 \to 1$, $5 \to 5$ and $2 \to 6 \to 7 \to 4 \to 2$. The standard form is $(3 \; 1)(5)(7 \; 4 \; 2 \; 6)$, so $\hat{w} = 3157426$, as in @fig:pst-fundamental.

```go file=examples/D2/permstat/foata.go region=fundamental
for m := 1; m <= len(w); m++ {
    big := true // is m the largest element of its cycle?
    for j := w[m-1]; j != m; j = w[j-1] {
        if j > m {
            big = false
            break
        }
    }
    if big { // write the cycle of m, starting at m
        u = append(u, m)
        for j := w[m-1]; j != m; j = w[j-1] {
            u = append(u, j)
        }
    }
}
```

::: figure fig:pst-fundamental {fig=d2-pst-fundamental width=1.0}
The fundamental bijection on $w = 3612574$. Left: the cycles of $w$, coloured. Right: the word $\hat{w} = 3157426$. Its records 3, 5 and 7 start the cycles, and a bar before each record cuts the word back into cycles.
:::

::: theorem thm:pst-fundamental-bijection (The fundamental bijection) {lean="none: needs the standard cycle form, not in Mathlib"}
The map $w \mapsto \hat{w}$ is a bijection from $S_n$ to $S_n$. For each $w \in S_n$,
$$ \operatorname{cyc}(w) = \operatorname{rec}(\hat{w}), \qquad \operatorname{des}(\hat{w}) = |\{i : w_i < i\}| = \operatorname{exc}(w^{-1}) . $$ {#eq:pst-fundamental}
:::

::: proof
First we show that the records of $\hat{w}$ are the first letters of the cycles. The first letter of a cycle is the largest of its cycle, and it is larger than the largest letters of the cycles before it. So it is larger than all letters before it, and it is a record. Any other letter is smaller than the first letter of its cycle, which comes before it, so it is not a record. This proves $\operatorname{cyc}(w) = \operatorname{rec}(\hat{w})$.

So $w$ can be read off from $u = \hat{w}$: cut $u$ before each record, and read each piece as a cycle. Conversely, take any $u \in S_n$ and cut it before each record. Each piece starts with its record, which is larger than the other letters of the piece, since the next larger letter would be a new record. The first letters of the pieces increase. So the pieces are the standard form of one permutation $w$, and $\hat{w} = u$. The two maps are inverse to each other, and $w \mapsto \hat{w}$ is a bijection.

For the descents, look at two neighbours $a$, $b$ of $\hat{w}$. If $b$ starts a new cycle, it is a record, so $a < b$ is an ascent. In this case $a$ is the last letter of its cycle, so $w(a)$ is the first letter of that cycle, the largest one, and $w(a) \ge a$. If $a$ and $b$ lie in the same cycle, then $b = w(a)$, so $a > b$ exactly when $w(a) < a$. The last letter of $\hat{w}$ is the last letter of its cycle, so again $w(a) \ge a$. So the descents of $\hat{w}$ correspond to the letters $a$ with $w(a) < a$, one for one. The last equation was shown above.
:::

::: corollary cor:pst-exc-eulerian (Excedances and records) {lean="none: rests on the fundamental bijection"}
For $1 \le k \le n$, the number of $w \in S_n$ with $\operatorname{exc}(w) = k - 1$ is the Eulerian number $A(n, k)$. The number of $w \in S_n$ with $\operatorname{rec}(w) = k$ is the Stirling number $c(n, k)$.
:::

::: proof
The maps $w \mapsto w^{-1}$ and $w \mapsto \hat{w}$ are bijections of $S_n$. By @eq:pst-fundamental, the number of $w$ with $\operatorname{exc}(w) = k - 1$ is the number of $v = w^{-1}$ with $k - 1$ deficiencies, which is the number of $u = \hat{v}$ with $\operatorname{des}(u) = k - 1$. This is $A(n, k)$. The second claim follows from $\operatorname{cyc}(w) = \operatorname{rec}(\hat{w})$ and @def:stirling-first.
:::

So the bijection proves @ex:pst-records again, now with a map. The statistics that have the Eulerian distribution, such as $\operatorname{des}$ and $\operatorname{exc}$, are called [Eulerian statistics]{.idx}. The test `TestFundamental` checks @eq:pst-fundamental and the inverse map for $n \le 8$, and `TestEulerian` checks that $\operatorname{exc}$ is Eulerian for $n \le 9$.

The bijection keeps two numbers at once. By @eq:pst-fundamental, it takes the pair formed by $\operatorname{cyc}(w)$ and the number of deficiencies of $w$ to the pair $\operatorname{rec}(\hat{w})$, $\operatorname{des}(\hat{w})$. So these two pairs have the same joint distribution on $S_n$. Two separate proofs by generating polynomials, one for each statistic, would not show this.

::: check chk:pst-fundamental-bijection
1. Find $\hat{w}$ for $w = 2431$, and check @eq:pst-fundamental.
2. Which permutation $w$ has $\hat{w} = 21534$?
:::
