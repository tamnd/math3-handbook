---
title: Computing Killing forms
---

In this section $k$ is any field, and we name its characteristic where it matters.

## The general linear algebra

The maps $\operatorname{ad} x$ on matrices are built from left and right products. One trace is enough for all of them.

::: lemma lem:kill-sandwich (The trace of a two-sided product)
Let $a$ and $b$ be $n \times n$ matrices over $k$. The linear map $z \mapsto azb$ on the $n \times n$ matrices has the trace $\operatorname{tr} a \operatorname{tr} b$. The map $z \mapsto az^{\mathsf T}b$ has the trace $\operatorname{tr}(ab^{\mathsf T})$.
:::

::: proof
The trace of a linear map is the sum, over a basis, of the coefficient of each basis vector in its own image. The basis is $E_{ij}$. The entry $(i, j)$ of $aE_{ij}b$ is $a_{ii}b_{jj}$, and the sum over $i$ and $j$ is $\operatorname{tr} a \operatorname{tr} b$. The entry $(i, j)$ of $aE_{ji}b$ is $a_{ij}b_{ij}$, and the sum is $\sum_{i,j} a_{ij}b_{ij} = \operatorname{tr}(ab^{\mathsf T})$.
:::

::: proposition prop:kill-sl-n (The Killing forms of gl_n and sl_n)
Let $k$ be any field.

1. On $\mathfrak{gl}_n$, $\kappa(x, y) = 2n\operatorname{tr}(xy) - 2\operatorname{tr} x \operatorname{tr} y$.
2. On $\mathfrak{sl}_n$, $\kappa(x, y) = 2n\operatorname{tr}(xy)$.
:::

::: proof
For $z \in \mathfrak{gl}_n$,
$$ \operatorname{ad} x \operatorname{ad} y \, z = x(yz - zy) - (yz - zy)x = xyz - xzy - yzx + zyx . $$
By @lem:kill-sandwich the four terms have the traces $n\operatorname{tr}(xy)$, $\operatorname{tr} x \operatorname{tr} y$, $\operatorname{tr} y \operatorname{tr} x$ and $n\operatorname{tr}(yx)$. With the signs this is part 1. Now $\mathfrak{sl}_n$ is an ideal of $\mathfrak{gl}_n$, so by @prop:kill-ideal-restriction its Killing form is the restriction of the form of part 1, where the traces of $x$ and $y$ are $0$.
:::

For $n = 2$ part 2 gives the form $4\operatorname{tr}(xy)$ of Section 4.1. Part 1 shows that the identity lies in the radical on $\mathfrak{gl}_n$: $\kappa(I, y) = 2n\operatorname{tr} y - 2n\operatorname{tr} y = 0$. On $\mathfrak{gl}_2$ in the basis $E_{11}$, $E_{12}$, $E_{21}$, $E_{22}$ the matrix of $\kappa$ is
$$ \begin{bmatrix} 2 & 0 & 0 & -2 \\ 0 & 0 & 4 & 0 \\ 0 & 4 & 0 & 0 \\ -2 & 0 & 0 & 2 \end{bmatrix} . $$
Outside characteristic $2$ it has rank $3$, so the radical is the line of $E_{11} + E_{22} = I$ (@fig:kill-gl2).

::: figure fig:kill-gl2 {fig=a9-kill-gl2 width=0.95}
The Killing form of $\mathfrak{gl}_2$ over $\mathbb{R}$. Left: its matrix, with the six nonzero entries shaded. Right: the plane of the diagonal matrices $\operatorname{diag}(a, d)$, where $\kappa(x, x) = 2(a - d)^2$. The thick line is the radical, the line of the identity. On each of the two thin lines $a - d = 1$ and $a - d = -1$, $\kappa(x, x) = 2$.
:::

