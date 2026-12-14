---
title: Solutions
---

## Check yourself

::: answer chk:independence
1. They are dependent: $(1, 2, 3) - 2(2, 3, 4) + (3, 4, 5) = \mathbf{0}$.
2. The matrix with the columns $(1, t)$ and $(t, 4)$ reduces to the pivots $1$ and $4 - t^2$. So the vectors are independent exactly when $t^2 \neq 4$, that is, $t \neq 2$ and $t \neq -2$.
3. No. $x(x - 1) = x^2 - x$, so $x - x^2 + x(x - 1) = 0$ is a dependence.
:::

::: answer chk:exchange
1. No: $\mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3$ span $\mathbb{R}^3$, so an independent list has at most 3 vectors. No: $\mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3$ are independent, so a spanning list has at least 3 vectors.
2. Three vectors in the span of two vectors are dependent, since $3 > 2$.
3. Yes: in $\mathbf{u}_2 = 0\mathbf{u}_1 + \mathbf{e}_2 + \mathbf{e}_3$ the weight of $\mathbf{e}_3$ is 1, and $\mathbf{u}_1, \mathbf{e}_2, \mathbf{u}_2$ span $\mathbb{R}^3$. No: the weight of $\mathbf{u}_1$ is 0, and $\mathbf{u}_2, \mathbf{e}_2, \mathbf{e}_3$ span only the plane of $\mathbf{e}_2$ and $\mathbf{e}_3$.
:::

::: answer chk:bases
1. No: $(2, 4) = 2(1, 2)$, so the pair is dependent. No: three vectors of $\mathbb{R}^2$ are dependent.
2. The equation gives $x = 2y - z$, with the free variables $y$ and $z$. The special solutions $(2, 1, 0)$ and $(-1, 0, 1)$ are a basis.
3. No. Let $\mathbf{e}_k$ be the sequence with 1 at place $k$ and 0 at the other places. For each $n$ the sequences $\mathbf{e}_1, \dots, \mathbf{e}_{n+1}$ are independent, so by the exchange lemma no $n$ sequences span the space.
:::

::: answer chk:dimension
1. Six: the matrices $E_{ij}$ with $i \le j$ are a basis.
2. No. The space $\mathbb{R}^4$ has dimension 4, and fewer than 4 vectors do not span it.
3. $W$ holds $x^3 = (x^3 + x) - x$, so it holds the basis $1, x, x^2, x^3$, and $W = \mathcal{P}_3$.
:::

::: answer chk:coordinates
1. $(3, 3) = (2, 1) + (1, 2)$, so the coordinates are $(1, 1)$.
2. $x^2 = 1 - 2(1 + x) + (1 + x)^2$, so the coordinates are $(1, -2, 1)$.
3. $L_1 = -x(x - 2) = 2x - x^2$, so the coordinates are $(0, 2, -1)$.
:::

::: answer chk:four-subspaces
1. Row space 3 and null space $7 - 3 = 4$, both in $\mathbb{R}^7$. Column space 3 and left null space $5 - 3 = 2$, both in $\mathbb{R}^5$.
2. Here $R = \begin{bmatrix} 1 & 1 \\ 0 & 0 \end{bmatrix}$ and $r = 1$. Row space: $(1, 1)$. Null space: $(-1, 1)$. Column space: $(1, 1)$. Left null space: $(-1, 1)$.
3. No. The row space has dimension $r$ and the null space $3 - r$. Both are 1 only if $r = 1$ and $r = 2$.
:::

::: answer chk:dimension-of-sum
1. The sum has dimension between 3 and 5, so $\dim (U \cap W) = 6 - \dim (U + W)$ is 1, 2 or 3.
2. No: by @eq:intersection-bound the intersection has dimension at least $4 + 4 - 6 = 2$.
3. No: the sum would have dimension $2 + 3 - 0 = 5$, more than $\dim \mathbb{R}^4$.
:::

