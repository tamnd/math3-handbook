---
title: The chromatic polynomial
---

G. D. Birkhoff counted the proper colorings of a map with $k$ colors in 1912 [@birkhoff1912]. He hoped to prove that the count is positive for $k = 4$. The plan did not succeed, but the count has a rich structure.

::: definition def:vcol-chromatic-polynomial (Chromatic polynomial)
Let $G$ be a graph and $k \ge 0$ an integer. Then $P(G, k)$ is the number of proper colorings of $G$ with colors from the set $\{1, \dots, k\}$. Not all $k$ colors need to be used.
:::

::: lean def:vcol-chromatic-polynomial
:::

So $\chi(G)$ is the least $k$ with $P(G, k) > 0$. The graph $\overline{K_n}$ with no edges has $P(\overline{K_n}, k) = k^n$. For $K_n$ the vertices take different colors one after another, so
$$ P(K_n, k) = k (k - 1) (k - 2) \cdots (k - n + 1) . $$
The recursion below shows that for each $G$ the count is a polynomial in $k$, of degree $n$. We call it the **chromatic polynomial** of $G$, and we write $P(G, x)$ for its value at a real number $x$.

## Deletion and contraction

The basic tool is a recursion on the edges. For an edge $e = uv$, the graph $G/e$ is the contraction of Chapter 1: $u$ and $v$ become one vertex, adjacent to all neighbours of $u$ and of $v$. Two edges that become parallel are kept as one edge.

