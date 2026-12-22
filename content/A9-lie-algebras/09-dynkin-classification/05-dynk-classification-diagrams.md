---
title: The classification of the diagrams
---

The rules leave four shapes: a chain, a chain with one double edge, a triple edge with its two vertices, and a tree with three arms. We now find which of them are possible.

## Trees with three arms

For integers $p, q, r \geq 1$ let $T_{p,q,r}$ be the tree with three arms of single edges that meet in one common vertex. The arms have $p$, $q$ and $r$ vertices, and we count the common vertex in each arm. So $T_{p,q,r}$ has $p + q + r - 2$ vertices. If one of the three numbers is $1$, it is a chain. Otherwise the common vertex is a branch point. @fig:dynk-tpqr shows $T_{5,3,2}$ and the condition that we will find.

::: figure fig:dynk-tpqr {fig=a9-dynk-tpqr width=1}
(a) The tree $T_{5,3,2}$, which is $E_8$, with its arms of $5$, $3$ and $2$ vertices. (b) The pairs $(p, q)$ with $p \geq q \geq 2$ for the trees $T_{p,q,2}$. The colored region is $1/p + 1/q + 1/2 > 1$, and the dots in it are the diagrams of type D and E. The circles on the curve are $(4, 4)$ and $(6, 3)$.
:::

## The theorem

::: theorem thm:dynk-diagrams (The connected Dynkin diagrams) {lean="none: the classification of Dynkin diagrams; Mathlib does not have it in v4.36.0"}
The Dynkin diagram of every base of an irreducible root system is one of the diagrams
$$ A_n \ (n \geq 1), \quad B_n \ (n \geq 2), \quad C_n \ (n \geq 3), \quad D_n \ (n \geq 4), \quad E_6, \quad E_7, \quad E_8, \quad F_4, \quad G_2 $$
of @fig:dynk-opening, and no two of these diagrams are the same.
:::

Section 9.6 shows that each of the diagrams occurs. So the connected Dynkin diagrams are exactly these nine types.

::: proof
Let $\Delta$ be a base with $n$ elements. The unit vectors of $\Delta$ form an admissible set $U$, and its graph $\Gamma$ is the Coxeter graph. By @prop:dynk-connected, $\Gamma$ is connected. In steps 1 to 4 we find $\Gamma$, and in step 5 the arrows.

*Step 1: a triple edge.* If $u$ and $v$ are joined by three edges, then by rule 4 no other edge meets $u$ or $v$. Since $\Gamma$ is connected, $U = \{u, v\}$. This is the graph of $G_2$. From now on there are only single and double edges.

*Step 2: at most one special place.* We call a double edge, and also a vertex with three neighbors, a special place. By rule 4 no vertex has more than three neighbors, and the edges at a vertex with three neighbors are single. Suppose that there are two special places. Choose two of them and a path in $\Gamma$ that joins them, such that the path is as short as possible. If a special place is a double edge, the path starts at one of its two ends and does not use the edge. No other special place lies on the path, so all its edges are single. The path can also have only one vertex.

By rule 5 we shrink the path to one vertex $v$. A double edge at an end of the path becomes two edges at $v$. A vertex with three neighbors at an end of a path with at least two vertices gives two more edges at $v$, since the path uses one of its three. If the path has one vertex, this vertex lies on two double edges, or on a double edge with two further neighbors. In all cases at least four edges meet at one vertex, against rule 4. So there is at most one special place.

If there is none, every vertex has at most two neighbors and all edges are single. Since $\Gamma$ is connected and has no cycles, it is a chain, the graph of $A_n$.

