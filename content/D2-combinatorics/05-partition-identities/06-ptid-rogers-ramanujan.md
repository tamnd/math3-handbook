---
title: The Rogers-Ramanujan identities
---

The identities of this chapter so far have proofs of a few lines once the right bijection or involution is found. The two identities of this section look as simple, but their proofs need more tools than this chapter has. We state them in two forms, read them as statements about partitions, and check them by machine. The proofs are not given here, and the notes at the end of the chapter point to them.

## Two forms of the identities

::: theorem thm:ptid-rogers-ramanujan (The Rogers-Ramanujan identities) {lean="none: a long proof"}
As formal power series in $q$,
$$ \sum_{k \ge 0} \frac{q^{k^2}}{(q)_k} = \prod_{n \ge 0} \frac{1}{(1 - q^{5n+1})(1 - q^{5n+4})} , $$ {#eq:ptid-rr-first}
$$ \sum_{k \ge 0} \frac{q^{k^2 + k}}{(q)_k} = \prod_{n \ge 0} \frac{1}{(1 - q^{5n+2})(1 - q^{5n+3})} . $$ {#eq:ptid-rr-second}
:::

These are the **Rogers-Ramanujan identities**. In the notation of @def:ptid-q-pochhammer the right sides are $1/((q; q^5)_\infty (q^4; q^5)_\infty)$ and $1/((q^2; q^5)_\infty (q^3; q^5)_\infty)$. Both sides of the first identity start with $1 + q + q^2 + q^3 + 2q^4$, and both sides of the second start with $1 + q^2 + q^3 + q^4 + q^5 + 2q^6$. The left sides look like the series of @eq:qan-euler-distinct, and the right sides count partitions with parts in fixed classes modulo 5. Nothing in the left sides points to the number 5.

The right side of @eq:ptid-rr-first counts the partitions into parts congruent to 1 or 4 modulo 5, as in @sec:ptid-generating-functions. The left side counts partitions too. A partition into $k$ parts $\lambda_1 > \lambda_2 > \dots > \lambda_k$ with $\lambda_i - \lambda_{i+1} \ge 2$ contains the staircase $2k - 1, 2k - 3, \dots, 3, 1$, which has $k^2$ cells. Remove it: the numbers $\lambda_i - (2k - 2i + 1)$ are a partition with at most $k$ parts, padded with zeros. This is a bijection, so by @prop:ptid-at-most-k-parts the term $q^{k^2}/(q)_k$ counts the partitions into $k$ parts that differ by at least 2. For the second identity the staircase is $2k, 2k - 2, \dots, 2$, with $k^2 + k$ cells, and the smallest part is at least 2.

::: corollary cor:ptid-rr-partitions (The identities as statements on partitions) {lean="none: rests on Rogers-Ramanujan"}
For each $n \ge 0$:

1. the partitions of $n$ whose parts differ by at least 2 are as many as the partitions of $n$ into parts congruent to $\pm 1$ modulo 5;
2. the partitions of $n$ whose parts differ by at least 2 and are at least 2 are as many as the partitions of $n$ into parts congruent to $\pm 2$ modulo 5.
:::

For $n = 9$ there are five partitions of each kind in the first identity, drawn in @fig:ptid-rogers-ramanujan. The parts that differ by at least 2 give $9$, $8 + 1$, $7 + 2$, $6 + 3$ and $5 + 3 + 1$. The parts in $\{1, 4, 6, 9\}$ give $9$, $6 + 1 + 1 + 1$, $4 + 4 + 1$, $4 + 1 + 1 + 1 + 1 + 1$ and nine parts 1. No natural map pairs the two rows.

::: figure fig:ptid-rogers-ramanujan {fig=d2-ptid-rogers-ramanujan width=0.95}
The partitions of 9 in the first Rogers-Ramanujan identity. Top row: the five partitions whose parts differ by at least 2. Bottom row: the five partitions into parts congruent to 1 or 4 modulo 5. Each row is coloured with one colour.
:::

There is a third reading of the left side of @eq:ptid-rr-first. The term $q^{k^2}/(q)_k$ also counts the partitions whose Durfee square has side $k$ and no cells below it, that is, the partitions into exactly $k$ parts, all at least $k$. It is the Durfee identity @eq:ptid-durfee with one of the two pieces removed.

## History in brief

L. J. Rogers proved both identities in 1893, in a long paper on the expansion of infinite products [@rogers1893]. The paper drew no attention. S. Ramanujan found the identities before 1913 with no proof, and P. A. MacMahon stated them in his book on partitions, with the forms of @cor:ptid-rr-partitions [@macmahon1916]. MacMahon had no proof, and he checked the coefficients of the two sides by hand. In 1917 Ramanujan found Rogers's paper, and I. Schur proved the identities again, independently, with polynomials that approximate the two sums [@schur1917]. Schur stated the identities as equalities between classes of partitions, the form we have used.

A proof by bijection had to wait until 1981. A. M. Garsia and S. C. Milne built one with the involution principle of Chapter 1 (@thm:invol-garsia-milne) [@garsiamilne1981]. Their map combines the bijections of several simpler identities, and it is long. No simple bijection between the two families of @fig:ptid-rogers-ramanujan is known.

## A check by machine

The two sides of each identity can be compared for all $n \le N$ in time polynomial in $N$, as MacMahon did by hand for small $n$. The function `RogersRamanujan` of `examples/D2/partitions` computes three lists for $a = 0$ or $a = 1$. The first is the coefficients of $\sum_k q^{k^2 + ak}/(q)_k$, by the partitions into at most $k$ parts. The second counts the partitions with parts that differ by at least 2 and exceed $a$. It uses the numbers $g_m(n)$ of such partitions of $n$ with parts at most $m$, and the rule
$$ g_m(n) = g_{m-1}(n) + g_{m-2}(n - m) , $$ {#eq:ptid-gap-recurrence}
where the second term counts those with largest part $m$, since the next part is at most $m - 2$. The third list counts the partitions into parts congruent to $a + 1$ or $4 - a$ modulo 5, by the method of @alg:partition-numbers.

```go file=examples/D2/partitions/partitions.go region=rogers-ramanujan
sum = make([]int64, N+1)
for k := 0; k*k+a*k <= N; k++ {
    // q^(k^2 + ak) times the partitions into at most k parts
    c := make([]int64, N+1)
    c[0] = 1
    for j := 1; j <= k; j++ {
        for m := j; m <= N; m++ {
            c[m] += c[m-j]
        }
    }
    for m := 0; m+k*k+a*k <= N; m++ {
        sum[m+k*k+a*k] += c[m]
    }
}
// g[m][n]: partitions of n, parts > a, at most m, differing by >= 2
g := make([][]int64, N+1)
for m := range g {
    g[m] = make([]int64, N+1)
    g[m][0] = 1
    for n := 1; n <= N; n++ {
        if m > 0 {
            g[m][n] = g[m-1][n]
        }
        if m > a && n >= m {
            g[m][n] += g[max(m-2, 0)][n-m]
        }
    }
}
gaps = g[N]
mod5 = make([]int64, N+1)
mod5[0] = 1
for j := 1; j <= N; j++ {
    if j%5 == a+1 || j%5 == 4-a {
        for m := j; m <= N; m++ {
            mod5[m] += mod5[m-j]
        }
    }
}
```

The tests run the function with $N = 200$ for both values of $a$, and check that the three lists agree. At $n = 200$ the counts are $36751595$ for the first identity and $22958885$ for the second. This checks @thm:ptid-rogers-ramanujan for $n \le 200$, which is far from a proof. It is a test that any proof must pass, and it would detect a misprint in the statement.

::: check chk:ptid-rogers-ramanujan
1. List the partitions of 10 with parts that differ by at least 2, and the partitions of 10 into parts congruent to $\pm 1$ modulo 5.
2. Do the same for the second identity and $n = 10$.
3. Find the coefficient of $q^9$ in $\sum_k q^{k^2}/(q)_k$ term by term.
:::
