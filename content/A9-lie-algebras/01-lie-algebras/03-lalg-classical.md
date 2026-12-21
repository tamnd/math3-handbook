---
title: The classical algebras
---

This section builds the main examples, spaces of matrices closed under $[x, y] = xy - yx$, from the trace and from bilinear forms.

## Matrices of trace zero

::: definition def:lalg-classical (The classical Lie algebras)
Let $V$ be a vector space of dimension $n$ over $k$.

1. The **general linear Lie algebra** $\mathfrak{gl}(V)$ is the space of linear maps $V \to V$ with the bracket $[x, y] = xy - yx$. Its matrix form is $\mathfrak{gl}_n$, the $n \times n$ matrices over $k$ with the same bracket.
2. The **special linear Lie algebra** $\mathfrak{sl}_n$ is the space of $x \in \mathfrak{gl}_n$ with $\operatorname{tr} x = 0$.
3. Let $\beta$ be a nondegenerate bilinear form on $V$. If $\beta$ is symmetric, the **orthogonal Lie algebra** $\mathfrak{so}(V, \beta)$ is the space of $x \in \mathfrak{gl}(V)$ with $\beta(xv, w) + \beta(v, xw) = 0$ for all $v, w \in V$. If $\beta$ is alternating, the same condition defines the **symplectic Lie algebra** $\mathfrak{sp}(V, \beta)$.
:::

By @prop:lalg-associative, $\mathfrak{gl}(V)$ and $\mathfrak{gl}_n$ are Lie algebras. For $\mathfrak{sl}_n$, the trace of @def:trace has $\operatorname{tr}(xy) = \operatorname{tr}(yx)$, so $\operatorname{tr}[x, y] = 0$. For the forms, if $x$ and $y$ satisfy the condition, then
$$ \beta(xyv, w) = -\beta(yv, xw) = \beta(v, yxw), $$
and in the same way $\beta(yxv, w) = \beta(v, xyw)$. Subtract: $\beta([x, y]v, w) = -\beta(v, [x, y]w)$, which is the condition for $[x, y]$.