*Step 3: one double edge.* No vertex has three neighbors, so $\Gamma$ is a chain with one double edge. We write its vertices as $u_1, \dots, u_p, v_q, \dots, v_1$, with the double edge between $u_p$ and $v_q$ and $p, q \geq 1$. Put
$$ u = \sum_{i=1}^{p} iu_i, \qquad v = \sum_{i=1}^{q} iv_i . $$
Since $2(u_i, u_{i+1}) = -1$, we have
$$ (u, u) = \sum_{i=1}^{p} i^2 - \sum_{i=1}^{p-1} i(i + 1) = p^2 - \sum_{i=1}^{p-1} i = \frac{p(p + 1)}{2} . $$ {#eq:dynk-arm-length}
In the same way $(v, v) = q(q + 1)/2$. Only $u_p$ and $v_q$ are joined, with $(u_p, v_q)^2 = \tfrac12$. So $(u, v)^2 = p^2q^2/2$. The vectors $u$ and $v$ are linearly independent, so the inequality of Cauchy and Schwarz (@thm:orth-cauchy-schwarz) is strict:
$$ \frac{p^2q^2}{2} < \frac{p(p + 1)}{2} \cdot \frac{q(q + 1)}{2} . $$
We divide by $pq/4$ and get $2pq < (p + 1)(q + 1)$. This is the same as $(p - 1)(q - 1) < 2$. So $p = 1$, or $q = 1$, or $p = q = 2$. In the first two cases the double edge is at an end of the chain, as in $B_n$ and $C_n$. In the last case the graph is that of $F_4$.

*Step 4: one vertex with three neighbors.* All edges are single, so $\Gamma$ is a tree $T_{p,q,r}$ with $p \geq q \geq r \geq 2$. Let $z$ be the common vertex. Let $u_1, \dots, u_{p-1}$ be the other vertices of the first arm, where $u_1$ is the end and $u_{p-1}$ is joined to $z$. Put $u = \sum_{i=1}^{p-1} iu_i$. By @eq:dynk-arm-length with $p - 1$ in place of $p$, we have $(u, u) = (p - 1)p/2$. Also $(u, z) = -(p - 1)/2$. So the angle $\theta_p$ between $u$ and $z$ has
$$ \cos^2\theta_p = \frac{(u, z)^2}{(u, u)(z, z)} = \frac{(p - 1)^2}{4} \cdot \frac{2}{(p - 1)p} = \frac{p - 1}{2p} = \frac12\left(1 - \frac1p\right) . $$ {#eq:dynk-arm-angle}
The other arms give vectors $v$ and $w$ with $q$ and $r$ in place of $p$. The vectors $u$, $v$, $w$ are orthogonal to each other, because there are no edges between different arms. Since $z$ is not in their span, its projection to the span is shorter than $z$. The squared length of the projection is the sum of the three numbers $\cos^2$. So
$$ \frac12\left(1 - \frac1p\right) + \frac12\left(1 - \frac1q\right) + \frac12\left(1 - \frac1r\right) < 1, \qquad \text{that is,} \qquad \frac1p + \frac1q + \frac1r > 1 . $$ {#eq:dynk-pqr}
From $p \geq q \geq r$ we get $3/r > 1$, so $r = 2$. Then $1/p + 1/q > \tfrac12$. So $2/q > \tfrac12$ and $q \in \{2, 3\}$. For $q = 2$ every $p \geq 2$ is allowed. The tree $T_{p,2,2}$ has $n = p + 2$ vertices and is the graph of $D_n$ with $n \geq 4$. For $q = 3$ we need $1/p > \tfrac16$, so $p \in \{3, 4, 5\}$. The trees $T_{3,3,2}$, $T_{4,3,2}$ and $T_{5,3,2}$ have $6$, $7$ and $8$ vertices. They are the graphs of $E_6$, $E_7$ and $E_8$.

*Step 5: the arrows.* A graph with single edges only is already a Dynkin diagram. The other graphs have one multiple edge, and there are two choices for its arrow.

- $G_2$ and the double edge with $n = 2$: if we exchange the two vertices, one choice becomes the other. So there is one diagram each, $G_2$ and $B_2$.
- The chain with $n \geq 3$ and the double edge at an end: the arrow points to the last vertex or away from it. This gives $B_n$ and $C_n$. They are different, because every isomorphism of these graphs fixes the last vertex.
- The chain with $p = q = 2$: if we reverse the order of the chain, one choice becomes the other. So there is one diagram $F_4$.

*No repeats.* We have compared diagrams with the same graph in step 5. All other pairs have different graphs. They differ in the number of vertices, in the multiple edges, in the place of the double edge or in the lengths of the arms.
:::

The inequality @eq:dynk-pqr is not only necessary. Give $T_{p,q,r}$ the matrix with $2$ on the diagonal and $-1$ for each edge, and let $x_p$ be its determinant for fixed $q$ and $r$. For $p = 1$ we have a chain with $q + r - 1$ vertices, so $x_1 = q + r$. Now remove the end of the first arm. By the expansion @eq:dynk-leaf, $x_p = 2x_{p-1} - x_{p-2}$ for $p \geq 3$. For $p = 2$ the common vertex is the neighbor of the end. Without both, two chains with $q - 1$ and $r - 1$ vertices remain, so $x_2 = 2(q + r) - qr$. So each step adds the same number $q + r - qr$, and $x_p = qr + p(q + r - qr)$. This is
$$ \det T_{p,q,r} = pqr\left(\frac1p + \frac1q + \frac1r - 1\right) . $$ {#eq:dynk-tpqr-det}
Suppose that the inequality holds. Build the tree from the chain of the second and the third arm, and then add the vertices of the first arm one by one. Every step gives a chain or a tree $T_{k,q,r}$ with $k \leq p$. All their determinants are positive, because $1/k \geq 1/p$. So the matrix is positive definite by the test of the leading minors (@thm:positive-definite-tests), and half of it contains the inner products of an admissible set.

For $(5, 3, 2)$ this is $6 + 10 + 15 - 30 = 1$, the determinant of $E_8$. The three triples with the sum equal to $1$ are $(3, 3, 3)$, $(4, 4, 2)$ and $(6, 3, 2)$, and their trees have the determinant $0$. The same triples describe the tilings of the plane by equal triangles with the angles $\pi/p$, $\pi/q$, $\pi/r$. The triples with a sum greater than $1$ belong in the same way to the sphere and to the regular solids.

## A search by computer

We can test the theorem in small rank without geometry. We say that a square matrix of integers has finite type if it satisfies three conditions. The diagonal entries are $2$. The other entries are $\leq 0$, and $c_{ij} = 0$ exactly when $c_{ji} = 0$. All principal minors are positive. By part 1 of @prop:dynk-det every Cartan matrix has finite type.

::: algorithm alg:dynk-posdef (Matrices of finite type)
Input: a rank $n$. Output: all matrices of finite type of rank $n$.

1. Start with the list that contains only the matrix $(2)$.
2. Repeat $n - 1$ times: for each matrix in the list, append one more row and column in all possible ways. The new pairs of entries are $(0, 0)$ or $(-a, -b)$ with $a, b \in \{1, 2, 3\}$. Keep a new matrix if its principal minors with the last row are positive.
3. Return the list.
:::

A minor with two rows is $4 - c_{ij}c_{ji}$, so the entries $0, -1, -2, -3$ are enough. The minors without the last row were tested in an earlier round.

```go file=examples/A9/dynkin/dynkin.go region=posdef
found := []Matrix{{{2}}}
for range n - 1 {
    var next []Matrix
    for _, c := range found {
        for _, d := range border(c) { // one more row and column
            if positive(d) { // the new principal minors
                next = append(next, d)
            }
        }
    }
    found = next
}
return found
```

The program keeps the matrices with a connected graph and counts them up to reordering.

| Rank | $1$ | $2$ | $3$ | $4$ |
| --- | --- | --- | --- | --- |
| Connected matrices of finite type | $1$ | $5$ | $15$ | $88$ |
| Up to reordering | $1$ | $3$ | $3$ | $5$ |
| Types | $A_1$ | $A_2, B_2, G_2$ | $A_3, B_3, C_3$ | $A_4, B_4, C_4, D_4, F_4$ |

The search finds the types of the theorem and nothing else. This is true in every rank, as the next example shows.

::: example ex:dynk-finite-type (Every matrix of finite type is a Cartan matrix)
Let $C$ have finite type. Let $S$ be the symmetric matrix with $2$ on the diagonal and $-\sqrt{c_{ij}c_{ji}}$ in the other places. Suppose first that the graph of $C$ has no cycle. In the expansion of a principal minor only products over pairs $c_{ij}c_{ji}$ remain, so $S$ and $C$ have the same principal minors. So $S$ is positive definite, and $\tfrac12S$ contains the inner products of an admissible set.

Now suppose that there is a cycle, and take a shortest one. Its part of $C$ has two more terms in the determinant, $-P_1$ and $-P_2$, where $P_1$ and $P_2$ are the products of the $|c_{ij}|$ in the two directions around the cycle. For $S$ both are replaced by $-\sqrt{P_1P_2}$. Since $P_1 + P_2 \geq 2\sqrt{P_1P_2}$, the determinant of $S$ is at least that of $C$, so it is positive. The smaller minors agree as before. So this part of $S$ is positive definite and gives an admissible set with a cycle, against rule 3.

So the proof of @thm:dynk-diagrams applies to $C$. If the graph is connected, $C$ is a reordering of the matrix of one of the nine types. By Section 9.6 each of these is a Cartan matrix, and a matrix with several components is built from such blocks.
:::

::: check chk:dynk-classification-diagrams
1. Find the triples $(p, q, r)$ with $p \geq q \geq r \geq 2$ and $1/p + 1/q + 1/r > 1$ for which $T_{p,q,r}$ has exactly $7$ vertices.
2. Why is the chain with five vertices and the double edge between the second and the third vertex not a Coxeter graph of a base?
3. How many matrices are reorderings of the Cartan matrix of $D_4$?
:::