## Exercises

::: solution exr:independent-test
1. Independent. The matrix with these columns reduces to three pivots; its determinant, which Chapter 7 defines, is $-2$.
2. Dependent: $(1, 2, 3, 4) - 2(2, 3, 4, 5) + (3, 4, 5, 6) = \mathbf{0}$.
3. Independent. $a(1 + x) + b(1 - x) + cx^2 = 0$ gives $a + b = 0$, $a - b = 0$ and $c = 0$.
4. Dependent: the first matrix minus the second is the third.
:::

::: solution exr:bases-of-subspaces
1. $x = y - 2z$. Basis $(1, 1, 0)$, $(-2, 0, 1)$; dimension 2.
2. $x_1 = -x_2$ and $x_3 = x_4$. Basis $(-1, 1, 0, 0)$, $(0, 0, 1, 1)$; dimension 2.
3. The condition is $a_0 + a_1 + a_2 + a_3 = 0$ on the coefficients, one equation in four unknowns. Basis $x - 1$, $x^2 - 1$, $x^3 - 1$; dimension 3.
4. The matrix with the four vectors as columns has the pivot columns 1 and 3. Basis $(1, 2, 1)$, $(1, 0, 1)$; dimension 2.
:::

::: solution exr:dimension-count
1. False: more than 3 vectors of $\mathbb{R}^3$ are dependent, by @thm:exchange.
2. False: a spanning list of $\mathbb{R}^4$ has at least 4 vectors.
3. True, by part 2 of @cor:n-vectors-basis.
4. True, by @prop:subspace-dimension.
5. False: $(1, 0)$ and $(2, 0)$ are nonzero and dependent.
:::

::: solution exr:coordinates-r2
1. $(1, 0)$ has $(\tfrac12, \tfrac12)$, $(0, 1)$ has $(\tfrac12, -\tfrac12)$, and $(5, 1)$ has $(3, 2)$.
2. $(1, 0)$ has $(\tfrac23, -\tfrac13)$, $(0, 1)$ has $(-\tfrac13, \tfrac23)$, and $(5, 1)$ has $(3, -1)$.
3. $\mathbf{x} = 3(2, 1) - (1, 2) = (5, 1)$, which agrees with part 2.
:::

::: solution exr:four-small
$R = \begin{bmatrix} 1 & 2 & 3 \\ 0 & 0 & 0 \end{bmatrix}$ and $r = 1$. Row space: $(1, 2, 3)$, dimension 1. Null space: $(-2, 1, 0)$ and $(-3, 0, 1)$, dimension 2. Column space: $(1, 2)$, dimension 1. Left null space: $(-2, 1)$, dimension 1. The dot products $(-2, 1, 0) \cdot (1, 2, 3)$ and $(-3, 0, 1) \cdot (1, 2, 3)$ are 0. The columns of $A$ are $(1, 2)$, $(2, 4)$, $(3, 6)$, and each has the dot product 0 with $(-2, 1)$.
:::

::: solution exr:extend-small
The matrix with the columns $(1, 2, 0, 0)$, $(0, 1, 1, 0)$, $\mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3, \mathbf{e}_4$ has the pivot columns 1, 2, 3 and 6. So the basis is $(1, 2, 0, 0)$, $(0, 1, 1, 0)$, $\mathbf{e}_1$, $\mathbf{e}_4$.
:::

::: solution exr:matrices-conditions
1. $n(n + 1)/2$. For $n = 3$: $E_{11}$, $E_{22}$, $E_{33}$, $E_{12} + E_{21}$, $E_{13} + E_{31}$, $E_{23} + E_{32}$.
2. $n(n - 1)/2$, since the diagonal is 0. For $n = 3$: $E_{12} - E_{21}$, $E_{13} - E_{31}$, $E_{23} - E_{32}$.
3. $n(n + 1)/2$. For $n = 3$: the six $E_{ij}$ with $i \le j$.
4. $n^2 - 1$, one equation on $n^2$ entries. For $n = 3$: the six $E_{ij}$ with $i \neq j$, and $E_{11} - E_{22}$, $E_{22} - E_{33}$.
5. With $A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$, $AJ = JA$ gives $c = 0$ and $a = d$. So $A = aI + bE_{12}$, and the dimension is 2.
:::

