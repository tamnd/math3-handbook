---
title: The classical algebras
---

The main examples of Lie algebras are spaces of matrices that are closed under the bracket $[x, y] = xy - yx$. This section builds them from the trace and from bilinear forms, and counts their dimensions.

## Matrices of trace zero

::: definition def:lalg-classical (The classical Lie algebras)
Let $V$ be a vector space of dimension $n$ over $k$.

1. The **general linear Lie algebra** $\mathfrak{gl}(V)$ is the space of linear maps $V \to V$ with the bracket $[x, y] = xy - yx$. Its matrix form is $\mathfrak{gl}_n$, the $n \times n$ matrices over $k$ with the same bracket.
2. The **special linear Lie algebra** $\mathfrak{sl}_n$ is the space of $x \in \mathfrak{gl}_n$ with $\operatorname{tr} x = 0$.
3. Let $\beta$ be a nondegenerate bilinear form on $V$. If $\beta$ is symmetric, the **orthogonal Lie algebra** $\mathfrak{so}(V, \beta)$ is the space of $x \in \mathfrak{gl}(V)$ with $\beta(xv, w) + \beta(v, xw) = 0$ for all $v, w \in V$. If $\beta$ is alternating, the same condition defines the **symplectic Lie algebra** $\mathfrak{sp}(V, \beta)$.
:::

By @prop:lalg-associative, $\mathfrak{gl}(V)$ and $\mathfrak{gl}_n$ are Lie algebras, and a basis of $V$ turns the first into the second. The other spaces are closed under the bracket, so they are Lie algebras as well. For $\mathfrak{sl}_n$, the trace of @def:trace has $\operatorname{tr}(xy) = \operatorname{tr}(yx)$, so $\operatorname{tr}[x, y] = 0$ for all $x$ and $y$. For the forms, suppose $x$ and $y$ satisfy the condition. Then
$$ \beta(xyv, w) = -\beta(yv, xw) = \beta(v, yxw), $$
and in the same way $\beta(yxv, w) = \beta(v, xyw)$. Subtract: $\beta([x, y]v, w) = -\beta(v, [x, y]w)$, which is the condition for $[x, y]$.