::: example ex:kill-sl3 (The Killing form of sl_3)
On $\mathfrak{sl}_3$, $\kappa(x, y) = 6\operatorname{tr}(xy)$. We use the basis of the six $E_{ij}$ with $i \neq j$, and $h_1 = E_{11} - E_{22}$, $h_2 = E_{22} - E_{33}$. Since $\operatorname{tr}(E_{ij}E_{kl})$ is $1$ when $j = k$ and $i = l$, and $0$ otherwise, $\kappa(E_{ij}, E_{ji}) = 6$. The products $h_iE_{jl}$ with $j \ne l$ have trace $0$. Last, $\kappa(h_1, h_1) = \kappa(h_2, h_2) = 12$ and $\kappa(h_1, h_2) = -6$. So the matrix has three blocks for the pairs $E_{ij}$, $E_{ji}$ and one for $h_1$, $h_2$ (@fig:kill-gram-sl3), and
$$ \det = \begin{vmatrix} 0 & 6 \\ 6 & 0 \end{vmatrix}^3 \begin{vmatrix} 12 & -6 \\ -6 & 12 \end{vmatrix} = (-36)^3 \cdot 108 = -5038848 = -3 \cdot 6^8 . $$
So $\kappa$ is nondegenerate exactly when the characteristic of $k$ is neither $2$ nor $3$.
:::

::: figure fig:kill-gram-sl3 {fig=a9-kill-gram-sl3 width=0.7}
The $8 \times 8$ matrix of $\kappa$ on $\mathfrak{sl}_3$ in the basis $E_{12}$, $E_{13}$, $E_{21}$, $E_{23}$, $E_{31}$, $E_{32}$, $h_1$, $h_2$. The ten nonzero entries are shaded and printed, and the other $54$ entries are $0$.
:::

## Orthogonal and symplectic algebras

Write $\mathfrak{so}_n$ for the skew-symmetric $n \times n$ matrices, and $\mathfrak{sp}_{2n}$ for the $2n \times 2n$ matrices $x$ with $x^{\mathsf T}J + Jx = 0$. Here $J$ has the blocks $0$, $I_n$ in its upper rows and $-I_n$, $0$ in its lower rows. So $J^{\mathsf T} = -J = J^{-1}$.

::: proposition prop:kill-classical (The Killing forms of so_n and sp_2n)
Let the characteristic of $k$ be other than $2$.

1. On $\mathfrak{so}_n$, $\kappa(x, y) = (n - 2)\operatorname{tr}(xy)$.
2. On $\mathfrak{sp}_{2n}$, $\kappa(x, y) = (2n + 2)\operatorname{tr}(xy)$.
:::

::: proof
Let $N$ be the size of the matrices, so $N = n$ in part 1 and $N = 2n$ in part 2. Put $\sigma(z) = -z^{\mathsf T}$ in part 1 and $\sigma(z) = Jz^{\mathsf T}J$ in part 2. Then $\sigma$ is linear and $\sigma(\sigma(z)) = z$, by $J^{\mathsf T} = -J$ and $J^2 = -I$. The algebra $L$ of each part is the space of the $z$ with $\sigma(z) = z$: multiply $z^{\mathsf T}J = -Jz$ by $J$ from the left.

Let $x, y \in L$ and let $T$ be the map $\operatorname{ad} x \operatorname{ad} y$ on all of $\mathfrak{gl}_N$. The map $P = \tfrac12(\mathrm{id} + \sigma)$ sends $\mathfrak{gl}_N$ onto $L$ and is the identity on $L$. So $TP$ sends $\mathfrak{gl}_N$ into $L$ and agrees with $T$ on $L$, and
$$ \kappa_L(x, y) = \operatorname{tr}(T|_L) = \operatorname{tr}(TP) = \tfrac12\operatorname{tr} T + \tfrac12\operatorname{tr}(T\sigma) . $$
An element of $L$ has trace $0$, since $\operatorname{tr} \sigma(z) = -\operatorname{tr} z$. In part 2 this uses $\operatorname{tr}(Jz^{\mathsf T}J) = \operatorname{tr}(z^{\mathsf T}J^2)$. So $\operatorname{tr} T = 2N\operatorname{tr}(xy)$ by @prop:kill-sl-n.

In part 1, $T\sigma(z) = -xyz^{\mathsf T} + xz^{\mathsf T}y + yz^{\mathsf T}x - z^{\mathsf T}yx$. By @lem:kill-sandwich its trace is $-\operatorname{tr}(xy) + \operatorname{tr}(xy^{\mathsf T}) + \operatorname{tr}(yx^{\mathsf T}) - \operatorname{tr}((yx)^{\mathsf T})$. With $x^{\mathsf T} = -x$ and $y^{\mathsf T} = -y$ this is $-4\operatorname{tr}(xy)$. So $\kappa_L(x, y) = \tfrac12(2n - 4)\operatorname{tr}(xy)$.