::: solution exr:polynomials-conditions
$\mathcal{P}_4$ has dimension 5, and each independent linear condition lowers the dimension by 1.

1. Dimension 4: $x$, $x^2$, $x^3$, $x^4$.
2. The condition is $a_1 + a_3 = 0$. Dimension 4: $1$, $x^2$, $x^4$, $x^3 - x$.
3. Dimension 3: $1$, $x^2$, $x^4$.
4. Dimension 3: $x^2$, $x^3$, $x^4$.
5. The condition is $2a_0 + \tfrac23 a_2 + \tfrac25 a_4 = 0$. Dimension 4: $x$, $x^3$, $3x^2 - 1$, $5x^4 - 1$.
:::

::: solution exr:coordinates-lagrange
1. $L_{-1} = \tfrac12 x(x - 1)$, $L_0 = 1 - x^2$, $L_1 = \tfrac12 x(x + 1)$.
2. The coordinates are the values at $-1$, $0$, $1$: $[1]_{\mathcal{L}} = (1, 1, 1)$, $[x]_{\mathcal{L}} = (-1, 0, 1)$, $[x^2]_{\mathcal{L}} = (1, 0, 1)$.
3. $M = \begin{bmatrix} 0 & 1 & 0 \\ -\tfrac12 & 0 & \tfrac12 \\ \tfrac12 & -1 & \tfrac12 \end{bmatrix}$ and $V = \begin{bmatrix} 1 & -1 & 1 \\ 1 & 0 & 0 \\ 1 & 1 & 1 \end{bmatrix}$, and the product is $I$. The reason: $M$ turns Lagrange coordinates into monomial coordinates, and $V$ does the reverse, so $MV$ turns monomial coordinates into themselves.
:::

::: solution exr:four-subspaces-3x4
1. $[\,A \mid I\,]$ reduces to $\left[\begin{array}{cccc|ccc} 1 & 0 & -2 & 1 & 0 & -3 & 1 \\ 0 & 1 & 1 & 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 0 & 1 & 1 & -1 \end{array}\right]$, and the rank is 2.
2. Row space: $(1, 0, -2, 1)$, $(0, 1, 1, 0)$. Null space: $(2, -1, 1, 0)$, $(-1, 0, 0, 1)$. Column space: $(1, 0, 1)$, $(2, 1, 3)$. Left null space: $(1, 1, -1)$. The dimensions are $2 = r$, $2 = n - r$, $2 = r$ and $1 = m - r$.
3. $b_1 + b_2 - b_3 = 0$, that is, $\mathbf{b}$ is orthogonal to the basis $(1, 1, -1)$ of $N(A^{\mathsf T})$. Row 3 of $A$ is row 1 plus row 2.
:::

::: solution exr:sum-dimension-r4
The four vectors as columns have rank 3, and the null space is spanned by $(-1, -1, 1, 0)$: $(1, 1, 0, 0) + (0, 1, 1, 0) = (1, 2, 1, 0)$. So $\dim (U + W) = 3$, and $U \cap W$ has the basis $(1, 2, 1, 0)$. Check: $3 + 1 = 2 + 2$.
:::

