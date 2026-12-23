---
title: Computing frequencies
---

A program can count the words of length $l$ in the word $\zeta^n(a)$, but this word grows like $r^n$. It is better to count letters of the substitution $\zeta_l$, because then the word is never written.

::: algorithm alg:uqe-word-frequencies (Word frequencies of a substitution)
Input: a primitive substitution $\zeta$, a word $w$ of length $l$ in its language, and $n \ge 0$.

Output: a table with the words of length $l$ that start in $\zeta^n(w)$ inside the block $\zeta^n(w_0)$, and the number of places of each.

1. Start with the table that has only $w$, with the count $1$.
2. Repeat $n$ times: begin an empty table. For each word $v$ of the old table with the count $c$, and for each word $u$ in the row $\zeta_l(v)$, add $c$ to the count of $u$.
:::

Step 2 multiplies the vector of the counts by $Q_l$. Since $\zeta_l$ is primitive, the table has all words of length $l$ in the language for large $n$. By the proof of @thm:uqe-substitution the counts divided by their sum tend to the frequencies. If there are $K$ words and no $\zeta(a)$ is longer than $b$, then the program looks at $nKb$ words at most. In it `Row` computes $\zeta_l(v)$.

```go file=examples/N16/invariant/invariant.go region=frequencies
// WordCounts returns the number of places at which each word as long as w
// starts in the first block of the image of w after n steps.
func (z Substitution) WordCounts(w string, n int) map[string]int {
    count := map[string]int{w: 1}
    for range n {
        next := map[string]int{}
        for v, c := range count {
            for _, u := range z.Row(v) {
                next[u] += c
            }
        }
        count = next
    }
    return count
}
```

For the Thue-Morse substitution and $w = 001$ the counts for $n = 10$ are $170$ or $171$ for each of the six words, with the sum $1024$ (@fig:uqe-words). To get exact frequencies we check $Q_l p = rp$ for a vector $p$ of rational numbers.

::: figure fig:uqe-words {fig=n16-uqe-words width=0.95}
Words of length $3$ that start in the first $2^n$ symbols of the Thue-Morse sequence. Left: the counts of all eight words for $n = 4$. Right: the smallest and the largest share of the six words that occur, for $n$ from $3$ to $12$, and the limit $\frac16$ as a dashed line.
:::

The size of the table is the number of words. The Thue-Morse sequence has $2, 4, 6, 10, 12, 16, 20, 22$ words of the lengths $1$ to $8$, the full shift has $2^l$ (@exr:uqe-word-count).

## Orbits of the skew product

In double precision the product $n^2\sqrt2$ for $n = 10^6$ can have an error of $0.0002$. The map $F$ of @ex:uqe-squares avoids the product. We store a point of $[0, 1)$ as an integer below $2^{64}$ that counts multiples of $2^{-64}$. Addition that drops the last carry is addition modulo $1$. If the stored value of $\alpha$ has the error $\delta < 2^{-64}$, then the point number $n$ has the error $n^2\delta$. For $n = 10^6$ this is less than $10^{-7}$. The discrepancies in @sec:uqe-weyl come from these points and @alg:erg-discrepancy. For $N = 10^6$ we get $0.0006$.

Such a number does not show equidistribution: a rational number that is close enough to $\alpha$ has almost the same discrepancy. And @thm:erg-unique-uniform does not say how large $N$ must be.

::: check chk:uqe-computing
1. Which tables does @alg:uqe-word-frequencies make for the Fibonacci substitution, $w = ab$ and $n = 1, 2$?
2. How many words does the algorithm look at for the Thue-Morse substitution, $l = 3$ and $n = 10$, at most?
3. The orbit in 64-bit integers is periodic, because there are finitely many states. Why is it still useful for $N = 10^6$?
:::
