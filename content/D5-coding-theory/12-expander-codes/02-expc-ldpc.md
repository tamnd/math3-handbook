---
title: Low-density parity-check codes
---

The number of edges of a Tanner graph is the number of nonzero entries of the matrix. We now keep the degrees fixed and let the length grow.

::: definition def:expc-ldpc (LDPC code)
Let $c \ge 1$ and $d \ge 1$. A Tanner graph is $(c, d)$-regular if each position has degree $c$ and each check has degree $d$. The binary code of a $(c, d)$-regular graph is a **low-density parity-check code**, or LDPC code.
:::

::: lean def:expc-ldpc
:::

The name refers to a family with fixed $c$ and $d$ and growing $n$. The matrix has $cn$ ones among $mn$ entries, so the density of ones is $c/m$ and tends to 0. The name is also used when the degrees differ but stay bounded.

::: proposition prop:expc-ldpc-rate (The rate from the degrees)
Let $G$ be a Tanner graph with $n$ positions and $m$ checks.

1. The code has rate at least $1 - m/n$.
2. If $G$ is $(c, d)$-regular, then $m = cn/d$, so $C(G)$ has rate at least $1 - c/d$.
3. If $G$ is $(c, d)$-regular and $c$ is even, then the dimension of $C(G)$ is at least $n - m + 1$.
:::

::: proof
1. The code is the null space of a matrix with $m$ rows. Its rank is at most $m$, so the dimension is at least $n - m$ (@thm:rank-nullity-maps).
2. Count the edges from both sides (@prop:graph-bipartite-sides): $cn = dm$.
3. Each column of $H$ has $c$ ones, and $c = 0$ in $\mathbb{F}_2$. So the sum of all rows is 0, and the rank is at most $m - 1$.
:::

::: lean prop:expc-ldpc-rate
:::

So a $(3, 6)$-regular graph always gives rate at least $1/2$. The bound can be far from the truth, since many rows may be dependent.

## Random graphs

R. G. Gallager introduced these codes in 1962, with $c \ge 3$ ones in each column and more than $c$ ones in each row [@gallager1962]. He showed that the typical minimum distance grows in proportion to the length. The graphs are chosen at random, as in the next algorithm (@fig:expc-ldpc).

::: algorithm alg:expc-random-graph (A random regular Tanner graph)
1. input: $n$, $c$, $d$ such that $m = cn/d$ is an integer and $c \le m$
2. write a list that contains each of the $m$ checks exactly $d$ times, and shuffle it
3. join position 1 to the first $c$ checks of the list, position 2 to the next $c$, and so on
4. while some position has the same check twice: exchange the second copy with a random place of the list
5. output: the graph
:::

```go file=examples/D5/expander/expander.go region=random
ends := make([]int, n*c) // position i owns the places ic, ..., ic+c-1
for k := range ends {
    ends[k] = k % m // each check appears d times
}
rng.Shuffle(len(ends), func(a, b int) { ends[a], ends[b] = ends[b], ends[a] })
for k := 0; k < len(ends); k++ {
    first := k - k%c
    if slices.Contains(ends[first:k], ends[k]) { // a double edge: exchange and start again
        l := rng.IntN(len(ends))
        ends[k], ends[l] = ends[l], ends[k]
        k = -1
    }
}
```

::: figure fig:expc-ldpc {fig=d5-expc-ldpc width=0.8}
A $(3, 6)$-regular Tanner graph with 24 positions (top) and 12 checks (bottom), from @alg:expc-random-graph with seed 1. The three edges of one position and the six edges of one check are drawn dark.
:::

The program does not choose all regular graphs with the same probability, and no theorem of this chapter uses it. For seed 1, $n = 1000$, $c = 5$ and $d = 10$ the 500 checks are independent, so the rate is exactly $1/2$. We call this graph $G_{1000}$ and use it below.

## What sparse checks cost

To test a word we read each edge once, so the test needs at most $cn$ additions in $\mathbb{F}_2$. To encode is another matter. We bring $H$ to systematic form by elimination, and the columns of the resulting generator matrix are no longer sparse in general. Then a codeword costs up to $k(n - k)$ additions, which is quadratic in $n$ for a fixed rate. In this chapter only the decoder is linear. Section 12.7 returns to the encoder.

::: check chk:expc-ldpc
1. A $(4, 6)$-regular graph has 600 positions. How many checks does it have? What does @prop:expc-ldpc-rate say about the dimension of its code, given that $c = 4$ is even?
2. Take all seven nonzero sums of the rows in @ex:expc-seven as checks. Show that the graph is $(4, 4)$-regular. Compare the bound of @prop:expc-ldpc-rate, for even $c$, with the dimension of the code.
3. How many letters 1 does a check matrix of a $(5, 10)$-regular code of length 1000 have, and what is the density?
:::
