---
title: Subspaces as wedges and Plücker coordinates
---

A plane through 0 in $\mathbb{R}^3$ has many bases, and each basis $u, v$ gives a wedge $u \wedge v$. These wedges differ only by a factor. So the plane gives one line in $\Lambda^2 \mathbb{R}^3$, and you can compute with that line in place of the plane. This section does the same for subspaces of any dimension.

::: proposition prop:wedge-subspace (A subspace gives a wedge up to a factor)
Let $U$ be a subspace of $V$ with a basis $u_1, \dots, u_k$.

1. If $u_1', \dots, u_k'$ is another basis of $U$, with $u_j' = \sum_i c_{ij} u_i$, then $u_1' \wedge \dots \wedge u_k' = \det C \; u_1 \wedge \dots \wedge u_k$, and $\det C \ne 0$.
2. If $v_1, \dots, v_k$ are vectors of $V$ with $v_1 \wedge \dots \wedge v_k = c \; u_1 \wedge \dots \wedge u_k$ for a number $c \ne 0$, then $v_1, \dots, v_k$ is a basis of $U$.
:::

::: proof
For part 1, expand $u_1' \wedge \dots \wedge u_k'$ by linearity in each place, as in the proof of @prop:wedge-top-forms. The computation there does not use that the values are numbers, and it gives the sum over the permutations $\sigma$ of $\operatorname{sgn} \sigma \; c_{\sigma(1) 1} \cdots c_{\sigma(k) k}$ times $u_1 \wedge \dots \wedge u_k$. This sum is $\det C$. The matrix $C$ of a change of basis is invertible, so $\det C \ne 0$. For part 2, the wedge of the $v_j$ is not 0, so the $v_j$ are independent by @thm:wedge-independence. By @cor:wedge-span a vector $v$ lies in the span of the $v_j$ if and only if $v \wedge v_1 \wedge \dots \wedge v_k = 0$. This is $c\, v \wedge u_1 \wedge \dots \wedge u_k = 0$, so it holds if and only if $v \in U$. The span of the $v_j$ is $U$.
:::

When $\det C = 1$ the two wedges are equal. @fig:wedge-same-plane shows two such bases of one plane. The two parallelograms have different shapes, but they lie in one plane and have the same area and the same sense of turning, and this is all that the wedge records.

::: figure fig:wedge-same-plane {fig=a2-wedge-same-plane width=0.55}
The plane spanned by $u = (1.2, 0, 0.3)$ and $v = (0, 1, 0.5)$ in $\mathbb{R}^3$. The second basis is $u' = c\,(u + 0.8 v)$ and $v' = c\,(-0.5 u + 0.7 v)$ with $c = 1/\sqrt{1.1}$, so the matrix of the change of basis has the determinant 1. The parallelogram on $u$ and $v$, shaded, and the one on $u'$ and $v'$, dashed, have the same wedge.
:::

::: definition def:wedge-decomposable (Decomposable $k$-vectors and Plücker coordinates)
A $k$-vector $\omega \in \Lambda^k V$ is **decomposable** if $\omega = v_1 \wedge \dots \wedge v_k$ for some vectors $v_1, \dots, v_k \in V$. Let $U$ be a subspace of $F^n$ of dimension $k$, and let $A$ be the $n \times k$ matrix whose columns are a basis of $U$. The numbers $p_S = \det(A_S)$, for the $k$-element subsets $S$ of $\{1, \dots, n\}$, are the **Plücker coordinates** of $U$.
:::

By @eq:wedge-coords the Plücker coordinates are the coefficients of the wedge of the basis, and by @prop:wedge-subspace another basis multiplies all of them by one nonzero number. So the Plücker coordinates of $U$ are fixed up to a common factor, and they are not all 0. For $k = 1$ they are the coordinates of a vector that spans the line $U$.

The set of lines through 0 in a space $W$ is the projective space $\mathbb{P}(W)$. A nonzero vector of $W$ gives the line it spans, and two vectors give the same line exactly when they are proportional. Write $\mathrm{Gr}(k, V)$ for the set of the $k$-dimensional subspaces of $V$, the Grassmannian. @prop:wedge-subspace says that the map
$$ \mathrm{Gr}(k, V) \to \mathbb{P}(\Lambda^k V), \qquad U \mapsto \text{the line through } u_1 \wedge \dots \wedge u_k , $$
is well defined and one-to-one. Its image is the set of lines of the nonzero decomposable $k$-vectors. Which $k$-vectors are decomposable? For $k = 2$ there is a test by quadratic equations, and we prove it now.