::: theorem thm:vcol-deletion-contraction (Deletion and contraction)
For every edge $e$ of a graph $G$,
$$ P(G, k) = P(G - e, k) - P(G / e, k) . $$ {#eq:vcol-deletion-contraction}
:::

::: proof
Let $e = uv$. The proper colorings of $G - e$ split into two groups. In the first group, $u$ and $v$ have different colors. These are the proper colorings of $G$. In the second group, $u$ and $v$ have the same color. Such a coloring gives a proper coloring of $G/e$, with the common color on the merged vertex. Each proper coloring of $G/e$ comes from exactly one coloring in this group. So $P(G - e, k) = P(G, k) + P(G/e, k)$.
:::

::: lean thm:vcol-deletion-contraction
:::

The graphs on the right have fewer edges. A graph with no edges has $k^n$ colorings, so induction on the edges shows that $P(G, k)$ is a polynomial in $k$. @fig:vcol-deletion-contraction applies the recursion to $C_4$.

::: figure fig:vcol-deletion-contraction {fig=d3-vcol-deletion-contraction width=0.9}
Deletion and contraction for (a) the cycle $C_4$ with the edge $e = uv$. (b) The graph $C_4 - e$ is a path with $k (k - 1)^3$ proper colorings. (c) The graph $C_4 / e$ is a triangle with $k (k - 1) (k - 2)$ proper colorings.
:::

::: example ex:vcol-four-cycle (The four-cycle)
From @fig:vcol-deletion-contraction,
$$ P(C_4, k) = k (k - 1)^3 - k (k - 1)(k - 2) = k (k - 1)(k^2 - 3k + 3) = k^4 - 4k^3 + 6k^2 - 3k . $$
For $k = 2$ this gives the two colorings that alternate around the cycle.
:::

::: proposition prop:vcol-tree-polynomial (Trees and cycles) {lean="none: Mathlib has no chromatic polynomial, and the D3 count of colorings is a number, not a polynomial"}
Every tree $T$ with $n$ vertices has $P(T, k) = k (k - 1)^{n-1}$. For $n \ge 3$, the cycle $C_n$ has
$$ P(C_n, k) = (k - 1)^n + (-1)^n (k - 1) . $$ {#eq:vcol-cycle-polynomial}
:::

::: proof
For a tree, use induction on $n$. The case $n = 1$ is clear. For $n \ge 2$, let $v$ be a leaf of $T$. Each proper coloring of $T - v$ extends in $k - 1$ ways, since $v$ must avoid the color of its one neighbour. So $P(T, k) = (k - 1) P(T - v, k)$.

For the cycle, use induction on $n$. For $n = 3$, $P(C_3, k) = k(k - 1)(k - 2) = (k - 1)^3 - (k - 1)$. For $n \ge 4$, take an edge $e$ of $C_n$. Then $C_n - e$ is a path with $n$ vertices, and $C_n / e$ is $C_{n-1}$. By @thm:vcol-deletion-contraction and induction,
$$ P(C_n, k) = k (k - 1)^{n-1} - (k - 1)^{n-1} - (-1)^{n-1} (k - 1) = (k - 1)^n + (-1)^n (k - 1) . $$
:::

Different graphs can have the same polynomial: all trees with $n$ vertices do.

## The coefficients

::: proposition prop:vcol-polynomial-coefficients (The coefficients) {lean="none: Mathlib has no chromatic polynomial, so its coefficients are not available"}
Let $G$ have $n \ge 1$ vertices and $m$ edges, and write $P(G, k) = \sum_{i=0}^{n} c_i k^i$. Then:

1. $c_n = 1$ and $c_{n-1} = -m$;
2. the coefficients alternate in sign: $(-1)^{n-i} c_i \ge 0$ for all $i$;
3. $c_0 = 0$.
:::

::: proof
Use induction on $m$. If $m = 0$, then $P(G, k) = k^n$, and all three claims hold. Let $m \ge 1$ and let $e$ be an edge. The graph $G - e$ has $n$ vertices and $m - 1$ edges. The graph $G/e$ has $n - 1 \ge 1$ vertices and at most $m - 1$ edges. By induction, $P(G - e, k) = k^n - (m - 1) k^{n-1} + \dots$ and $P(G/e, k) = k^{n-1} - \dots$. Subtracting as in @eq:vcol-deletion-contraction gives $c_n = 1$ and $c_{n-1} = -(m - 1) - 1 = -m$.

For the signs, the coefficient of $k^i$ in $P(G - e, k)$ has the sign $(-1)^{n-i}$ or is zero. The coefficient of $k^i$ in $P(G/e, k)$ has the sign $(-1)^{n-1-i}$ or is zero, so its negative has the sign $(-1)^{n-i}$ or is zero. The sum of two numbers of the same sign has that sign. Both constant terms are zero, so $c_0 = 0$.
:::

So the chromatic polynomial has no negative root. For $x < 0$, every term $c_i x^i$ has the sign $(-1)^{n-i} (-1)^i = (-1)^n$ or is zero, and the term $x^n$ is not zero. So $(-1)^n P(G, x) > 0$. The number of components is the least $i$ with $c_i \ne 0$ (@exr:vcol-components).

The value at $-1$ also counts something. An orientation of $G$ is [acyclic]{.idx} if it has no directed cycle.

::: theorem thm:vcol-stanley (Stanley's theorem) {lean="none: needs the chromatic polynomial at a negative value and acyclic orientations, which Mathlib does not have"}
For every graph $G$ with $n$ vertices, $(-1)^n P(G, -1)$ is the number of acyclic orientations of $G$.
:::

R. Stanley proved this in 1973 [@stanley1973]. For $K_n$ the value is $n!$, and an acyclic orientation of $K_n$ is the same as a linear order of its vertices.

## Computing the polynomial

::: algorithm alg:vcol-chromatic-polynomial (Chromatic polynomial by deletion and contraction)
**Input:** a graph with the vertices $0, \dots, n - 1$, given by a list of edges.

**Output:** the coefficients $c_0, \dots, c_n$ of its chromatic polynomial.

1. If there is no edge, return $k^n$.
2. Otherwise, take the first edge $e = uv$. Compute the polynomial of $G - e$ and the polynomial of $G/e$ by recursion.
3. Return the difference.
:::

The program `chrom` in `examples/D3/coloring` uses exact integers. To form $G/e$, it merges $v$ into $u$ and gives the last vertex the free number $v$.

```go file=examples/D3/coloring/coloring.go region=chrompoly
p := make([]*big.Int, n+1)
for i := range p {
    p[i] = new(big.Int)
}
if len(edges) == 0 { // n vertices and no edge: k^n
    p[n].SetInt64(1)
    return p
}
u, v := edges[0][0], edges[0][1]
rest := edges[1:]
// G / e: v merges into u, and the last vertex n-1 takes the number v
merged := [][2]int{}
seen := map[[2]int]bool{}
for _, e := range rest {
    a, b := e[0], e[1]
    if a == v {
        a = u
    }
    if b == v {
        b = u
    }
    if a == n-1 {
        a = v
    }
    if b == n-1 {
        b = v
    }
    f := [2]int{min(a, b), max(a, b)}
    if !seen[f] { // two edges to the same vertex become one
        seen[f] = true
        merged = append(merged, f)
    }
}
del, con := chrom(n, rest), chrom(n-1, merged)
for i := range del {
    p[i].Set(del[i])
    if i < len(con) {
        p[i].Sub(p[i], con[i]) // P(G) = P(G - e) - P(G / e)
    }
}
return p
```

Each call makes two calls with one edge less, so the time is at most $2^m$ times a polynomial. The test compares the result with a count of all colorings for $k \le 5$. No fast method is likely, since the test $P(G, 3) > 0$ decides whether $G$ is 3-colorable, an NP-complete question.

@fig:vcol-chromatic-poly plots three chromatic polynomials near the small integers.

::: figure fig:vcol-chromatic-poly {fig=d3-vcol-chromatic-poly width=0.75}
The chromatic polynomials of $C_4$, $C_5$ and $K_4 - e$ for $-0.3 \le k \le 2.8$. All three vanish at $k = 0$ and $k = 1$. The graphs $C_5$ and $K_4 - e$ need three colors, so their polynomials also vanish at $k = 2$. The polynomial of $C_4$ is positive at $k = 2$, since $C_4$ is bipartite.
:::

In these terms, the four color theorem [@appel1977] says that $P(G, 4) > 0$ for every planar graph $G$.

::: check chk:vcol-chromatic-polynomial
1. Compute $P(K_{1,3}, k)$ and $P(K_4 - e, k)$.
2. Can $k^4 - 3k^3 + 3k^2$ be a chromatic polynomial?
3. Find the number of acyclic orientations of $C_4$ from @ex:vcol-four-cycle.
:::