The matrix units $E_{ij}$ form a basis of $\mathfrak{gl}_n$, with $E_{ij} E_{kl} = \delta_{jk} E_{il}$ and
$$ [E_{ij}, E_{kl}] = \delta_{jk} E_{il} - \delta_{li} E_{kj} . $$ {#eq:lalg-matrix-units}
For $n = 2$, the matrices $e$, $h$, $f$ of @eq:lalg-efh form a basis of $\mathfrak{sl}_2$, with
$$ [h, e] = 2e, \qquad [h, f] = -2f, \qquad [e, f] = h . $$ {#eq:lalg-sl2-table}
(@fig:lalg-sl2-table). Chapter 2 builds all representations of $\mathfrak{sl}_2$ from these three rules.

::: figure fig:lalg-sl2-table {fig=a9-lalg-sl2-table width=0.7}
The bracket table of $\mathfrak{sl}_2$ as a triangle. The loops at $e$ and $f$ carry the brackets $[h, e] = 2e$ and $[h, f] = -2f$, and the arrows from $e$ and $f$ into $h$ carry $[e, f] = h$. The table on the right lists $[x, y]$ for $x$ in the row and $y$ in the column.
:::

## Matrices that preserve a form

Let $\beta$ have the matrix $S$ in a basis of $V$ (@def:form-matrix). Then $\beta(v, w) = v^{\mathsf T} S w$ for coordinate columns $v$ and $w$, and the condition of @def:lalg-classical reads $x^{\mathsf T} S + S x = 0$ for the matrix $x$. Since $S^{\mathsf T} = \pm S$, this says
$$ (Sx)^{\mathsf T} = x^{\mathsf T} S^{\mathsf T} = \pm x^{\mathsf T} S = \mp S x . $$
So $x \mapsto Sx$ is a linear bijection from the algebra onto the skew-symmetric matrices when $\beta$ is symmetric, and onto the symmetric matrices when $\beta$ is alternating. For $S = I_n$ the condition is $x^{\mathsf T} = -x$, and we write $\mathfrak{so}_n$ for the skew-symmetric $n \times n$ matrices. For the matrix
$$ J_n = \begin{bmatrix} 0 & I_n \\ -I_n & 0 \end{bmatrix} $$
of the standard alternating form of A2 (@thm:form-symplectic-basis), we write $\mathfrak{sp}_{2n}$ for the $2n \times 2n$ matrices with $x^{\mathsf T} J_n + J_n x = 0$.

::: proposition prop:lalg-classical-dimensions (Dimensions of the classical algebras)
Over every field, $\dim \mathfrak{gl}_n = n^2$ and $\dim \mathfrak{sl}_n = n^2 - 1$, and $\mathfrak{sp}(V, \beta)$ has dimension $m(2m + 1)$ when $\dim V = 2m$. If the characteristic of $k$ is not $2$, then $\mathfrak{so}(V, \beta)$ has dimension $n(n - 1)/2$ when $\dim V = n$.
:::

::: proof
The matrix units give $\dim \mathfrak{gl}_n = n^2$. The trace is a linear map $\mathfrak{gl}_n \to k$, and it is onto since $\operatorname{tr} E_{11} = 1$. Its kernel $\mathfrak{sl}_n$ has dimension $n^2 - 1$.

By the remark before the statement, $\dim \mathfrak{sp}(V, \beta)$ is the dimension of the symmetric $2m \times 2m$ matrices. Such a matrix is fixed by its entries on and above the diagonal, which number $2m(2m + 1)/2 = m(2m + 1)$. In the same way $\dim \mathfrak{so}(V, \beta)$ is the dimension of the skew-symmetric $n \times n$ matrices. If $1 + 1 \ne 0$, the rule $a_{ii} = -a_{ii}$ forces $a_{ii} = 0$, so such a matrix is fixed by its $n(n - 1)/2$ entries above the diagonal.
:::

For $x$ with rows $(a, b)$ and $(c, d)$, $J_1 x$ has rows $(c, d)$ and $(-a, -b)$, and it is symmetric exactly when $d = -a$. So $\mathfrak{sp}_2 = \mathfrak{sl}_2$.

::: example ex:lalg-block-shapes (Block shapes)
Write a $2n \times 2n$ matrix in blocks as $x = \begin{bmatrix} A & B \\ C & D \end{bmatrix}$ with $n \times n$ blocks. Then $J_n x = \begin{bmatrix} C & D \\ -A & -B \end{bmatrix}$. This is symmetric exactly when $B^{\mathsf T} = B$, $C^{\mathsf T} = C$ and $D = -A^{\mathsf T}$. So
$$ \mathfrak{sp}_{2n} = \left\{ \begin{bmatrix} A & B \\ C & -A^{\mathsf T} \end{bmatrix} : B^{\mathsf T} = B, \ C^{\mathsf T} = C \right\} . $$
The count is $n^2 + 2 \cdot n(n + 1)/2 = n(2n + 1)$ again. For the symmetric form with matrix $S = \begin{bmatrix} 0 & I_n \\ I_n & 0 \end{bmatrix}$, the same computation gives $Sx = \begin{bmatrix} C & D \\ A & B \end{bmatrix}$. This is skew-symmetric exactly when $B$ and $C$ are skew-symmetric and $D = -A^{\mathsf T}$, which gives $n^2 + n(n - 1) = 2n(2n - 1)/2$ dimensions (@fig:lalg-classical-shapes).
:::

::: figure fig:lalg-classical-shapes {fig=a9-lalg-classical-shapes width=0.95}
The block shapes for $n = 3$. Left: the orthogonal algebra of the form with matrix $S = \begin{bmatrix} 0 & I \\ I & 0 \end{bmatrix}$, with skew-symmetric corner blocks $B$ and $C$. Right: $\mathfrak{sp}_6$, with symmetric corner blocks. In both, the lower right block is $-A^{\mathsf T}$. Free entries are shaded, entries fixed by others are white, and forced zeros are marked $0$.
:::

If $S' = P^{\mathsf T} S P$, then $x \mapsto P^{-1} x P$ takes the algebra of $S$ onto that of $S'$ and keeps brackets. Over $\mathbb{C}$ every nondegenerate symmetric form has an orthonormal basis (@thm:form-orthogonal-basis), so the algebra of $S$ above is a copy of $\mathfrak{so}_{2n}(\mathbb{C})$.

## Triangular matrices and the Heisenberg algebra

The upper triangular $n \times n$ matrices form a Lie algebra $\mathfrak{b}_n$, and the strictly upper triangular ones form $\mathfrak{n}_n$. Every bracket in $\mathfrak{b}_n$ lies in $\mathfrak{n}_n$, since the diagonal of $xy$ is the product of the diagonals.

::: definition def:lalg-heisenberg (Heisenberg Lie algebra)
The **Heisenberg Lie algebra** over $k$ is the Lie algebra with basis $x, y, z$ and the brackets
$$ [x, y] = z, \qquad [x, z] = 0, \qquad [y, z] = 0 . $$
:::

By @prop:lalg-jacobi-basis, one test is enough: $[x, [y, z]] + [y, [z, x]] + [z, [x, y]] = [z, z] = 0$. The algebra is $\mathfrak{n}_3$: by @eq:lalg-matrix-units, $x = E_{12}$, $y = E_{23}$ and $z = E_{13}$ satisfy $[E_{12}, E_{23}] = E_{13}$, $[E_{12}, E_{13}] = 0$ and $[E_{23}, E_{13}] = 0$ (@fig:lalg-heisenberg).

::: figure fig:lalg-heisenberg {fig=a9-lalg-heisenberg width=0.8}
The Heisenberg algebra as $\mathfrak{n}_3$. Its basis is $x = E_{12}$, $y = E_{23}$ and $z = E_{13}$, at three places above the diagonal of a $3 \times 3$ matrix. The only nonzero bracket of basis vectors is $[x, y] = z$, drawn as an arrow from the two places of $x$ and $y$ to the corner of $z$. The other two brackets are $0$.
:::

The name comes from quantum mechanics: in the Weyl algebra of A6, $\partial$, $X$ and $1$ span a Heisenberg algebra.

## Rotations and the cross product

Over $\mathbb{R}$, the matrices $L_1$, $L_2$, $L_3$ of @eq:lalg-l-matrices form a basis of $\mathfrak{so}_3$. For $\mathbf{v} = (v_1, v_2, v_3)$ put
$$ \hat{\mathbf{v}} = v_1 L_1 + v_2 L_2 + v_3 L_3 = \begin{bmatrix} 0 & -v_3 & v_2 \\ v_3 & 0 & -v_1 \\ -v_2 & v_1 & 0 \end{bmatrix} . $$ {#eq:lalg-hat}

::: proposition prop:lalg-so3-cross (so_3 is the cross product)
The map $\mathbf{v} \mapsto \hat{\mathbf{v}}$ is a linear bijection $\mathbb{R}^3 \to \mathfrak{so}_3$. For all $\mathbf{v}, \mathbf{w} \in \mathbb{R}^3$,
$$ \hat{\mathbf{v}} \mathbf{w} = \mathbf{v} \times \mathbf{w} \qquad \text{and} \qquad \widehat{\mathbf{v} \times \mathbf{w}} = [\hat{\mathbf{v}}, \hat{\mathbf{w}}] . $$
So $\mathbb{R}^3$ with the cross product is isomorphic to the real Lie algebra $\mathfrak{so}_3$.
:::

::: proof
The map is linear, and it is a bijection since $L_1$, $L_2$, $L_3$ form a basis. The entries of $\hat{\mathbf{v}} \mathbf{w}$ are $v_2 w_3 - v_3 w_2$, $v_3 w_1 - v_1 w_3$ and $v_1 w_2 - v_2 w_1$, the entries of $\mathbf{v} \times \mathbf{w}$ in @def:cross-product.

Both sides of the last rule are bilinear and alternating, so it is enough to check it on the pairs $(\mathbf{e}_1, \mathbf{e}_2)$, $(\mathbf{e}_2, \mathbf{e}_3)$, $(\mathbf{e}_3, \mathbf{e}_1)$. Since $\hat{\mathbf{e}}_i = L_i$, Section 1.1 and @eq:lalg-cross-basis give $\widehat{\mathbf{e}_1 \times \mathbf{e}_2} = L_3 = [L_1, L_2]$, and the other two in the same way.
:::

Exercise @exr:lalg-so3-cross gives a second proof of the bracket rule. The isomorphism explains the opening figure: $e^{t\hat{\mathbf{v}}}$ turns space about the axis $\mathbf{v}$, and the bracket of two small rotations is the small rotation about the cross product of their axes.

::: check chk:lalg-classical
1. Write down a basis of $\mathfrak{so}_4$ and check its dimension against @prop:lalg-classical-dimensions.
2. Compute $[E_{13}, E_{32}]$ and $[E_{13}, E_{31}]$ in $\mathfrak{gl}_3$ with @eq:lalg-matrix-units.
3. Find $\hat{\mathbf{v}}$ for $\mathbf{v} = (1, 2, 3)$, and check $\hat{\mathbf{v}} \mathbf{v} = \mathbf{0}$.
:::
