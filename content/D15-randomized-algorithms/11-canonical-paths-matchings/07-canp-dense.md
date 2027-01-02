---
title: Dense bipartite graphs
---

@thm:canp-broder and @cor:canp-perfect-count need a polynomial bound on $q = m_{n-1}/m_n$. Here is the class of graphs for which Broder asked the question. A bipartite graph with the sides $U$ and $W$ of size $n$ each is *dense* if each vertex has at least $n/2$ neighbours.

::: proposition prop:canp-dense-ratio (Dense graphs have few near-perfect matchings) {lean="none: planned for Math3/D15/Ch11CanonicalPaths.lean, from the Hall theorem in Mathlib and Finset.card_le_card_of_injOn"}
Let $G$ be a dense bipartite graph with the sides $U$ and $W$ of size $n \ge 1$ each. Then $G$ has a perfect matching, and
$$
m_{n-1} \le n^2 \, m_n , \qquad \text{so} \qquad q \le n^2 .
$$
:::

::: proof
First we check Hall's condition for $U$. Let $\emptyset \ne S \subseteq U$. If $|S| \le n/2$, then $|N(S)| \ge n/2 \ge |S|$, since one vertex of $S$ already has $n/2$ neighbours. If $|S| > n/2$, then each $w \in W$ has at least $n/2$ neighbours in $U$, and $|N(w)| + |S| > n$, so $w$ has a neighbour in $S$. Then $N(S) = W$ and $|N(S)| = n \ge |S|$. By Hall's theorem (@thm:hall) there is a matching that covers $U$, and it is perfect.

Now let $N$ be a near-perfect matching with the holes $u \in U$ and $v \in W$. We define a perfect matching $f_{u,v}(N)$.

1. If $uv$ is an edge, let $f_{u,v}(N) = N + uv$.
2. Else, all neighbours of $u$ lie in $W - v$ and are covered by $N$. Let $A$ be the set of their partners in $N$. Then $A \subseteq U - u$ and $|A| \ge n/2$. All neighbours of $v$ lie in $U - u$, and there are at least $n/2$ of them. As $|U - u| = n - 1 < |A| + |N(v)|$, some vertex $z \in A$ is a neighbour of $v$. Let $w$ be the least neighbour of $u$ whose partner $z$ in $N$ is a neighbour of $v$, and let $f_{u,v}(N) = N - wz + uw + zv$.

In case 2 the path $u, w, z, v$ alternates, and the new matching covers $u$ and $v$. So $f_{u,v}(N)$ is perfect in both cases. Given $u$, $v$ and $M = f_{u,v}(N)$, we find $N$ again: if $uv \in M$, then case 1 holds, since in case 2 the pair $uv$ is not an edge, and $N = M - uv$. Else let $w$ be the partner of $u$ in $M$ and $z$ the partner of $v$, and then $N = M - uw - zv + wz$. So $f_{u,v}$ is injective on $\mathcal{M}(u, v)$, and $|\mathcal{M}(u, v)| \le m_n$. Summing over the $n^2$ pairs $(u, v)$ gives $m_{n-1} \le n^2 m_n$.
:::

The map $f_{u,v}$ in the program takes a near-perfect matching of a bipartite graph and returns the perfect matching of the proof. The function `TestDense` checks for several dense graphs that it is defined and injective, and that $q \le n^2$.

```go file=examples/D15/matchings/dense.go region=dense-extend
// DenseExtend returns the perfect matching f(s) of Section 11.7 for a
// near-perfect matching s with the holes u < v of a bipartite graph: s + uv
// if uv is an edge; else s - wz + uw + zv for the least neighbour w of u
// whose partner z in s is a neighbour of v. It reports false if there is
// no such w.
func (g *Graph) DenseExtend(s uint64) (uint64, bool) {
    h := g.Holes(s)
    if len(h) != 2 {
        return 0, false
    }
    u, v := h[0], h[1]
    if e := g.Edge(u, v); e >= 0 {
        return s | 1<<uint(e), true
    }
    for w := 0; w < g.N; w++ {
        uw := g.Edge(u, w)
        if uw < 0 {
            continue
        }
        wz := g.matchedEdge(s, w)
        if wz < 0 {
            continue
        }
        z := g.Edges[wz][0] + g.Edges[wz][1] - w
        if zv := g.Edge(z, v); zv >= 0 {
            return s&^(1<<uint(wz)) | 1<<uint(uw) | 1<<uint(zv), true
        }
    }
    return 0, false
}
```

::: example ex:canp-k44-minus (A dense graph)
Delete a perfect matching from $K_{4,4}$. Each vertex keeps $3 \ge 2$ neighbours, so the graph is dense. Its perfect matchings are the permutations of $4$ elements without a fixed point, so $m_4 = 9$. The program counts $m_3 = 44$, so $q = \frac{44}{9} \approx 4.9$, far below $n^2 = 16$. The program also finds $q = n$ for $K_{3,3}$, $K_{4,4}$ and $K_{5,5}$. The cycles $C_6$ and $C_8$ are dense too, with $q = \frac92 \le 9$ and $q = 8 \le 16$.
:::

Now let $A$ be an $n \times n$ matrix with entries in $\{0, 1\}$. Its permanent
$$
\operatorname{per} A = \sum_{\sigma} \prod_{i=1}^{n} a_{i \sigma(i)} ,
$$
with the sum over all permutations $\sigma$ of $\{1, \dots, n\}$, counts the permutations with $a_{i \sigma(i)} = 1$ for all $i$. These are the perfect matchings of the bipartite graph $G_A$ with the sides $\{1, \dots, n\}$ and $\{1', \dots, n'\}$ and the edges $i j'$ for $a_{ij} = 1$. So $\operatorname{per} A = m_n(G_A)$.

::: corollary cor:canp-dense-permanent (Dense permanents) {lean="none: planned for Math3/D15/Ch11CanonicalPaths.lean, with Matrix.permanent"}
There is a fully polynomial randomized approximation scheme for the permanent of the $n \times n$ matrices with entries in $\{0, 1\}$ in which each row sum and each column sum is at least $n/2$.
:::

::: proof
The row sums and the column sums are the degrees in $G_A$, so $G_A$ is dense. By @prop:canp-dense-ratio, $q \le n^2$, and @cor:canp-perfect-count with $\hat q = n^2$ gives the scheme. Its running time is a polynomial in $n$, $1/\varepsilon$ and $\max\{1, \ln(1/\delta)\}$, since $m \le n^2$.
:::

The Broder chain itself also mixes fast here. By @thm:canp-broder and $q \le n^2$, its gap is at least $1/(8 m n (1 + n^2)^2)$. In 1989 Jerrum and Sinclair proved a polynomial bound for dense graphs, which they call the first rapid mixing result that they know of for such a chain, with the conductance at least $1/(12 n^6)$ [@jerrumsinclair1989, Section 1 and Theorem 3.2].

The bound $n/2$ cannot be lowered to $n/2 - 1$ in the definition of dense. @exr:canp-no-perfect gives a bipartite graph in which each vertex has at least $n/2 - 1$ neighbours and which has no perfect matching.

::: check chk:canp-dense

1. Is the cycle $C_{10}$ dense? Compare its ratio $q$ with $n^2$.
2. In case 2 of the proof, why do all neighbours of $v$ lie in $U - u$, and why are they all covered by $N$?
:::
