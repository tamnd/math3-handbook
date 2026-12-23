---
title: Ranks by machine
---

## The rank from a matrix

Let $A$ be a ring and $M$ an $A$-module of finite presentation, the cokernel of a matrix $\Phi$ with $n$ rows and $m$ columns. So $A^m \to A^n \to M \to 0$ is exact. The tensor product with $\kappa(x)$ is right exact. Let $\Phi(x)$ be the matrix of the values of the entries at $x$. Then
$$ \operatorname{rk}_x \widetilde{M} = n - \operatorname{rank}\Phi(x) . $$ {#eq:qcoh-rank-matrix}
A matrix over a field has a rank less than $s$ exactly when all its minors of size $s$ are $0$. So the set with $\operatorname{rk}_x\widetilde{M} \ge r$ is the closed set where all minors of $\Phi$ of size $n - r + 1$ vanish. This is @thm:qcoh-semicontinuous again, now with equations. The ideal of these minors is the Fitting ideal of A7 (@prop:lclz-fitting-generators), and it does not depend on the matrix. The *strata*, the sets with $\operatorname{rk}_x\widetilde{M} = r$, are locally closed.

::: algorithm alg:qcoh-rank (Ranks at the rational points)
*Input:* a prime $p$ and a matrix $\Phi$ over $\mathbb{F}_p[x, y]$ with $n$ rows. *Output:* for each $r$ the points of $\mathbb{F}_p^2$ where the cokernel of $\Phi$ has the rank $r$.

1. For each of the $p^2$ points $v$ compute the matrix $\Phi(v)$ over $\mathbb{F}_p$.
2. Find its rank by row reduction, and put $v$ into the list with the number $n - \operatorname{rank}\Phi(v)$.
:::

*Why it is correct.* This is @eq:qcoh-rank-matrix, since the residue field of a rational point is $\mathbb{F}_p$.

```go file=examples/G13/modules/modules.go region=rank
// Strata returns for each r the points (x, y) of the plane over F_p where the cokernel of phi has the rank r.
func Strata(phi [][]Poly, p int) [][][2]int {
    n := len(phi)
    out := make([][][2]int, n+1)
    for x := range p {
        for y := range p {
            var a [][]int
            for _, row := range phi {
                var v []int
                for _, f := range row {
                    v = append(v, f.value([3]int{x, y}, p))
                }
                a = append(a, v)
            }
            r := n - Rank(a, p)
            out[r] = append(out[r], [2]int{x, y})
        }
    }
    return out
}
```

For the matrix of @eq:qcoh-opening-presentation the program finds the rank $2$ at one point and the rank $1$ at the other $p^2 - 1$ points.

::: example ex:qcoh-strata (A circulant matrix)
Let $M$ be the cokernel of
$$ \Phi = \begin{pmatrix} x & y & 1 \\ y & 1 & x \\ 1 & x & y \end{pmatrix}, \qquad \det\Phi = -(x + y + 1)(x^2 + y^2 + 1 - xy - x - y) . $$
The support of $M$ is the curve $\det\Phi = 0$. The minors of size $2$ show where the rank is at least $2$: among them are $x - y^2$ and $y - x^2$, up to a sign. So such a point has $x = y^2$ and $y = x^2$, and $xy - 1$ is a minor too. This gives $x^3 = 1$ and $y = x^2$. Conversely, at such a point the three rows are multiples of $(1, x, x^2)$, so the rank of $M$ is $2$ there.

Over $\mathbb{F}_5$ the only solution of $x^3 = 1$ is $1$. @fig:qcoh-strata shows the result of the program: the rank is $0$ at $19$ points, $1$ at $5$ points and $2$ at $(1, 1)$. Over $\mathbb{F}_7$ the solutions are $1$, $2$ and $4$, and there are three points with the rank $2$.
:::

::: figure fig:qcoh-strata {fig=g13-qcoh-strata width=0.8}
The rank of the cokernel of the matrix $\Phi$ of @ex:qcoh-strata at the $25$ points of the plane over $\mathbb{F}_5$. The five points with the rank $1$ lie on the line $x + y + 1 = 0$. The point $(1, 1)$ has the rank $2$.
:::

The picture hides a part of the support. The second factor of $\det\Phi$ is the product of the two lines $x + \omega y + \omega^2 = 0$ for the roots $\omega \in \mathbb{F}_{25}$ of $\omega^2 + \omega + 1 = 0$. They meet in $(1, 1)$, and this is their only point over $\mathbb{F}_5$. So the point $(1, 1)$ is not isolated in the support.

## The dimensions of a graded module

For a finitely generated graded module over $S = k[x_0, \dots, x_n]$ each piece $M_d$ is a vector space of finite dimension. Let $M$ be the cokernel of $\Phi : \bigoplus_j S(-b_j) \to \bigoplus_i S(-a_i)$, as in @cor:qcoh-graded-presentation.

::: algorithm alg:qcoh-degree (The dimension in one degree)
*Input:* a field $k$, the degrees $a_i$ and $b_j$, the matrix $\Phi$ with entries $\Phi_{ij} \in S_{b_j - a_i}$, and $d \in \mathbb{Z}$. *Output:* $\dim_k M_d$.

1. List the pairs $(i, e)$ of a number $i$ and a monomial $e$ of degree $d - a_i$. They are a basis of $\bigoplus_i S(-a_i)_d$.
2. For each $j$ and each monomial $e$ of degree $d - b_j$ write the vector $(e\,\Phi_{ij})_i$ in this basis.
3. Return the number of the pairs of step 1 minus the rank of the vectors of step 2.
:::

*Why it is correct.* The part of degree $d$ of an exact sequence of graded modules is exact. So $M_d$ is the cokernel of the linear map $\Phi_d$, and the vectors of step 2 are the images of a basis. The function `Dim` in `examples/G13/modules/` is this algorithm over $\mathbb{F}_p$ for $n \le 2$.

For the ideal $I = (x_1, x_2)$ of a point in the plane, $\dim I_d = \binom{d + 2}{2} - 1$ for $d \ge 1$, since $S/I = k[x_0]$. In the presentation $S(-2) \to S(-1)^2 \to I \to 0$, as in @eq:qcoh-koszul, the first map is injective, since $S$ is a domain. So we get $2\binom{d + 1}{2} - \binom{d}{2}$, the same number. The program finds $0, 2, 5, 9, 14, 20, 27$ for $d = 0, \dots, 6$.

::: check chk:qcoh-computing
1. Find the strata of the cokernel of the matrix $\begin{pmatrix} x & 0 \\ 0 & y \end{pmatrix}$ over $k[x, y]$, and the number of their points over $\mathbb{F}_p$.
2. Let $\Phi$ have $n$ rows and $m < n$ columns. What is the least possible rank of the cokernel at a point?
3. Let $M = S/(x_0^2, x_1)$ on $\mathbb{P}^1$. Find $\dim M_d$ for all $d$ with @alg:qcoh-degree or by hand. Which sheaf is $\widetilde{M}$?
4. The cokernel of $\Phi$ has the rank $1$ at all points of $\mathbb{F}_p^2$. Does it follow that its sheaf is locally free on the plane?
:::