In part 2, $T\sigma(z) = xyJz^{\mathsf T}J - xJz^{\mathsf T}Jy - yJz^{\mathsf T}Jx + Jz^{\mathsf T}Jyx$. The first term has the trace $\operatorname{tr}(xyJJ^{\mathsf T}) = \operatorname{tr}(xy)$. The second has $-\operatorname{tr}(xJ(Jy)^{\mathsf T}) = -\operatorname{tr}(xJy^{\mathsf T}J^{\mathsf T}) = \operatorname{tr}(xJy^{\mathsf T}J) = \operatorname{tr}(xy)$, and the third has $\operatorname{tr}(yx)$ in the same way. The fourth has $\operatorname{tr}(J(Jyx)^{\mathsf T}) = \operatorname{tr}((yx)^{\mathsf T}J^{\mathsf T}J) = \operatorname{tr}(yx)$. The sum is $4\operatorname{tr}(xy)$, and $\kappa_L(x, y) = \tfrac12(4n + 4)\operatorname{tr}(xy)$.
:::

The constants of the three families are in @fig:kill-constants. For $n = 2$ the first is $0$, and $\mathfrak{so}_2$ has dimension $1$ and is abelian. For $\mathfrak{sp}_2 = \mathfrak{sl}_2$ both propositions give $4$. On $\mathfrak{so}_3$, with $[e_1, e_2] = e_3$, $[e_2, e_3] = e_1$ and $[e_3, e_1] = e_2$, @exr:kill-so3 finds $\kappa(u, v) = -2\, u \cdot v$, with determinant $-8$.

::: figure fig:kill-constants {fig=a9-kill-constants width=0.85}
The constants $c$ with $\kappa(x, y) = c\operatorname{tr}(xy)$, for $n$ from $2$ to $6$: $2n$ for $\mathfrak{sl}_n$, $n - 2$ for $\mathfrak{so}_n$ and $2n + 2$ for $\mathfrak{sp}_{2n}$. Each constant is written next to its point.
:::

## The Killing form from structure constants

Let $x_1, \dots, x_d$ be a basis of $L$ with $[x_i, x_j] = \sum_l c_{ij}^l x_l$. The coefficient of $x_a$ in $\operatorname{ad} x_i \operatorname{ad} x_j \, x_a$ is $\sum_b c_{ja}^b c_{ib}^a$. Summing over $a$ gives
$$ \kappa(x_i, x_j) = \sum_{a, b = 1}^{d} c_{ia}^{b}\, c_{jb}^{a}, $$ {#eq:kill-gram}
where we exchanged the names $a$ and $b$.

::: algorithm alg:kill-gram (The matrix of the Killing form)
Input: structure constants $c_{ij}^l$ of a Lie algebra with a basis $x_1, \dots, x_d$. Output: the $d \times d$ matrix with the entries $\kappa(x_i, x_j)$.

1. For each pair $(i, j)$, start with the sum $0$.
2. For each pair $(a, b)$, add $c_{ia}^{b} c_{jb}^{a}$ to the sum.
3. Return the matrix of the sums.
:::

This takes $d^4$ products. The Go package runs it over $\mathbb{Q}$, with `c[i][a][b]` for $c_{ia}^{b}$.

```go file=examples/A9/killing/killing.go region=gram
t := new(big.Rat)
for i := range d {
    for j := range d {
        for a := range d {
            for b := range d { // the entry (a, b) of ad x_j times the entry (b, a) of ad x_i
                k[i][j].Add(k[i][j], t.Mul(c[i][a][b], c[j][b][a]))
            }
        }
    }
}
return k
```

The tests of the package find the determinants $-128$ for $\mathfrak{sl}_2$, $-5038848$ for $\mathfrak{sl}_3$ and $-8$ for $\mathfrak{so}_3$. They also find $4096$ for $\mathfrak{so}_4$ in the basis of the $E_{ij} - E_{ji}$ with $i < j$. There $\kappa = 2\operatorname{tr}(xy)$ is $-4$ on each basis vector, and $(-4)^6 = 4096$.

::: check chk:kill-computing
1. Find $\kappa(h, h)$ in $\mathfrak{sl}_n$ for $h = E_{11} - E_{22}$ and $n \ge 2$.
2. For which $n \ge 1$ is the Killing form of $\mathfrak{sp}_{2n}$ over $\mathbb{F}_5$ equal to $0$?
3. Use @eq:kill-gram to find $\kappa(x, x)$ in the algebra with the basis $x$, $y$ and $[x, y] = y$.
:::
