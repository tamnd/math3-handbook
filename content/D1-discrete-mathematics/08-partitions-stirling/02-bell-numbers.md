---
title: The Bell numbers
---

The four friends of the opening could sit in 15 ways in all. This number counts the partitions of a 4-set with any number of blocks.

::: definition def:bell-number (Bell number)
For an integer $n \ge 0$, the **Bell number** $B_n$ is the number of partitions of $[n]$. By the sum rule,
$$ B_n = \sum_{k=0}^{n} S(n, k) . $$
:::

::: lean def:bell-number
:::

The row sums of @fig:ptn-stirling-triangle give
$$ B_0, B_1, \dots, B_{10} = 1, 1, 2, 5, 15, 52, 203, 877, 4140, 21147, 115975 . $$
The value $B_3 = 5$ is the count of F1 Chapter 6 (@ex:rel-partitions-small). By @thm:equivalence-partition, $B_n$ is also the number of equivalence relations on an $n$-set.

::: example ex:ptn-rhymes (Rhyme schemes)
A poem has four lines. Its rhyme scheme says which lines rhyme with which, as $abab$ or $aabb$. Rhyming is an equivalence relation on the lines, so a rhyme scheme is a partition of $[4]$: $abab$ is $13|24$, and $aabb$ is $12|34$. There are $B_4 = 15$ rhyme schemes for four lines, and $B_{14} = 190\,899\,322$ for a sonnet of fourteen lines.
:::

## A recurrence

The Bell numbers have a recurrence of their own, with binomial coefficients as weights.

::: proposition prop:ptn-bell-recurrence (The recurrence for $B_n$)
For each $n \ge 0$,
$$ B_{n+1} = \sum_{k=0}^{n} \binom{n}{k} B_k . $$ {#eq:ptn-bell-rule}
:::

::: proof
Sort the partitions of $[n + 1]$ by the block $T$ that contains $n + 1$. Let $T \setminus \{n + 1\}$ have $n - k$ elements. There are $\binom{n}{n-k} = \binom{n}{k}$ choices of these elements in $[n]$. The other blocks form a partition of the remaining $k$ elements of $[n]$, and there are $B_k$ of them. So the product rule gives $\binom{n}{k} B_k$ partitions for each $k$, and the sum rule adds them.
:::

::: lean prop:ptn-bell-recurrence
:::

For example, $B_5 = \binom{4}{0} \cdot 1 + \binom{4}{1} \cdot 1 + \binom{4}{2} \cdot 2 + \binom{4}{3} \cdot 5 + \binom{4}{4} \cdot 15 = 1 + 4 + 12 + 20 + 15 = 52$. Chapter 7 found the same rule from the exponential generating function of the Bell numbers (@exr:gf-bell-egf).

## The Bell triangle

The recurrence needs a row of Pascal's triangle for each new number. A triangle that C. S. Peirce found in 1880 needs additions only. It is often called the Bell triangle. Its rows are built by two rules:

1. row 0 is the single number 1, and each later row starts with the last number of the row above it;
2. each further entry of a row is the entry to its left plus the entry above that one.

Write $A(n, k)$ for the entry $k$ of row $n$, for $0 \le k \le n$. The rules say $A(0, 0) = 1$, $A(n, 0) = A(n - 1, n - 1)$ for $n \ge 1$, and $A(n, k) = A(n, k - 1) + A(n - 1, k - 1)$ for $1 \le k \le n$. @fig:ptn-bell-triangle shows rows 0 to 6.

::: figure fig:ptn-bell-triangle {fig=d1-bell-triangle width=0.8}
The Bell triangle, rows 0 to 6. Each row starts with the last entry of the row above, and each further entry is the entry to its left plus the entry above that one, as $37 = 27 + 10$. The first column, shaded, holds the Bell numbers $B_0, \dots, B_6$, and the last entry of row $n$ is $B_{n+1}$.
:::

::: proposition prop:ptn-bell-triangle (The Bell triangle)
For $0 \le k \le n$,
$$ A(n, k) = \sum_{j=0}^{k} \binom{k}{j} B_{n-k+j} . $$
In particular $A(n, 0) = B_n$ and $A(n, n) = B_{n+1}$.
:::

::: proof
We use induction on $n$. For $n = 0$ both sides are 1. Let $n \ge 1$, and assume the formula for the row $n - 1$. Then $A(n, 0) = A(n - 1, n - 1) = \sum_j \binom{n-1}{j} B_j = B_n$ by @eq:ptn-bell-rule, which is the formula for $k = 0$.

Now let $1 \le k \le n$, and assume the formula for $A(n, k - 1)$. By the rule of the triangle and the two formulas,
$$ A(n, k) = \sum_{j} \binom{k-1}{j} B_{n-k+1+j} + \sum_{j} \binom{k-1}{j} B_{n-k+j} = \sum_{j} \Bigl( \binom{k-1}{j-1} + \binom{k-1}{j} \Bigr) B_{n-k+j} , $$
where the first sum was shifted from $j$ to $j - 1$. Pascal's rule @eq:bin-pascal-rule turns the bracket into $\binom{k}{j}$. This proves the formula for $k$. For $k = n$ it gives $A(n, n) = \sum_j \binom{n}{j} B_j = B_{n+1}$, again by @eq:ptn-bell-rule.
:::

::: lean prop:ptn-bell-triangle
:::

The triangle needs about $n^2/2$ additions for $B_0, \dots, B_n$ and keeps only one row at a time. The Bell numbers grow fast: $B_{25}$ still fits into 64 bits, but $B_{26}$ does not. The Go version in `examples/D1/stirling` uses the big integers of `math/big`:

```go file=examples/D1/stirling/stirling.go region=triangle
B := []*big.Int{big.NewInt(1)}
row := []*big.Int{big.NewInt(1)}
for len(B) <= n {
    next := []*big.Int{row[len(row)-1]}
    for _, a := range row {
        next = append(next, new(big.Int).Add(next[len(next)-1], a))
    }
    B = append(B, next[0])
    row = next
}
return B
```

The test in the package checks the numbers of the triangle against the row sums of the Stirling numbers up to $n = 100$, and the example prints the first Bell number above $2^{64}$:

```text
26 4638590332229999353 49631246523618756274
846749014511809332450147
```
The first line gives $n = 26$, $B_{25}$ and $B_{26}$, and the second line gives $B_{30}$.

::: check chk:ptn-bell
1. Compute row 7 of the Bell triangle from row 6 in @fig:ptn-bell-triangle, and read off $B_7$ and $B_8$.
2. How many equivalence relations does a set of 5 elements have?
3. How many of the 15 partitions of $[4]$ have 1 and 4 in the same block?
:::
