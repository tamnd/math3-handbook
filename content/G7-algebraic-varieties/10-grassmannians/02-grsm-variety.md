---
title: The Grassmannian variety
---

## From a subspace to a point

Let $0 < r < n$, and let $e_0, \dots, e_{n - 1}$ be the standard basis of $k^n$. We number from $0$, so that the points $[x_0 : \dots : x_{n - 1}]$ of $\mathbb{P}^{n - 1}$ are the one-dimensional subspaces of $k^n$. As in A2, $\mathrm{Gr}(r, n)$ is the set of the $r$-dimensional subspaces of $k^n$. Such a subspace is the same thing as a linear subspace of dimension $r - 1$ of $\mathbb{P}^{n - 1}$. So $\mathrm{Gr}(1, n) = \mathbb{P}^{n - 1}$, and $\mathrm{Gr}(2, 4)$ is the set of the lines of $\mathbb{P}^3$. For $r = 0$ and for $r = n$ the set has one element, and we leave these cases out.

We describe a subspace $W$ by an $r \times n$ matrix $M$ whose rows are a basis of $W$. Another basis gives the matrix $gM$ with $g \in \mathrm{GL}_r(k)$. For a set $I$ of $r$ column numbers let $p_I(M)$ be the minor of $M$ with the columns in $I$, in increasing order. Then $p_I(gM) = \det(g) \, p_I(M)$. These are the [[plucker-coordinates|Plücker coordinates]] of $W$ (@def:wedge-decomposable; there the basis vectors are columns). For two rows $u$ and $v$ we write $p_{ij} = u_iv_j - u_jv_i$. This has a meaning for all $i$ and $j$, with $p_{ji} = -p_{ij}$.

::: example ex:grsm-line (Coordinates of a line)
Let $L$ be the line in $\mathbb{P}^3$ through $[1 : 0 : 2 : 3]$ and $[0 : 1 : 4 : 5]$. The matrix is
$$ M = \begin{pmatrix} 1 & 0 & 2 & 3 \\ 0 & 1 & 4 & 5 \end{pmatrix} , \qquad (p_{01}, p_{02}, p_{03}, p_{12}, p_{13}, p_{23}) = (1, 4, 5, -2, -3, -2) . $$
The six numbers are not independent: $p_{01}p_{23} - p_{02}p_{13} + p_{03}p_{12} = -2 + 12 - 10 = 0$. Two other points $[1 : 1 : 6 : 8]$ and $[1 : -1 : -2 : -2]$ of $L$ give $-2$ times these numbers, because the change of basis has the determinant $-2$.
:::

What do we know from A2? By @prop:wedge-subspace the point $[p_I(W)]$ determines $W$, for every $r$. For $r = 2$, @thm:wedge-decomposable describes the points that arise by quadratic equations. Both hold over every field. Now we want a closed set for every $r$. The next proof finds equations of a higher degree, and it needs no computation with minors.

