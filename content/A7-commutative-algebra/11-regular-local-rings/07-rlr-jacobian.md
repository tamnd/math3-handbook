---
title: The Jacobian criterion
label: sec:rlr-jacobian
---

## Moving the point to the origin

@lem:rlr-linear reads the embedding dimension at the origin from linear parts. At another point the linear part comes from derivatives. Let $P = k[x_1, \dots, x_n]$. The partial derivative $\partial f/\partial x_j$ is the [[formal-derivative|formal derivative]] of $f$ as a polynomial in $x_j$ over the ring of polynomials in the other variables. It obeys the rules for sums and products in every characteristic, as in A5, @prop:sepn-derivative-rules.

For $f_1, \dots, f_m \in P$ and $a \in k^n$ let $J(a)$ be the $m \times n$ matrix over $k$ with the entry $(\partial f_i/\partial x_j)(a)$ in row $i$ and column $j$. It is the Jacobian matrix of $f_1, \dots, f_m$ at $a$.

::: lemma lem:rlr-rank (Embedding dimension from derivatives)
Let $k$ be any field, $I = (f_1, \dots, f_m)$ an ideal of $P$, and $a \in k^n$ a common zero of the $f_i$. Let $\mathfrak{m}_a = (x_1 - a_1, \dots, x_n - a_n)$ and $A = (P/I)_{\mathfrak{m}_a}$. Then
$$ \operatorname{edim} A = n - \operatorname{rank} J(a) . $$ {#eq:rlr-rank}
:::

::: proof
Put $y_j = x_j - a_j$. For every $f \in P$ we claim
$$ f = f(a) + \sum_{j=1}^n \frac{\partial f}{\partial x_j}(a)\, y_j + (\text{terms of degree at least } 2 \text{ in the } y_j) . $$ {#eq:rlr-taylor}
This holds for constants and for the $x_j$. If it holds for $f$ and $g$, then it holds for $f + g$, and for $fg$ by the product rule. So it holds for all polynomials. The change of variables from $x_j$ to $y_j$ moves $a$ to the origin, and the linear part of $f_i$ is the row $i$ of $J(a)$. Now apply @lem:rlr-linear.
:::

::: lean lem:rlr-rank
:::

The lemma allows any ideal, but it needs a point with coordinates in $k$. It describes one side of the comparison. The other side is the dimension of $A$.

## The criterion

Let $k$ be algebraically closed and $X \subseteq k^n$ an irreducible affine variety with coordinate ring $k[X] = P/I(X)$ and $d = \dim k[X]$. The local ring of $X$ at $a \in X$ is the localization of $k[X]$ at the maximal ideal $\mathfrak{m}_a$ of the functions that vanish at $a$. We call $X$ regular at $a$ if this ring is regular, and singular at $a$ if it is not.

::: theorem thm:rlr-jacobian (Jacobian criterion)
Let $k$ be an algebraically closed field and $X \subseteq k^n$ an irreducible affine variety of dimension $d$. Let $f_1, \dots, f_m$ generate the ideal $I(X)$. Then for every $a \in X$
$$ \operatorname{rank} J(a) \le n - d , $$
and $X$ is regular at $a$ if and only if $\operatorname{rank} J(a) = n - d$.
:::

::: proof
Let $A$ be the local ring of $X$ at $a$. The ideal $I(X)$ is prime (@prop:nlst-varieties), so $k[X]$ is an affine domain. By @thm:nlst-dimension every maximal chain of primes in $k[X]$ has length $d$. A chain that ends in $\mathfrak{m}_a$ and cannot be refined is maximal, since it starts at $0$ and $\mathfrak{m}_a$ is a maximal ideal. So $\dim A = d$. By @lem:rlr-rank, $\operatorname{edim} A = n - \operatorname{rank} J(a)$. Now $d \le \operatorname{edim} A$ is the first claim, and equality is regularity.
:::

::: lean thm:rlr-jacobian
:::

This is the **Jacobian criterion**. The hypothesis on the $f_i$ cannot be dropped: they must generate the full ideal $I(X)$, and polynomials with the zero set $X$ are not enough. The equation $x^2 = 0$ in $k^1$ has the zero set $X = \{0\}$, of dimension $0$. Its derivative $2x$ vanishes at $0$, so the rank is $0$ and not $n - d = 1$. But $I(X) = (x)$, and the derivative of $x$ is $1$. The equation $x^2$ describes the ring $k[x]/(x^2)$, which is not regular. If polynomials $f_i$ with zero set $X$ have rank $n - d$ at $a$, then $X$ is still regular at $a$. Adding them to generators of $I(X)$ does not lower the rank. Only the converse fails.

For a reducible variety $X$ the dimension depends on the point. Let $f_1, \dots, f_m$ generate $I(X)$, and let $A$ be the local ring of $X$ at $a$. The minimal primes of $A$ belong to the components of $X$ through $a$, so $\dim A$ is the largest dimension of such a component. By @lem:rlr-rank, $A$ is regular exactly when $\operatorname{rank} J(a) = n - \dim A$. For example, let $X$ be the union of the plane $z = 0$ and the $z$-axis, with $I(X) = (z) \cap (x, y) = (xz, yz)$. The rows of $J$ are $(z, 0, x)$ and $(0, z, y)$. The rank is $2 = 3 - 1$ at $(0, 0, 1)$ and $1 = 3 - 2$ at $(1, 0, 0)$, so $X$ is regular at both points. At the origin the rank is $0$, less than $3 - 2$, and $X$ is singular there.

::: example ex:rlr-cone (The vertex of the cone)
The polynomial $xz - y^2$ is irreducible: it has degree $1$ in $x$, and its coefficients $z$ and $-y^2$ have no common factor. So it generates the ideal of the cone $X \subset k^3$, with $n - d = 1$. The matrix is
$$ J = \begin{pmatrix} z & -2y & x \end{pmatrix} . $$
Its rank is $0$ exactly when $x = z = 0$ and $2y = 0$. On the cone $x = 0$ forces $y = 0$. So the origin is the one singular point, in every characteristic. @fig:rlr-cone shows it.
:::

::: figure fig:rlr-cone {fig=a7-rlr-cone width=0.5}
The cone $xz = y^2$ and three lines on it through the vertex, with $(x, y, z)$ in the directions $(1, 0, 0)$, $(0, 0, 1)$ and $(1, 1, 1)$. These directions are linearly independent, so no plane contains them. This agrees with the embedding dimension $3$ at the vertex.
:::

::: example ex:rlr-twisted-cubic (The twisted cubic)
Let $X = \{(t, t^2, t^3)\} \subset k^3$. The map $k[x, y, z] \to k[t]$ with $x \mapsto t$, $y \mapsto t^2$ and $z \mapsto t^3$ has the kernel $(y - x^2, z - x^3)$. So this is $I(X)$, and $d = 1$. The matrix is
$$ J(a) = \begin{pmatrix} -2t & 1 & 0 \\ -3t^2 & 0 & 1 \end{pmatrix} . $$
The last two columns give rank $2 = n - d$ at every point, so $X$ is regular everywhere (@fig:rlr-jacobian).
:::

::: figure fig:rlr-jacobian {fig=a7-rlr-jacobian width=0.62}
The twisted cubic at $t = -1$, $0$ and $1$. At each point the two arrows are the rows of the Jacobian matrix, the gradients of $y - x^2$ (dark) and $z - x^3$ (grey), scaled to one length in space. They are linearly independent, and the curve runs in the one direction perpendicular to both.
:::

::: algorithm alg:rlr-jacobian (Rank of the Jacobian matrix)
Input: polynomials $f_1, \dots, f_m$ over $\mathbb{Q}$ in $n$ variables, and a common zero $a \in \mathbb{Q}^n$. Output: $\operatorname{rank} J(a)$. The embedding dimension at $a$ is $n$ minus this rank. As in @alg:rlr-edim, the program takes integer coefficients.

```go file=examples/A7/regular/regular.go region=jacobian
m := make([][]*big.Rat, len(fs))
for i, f := range fs {
    m[i] = make([]*big.Rat, len(a))
    for j := range a {
        m[i][j] = Eval(Partial(f, j), a) // the entry df_i/dx_j at a
    }
}
return Rank(m) // by exact Gaussian elimination
```
:::

The tests find rank $2$ on the twisted cubic at every point $(t, t^2, t^3)$ that they try, and rank $0$ on the cone at the vertex only.

## The singular locus

::: corollary cor:rlr-singular-locus (Singular points form a closed set)
Let $X \subseteq k^n$ be as in @thm:rlr-jacobian. The points where $X$ is singular form a closed subset of $X$. It is the zero set of $f_1, \dots, f_m$ and of all minors of size $n - d$ of the matrix $(\partial f_i/\partial x_j)$. These are the determinants of its submatrices with $n - d$ rows and $n - d$ columns.
:::

::: proof
By @thm:rlr-jacobian, $X$ is singular at $a$ exactly when $\operatorname{rank} J(a) < n - d$. A matrix over a field has rank at least $r$ exactly when some $r$ rows and $r$ columns form an invertible matrix, since row rank and column rank agree (A1, @thm:row-rank-column-rank). So the condition says that all minors of size $n - d$ vanish at $a$. For $X = k^n$ the number $n - d$ is $0$. The empty minor is $1$, so there is no singular point.
:::

::: lean cor:rlr-singular-locus
:::

::: example ex:rlr-umbrella (A line of singular points)
The polynomial $x^2 - y^2z$ is irreducible: it has degree $1$ in $z$, and $x^2$ and $y^2$ have no common factor. For the surface $x^2 = y^2z$ we get $J = (2x, -2yz, -y^2)$. If this row vanishes, then $y = 0$, and the equation gives $x = 0$. Conversely, the row vanishes at every point $(0, 0, z)$. So the singular locus is the $z$-axis, in every characteristic (@fig:rlr-singular-locus).
:::

::: figure fig:rlr-singular-locus {fig=a7-rlr-singular-locus width=0.55}
The real surface $x^2 = y^2z$. For $z > 0$ two sheets $x = \pm y\sqrt z$ cross along the $z$-axis, and for $z < 0$ only the axis is left. All points of the axis are singular. The dotted part of the axis is behind a sheet.
:::

Can all points of a variety be singular? An irreducible hypersurface always has a regular point (@exr:rlr-hypersurface). G7 proves that every irreducible variety has one.

Over a field that is not algebraically closed, @lem:rlr-rank still works at the points with coordinates in $k$. At another maximal ideal, with residue field $\kappa$ and local ring $A$, take the classes of the derivatives in $\kappa$. Rank $n - \dim A$ is still sufficient, but it can fail to be necessary when $\kappa$ is inseparable over $k$. @exr:rlr-zariski proves the first claim, and it gives a regular local ring where all derivatives vanish.

::: check chk:rlr-jacobian
1. Find the singular points of $xy = z^2$ over an algebraically closed field of characteristic $2$.
2. Compute $J$ for $x^2 + y^2 - 1$. In which characteristic is the rank $0$ at every point of the zero set, and why is that no contradiction to @thm:rlr-jacobian?
3. The curve $X$ in $k^3$ has dimension $1$, and $I(X)$ needs three generators. Which ranks does @thm:rlr-jacobian allow for $J(a)$?
:::
