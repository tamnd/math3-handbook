---
title: Computing ranks and small cases
---

## Rank over a prime field

The method turns a question on sets into a rank, and a rank is easy to compute. Over $\mathbb{F}_p$ there are no rounding errors, and all numbers stay below $p$. The code of this section is in the package `linalg`.

::: algorithm alg:ldim-rank (Rank modulo a prime)
*Input:* a prime $p$ and an $m \times n$ matrix $A$ with entries in $\mathbb{F}_p$.

1. Put $r = 0$. The first $r$ rows are finished.
2. For each column $c = 1, \dots, n$: look for a row $i > r$ with $A_{ic} \ne 0$. If there is none, go to the next column.
3. Otherwise exchange the rows $i$ and $r + 1$, and increase $r$ by 1. Subtract from each row $i > r$ the multiple $A_{ic} A_{rc}^{-1}$ of row $r$.

*Output:* the number $r$, the rank of $A$ over $\mathbb{F}_p$.
:::

*Why this is right.* The steps do not change the span of the rows. After column $c$, all rows below row $r$ have zeros in the columns $1, \dots, c$. At the end these rows are 0. The first $r$ rows have their first nonzero entries in different columns, so they are independent. The number of operations in $\mathbb{F}_p$ is at most a constant times $m n \min(m, n)$, and there is one inverse for each row that is finished. By the small theorem of Fermat the inverse of $x$ is $x^{p-2}$.

```go file=examples/D7/linalg/linalg.go region=rank
r := 0 // the rows a[0], ..., a[r-1] are finished
for c := 0; c < len(a[0]) && r < len(a); c++ {
    i := r
    for i < len(a) && a[i][c] == 0 {
        i++
    }
    if i == len(a) {
        continue // no pivot in column c
    }
    a[r], a[i] = a[i], a[r]
    inv := power(a[r][c], p-2, p)
    for i := r + 1; i < len(a); i++ {
        f := a[i][c] * inv % p
        for j := c; j < len(a[i]); j++ {
            a[i][j] = (a[i][j] + (p-f)*a[r][j]) % p
        }
    }
    r++
}
```

For $p = 2$ a row with at most 64 entries is one machine word, and to subtract a row is one operation `^`. The program keeps one word for each possible highest bit. A new word is reduced until it is 0 or has a highest bit that is not yet used.

```go file=examples/D7/linalg/linalg.go region=ranktwo
var pivot [64]uint64 // pivot[b] is 0 or a word with highest bit b
r := 0
for _, w := range words {
    for w != 0 {
        b := bits.Len64(w) - 1
        if pivot[b] == 0 {
            pivot[b] = w
            r++
            break
        }
        w ^= pivot[b]
    }
}
```

::: example ex:ldim-rank-j (One matrix, many ranks)
Let $A = J - I$ be the $n \times n$ matrix with 0 on the diagonal and 1 at all other places. Over $\mathbb{Q}$ its determinant is $(-1)^{n-1} (n - 1)$, so for $n \ge 2$ the rank is $n$. Modulo a prime $p$ that divides $n - 1$, the sum of all rows is 0, and the rank is $n - 1$. So over $\mathbb{F}_2$ the rank is $n$ for even $n$ and $n - 1$ for odd $n$. The rank over $\mathbb{F}_p$ is never larger than the rank over $\mathbb{Q}$, since an integer determinant that is not 0 modulo $p$ is not 0. So one computation modulo $p$ gives a safe lower bound for the rational rank. The proof of @thm:ldim-frankl-wilson does the same.
:::

## Largest families for small $n$

To test a bound we need the largest family itself. Make a graph whose vertices are the allowed sets, and join two sets if the rule allows them together. A family is then a clique, and we look for a largest clique. The function `MaxClique` tries the vertices one by one. It stops early if the candidates that are left are too few to beat the best clique so far.

```go file=examples/D7/linalg/linalg.go region=clique
var grow func(clique, cand uint64)
grow = func(clique, cand uint64) {
    if bits.OnesCount64(clique) > bits.OnesCount64(best) {
        best = clique
    }
    // each round takes one vertex v: first all cliques with v, then v leaves cand
    for cand != 0 && bits.OnesCount64(clique)+bits.OnesCount64(cand) > bits.OnesCount64(best) {
        v := bits.TrailingZeros64(cand)
        grow(clique|1<<v, cand&adj[v])
        cand &^= 1 << v
    }
}
```

The rules on parity have four forms. The table gives the largest number of different clubs for $n \le 6$, as the program finds it.

| sizes | intersections | $n = 1$ | 2 | 3 | 4 | 5 | 6 | value |
|---|---|---|---|---|---|---|---|---|
| odd | even | 1 | 2 | 3 | 4 | 5 | 6 | $n$ |
| even | even | 1 | 2 | 2 | 4 | 4 | 8 | $2^{\lfloor n/2 \rfloor}$ |
| odd | odd | 1 | 1 | 2 | 2 | 4 | 4 | $2^{\lfloor (n-1)/2 \rfloor}$ |
| even | odd | 1 | 1 | 3 | 3 | 5 | 5 | $2 \lceil n/2 \rceil - 1$ |

The first two rows are @thm:ldim-oddtown and @thm:ldim-eventown. The third row is @exr:ldim-odd-odd. For the last row, add one new person to each club of an even size. This gives clubs for the odd rule with $n + 1$ people, so there are at most $n + 1$ of them. The table shows that this simple bound is not exact. We state the value in the last row without proof.

## The numbers of the chapter

The graph $G_2$ of @thm:ldim-ramsey has 56 vertices, so each set of neighbors is one word. The program finds a largest clique with 7 vertices and a largest independent set with 8, in less than a second. For $p = 3$ there are $2\,220\,075$ vertices, and a search for a largest clique by this method is hopeless. The theorem gives the bound 351 without any search.

From $p = 19$ on, the number $\binom{4p-1}{2p-1}$ in @eq:ldim-parts has more than 64 bits. The package `math/big` of Go computes them exactly, so no rounding can change the comparison of 1562 and 1326.

```go file=examples/D7/linalg/linalg.go region=parts
all := new(big.Int).Binomial(4*p-1, 2*p-1)
part := new(big.Int).Binomial(4*p-1, p-1)
m, rest := new(big.Int).DivMod(all, part, new(big.Int))
if rest.Sign() > 0 {
    m.Add(m, big.NewInt(1))
}
```

The last function tests weak saturation. It adds every edge that completes a $K_r$ until nothing changes. The order of the steps does not matter: an edge that is allowed now is allowed later too, because the graph only grows. So the final graph is the same for each order.

```go file=examples/D7/linalg/linalg.go region=close
for again := true; again; {
    again = false
    for u := range g {
        for v := range u {
            if g[u]>>v&1 == 0 && hasClique(g, g[u]&g[v], r-2) {
                g[u] |= 1 << v
                g[v] |= 1 << u
                again = true
            }
        }
    }
}
```

A loop over all graphs with a given number of edges then confirms @cor:ldim-weak-saturation for $r = 3, 4, 5$ and $n \le 6$. For $r = 4$ and $n = 7$ the program also finds 11 edges, after it has tried all $2^{20}$ graphs with at most 10 edges.

::: check chk:ldim-computing
1. What is the rank of $J - I$ for $n = 7$ over $\mathbb{F}_2$, over $\mathbb{F}_3$ and over $\mathbb{F}_5$?
2. Why can a rank modulo $p$ prove that integer vectors are independent, but not that they are dependent?
3. In the function that closes a graph, why is a set of $r - 2$ common neighbors that are pairwise adjacent what we need?
:::
