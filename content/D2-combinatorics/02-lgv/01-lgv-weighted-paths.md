---
title: Weighted paths in a graph
---

D1 counted the lattice paths between two points with one binomial coefficient. This chapter counts families of paths, several at once, under the rule that no two paths of the family touch. The setting is a directed graph with weights on its edges, and lattice paths are the main example. This section sets up the graph, the weight of a path and the matrix that collects the sums of the weights.

## Directed graphs without cycles

A [directed graph]{.idx} $G$ has a finite set $V$ of vertices and a set of edges, and each edge goes from a vertex $u$ to a different vertex $v$. We allow at most one edge from $u$ to $v$ and write it $u \to v$. A [directed path]{.idx} from $u$ to $v$ is a sequence of vertices $u = v_0, v_1, \dots, v_r = v$ with an edge $v_{i-1} \to v_i$ for each $i$. Its length is $r$, and for each vertex $u$ there is one path of length 0 from $u$ to $u$. The graph is [acyclic]{.idx} if it has no path of length at least 1 from a vertex back to itself.

In an acyclic graph a path never repeats a vertex, because the part between two visits would be a path from the vertex back to itself. So a path has at most $\lvert V \rvert$ vertices, and there are only finitely many paths. An acyclic graph also has a [topological order]{.idx}: a list of its vertices in which each edge goes from an earlier vertex to a later one. To find one, note that some vertex has no edge into it. Otherwise we could walk backwards along edges forever, and a vertex would repeat. Put such a vertex first, remove it, and repeat.

Let $R$ be a commutative ring, such as $\mathbb{Z}$ or a ring of polynomials. A weight function gives each edge $u \to v$ a weight $w(u \to v) \in R$.

::: definition def:lgv-path-matrix (Path matrix)
Let $G$ be a finite acyclic directed graph with weights in a commutative ring $R$. The [weight]{.idx} $w(P)$ of a path $P$ is the product of the weights of its edges, and a path of length 0 has the weight 1. For vertices $u$ and $v$ let
$$ m(u, v) = \sum_{P \colon u \to v} w(P) , $$
the sum over all paths from $u$ to $v$. For sources $a_1, \dots, a_k$ and sinks $b_1, \dots, b_k$, the **path matrix** is the $k \times k$ matrix $M = \bigl( m(a_i, b_j) \bigr)_{i,j=1}^{k}$.
:::

::: lean def:lgv-path-matrix
:::

When all weights are 1, $m(u, v)$ is the number of paths from $u$ to $v$. Weights that are variables keep track of the steps that a path takes, as the weights of a weighted set did in Chapter 1.

::: example
@fig:lgv-path-matrix shows a graph with the sources $a_1, a_2, a_3$, two inner vertices $v_1, v_2$ and the sinks $b_1, b_2, b_3$. The edge $a_2 \to v_1$ has the weight 2, and all other edges have the weight 1. From $a_2$ to $b_2$ there are two paths, through $v_1$ with the weight 2 and through $v_2$ with the weight 1, so $m(a_2, b_2) = 3$. From $a_1$ to $b_3$ there is no path, so $m(a_1, b_3) = 0$. The whole path matrix is printed in the figure, and its determinant is $2 \cdot 5 - 1 \cdot 4 + 0 = 6$.
:::

::: figure fig:lgv-path-matrix {fig=d2-lgv-path-matrix width=1.0}
An acyclic graph with three sources and three sinks. The coloured edge has the weight 2 and all other edges have the weight 1. On the right is the path matrix $M = \bigl(m(a_i, b_j)\bigr)$.
:::

## Lattice paths