::: solution exr:independent-functions
1. Independent. With $t = e^x$, $ae^x + be^{2x} + ce^{3x} = at + bt^2 + ct^3$ is 0 for all $t > 0$. A polynomial with infinitely many roots is 0, so $a = b = c = 0$.
2. Independent. If $a + bx + c\lvert x \rvert = 0$ for all $x$, then $x = 0$ gives $a = 0$, and $x = \pm 1$ give $b + c = 0$ and $-b + c = 0$.
3. Dependent. $\sin(x + k) = \cos k \sin x + \sin k \cos x$, so the three functions lie in the span of $\sin x$ and $\cos x$, and three vectors in the span of two are dependent.
4. Dependent: $\cos 2x = 2\cos^2 x - 1$.
:::

::: solution exr:three-lines
Let $U$, $W$, $X$ be three different lines through $\mathbf{0}$ in $\mathbb{R}^2$. Each two meet only at $\mathbf{0}$, and $U + W + X = \mathbb{R}^2$. The left side of the formula is $\dim \mathbb{R}^2 = 2$. The right side is $1 + 1 + 1 - 0 - 0 - 0 + 0 = 3$.
:::

::: hint exr:dimension-of-sum-proof
For part 2: $[\,A \ B\,](\mathbf{x}, \mathbf{z}) = \mathbf{0}$ says $A\mathbf{x} = -B\mathbf{z}$, a vector of both $U$ and $W$. If two vectors of the null space give the same $A\mathbf{x}$, then the difference has $A\mathbf{x} = \mathbf{0}$, so $\mathbf{x} = \mathbf{0}$ because the columns of $A$ are independent, and then $B\mathbf{z} = \mathbf{0}$ gives $\mathbf{z} = \mathbf{0}$. For part 3 use @prop:coordinates-linear in the same way. The Lean library proves the theorem from Mathlib's `Submodule.finrank_sup_add_finrank_inf_eq`.
:::

::: hint exr:rank-of-sum
$(A + B)\mathbf{x} = A\mathbf{x} + B\mathbf{x}$. Then use @prop:subspace-dimension and @thm:dimension-of-sum: $\dim (C(A) + C(B)) \le \dim C(A) + \dim C(B)$. For part 3 try $A = E_{11}$, $B = E_{22}$, and $B = -A$.
:::

::: hint exr:sines-independent
For whole numbers $j, k \ge 1$, $\int_0^{\pi} \sin jx \sin kx \, dx$ is 0 when $j \neq k$ and $\pi/2$ when $j = k$. Multiply a dependence $\sum c_j \sin jx = 0$ by $\sin kx$ and integrate.
:::

::: hint exr:hyperplanes
For part 1, a nonzero row has rank 1. For the converse, put a basis of the hyperplane as the rows of an $(n - 1) \times n$ matrix and take a nonzero $\mathbf{a}$ in its null space. For part 2 use @eq:intersection-bound and induction: a subspace $X$ meets a hyperplane in dimension at least $\dim X - 1$.
:::

::: hint exr:oddtown
Over $\mathbb{F}_2$, $\mathbf{v}_i \cdot \mathbf{v}_i$ is the size of club $i$ and $\mathbf{v}_i \cdot \mathbf{v}_j$ is the size of the common part, both taken in $\mathbb{F}_2$. So $\mathbf{v}_i \cdot \mathbf{v}_i = 1$ and $\mathbf{v}_i \cdot \mathbf{v}_j = 0$ for $i \neq j$. Take the dot product of a dependence with $\mathbf{v}_j$. The $n$ clubs of one person each reach the bound. For clubs of even size, pair the people and take all unions of pairs.
:::

::: hint exr:equal-sum-squares
The conditions are 8 equations in 10 unknowns, of rank 7, so $\dim \mathcal{M} = 3$. A basis: the matrix of all 1s, $\begin{bmatrix} 1 & -1 & 0 \\ -1 & 0 & 1 \\ 0 & 1 & -1 \end{bmatrix}$ and $\begin{bmatrix} 0 & 1 & -1 \\ -1 & 0 & 1 \\ 1 & -1 & 0 \end{bmatrix}$. For part 4, add the middle row, the middle column and the two diagonals. The squares with equal row and column sums form a space of dimension 5.
:::
