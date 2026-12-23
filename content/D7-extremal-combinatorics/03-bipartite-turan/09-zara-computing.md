---
title: Computing
---

A computer search can find the small values of $z(n, n; 2, 2)$ in @fig:zara-reiman. There are $2^{64}$ matrices of zeros and ones with 8 rows and 8 columns, so a search needs two ideas: use the symmetry, and stop early.

## The search

*Symmetry.* A new order of the rows or of the columns changes nothing. So we may assume that the numbers of ones in the rows do not increase from the top to the bottom. The columns that are equal in all rows so far form a class, and we may exchange the columns inside a class. So we may assume that the next row has its ones at the start of each class. This row then cuts each class into at most two smaller classes.

*A bound.* Suppose that $r$ rows are still missing. A row with $c$ ones uses $\binom{c}{2}$ pairs of columns, and no pair may be used twice. Let $P$ be the number of pairs that no row uses so far, and let $c$ be the number of ones of the last row. The missing rows have at most $c$ ones each, and the sum of their numbers $\binom{c_i}{2}$ is at most $P$. We compute the largest possible $\sum c_i$. If this is not enough to beat the best matrix so far, then we stop.

To find this largest sum, start with empty rows and add ones. The step from $c - 1$ to $c$ ones in a row costs $c - 1$ new pairs. The costs grow with $c$, so it is best to fill all rows to the same height, one level after the other. The following lines do this, where `top` is $c$ and `pairs` is $P$.

```go file=examples/D7/zarankiewicz/zarankiewicz.go region=rest
sum := 0
for c := 1; c <= top; c++ {
    // a row with c-1 ones gets one more and uses c-1 new pairs of columns
    k := r
    if c > 1 && pairs/(c-1) < k {
        k = pairs / (c - 1)
    }
    sum += k
    pairs -= k * (c - 1)
    if k < r {
        break
    }
}
return sum
```

::: algorithm alg:zara-search (The best matrix without a rectangle)
Input: numbers $m, n \ge 1$. The state is a list of rows, the classes of equal columns, the number $P$ of free pairs and the number of ones. The best matrix is empty at the start.

1. If the list has $m$ rows, record it as the best matrix and go back.
2. Go through the rows that share at most one column of ones with each earlier row. Take only rows with their ones at the start of the classes, and with at most as many ones as the last row. Do steps 3 and 4 for each of them, and then go back.
3. Compute the bound for the rows that are still missing after this row.
4. If the ones so far, the ones of this row and the bound together beat the best matrix, add the row, cut the classes, go to step 1, and remove the row afterwards.
5. Return the best matrix.
:::

The algorithm is correct: the two assumptions on the order lose no matrix up to symmetry, and a branch that stops has no better matrix. It ends since there are finitely many rows. The main step in Go is this.

```go file=examples/D7/zarankiewicz/zarankiewicz.go region=search
s.Nodes++
r := s.M - len(s.rows)
if r == 0 {
    s.Ones, s.Best = ones, append([]uint32(nil), s.rows...)
    return
}
s.eachRow(cut, func(row uint32, next []int) {
    c := bits.OnesCount32(row)
    p := pairs - c*(c-1)/2
    if c <= top && p >= 0 && ones+c+rest(r-1, p, c) > s.Ones {
        s.rows = append(s.rows, row)
        s.place(ones+c, c, p, next)
        s.rows = s.rows[:len(s.rows)-1]
    }
})
```

::: example ex:zara-search-run (What the search finds)
The table shows the results. A node is a call of the function `place`.

| $n$ | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $z(n, n; 2, 2)$ | 6 | 9 | 12 | 16 | 21 | 24 | 29 | 34 |
| bound of @thm:zara-reiman | 6 | 9 | 12 | 16 | 21 | 25 | 30 | 35 |
| nodes | 7 | 10 | 14 | 27 | 43 | 322 | 486 | 12297 |

For $n = 7$ the search finds a Fano plane, and the bound shows at once that nothing is better. For $n = 8, 9, 10$ the bound is one too large, so the search must also refute a matrix with 25, 30 and 35 ones. For $n = 8$ this takes most of the nodes, since the best matrix is node 59. For $n = 9$ and $n = 10$ most of the nodes come before the best matrix, which is node 467 and node 12292.
:::

Larger $n$ need better bounds and a better use of the symmetry. The values up to $n = 21$ in @fig:zara-reiman are the work of several authors, who also used the theory of designs [@oeisa072567].

## The norm graph and the points and lines

The norm graph needs no search. A vertex $(x + y \sqrt d, a)$ gets the number $(xp + y)(p - 1) + a - 1$, and the program tests each pair of vertices.

```go file=examples/D7/zarankiewicz/zarankiewicz.go region=norm
for u := 0; u < g.N; u++ {
    A, a := u/(p-1), u%(p-1)+1
    for v := u + 1; v < g.N; v++ {
        B, b := v/(p-1), v%(p-1)+1
        x, y := A/p+B/p, A%p+B%p
        if Norm(x, y, d, p) == a*b%p {
            g.Join(u, v)
        }
    }
}
```

To test @thm:zara-norm-graph we store the neighborhood of each vertex as a row of bits. The number of common neighbors of three vertices is then a count of bits.

```go file=examples/D7/zarankiewicz/zarankiewicz.go region=triples
both := make([]uint64, len(g.Adj[0]))
for u := 0; u < g.N; u++ {
    for v := u + 1; v < g.N; v++ {
        for i := range both {
            both[i] = g.Adj[u][i] & g.Adj[v][i]
        }
        for w := v + 1; w < g.N; w++ {
            c := 0
            for i, x := range both {
                c += bits.OnesCount64(x & g.Adj[w][i])
            }
            count[c]++
        }
    }
}
```

::: example ex:zara-triples (Common neighbors of triples)
For $p = 3$ there are $\binom{18}{3} = 816$ triples. Of these, 232 have no common neighbor, 328 have one, and 256 have two. We can check the numbers by a count of the pairs of a vertex and three of its neighbors. By @ex:zara-norm-three their number is $8 \binom{7}{3} + 10 \binom{8}{3} = 280 + 560 = 840$, and also $328 + 2 \cdot 256 = 840$. For $p = 7$ there are 4 192 244 triples, of which 1 337 252 have no common neighbor, 676 848 have one and 2 178 144 have two. No triple has three.
:::

The graph $W_k(p)$ is made by a walk along each line. The function `step` adds the direction $\gamma(z)$ to a point.

```go file=examples/D7/zarankiewicz/zarankiewicz.go region=lines
next := q
for z := 0; z < p; z++ {
    seen := make([]bool, q)
    for start := 0; start < q; start++ {
        if seen[start] {
            continue
        }
        for x := start; !seen[x]; x = step(x, z, k, p) {
            seen[x] = true
            g.Join(x, next)
        }
        next++
    }
}
```

The tests of the package look for cycles in these graphs. They find no $C_4$, $C_6$ or $C_{10}$ where @thm:zara-wenger forbids them, and a $C_8$ in every case. They also check @lem:zara-ab-paths for all colorings of all cycles with a chord with at most 9 vertices.

::: check chk:zara-computing
1. The search for $n = 3$ has placed the row 111. What are the classes of the columns, and which rows can come next?
2. Compute the bound for $r = 2$ missing rows, $c = 3$ and $P = 4$.
3. How many triples does the program test for $p = 5$?
:::