The matrix units $E_{ij}$ form a basis of $\mathfrak{gl}_n$, and their products are $E_{ij} E_{kl} = \delta_{jk} E_{il}$. So their brackets are
$$ [E_{ij}, E_{kl}] = \delta_{jk} E_{il} - \delta_{li} E_{kj} . $$ {#eq:lalg-matrix-units}
These are the structure constants of $\mathfrak{gl}_n$. Each is $0$, $1$ or $-1$, and the bracket of two units is a unit, a difference $E_{ii} - E_{jj}$, or $0$.

For $n = 2$, the matrices $e$, $h$, $f$ of @eq:lalg-efh form a basis of $\mathfrak{sl}_2$. Their brackets are
$$ [h, e] = 2e, \qquad [h, f] = -2f, \qquad [e, f] = h . $$ {#eq:lalg-sl2-table}
So $h$ scales $e$ and $f$ by $2$ and $-2$, and the bracket of $e$ and $f$ comes back to $h$ (@fig:lalg-sl2-table). These three rules fix the Lie algebra $\mathfrak{sl}_2$, and Chapter 2 builds all its representations from them.

::: figure fig:lalg-sl2-table {fig=a9-lalg-sl2-table width=0.7}
The bracket table of $\mathfrak{sl}_2$ as a triangle. The loops at $e$ and $f$ carry the brackets $[h, e] = 2e$ and $[h, f] = -2f$, and the arrows from $e$ and $f$ into $h$ carry $[e, f] = h$. The table on the right lists $[x, y]$ for $x$ in the row and $y$ in the column.
:::

## Matrices that preserve a form

Let $\beta$ have the matrix $S$ in a basis of $V$ (@def:form-matrix). Then $\beta(v, w) = v^{\mathsf T} S w$ for coordinate columns $v$ and $w$, and the condition of @def:lalg-classical reads $x^{\mathsf T} S + S x = 0$ for the matrix $x$. Since $S^{\mathsf T} = \pm S$, this says
$$ (Sx)^{\mathsf T} = x^{\mathsf T} S^{\mathsf T} = \pm x^{\mathsf T} S = \mp S x . $$
So $Sx$ is skew-symmetric when $\beta$ is symmetric, and symmetric when $\beta$ is alternating. Since $S$ is invertible, $x \mapsto Sx$ is a linear bijection from the algebra onto the skew-symmetric or the symmetric matrices.

Two choices of $S$ give the standard matrix forms. For $S = I_n$, the condition is $x^{\mathsf T} = -x$, and we write $\mathfrak{so}_n$ for the skew-symmetric $n \times n$ matrices. For the matrix
$$ J_n = \begin{bmatrix} 0 & I_n \\ -I_n & 0 \end{bmatrix} $$
of the standard alternating form of A2 (@thm:form-symplectic-basis), we write $\mathfrak{sp}_{2n}$ for the $2n \times 2n$ matrices with $x^{\mathsf T} J_n + J_n x = 0$.

::: proposition prop:lalg-classical-dimensions (Dimensions of the classical algebras)
Over every field, $\dim \mathfrak{gl}_n = n^2$ and $\dim \mathfrak{sl}_n = n^2 - 1$, and $\mathfrak{sp}(V, \beta)$ has dimension $m(2m + 1)$ when $\dim V = 2m$. If the characteristic of $k$ is not $2$, then $\mathfrak{so}(V, \beta)$ has dimension $n(n - 1)/2$ when $\dim V = n$.
:::

::: proof
The matrix units give $\dim \mathfrak{gl}_n = n^2$. The trace is a linear map $\mathfrak{gl}_n \to k$, and it is onto since $\operatorname{tr} E_{11} = 1$. Its kernel $\mathfrak{sl}_n$ has dimension $n^2 - 1$.

By the remark before the statement, $\dim \mathfrak{sp}(V, \beta)$ is the dimension of the symmetric $2m \times 2m$ matrices. Such a matrix is fixed by its entries on and above the diagonal, which number $2m(2m + 1)/2 = m(2m + 1)$. In the same way $\dim \mathfrak{so}(V, \beta)$ is the dimension of the skew-symmetric $n \times n$ matrices. If $1 + 1 \ne 0$, the rule $a_{ii} = -a_{ii}$ forces $a_{ii} = 0$, so such a matrix is fixed by its $n(n - 1)/2$ entries above the diagonal.
:::

In characteristic $2$ the skew-symmetric and the symmetric matrices are the same, and the count for $\mathfrak{so}$ fails. This is one reason why the theory of this volume avoids characteristic $2$. The smallest case is a familiar one. For $n = 1$, write $x$ with the entries $a, b, c, d$ in rows. Then $J_1 x$ has rows $(c, d)$ and $(-a, -b)$, and it is symmetric exactly when $d = -a$. So $\mathfrak{sp}_2 = \mathfrak{sl}_2$.

::: example ex:lalg-block-shapes (Block shapes)
Write a $2n \times 2n$ matrix in blocks as $x = \begin{bmatrix} A & B \\ C & D \end{bmatrix}$ with $n \times n$ blocks. Then $J_n x = \begin{bmatrix} C & D \\ -A & -B \end{bmatrix}$. This is symmetric exactly when $B^{\mathsf T} = B$, $C^{\mathsf T} = C$ and $D = -A^{\mathsf T}$. So
$$ \mathfrak{sp}_{2n} = \left\{ \begin{bmatrix} A & B \\ C & -A^{\mathsf T} \end{bmatrix} : B^{\mathsf T} = B, \ C^{\mathsf T} = C \right\} . $$
The count is $n^2 + 2 \cdot n(n + 1)/2 = n(2n + 1)$ again. For the symmetric form with matrix $S = \begin{bmatrix} 0 & I_n \\ I_n & 0 \end{bmatrix}$, the same computation gives $Sx = \begin{bmatrix} C & D \\ A & B \end{bmatrix}$. This is skew-symmetric exactly when $B$ and $C$ are skew-symmetric and $D = -A^{\mathsf T}$, which gives $n^2 + n(n - 1) = 2n(2n - 1)/2$ dimensions (@fig:lalg-classical-shapes).
:::

::: figure fig:lalg-classical-shapes {fig=a9-lalg-classical-shapes width=0.95}
The block shapes for $n = 3$. Left: the orthogonal algebra of the form with matrix $S = \begin{bmatrix} 0 & I \\ I & 0 \end{bmatrix}$, with skew-symmetric corner blocks $B$ and $C$. Right: $\mathfrak{sp}_6$, with symmetric corner blocks. In both, the lower right block is $-A^{\mathsf T}$. Free entries are shaded, entries fixed by others are white, and forced zeros are marked $0$.
:::

Over $\mathbb{C}$ the choice of $S$ does not matter. If $S' = P^{\mathsf T} S P$ is a second matrix of the same form, then $x \mapsto P^{-1} x P$ takes the algebra of $S$ onto the algebra of $S'$. Indeed $y = P^{-1} x P$ gives $y^{\mathsf T} S' + S' y = P^{\mathsf T}(x^{\mathsf T} S + S x) P$. The map keeps brackets, since $P^{-1} xy P = (P^{-1} x P)(P^{-1} y P)$. Over $\mathbb{C}$ every nondegenerate symmetric form has an orthonormal basis, by @thm:form-orthogonal-basis and square roots. So the algebra of $S$ above is a copy of $\mathfrak{so}_{2n}(\mathbb{C})$. Over $\mathbb{R}$ the form of $S$ has signature $(n, n)$, and its algebra is not $\mathfrak{so}_{2n}(\mathbb{R})$.

## Triangular matrices and the Heisenberg algebra

The upper triangular $n \times n$ matrices are closed under products, so they form a Lie algebra $\mathfrak{b}_n$ under the bracket. So do the strictly upper triangular matrices, with zeros on the diagonal, and we call them $\mathfrak{n}_n$. They have dimensions $n(n + 1)/2$ and $n(n - 1)/2$. In $\mathfrak{b}_n$ the diagonal of $[x, y]$ is $0$, since the diagonal of $xy$ is the product of the diagonals of $x$ and $y$. So every bracket in $\mathfrak{b}_n$ lies in $\mathfrak{n}_n$.

::: definition def:lalg-heisenberg (Heisenberg Lie algebra)
The **Heisenberg Lie algebra** over $k$ is the Lie algebra with basis $x, y, z$ and the brackets
$$ [x, y] = z, \qquad [x, z] = 0, \qquad [y, z] = 0 . $$
:::

By @prop:lalg-jacobi-basis, one test of the Jacobi identity is enough: $[x, [y, z]] + [y, [z, x]] + [z, [x, y]] = 0 + 0 + [z, z] = 0$. The algebra lives inside $\mathfrak{gl}_3$ as $\mathfrak{n}_3$. By @eq:lalg-matrix-units, $x = E_{12}$, $y = E_{23}$ and $z = E_{13}$ satisfy $[E_{12}, E_{23}] = E_{13}$, $[E_{12}, E_{13}] = 0$ and $[E_{23}, E_{13}] = 0$ (@fig:lalg-heisenberg).

::: figure fig:lalg-heisenberg {fig=a9-lalg-heisenberg width=0.8}
The Heisenberg algebra as $\mathfrak{n}_3$. Its basis is $x = E_{12}$, $y = E_{23}$ and $z = E_{13}$, at three places above the diagonal of a $3 \times 3$ matrix. The only nonzero bracket of basis vectors is $[x, y] = z$, drawn as an arrow from the two places of $x$ and $y$ to the corner of $z$. The other two brackets are $0$.
:::

The name comes from quantum mechanics. In the Weyl algebra of A6, the operators $\partial$ and $X$ satisfy $[\partial, X] = 1$, and $1$ commutes with both. So $\partial$, $X$, $1$ span a Heisenberg algebra inside $A_1(k)$, with $\partial$, $X$ and $1$ in the places of $x$, $y$ and $z$. In physics $X$ is a position, $\partial$ is a momentum up to a constant, and the rule $[\partial, X] = 1$ is the canonical commutation relation.

## Rotations and the cross product

For $k = \mathbb{R}$ and $n = 3$, $\mathfrak{so}_3$ is the space of skew-symmetric $3 \times 3$ real matrices. It has dimension $3$, and the matrices $L_1$, $L_2$, $L_3$ of @eq:lalg-l-matrices form a basis. For $\mathbf{v} = (v_1, v_2, v_3)$ put
$$ \hat{\mathbf{v}} = v_1 L_1 + v_2 L_2 + v_3 L_3 = \begin{bmatrix} 0 & -v_3 & v_2 \\ v_3 & 0 & -v_1 \\ -v_2 & v_1 & 0 \end{bmatrix} . $$ {#eq:lalg-hat}

::: proposition prop:lalg-so3-cross (so_3 is the cross product)
The map $\mathbf{v} \mapsto \hat{\mathbf{v}}$ is a linear bijection $\mathbb{R}^3 \to \mathfrak{so}_3$. For all $\mathbf{v}, \mathbf{w} \in \mathbb{R}^3$,
$$ \hat{\mathbf{v}} \mathbf{w} = \mathbf{v} \times \mathbf{w} \qquad \text{and} \qquad \widehat{\mathbf{v} \times \mathbf{w}} = [\hat{\mathbf{v}}, \hat{\mathbf{w}}] . $$
So $\mathbb{R}^3$ with the cross product is isomorphic to the real Lie algebra $\mathfrak{so}_3$.
:::

::: proof
A skew-symmetric $3 \times 3$ matrix has zero diagonal and is fixed by its three entries above the diagonal. By @eq:lalg-hat these entries are $-v_3$, $v_2$ and $-v_1$, so each such matrix is $\hat{\mathbf{v}}$ for exactly one $\mathbf{v}$. The map is linear by its definition.

Multiply @eq:lalg-hat by $\mathbf{w}$. The entries of $\hat{\mathbf{v}} \mathbf{w}$ are $v_2 w_3 - v_3 w_2$, $v_3 w_1 - v_1 w_3$ and $v_1 w_2 - v_2 w_1$. These are the entries of $\mathbf{v} \times \mathbf{w}$ in @def:cross-product.

Both sides of the last rule are bilinear in $\mathbf{v}$ and $\mathbf{w}$, so it is enough to check it on pairs of basis vectors. For $\mathbf{v} = \mathbf{w}$ both sides are $0$. Section 1.1 showed $[L_1, L_2] = L_3$, $[L_2, L_3] = L_1$ and $[L_3, L_1] = L_2$, and $\hat{\mathbf{e}}_i = L_i$. With @eq:lalg-cross-basis this gives $\widehat{\mathbf{e}_1 \times \mathbf{e}_2} = \hat{\mathbf{e}}_3 = L_3 = [L_1, L_2]$, and the other two cyclic pairs in the same way. The swapped pairs follow, since both sides change sign.
:::

So the rule $\hat{\mathbf{v}} \mathbf{w} = \mathbf{v} \times \mathbf{w}$ says that $\hat{\mathbf{v}}$ is the matrix of the map $\mathbf{w} \mapsto \mathbf{v} \times \mathbf{w}$. Exercise @exr:lalg-so3-cross gives a second proof of the bracket rule, from the Jacobi identity of the cross product. The isomorphism explains the opening figure. The rotation $e^{t\hat{\mathbf{v}}}$ turns space about the axis $\mathbf{v}$, and the bracket of two small rotations is the small rotation about the cross product of their axes.

::: check chk:lalg-classical
1. Write down a basis of $\mathfrak{so}_4$ and check its dimension against @prop:lalg-classical-dimensions.
2. Compute $[E_{13}, E_{32}]$ and $[E_{13}, E_{31}]$ in $\mathfrak{gl}_3$ with @eq:lalg-matrix-units.
3. Find $\hat{\mathbf{v}}$ for $\mathbf{v} = (1, 2, 3)$, and check $\hat{\mathbf{v}} \mathbf{v} = \mathbf{0}$.
:::