Extend the coefficients of a 2-vector $\omega = \sum_{i < j} p_{ij}\, e_i \wedge e_j$ to all pairs by $p_{ji} = -p_{ij}$ and $p_{ii} = 0$. For four indices put
$$ R(a, b, c, d) = p_{ab}\, p_{cd} - p_{ac}\, p_{bd} + p_{ad}\, p_{bc} . $$ {#eq:wedge-plucker-relation}
If you swap $a$ and $b$, or $b$ and $c$, or $c$ and $d$, then $R$ changes sign: for $a$ and $b$, the three terms become $-p_{ab} p_{cd}$, $-p_{ad} p_{bc}$ and $+p_{ac} p_{bd}$. These swaps give all permutations, so $R$ changes by the sign of the permutation when its four indices are permuted.

::: theorem thm:wedge-decomposable (Plücker relations)
Let $V$ have the basis $e_1, \dots, e_n$, and let $\omega = \sum_{i < j} p_{ij}\, e_i \wedge e_j$ be a 2-vector. Then $\omega$ is decomposable if and only if
$$ p_{ab}\, p_{cd} - p_{ac}\, p_{bd} + p_{ad}\, p_{bc} = 0 \quad \text{for all } a < b < c < d . $$
If $1 + 1 \ne 0$ in $F$, this holds if and only if $\omega \wedge \omega = 0$.
:::

::: proof
First let $\omega = u \wedge v$, so that $p_{ij} = u_i v_j - u_j v_i$ for all $i$ and $j$. Expand the three products of @eq:wedge-plucker-relation. You get twelve terms of the form $\pm u_x v_y u_z v_w$, and each one comes twice with opposite signs. For example $u_a v_b u_c v_d$ comes from $p_{ab} p_{cd}$ with the sign $+$, and from $p_{ad} p_{bc}$, as the product of $u_a v_d$ and $-u_c v_b$, with the sign $-$. So $R = 0$.

Now let all the relations hold. If $\omega = 0$, then $\omega = 0 \wedge e_1$. Otherwise choose $a < b$ with $p_{ab} \ne 0$, and divide $\omega$ by $p_{ab}$, so that $p_{ab} = 1$; a decomposable $\omega / p_{ab}$ gives a decomposable $\omega$. Set
$$ u = \sum_{j} p_{aj}\, e_j , \qquad v = \sum_{j} p_{bj}\, e_j . $$
The coefficient of $e_i \wedge e_j$ in $u \wedge v$ is $p_{ai} p_{bj} - p_{aj} p_{bi}$. If $i$ and $j$ are not in $\{a, b\}$, then $R(a, b, i, j) = 0$ holds, since it is $\pm R$ at the four indices in increasing order, and with $p_{ab} = 1$ it says $p_{ij} = p_{ai} p_{bj} - p_{aj} p_{bi}$. If $i = a$, the coefficient is $p_{aa} p_{bj} - p_{aj} p_{ba} = p_{aj}$, and if $i = b$, it is $p_{ab} p_{bj} - p_{aj} p_{bb} = p_{bj}$. The case $j \in \{a, b\}$ is the same. So $u \wedge v$ and $\omega$ have the same coefficients, and $\omega = u \wedge v$.

For the last sentence, compute $\omega \wedge \omega$ with part 4 of @prop:wedge-product-rules. A term $e_i \wedge e_j \wedge e_k \wedge e_l$ with a repeated index is 0. For $a < b < c < d$, six terms give $e_a \wedge e_b \wedge e_c \wedge e_d$: the pairs $\{a, b\}$ and $\{c, d\}$ in both orders with the sign $+$. Then come the pairs $\{a, c\}$ and $\{b, d\}$ with the sign $-$, and the pairs $\{a, d\}$ and $\{b, c\}$ with the sign $+$. So the coefficient of $e_a \wedge e_b \wedge e_c \wedge e_d$ in $\omega \wedge \omega$ is $2 R(a, b, c, d)$, and it is 0 for all $a < b < c < d$ if and only if the relations hold.
:::

The relations are quadratic equations in the $\binom{n}{2}$ coordinates. So the planes through 0 of $F^n$ are the points of $\mathbb{P}(\Lambda^2 F^n)$ that satisfy a set of quadratic equations. For $k > 2$ there are also quadratic relations, with more terms; @exr:wedge-plucker-general gives them. The proof of the theorem also tells you how to factor a decomposable 2-vector.

::: example ex:wedge-klein (Planes in $F^4$)
For $n = 4$ there is one set $\{1, 2, 3, 4\}$ of four indices, so there is one relation:
$$ p_{12}\, p_{34} - p_{13}\, p_{24} + p_{14}\, p_{23} = 0 . $$
The planes through 0 in $F^4$ are the points of the 5-dimensional projective space $\mathbb{P}(\Lambda^2 F^4)$ on this quadric, the Klein quadric. Take $u = (1, 0, 1, 2)$ and $v = (0, 1, 3, 1)$. The $2 \times 2$ minors of $[u \; v]$ give
$$ (p_{12}, p_{13}, p_{14}, p_{23}, p_{24}, p_{34}) = (1, 3, 1, -1, -2, -5) , $$
and $1 \cdot (-5) - 3 \cdot (-2) + 1 \cdot (-1) = 0$. For $\omega = e_1 \wedge e_2 + e_3 \wedge e_4$, the left side is $1 \cdot 1 - 0 + 0 = 1$, so $\omega$ is not decomposable, as @pit:wedge-not-every said. This agrees with @pit:wedge-square, where $\omega \wedge \omega = 2\, e_1 \wedge e_2 \wedge e_3 \wedge e_4$.
:::

You can count the dimensions. A plane in $F^4$ in general position has a basis of the form $(1, 0, a, b)$ and $(0, 1, c, d)$, the columns of a matrix in reduced echelon form, so the planes depend on four numbers. The space $\mathbb{P}(\Lambda^2 F^4)$ depends on five ratios, and one equation takes away one of them. In general a $k$-dimensional subspace of $F^n$ depends on $k(n - k)$ numbers, while $\mathbb{P}(\Lambda^k F^n)$ has dimension $\binom{n}{k} - 1$, and the difference grows fast with $n$.

In Go, `Plucker` computes the minors of the matrix with the given columns, and `PluckerRelation` is the left side of the relation for $n = 4$.

```go file=examples/A2/exterior/exterior.go region=plucker
// Plucker returns the Plücker coordinates of the span of k vectors of
// R^n: for each k-subset S of the rows, in lexicographic order, the
// determinant of the k by k matrix of the rows in S. By Section 12.3
// these are the coefficients of v_1 ∧ ... ∧ v_k.
func Plucker(vs ...[]float64) ([]float64, error) {
    k := len(vs)
    if k == 0 {
        return nil, ErrShape
    }
    n := len(vs[0])
    var out []float64
    for _, s := range Subsets(n, k) {
        m := make([][]float64, k)
        for i, row := range s {
            m[i] = make([]float64, k)
            for j, v := range vs {
                if len(v) != n {
                    return nil, ErrShape
                }
                m[i][j] = v[row]
            }
        }
        out = append(out, Det(m))
    }
    return out, nil
}

// PluckerRelation returns p12 p34 - p13 p24 + p14 p23 for the six
// coordinates of a 2-vector of R^4, in the order 12, 13, 14, 23, 24, 34.
// It is zero exactly for the decomposable 2-vectors.
func PluckerRelation(p []float64) float64 {
    return p[0]*p[5] - p[1]*p[4] + p[2]*p[3]
}
```

::: check chk:wedge-plucker
1. Find the Plücker coordinates of the plane in $F^4$ spanned by $(1, 1, 0, 0)$ and $(0, 0, 1, 1)$, and check the relation.
2. Which of $e_1 \wedge e_2 + e_1 \wedge e_3 + e_1 \wedge e_4$ and $e_1 \wedge e_3 + e_2 \wedge e_4$ is decomposable? Factor it.
3. A basis of $U$ is changed by a matrix of determinant 3. What happens to the Plücker coordinates of $U$?
:::