The main example is the lattice $\mathbb{Z}^2$, with an edge from $(x, y)$ to $(x + 1, y)$, a step E, and an edge from $(x, y)$ to $(x, y + 1)$, a step N. A path in this graph is a [[lattice-path|lattice path]] as in @def:lattice-path. The lattice is infinite, but a path from $u$ to $v$ stays in the rectangle with the corners $u$ and $v$. So for any finite set of points we can work in a large finite rectangle. Each step adds 1 to $x + y$, so the graph is acyclic. With all weights 1, @eq:bin-paths-count gives the path matrix:
$$ m\bigl((a, b), (c, d)\bigr) = \binom{(c - a) + (d - b)}{c - a} , $$ {#eq:lgv-lattice-count}
which is 0 when $c < a$ or $d < b$. A weight $x$ on each step E and $y$ on each step N gives $x^{c-a} y^{d-b}$ times this number, and weights that depend on the place of the step give more refined counts (@exr:lgv-small-matrices).

## Computing the path matrix

Every path from $a$ to $v$ of length at least 1 ends with an edge $u \to v$, and removing this edge leaves a path from $a$ to $u$. So
$$ m(a, v) = \sum_{u \to v} m(a, u)\, w(u \to v) \qquad (v \ne a) , $$ {#eq:lgv-recurrence}
with $m(a, a) = 1$. In a topological order, all the vertices $u$ with an edge $u \to v$ come before $v$, so one pass over the vertices in this order computes $m(a, v)$ for all $v$. The function `PathMatrix` in `examples/D2/lgv` numbers the vertices in a topological order and runs over the edges sorted by their first vertex:

```go file=examples/D2/lgv/lgv.go region=path-matrix
f := make([]*big.Int, n) // f[v]: the sum of the weights of the paths from s to v
for v := range f {
    f[v] = new(big.Int)
}
f[s].SetInt64(1)
for _, e := range es { // all edges into e.From come earlier
    f[e.To].Add(f[e.To], new(big.Int).Mul(f[e.From], e.W))
}
```

For each source the pass takes time proportional to the number of edges, so the whole matrix takes $k$ passes. Its test builds the graph of @fig:lgv-path-matrix and checks the matrix there.

Section 2 shows that the determinant of the path matrix counts families of paths. For an integer matrix we want the determinant exactly. Gaussian elimination over the rationals works, but the fractions grow. [Fraction-free elimination]{.idx}, due to Bareiss, keeps every entry an integer. In step $k$ it replaces each entry below and to the right of the pivot by a $2 \times 2$ determinant divided by the previous pivot. The division is always exact, because each new entry is a minor of the original matrix [@bareiss1968].

::: algorithm alg:lgv-bareiss (Determinant by fraction-free elimination)
1. input: an $n \times n$ matrix $A = (a_{ij})$ with integer entries
2. $s \leftarrow 1$, $p \leftarrow 1$
3. for $k = 1, 2, \dots, n - 1$:
4. | if $a_{kk} = 0$: exchange row $k$ with a later row $r$ with $a_{rk} \ne 0$ and set $s \leftarrow -s$; if there is none, return 0
5. | for $i, j = k + 1, \dots, n$: $a_{ij} \leftarrow (a_{ij} a_{kk} - a_{ik} a_{kj}) / p$
6. | $p \leftarrow a_{kk}$
7. return $s \, a_{nn}$
:::

```go file=examples/D2/lgv/lgv.go region=bareiss
sign, prev := 1, big.NewInt(1)
for k := 0; k < n-1; k++ {
    if a[k][k].Sign() == 0 { // find a row with a nonzero pivot
        p := k + 1
        for p < n && a[p][k].Sign() == 0 {
            p++
        }
        if p == n {
            return new(big.Int)
        }
        a[k], a[p] = a[p], a[k]
        sign = -sign
    }
    for i := k + 1; i < n; i++ {
        for j := k + 1; j < n; j++ {
            t := new(big.Int).Mul(a[i][j], a[k][k])
            t.Sub(t, new(big.Int).Mul(a[i][k], a[k][j]))
            a[i][j] = t.Quo(t, prev) // exact
        }
    }
    prev = a[k][k]
}
d := new(big.Int).Set(a[n-1][n-1])
if sign < 0 {
    d.Neg(d)
}
```

The algorithm uses $O(n^3)$ operations on integers, and the integers stay as small as the minors of $A$. The test compares `Det` with known determinants, also ones that need an exchange of rows.

::: check chk:lgv-weighted-paths
1. In @fig:lgv-path-matrix, list the paths from $a_2$ to $b_1$ and find $m(a_2, b_1)$.
2. Find the path matrix of the sources $(0, 0), (1, 0)$ and the sinks $(2, 2), (3, 2)$ in the lattice, and its determinant.
:::