::: theorem thm:grsm-embedding (Subspaces form a projective variety)
Let $0 < r < n$ and $N = \binom{n}{r} - 1$. The map
$$ \mathrm{Gr}(r, n) \to \mathbb{P}^N , \qquad W \mapsto [p_I(W)]_I , $$ {#eq:grsm-embedding}
is injective, and its image is closed in $\mathbb{P}^N$. For $r = 2$ the image is the zero set of the forms $p_{ab}p_{cd} - p_{ac}p_{bd} + p_{ad}p_{bc}$ with $a < b < c < d$.
:::

::: proof
Let $V = k^n$. The numbers $p_I$ are the coordinates of the vector $w_1 \wedge \dots \wedge w_r$ of $\Lambda^r V$ in the basis of the wedges $e_I$, where $w_1, \dots, w_r$ is a basis of $W$ (@eq:wedge-coords). The map is injective by @prop:wedge-subspace. The image consists of the points $[\omega]$ with a [[decomposable-k-vector|decomposable]] $\omega \ne 0$. The last statement is @thm:wedge-decomposable. For $n = 3$ there are no such forms, and every point of $\mathbb{P}^2$ is in the image.

To show that the image is closed, we find out when $\omega$ is decomposable. Let $\omega \in \Lambda^r V$ with $\omega \ne 0$, and consider the linear map
$$ \mu_\omega : V \to \Lambda^{r + 1}V , \qquad v \mapsto v \wedge \omega . $$
Choose a basis $v_1, \dots, v_n$ of $V$ whose first $m$ vectors are a basis of $\ker \mu_\omega$. Write $\omega = \sum_J c_J v_J$ with wedges $v_J$ of basis vectors. Let $i \le m$. The products $v_i \wedge v_J$ with $i \notin J$ are different basis vectors of $\Lambda^{r + 1}V$, up to sign. So $v_i \wedge \omega = 0$ gives $c_J = 0$ for each $J$ that does not contain $i$. Hence only sets $J$ with $\{ 1, \dots, m \} \subseteq J$ occur in $\omega$. As $\omega \ne 0$, we get $m \le r$. If $m = r$, then $\omega = c \, v_1 \wedge \dots \wedge v_r$, so $\omega$ is decomposable. Conversely, if $\omega = w_1 \wedge \dots \wedge w_r \ne 0$, then the $r$ independent vectors $w_i$ lie in the kernel, so $m = r$.

So $\omega$ is decomposable if and only if $\dim \ker \mu_\omega \ge r$, that is, if and only if the rank of $\mu_\omega$ is at most $n - r$. The entries of the matrix of $\mu_\omega$ are $0$ or the coordinates of $\omega$ up to sign. The condition on the rank says that all minors of size $n - r + 1$ of this matrix are $0$. These minors are forms in the coordinates of $\omega$, so the image is a projective variety.
:::

::: definition def:grsm-variety (Grassmannian variety)
Let $0 < r < n$. The image of the map @eq:grsm-embedding is the **Grassmannian variety** $\mathrm{Gr}(r, n)$, a projective variety in $\mathbb{P}^N$. The map itself is the **Plücker embedding**.
:::

From now on we do not distinguish a subspace $W$ and its point $[p_I(W)]$. Another basis of $k^n$ changes the coordinates $p_I$ by an invertible linear map of $\Lambda^r k^n$. So it changes the variety only by a projective map of $\mathbb{P}^N$, and every matrix $g \in \mathrm{GL}_n(k)$ gives an automorphism $W \mapsto g(W)$ of the variety $\mathrm{Gr}(r, n)$. We often use this to put a subspace into a good position. Many books write $\mathbb{G}(r - 1, n - 1)$ for $\mathrm{Gr}(r, n)$ and think of linear subspaces of $\mathbb{P}^{n - 1}$.

## Charts

Near a point of $\mathbb{P}^{n - 1}$ we divide by a coordinate that is not $0$. For $\mathrm{Gr}(r, n)$ we multiply by the inverse of an $r \times r$ block that is invertible.

::: example ex:grsm-chart (The lines with $p_{01} \ne 0$)
Let $W \in \mathrm{Gr}(2, 4)$ with $p_{01}(W) \ne 0$. The first two columns of a matrix $M$ of $W$ form an invertible matrix $g$, and $g^{-1}M$ is the only matrix of $W$ of the form
$$ \begin{pmatrix} 1 & 0 & a & b \\ 0 & 1 & c & d \end{pmatrix} , \qquad (p_{01}, p_{02}, p_{03}, p_{12}, p_{13}, p_{23}) = (1, c, d, -a, -b, ad - bc) . $$ {#eq:grsm-chart}
So $a, b, c, d$ are coordinates on the set $p_{01} \ne 0$, and every point of $\mathbb{A}^4$ occurs. The four numbers are Plücker coordinates again, up to sign, and the last coordinate $p_{23} = ad - bc$ follows from the others. @fig:grsm-chart shows this chart and another one.
:::

::: figure fig:grsm-chart {fig=g7-grsm-chart width=0.9}
The charts $p_{01} \ne 0$ and $p_{13} \ne 0$ of $\mathrm{Gr}(2, 4)$. The shaded columns hold the unit matrix, and the four other entries are free. A line whose two minors $p_{01}$ and $p_{13}$ are not $0$ has a matrix of each form.
:::

::: proposition prop:grsm-charts (Charts of the Grassmannian)
Let $0 < r < n$. For a set $I \subset \{ 0, \dots, n - 1 \}$ with $r$ elements let $G_I$ be the set of all $W \in \mathrm{Gr}(r, n)$ with $p_I(W) \ne 0$.

1. The sets $G_I$ are open and cover $\mathrm{Gr}(r, n)$, and each $G_I$ is isomorphic to $\mathbb{A}^{r(n - r)}$.
2. $\mathrm{Gr}(r, n)$ is an irreducible smooth variety of dimension $r(n - r)$. It is a rational variety.
:::

::: proof
1. The set $G_I$ is the part of $\mathrm{Gr}(r, n)$ in a standard affine piece of $\mathbb{P}^N$, so it is open. Some minor of $W$ is not $0$, so the sets cover.

   Let $i_1 < \dots < i_r$ be the elements of $I$. As in the example, each $W \in G_I$ has exactly one matrix $X$ whose columns in $I$ form the unit matrix. Conversely, every such matrix has rank $r$ and gives a point of $G_I$. The other entries $x_{lj}$, with $1 \le l \le r$ and $j \notin I$, are arbitrary. This is a bijection between $G_I$ and $\mathbb{A}^{r(n - r)}$. We show that it is a morphism in both directions, with @prop:mrat-to-affine.

   From $X$ to $W$: we have $p_I = 1$, and the other coordinates $p_J/p_I$ are minors of $X$, so they are polynomials in the $x_{lj}$. From $W$ to $X$: let $J$ be the set $I$ with $i_l$ replaced by $j \notin I$. Take the unit matrix in the columns $I$, and put the column $j$ in the place $l$. The new matrix has the determinant $x_{lj}$. It has the columns of $J$, perhaps in another order, so $x_{lj} = \pm p_J/p_I$. This is a regular function on $G_I$.

2. *Any two charts meet.* Let $I \ne J$, and choose a bijection $\sigma : I \setminus J \to J \setminus I$. Let $W$ be spanned by the vectors $e_i$ with $i \in I \cap J$ and $e_i + e_{\sigma(i)}$ with $i \in I \setminus J$. In the columns $I$, and in the columns $J$ too, these vectors form a unit matrix, up to the order of the columns. So $p_I(W) \ne 0$ and $p_J(W) \ne 0$.

   *Irreducible.* Let $O$ and $O'$ be nonempty open subsets of $\mathrm{Gr}(r, n)$. Then $O$ meets some $G_I$, and $O'$ meets some $G_J$. The set $G_I \cap G_J$ is open and not empty. The chart $G_I$ is irreducible, so $O$ meets $G_I \cap G_J$. In the same way $O'$ meets $G_I \cap G_J$. This set is open in $G_I$, so it is irreducible, and its two nonempty open subsets meet. Hence $O \cap O' \ne \emptyset$.

   *The rest.* A nonempty open subset of an irreducible variety has the same dimension (@thm:vdim-trdeg), so the dimension is $r(n - r)$. Each point has a neighbourhood that is isomorphic to an affine space, so it is a smooth point (@def:tspc-smooth). The chart $G_I$ is also isomorphic to an open subset of $\mathbb{P}^{r(n - r)}$. So $\mathrm{Gr}(r, n)$ is birational to this projective space.
:::

For $r = 1$ the charts are the standard affine pieces of $\mathbb{P}^{n - 1}$. The lines of $\mathbb{P}^3$ have dimension $2 \cdot 2 = 4$, as we guessed in @sec:grsm-opening. The codimension of $\mathrm{Gr}(r, n)$ in $\mathbb{P}^N$ is large in general. For example, $\mathrm{Gr}(2, 5)$ has dimension $6$ in $\mathbb{P}^9$. It is the zero set of five quadratic equations, and its codimension is three.

::: pitfall pit:grsm-charts (One chart does not show all lines)
A line that lies in the plane $x_0 = 0$, or in the plane $x_1 = 0$, or that meets the line $x_0 = x_1 = 0$, does not appear in the chart @eq:grsm-chart. All these lines have $p_{01} = 0$. They are at the infinity of the chart. A dimension count in one chart is safe, since the chart is dense. A list of special lines is not.
:::

## Between lines and coordinates

The proof of @prop:grsm-charts is also a method. From a point of $\mathbb{P}^N$ we can find the subspace, if there is one.

::: algorithm alg:grsm-plucker (Plücker coordinates and back)
*Input:* six elements $p_{01}, p_{02}, p_{03}, p_{12}, p_{13}, p_{23}$ of a field, not all $0$. *Output:* two points that span the line with these Plücker coordinates, or the answer that there is no such line.

1. If $p_{01}p_{23} - p_{02}p_{13} + p_{03}p_{12} \ne 0$, answer "no line" and stop.
2. Choose $a < b$ with $p_{ab} \ne 0$. Put $p_{ii} = 0$ and $p_{ji} = -p_{ij}$.
3. Return the points $[p_{a0} : p_{a1} : p_{a2} : p_{a3}]$ and $[p_{b0} : p_{b1} : p_{b2} : p_{b3}]$.
:::

The two rows have the unit matrix in the columns $a$ and $b$, up to the factor $p_{ab}$ and the order and sign of the rows. So this is the matrix of the chart $p_{ab} \ne 0$. For the numbers of @ex:grsm-line and $a = 0$, $b = 1$ we get $(0, 1, 4, 5)$ and $(-1, 0, -2, -3)$. These rows span the line of the example. The function `Line` in `examples/G7/grassmannian` does this over $\mathbb{F}_p$.

```go file=examples/G7/grassmannian/grassmannian.go region=line
if Q(q, p) != 0 {
    return u, v, false
}
for n, ab := range pairs {
    if q[n] == 0 {
        continue
    }
    for i := range 4 {
        u[i] = mod(at(q, ab[0], i), p)
        v[i] = mod(at(q, ab[1], i), p)
    }
    return u, v, true
}
return u, v, false // all six numbers are 0
```

::: check chk:grsm-variety
1. How many Plücker coordinates has a point of $\mathrm{Gr}(3, 6)$, and what is the dimension of this variety?
2. Find a line in $\mathbb{P}^3$ for which exactly one of the six coordinates $p_{ij}$ is not $0$. How many such lines are there?
3. Which line has the coordinates $(p_{01}, p_{02}, p_{03}, p_{12}, p_{13}, p_{23}) = (0, 1, 1, 1, 1, 0)$?
:::
