---
title: Solutions
---

## Check yourself

::: answer chk:matrices-as-maps
1. $A = \begin{bmatrix} 2 & 3 & 4 \\ 3 & 4 & 5 \end{bmatrix}$, and $A(1, 0, -1) = (2 - 4, 3 - 5) = (-2, -2)$.
2. The images of $\mathbf{e}_1$ and $\mathbf{e}_2$ are the columns: $\begin{bmatrix} 1 & 0 \\ 2 & -1 \end{bmatrix}$.
3. $\begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}$, and $(3, 4)$ goes to $(3, -4)$.
:::

::: answer chk:product
1. $AB = \begin{bmatrix} 4 & 1 \\ 2 & 2 \end{bmatrix}$ and $BA = \begin{bmatrix} 3 & 3 \\ 1 & 3 \end{bmatrix}$. They are different.
2. $AB$ is defined and is $2 \times 4$. $BA$ is not defined, because $B$ has 4 columns and $A$ has 2 rows.
3. Entry $(1, 1)$ of $R_\alpha R_\beta$ is $\cos\alpha\cos\beta - \sin\alpha\sin\beta = \cos(\alpha + \beta)$, and entry $(2, 1)$ is $\sin\alpha\cos\beta + \cos\alpha\sin\beta = \sin(\alpha + \beta)$. The second column follows in the same way. The product turns by $\beta$ and then by $\alpha$.
:::

::: answer chk:inverses
1. $ad - bc = 8 - 7 = 1$, so the inverse is $\begin{bmatrix} 2 & -7 \\ -1 & 4 \end{bmatrix}$. The product with $A$ is $\begin{bmatrix} 8 - 7 & -14 + 14 \\ 2 - 2 & -7 + 8 \end{bmatrix} = I$.
2. When $4 - t^2 = 0$, that is, $t = 2$ or $t = -2$.
3. $A^{-1} = A$, since $AA = I$. The swap $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ is an example: two swaps give back the start.
:::

::: answer chk:elementary-matrices
1. $E_{31}(4) = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 4 & 0 & 1 \end{bmatrix}$, and its inverse is $E_{31}(-4)$, with $-4$ in the same place.
2. $P_{12}A = \begin{bmatrix} 3 & 4 \\ 1 & 2 \end{bmatrix}$ swaps the rows. $AP_{12} = \begin{bmatrix} 2 & 1 \\ 4 & 3 \end{bmatrix}$ swaps the columns.
3. $\begin{bmatrix} 1 & 0 \\ 3 & 2 \end{bmatrix} = E_{21}(3)\,D_2(2) = \begin{bmatrix} 1 & 0 \\ 3 & 1 \end{bmatrix} \begin{bmatrix} 1 & 0 \\ 0 & 2 \end{bmatrix}$. Other products are also correct.
:::

::: answer chk:transpose
1. $\begin{bmatrix} 1 & 3 \\ 0 & -1 \\ 2 & 4 \end{bmatrix}$.
2. $(A + A^{\mathsf T})^{\mathsf T} = A^{\mathsf T} + (A^{\mathsf T})^{\mathsf T} = A^{\mathsf T} + A$.
3. $\mathbf{u}\mathbf{u}^{\mathsf T} = \begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$, and $\mathbf{u}^{\mathsf T}\mathbf{u} = 1 + 4 = 5$.
:::

::: answer chk:blocks
1. The blocks are $\begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$ and $\begin{bmatrix} 5 \end{bmatrix}$. Invert each block: the inverse is $\begin{bmatrix} -2 & 1 & 0 \\ \tfrac32 & -\tfrac12 & 0 \\ 0 & 0 & \tfrac15 \end{bmatrix}$.
2. The rows of $B$ must be cut in the same way, $4 = 1 + 3$.
3. $\begin{bmatrix} I & B \\ 0 & I \end{bmatrix}^2 = \begin{bmatrix} I & B + B \\ 0 & I \end{bmatrix} = \begin{bmatrix} I & 2B \\ 0 & I \end{bmatrix}$.
:::

::: answer chk:lu
1. The multiplier is $l_{21} = 2$, so $L = \begin{bmatrix} 1 & 0 \\ 2 & 1 \end{bmatrix}$ and $U = \begin{bmatrix} 2 & 3 \\ 0 & 1 \end{bmatrix}$.
2. $L\mathbf{c} = (1, 3)$ gives $\mathbf{c} = (1, 1)$. Then $U\mathbf{x} = (1, 1)$ gives $x_2 = 1$ and $x_1 = (1 - 3)/2 = -1$.
3. $P = \begin{bmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{bmatrix}$. The columns of $P$ are $\mathbf{e}_2$, $\mathbf{e}_3$, $\mathbf{e}_1$. Entry $(i, j)$ of $P^{\mathsf T}P$ is the dot product of columns $i$ and $j$, which is 1 for $i = j$ and 0 for $i \neq j$.
:::

::: answer chk:walks
1. $A = \begin{bmatrix} 0 & 1 & 0 \\ 1 & 0 & 1 \\ 0 & 1 & 0 \end{bmatrix}$ and $A^2 = \begin{bmatrix} 1 & 0 & 1 \\ 0 & 2 & 0 \\ 1 & 0 & 1 \end{bmatrix}$. $(A^2)_{13} = 1$ counts the one walk $1, 2, 3$ of length 2.
2. $1, 2, 1, 2$; $1, 3, 1, 2$; $1, 4, 1, 2$; $1, 2, 3, 2$; $1, 4, 3, 2$.
3. $A^{\mathsf T} = A$, so $(A^k)^{\mathsf T} = (A^{\mathsf T})^k = A^k$ by @prop:transpose-product. In words: a walk from $i$ to $j$ read backwards is a walk from $j$ to $i$.
:::

## Exercises

::: solution exr:products-small
1. $AB = \begin{bmatrix} 7 & 1 \\ -2 & 0 \end{bmatrix}$, $BA = \begin{bmatrix} 3 & 5 \\ 2 & 4 \end{bmatrix}$ and $A^2 = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} = I$. So $AB \neq BA$, and $A$ is its own inverse.
2. $AC$ is defined, because $A$ has 2 columns and $C$ has 2 rows. It is $2 \times 3$: $AC = \begin{bmatrix} -1 & 2 & 2 \\ 1 & -1 & 0 \end{bmatrix}$. $CA$ is not defined, because $C$ has 3 columns and $A$ has 2 rows.
3. $A(2, -1) = 2(1, 0) - (2, -1) = (0, 1)$.
:::

::: solution exr:inverses-small
1. $ad - bc = 6 - 5 = 1$, so by @eq:inverse-two the inverse is $\begin{bmatrix} 2 & -1 \\ -5 & 3 \end{bmatrix}$. Check: $\begin{bmatrix} 3 & 1 \\ 5 & 2 \end{bmatrix} \begin{bmatrix} 2 & -1 \\ -5 & 3 \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}$.
2. $ad - bc = 4 - 4 = 0$, so there is no inverse. The second column is twice the first, so $A(2, -1) = \mathbf{0}$, and no matrix can bring $\mathbf{0}$ back to $(2, -1)$.
3. Gauss-Jordan on $[\,A \;\, I\,]$: $R_1 \to R_1 - 2R_2$ and $R_3 \to \tfrac13 R_3$. The inverse is $\begin{bmatrix} 1 & -2 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & \tfrac13 \end{bmatrix}$.
4. $R_1 \to R_1 - R_2$ and $R_2 \to R_2 - R_3$ give $I$ on the left. The inverse is $\begin{bmatrix} 1 & -1 & 0 \\ 0 & 1 & -1 \\ 0 & 0 & 1 \end{bmatrix}$. Row 1 of $A$ times the columns of this matrix gives $1$, $-1 + 1 = 0$ and $-1 + 1 = 0$, and so on for the other rows.
:::

::: solution exr:lu-three
1. Column 1: $l_{21} = 2$ and $l_{31} = 4$ give the rows $(0, 1, 1)$ and $(0, 3, 5)$. Column 2: $l_{32} = 3$ gives $(0, 0, 2)$. So
$$ L = \begin{bmatrix} 1 & 0 & 0 \\ 2 & 1 & 0 \\ 4 & 3 & 1 \end{bmatrix}, \qquad U = \begin{bmatrix} 2 & 1 & 1 \\ 0 & 1 & 1 \\ 0 & 0 & 2 \end{bmatrix} . $$
2. $L\mathbf{c} = (4, 10, 24)$: $c_1 = 4$, $c_2 = 10 - 8 = 2$, $c_3 = 24 - 16 - 6 = 2$. $U\mathbf{x} = (4, 2, 2)$: $x_3 = 1$, $x_2 = 2 - 1 = 1$, $x_1 = (4 - 1 - 1)/2 = 1$. So $\mathbf{x} = (1, 1, 1)$, and $A(1, 1, 1) = (4, 10, 24)$ checks it.
3. Suppose $\begin{bmatrix} 0 & 1 \\ 1 & 1 \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ l & 1 \end{bmatrix} \begin{bmatrix} a & b \\ 0 & d \end{bmatrix} = \begin{bmatrix} a & b \\ la & lb + d \end{bmatrix}$. Entry $(1, 1)$ gives $a = 0$, and then entry $(2, 1)$ gives $1 = la = 0$, which is false. With $P = P_{12}$, $PA = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ is already upper triangular, so $L = I$ and $U = PA$.
:::

::: solution exr:transpose-practice
1. $AB = \begin{bmatrix} 5 & 2 & -1 \\ 11 & 4 & -3 \\ 17 & 6 & -5 \end{bmatrix}$, so $(AB)^{\mathsf T} = \begin{bmatrix} 5 & 11 & 17 \\ 2 & 4 & 6 \\ -1 & -3 & -5 \end{bmatrix}$. With $B^{\mathsf T} = \begin{bmatrix} 1 & 2 \\ 0 & 1 \\ -1 & 0 \end{bmatrix}$ and $A^{\mathsf T} = \begin{bmatrix} 1 & 3 & 5 \\ 2 & 4 & 6 \end{bmatrix}$, the product $B^{\mathsf T}A^{\mathsf T}$ gives the same matrix.
2. $A^{\mathsf T}A = \begin{bmatrix} 1 + 9 + 25 & 2 + 12 + 30 \\ 2 + 12 + 30 & 4 + 16 + 36 \end{bmatrix} = \begin{bmatrix} 35 & 44 \\ 44 & 56 \end{bmatrix}$. Each entry is a dot product of two columns of $A$, and the dot product does not depend on the order.
3. $\begin{bmatrix} 1 & 0 \\ 0 & 2 \end{bmatrix} \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix} = \begin{bmatrix} 0 & 1 \\ 2 & 0 \end{bmatrix}$. It is not symmetric (@pit:symmetric-product).
:::

::: solution exr:powers
1. $A^2 = \begin{bmatrix} 1 & 2 \\ 0 & 1 \end{bmatrix}$ and $A^3 = \begin{bmatrix} 1 & 3 \\ 0 & 1 \end{bmatrix}$. The guess is $A^n = \begin{bmatrix} 1 & n \\ 0 & 1 \end{bmatrix}$. It holds for $n = 1$. If it holds for $n$, then $A^{n+1} = A^nA = \begin{bmatrix} 1 & 1 + n \\ 0 & 1 \end{bmatrix}$. Each power is a shear, and the shears add.
2. $D^n = \begin{bmatrix} 2^n & 0 \\ 0 & (-1)^n \end{bmatrix}$. For a diagonal matrix, each diagonal entry goes to its power.
3. $R^2 = \begin{bmatrix} -1 & 0 \\ 0 & -1 \end{bmatrix} = -I$, the turn by $180^\circ$, which sends each point $\mathbf{x}$ to $-\mathbf{x}$. $R^4 = (-I)^2 = I$: four quarter turns bring each point back.
4. $N = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$. It sends $\mathbf{e}_2$ to $\mathbf{e}_1$ and $\mathbf{e}_1$ to $\mathbf{0}$, so two steps send every vector to $\mathbf{0}$.
:::

::: solution exr:geometric-maps
1. $\mathbf{e}_1 \mapsto -\mathbf{e}_1$ and $\mathbf{e}_2 \mapsto \mathbf{e}_2$, so the matrix is $\begin{bmatrix} -1 & 0 \\ 0 & 1 \end{bmatrix}$.
2. $\mathbf{e}_1 \mapsto \tfrac{1}{\sqrt2}(1, 1)$ and $\mathbf{e}_2 \mapsto \tfrac{1}{\sqrt2}(-1, 1)$, so the matrix is $\tfrac{1}{\sqrt2} \begin{bmatrix} 1 & -1 \\ 1 & 1 \end{bmatrix}$. This is $R_\theta$ with $\theta = 45^\circ$.
3. The nearest point of the line to $\mathbf{e}_1$ is $(\tfrac12, \tfrac12)$, and the same for $\mathbf{e}_2$. So $P = \begin{bmatrix} \tfrac12 & \tfrac12 \\ \tfrac12 & \tfrac12 \end{bmatrix}$.
4. The reflection in $y = x$ is $P_{12} = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$, and it acts first, so it stands on the right: $R_{90}P_{12} = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix} \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix} = \begin{bmatrix} -1 & 0 \\ 0 & 1 \end{bmatrix}$. This is the reflection in the $y$ axis of part 1. On a point: $(x, y) \mapsto (y, x) \mapsto (-x, y)$.
5. Each entry of $P^2$ is $\tfrac14 + \tfrac14 = \tfrac12$, so $P^2 = P$. The first projection puts each point on the line, and a point on the line is its own nearest point, so the second projection does not move it.
:::

::: solution exr:commuting
1. Write $A = I + N$ with $N = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$. Then $AB = BA$ exactly when $NB = BN$. For $B = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$, $NB = \begin{bmatrix} c & d \\ 0 & 0 \end{bmatrix}$ and $BN = \begin{bmatrix} 0 & a \\ 0 & c \end{bmatrix}$. So $c = 0$ and $d = a$: the answer is all matrices $\begin{bmatrix} a & b \\ 0 & a \end{bmatrix}$.
2. $DB = \begin{bmatrix} a & b \\ 2c & 2d \end{bmatrix}$ and $BD = \begin{bmatrix} a & 2b \\ c & 2d \end{bmatrix}$. So $b = 2b$ and $2c = c$, which give $b = c = 0$: the answer is all diagonal matrices.
3. A matrix $B$ that commutes with every matrix commutes with $A$ and with $D$. By part 2 it is diagonal, so $b = 0$, and by part 1, $d = a$. So $B = aI$. Conversely, $(cI)M = cM = M(cI)$ for every $M$.
:::

::: solution exr:block-triangular-inverse
1. By @prop:block-product,
$$ \begin{bmatrix} A & B \\ 0 & D \end{bmatrix} \begin{bmatrix} A^{-1} & -A^{-1}BD^{-1} \\ 0 & D^{-1} \end{bmatrix} = \begin{bmatrix} AA^{-1} & -AA^{-1}BD^{-1} + BD^{-1} \\ 0 & DD^{-1} \end{bmatrix} = \begin{bmatrix} I & 0 \\ 0 & I \end{bmatrix} . $$
In the other order, the corner block is $A^{-1}B - A^{-1}BD^{-1}D = 0$, and the diagonal blocks are $I$.
2. Cut $M$ into $2 \times 2$ blocks: $A = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$, $B = \begin{bmatrix} 1 & 0 \\ 2 & 1 \end{bmatrix}$ and $D = I$. Then $A^{-1} = \begin{bmatrix} 1 & -1 \\ 0 & 1 \end{bmatrix}$ and $-A^{-1}B = -\begin{bmatrix} -1 & -1 \\ 2 & 1 \end{bmatrix}$, so
$$ M^{-1} = \begin{bmatrix} 1 & -1 & 1 & 1 \\ 0 & 1 & -2 & -1 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix} . $$
3. $\begin{bmatrix} A & 0 \\ C & D \end{bmatrix}^{-1} = \begin{bmatrix} A^{-1} & 0 \\ -D^{-1}CA^{-1} & D^{-1} \end{bmatrix}$. To find it, look for an inverse of the form $\begin{bmatrix} A^{-1} & 0 \\ X & D^{-1} \end{bmatrix}$. The product has the corner block $CA^{-1} + DX$, which is $0$ for $X = -D^{-1}CA^{-1}$. In the other order, the corner block is $XA + D^{-1}C = 0$. You can also take the transpose of part 1.
:::

::: solution exr:counting-walks
1. The adjacency matrix is $A = \begin{bmatrix} 0 & 1 & 0 & 0 \\ 1 & 0 & 1 & 0 \\ 0 & 1 & 0 & 1 \\ 0 & 0 & 1 & 0 \end{bmatrix}$. Its square is $A^2 = \begin{bmatrix} 1 & 0 & 1 & 0 \\ 0 & 2 & 0 & 1 \\ 1 & 0 & 2 & 0 \\ 0 & 1 & 0 & 1 \end{bmatrix}$. Its cube is $A^3 = \begin{bmatrix} 0 & 2 & 0 & 1 \\ 2 & 0 & 3 & 0 \\ 0 & 3 & 0 & 2 \\ 1 & 0 & 2 & 0 \end{bmatrix}$.
2. The walks are $1, 2, 1, 2$ and $1, 2, 3, 2$. That is two walks, and $(A^3)_{12} = 2$.
3. $(A^2)_{ii} = \sum_k a_{ik}a_{ki} = \sum_k a_{ik}^2 = \sum_k a_{ik}$, because $a_{ki} = a_{ik}$ and each entry is 0 or 1. The last sum counts the neighbours of $i$. In words: a walk of length 2 from $i$ back to $i$ goes to a neighbour and returns.
4. Each edge joins an odd vertex to an even vertex. So each step of a walk changes the parity of the vertex, and a walk of length $k$ from $i$ ends at a vertex $j$ with $j - i - k$ even. When $k + i + j$ is odd, $j - i - k$ is odd too, so there is no walk and the entry is 0. The chess board pattern of $A^2$ and $A^3$ shows this.
:::

::: solution exr:translation-trick
1. $T(a, b)(x, y, 1) = (x + a \cdot 1, y + b \cdot 1, 1) = (x + a, y + b, 1)$.
2. The product of the two matrices has the third column $(a + c, b + d, 1)$ and the first two columns $\mathbf{e}_1$, $\mathbf{e}_2$, so it is $T(a + c, b + d)$. Moving by $(a, b)$ and then by $(c, d)$ moves by the sum. So $T(a, b)T(-a, -b) = T(0, 0) = I$, and the inverse of $T(a, b)$ is $T(-a, -b)$.
3. By @prop:block-product, $\hat M \begin{bmatrix} \mathbf{x} \\ 1 \end{bmatrix} = \begin{bmatrix} M\mathbf{x} + \mathbf{0} \\ \mathbf{0}^{\mathsf T}\mathbf{x} + 1 \end{bmatrix} = \begin{bmatrix} M\mathbf{x} \\ 1 \end{bmatrix}$.
4. The first move acts first, so it stands on the right: the matrix is $T(1, 0)\,\hat R_{90}\,T(-1, 0)$. Then
$$ \hat R_{90}\,T(-1, 0) = \begin{bmatrix} 0 & -1 & 0 \\ 1 & 0 & -1 \\ 0 & 0 & 1 \end{bmatrix}, \qquad T(1, 0)\,\hat R_{90}\,T(-1, 0) = \begin{bmatrix} 0 & -1 & 1 \\ 1 & 0 & -1 \\ 0 & 0 & 1 \end{bmatrix} . $$
It sends $(1, 0, 1)$ to $(0 + 0 + 1, 1 + 0 - 1, 1) = (1, 0, 1)$, so it keeps $(1, 0)$ in place. It sends the origin to $(1, -1)$, which is the origin turned by $90^\circ$ about $(1, 0)$.
:::

::: solution exr:symmetric-split
1. $S^{\mathsf T} = \tfrac12 (A^{\mathsf T} + A) = S$ and $K^{\mathsf T} = \tfrac12 (A^{\mathsf T} - A) = -K$. The sum is $S + K = \tfrac12 A + \tfrac12 A = A$.
2. From $S + K = S' + K'$ we get $X = S - S' = K' - K$. This $X$ is symmetric, as a difference of symmetric matrices, and skew-symmetric, as a difference of skew-symmetric matrices. So $X = X^{\mathsf T} = -X$, which gives $X = 0$. So $S' = S$ and $K' = K$.
3. $\begin{bmatrix} 1 & 2 \\ 4 & 3 \end{bmatrix} = \begin{bmatrix} 1 & 3 \\ 3 & 3 \end{bmatrix} + \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$.
4. The number $\mathbf{x}^{\mathsf T}K\mathbf{x}$ is a $1 \times 1$ matrix, so it is equal to its transpose $\mathbf{x}^{\mathsf T}K^{\mathsf T}\mathbf{x} = -\mathbf{x}^{\mathsf T}K\mathbf{x}$. So it is 0. Then $\mathbf{x}^{\mathsf T}A\mathbf{x} = \mathbf{x}^{\mathsf T}S\mathbf{x} + \mathbf{x}^{\mathsf T}K\mathbf{x} = \mathbf{x}^{\mathsf T}S\mathbf{x}$.
:::

::: hint exr:one-sided-inverse-proof
1. Multiply $B\mathbf{x} = \mathbf{0}$ on the left by $A$: $\mathbf{x} = AB\mathbf{x} = A\mathbf{0} = \mathbf{0}$.
2. The homogeneous system with the matrix $[\,B \;\, \mathbf{y}\,]$ has $n + 1$ unknowns and $n$ equations, so it has a nonzero solution $(\mathbf{w}, t)$, with $B\mathbf{w} + t\mathbf{y} = \mathbf{0}$. If $t = 0$, then $B\mathbf{w} = \mathbf{0}$ with $\mathbf{w} \neq \mathbf{0}$, against part 1. So $t \neq 0$, and $\mathbf{z} = -\mathbf{w}/t$ works.
3. $BA\mathbf{y} = BAB\mathbf{z} = B(AB)\mathbf{z} = B\mathbf{z} = \mathbf{y}$. Take $\mathbf{y} = \mathbf{e}_j$ to see that column $j$ of $BA$ is $\mathbf{e}_j$. The Lean statement is in the library `Exercises` of math3-lean.
:::

::: hint exr:nilpotent
1. Multiply out. The sum telescopes to $I - N^k = I$. The product in the other order is the same sum, or use @thm:one-sided-inverse.
2. $N^2 = \begin{bmatrix} 0 & 0 & 3 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{bmatrix}$ and $N^3 = 0$, so $(I - N)^{-1} = I + N + N^2 = \begin{bmatrix} 1 & 1 & 5 \\ 0 & 1 & 3 \\ 0 & 0 & 1 \end{bmatrix}$. Check it by one product.
3. Show by induction on $k$ that $(N^k)_{ij} = 0$ when $j - i < k$. The step uses @eq:product-entry: in $(N^kN)_{ij} = \sum_l (N^k)_{il}\,n_{lj}$, a nonzero term needs $l - i \geq k$ and $j - l \geq 1$.
4. If $N$ is invertible, then $N^k$ is invertible by @prop:inverse-product. But $N^k = 0$, and $0\mathbf{x} = \mathbf{0}$ for every $\mathbf{x}$.
:::

::: hint exr:second-difference-lu
1. Show that before step $k$, row $k$ is $(0, \dots, 0, p_k, -1, 0, \dots)$ with the pivot $p_k$ in column $k$, and that rows $k + 1$ to $n$ are still the rows of $K_n$. Step $k$ changes only row $k + 1$, with the multiplier $-1/p_k$, and the new pivot is $p_{k+1} = 2 - 1/p_k$. With $p_1 = 2$ and $p_k = \tfrac{k+1}{k}$, this gives $p_{k+1} = 2 - \tfrac{k}{k+1} = \tfrac{k+2}{k+1}$.
2. $U$ has the pivots on its diagonal and $-1$ above it. $L$ has the multipliers below its diagonal. The product $2 \cdot \tfrac32 \cdot \tfrac43 \cdots \tfrac{n+1}{n}$ telescopes to $n + 1$. Chapter 7 shows that this number is the determinant of $K_n$.
3. Row 2 of $K_3$ times the columns of $\begin{bmatrix} 3 & 2 & 1 \\ 2 & 4 & 2 \\ 1 & 2 & 3 \end{bmatrix}$ gives $-3 + 4 - 1 = 0$, $-2 + 8 - 2 = 4$ and $-1 + 4 - 3 = 0$. Do the same for rows 1 and 3.
:::

::: hint exr:triangular-products
1. In $(LM)_{ij} = \sum_k l_{ik}m_{kj}$, a nonzero term needs $k \leq i$ and $j \leq k$, so $j \leq i$. For $i = j$ only $k = i$ is left, so the diagonal entries multiply.
2. Write a unit lower triangular matrix as $L = I - N$, where $N$ is lower triangular with zero diagonal. The transpose of part 3 of @exr:nilpotent gives $N^n = 0$, so $L^{-1} = I + N + \dots + N^{n-1}$. Each term is lower triangular by part 1.
3. Write $U = DV$, with $D$ the diagonal of $U$ and $V = D^{-1}U$ unit upper triangular. Then $U^{-1} = V^{-1}D^{-1}$, and the transpose of part 2 handles $V^{-1}$.
4. A matrix that is lower and upper triangular is diagonal, and unit means that its diagonal is 1. In @thm:lu, $L_1U_1 = L_2U_2$ gives $L_2^{-1}L_1 = U_2U_1^{-1}$. The left side is unit lower triangular and the right side is upper triangular, so both are $I$.
:::

::: hint exr:trace-ab
1. $\operatorname{tr}(AB) = \sum_{i=1}^m \sum_{j=1}^n a_{ij}b_{ji}$ and $\operatorname{tr}(BA) = \sum_{j=1}^n \sum_{i=1}^m b_{ji}a_{ij}$. The two double sums have the same terms.
2. By part 1, $\operatorname{tr}(AB - BA) = 0$, but $\operatorname{tr} I = n$.
3. Try $A = \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}$, $B = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ and $C = \begin{bmatrix} 0 & 0 \\ 1 & 0 \end{bmatrix}$. Then $ABC = A$ has trace 1, and $ACB = 0$ because $AC = 0$. A cyclic change, from $ABC$ to $BCA$, never changes the trace, by part 1 with the two factors $A$ and $BC$.
:::

::: hint exr:strassen
1. Expand each $M_k$ and collect terms. For example, $M_1 + M_4 - M_5 + M_7$ has twelve terms, and all cancel in pairs except $a_{11}b_{11} + a_{12}b_{21}$. Each product in the $M_k$ keeps an $a$ on the left and a $b$ on the right, so the proof also works for blocks.
2. With $k$ levels, each product of size $n$ becomes 7 products of size $n/2$, so $7^k$ products of size 1 remain. Use $7^k = 2^{k\log_2 7} = n^{\log_2 7}$.
3. The 18 additions are of blocks of size $n/2$, so $T(n) = 7T(n/2) + 18(n/2)^2$. Sum the geometric series: $T(2^k) \leq 7^k + 18 \cdot 4^{k-1} \sum_{i=0}^{k-1} (7/4)^i \leq 7 \cdot 7^k$.
4. Compare with @alg:matrix-product and with the blocked product of @sec:blocks. Typical values of $s$ are in the hundreds. The error of the fast method grows faster with $n$ than the error of @alg:matrix-product; [@golubvanloan2013, Section 1.3] discusses fast products.
:::

::: hint exr:band-lu-count
1. Use induction on the step $k$. Row $k$ has nonzero entries only in columns $k$ to $k + w$, and only rows $k + 1$ to $k + w$ have a nonzero entry in column $k$. So the step changes only the $w \times w$ block of $U$ in rows and columns $k + 1$ to $k + w$, which lies inside the band.
2. Each step makes $w$ multipliers, and each multiplier changes $w$ entries with one multiplication and one subtraction. That is about $2w^2$ operations per step and $2nw^2$ in all. For $w = 1$: the factorization takes 3 operations per row, the solve with $L$ takes 2, and the solve with $U$ takes 3.
3. Take $\begin{bmatrix} 1 & 1 & 0 \\ 2 & 1 & 1 \\ 0 & 1 & 1 \end{bmatrix}$. Partial pivoting swaps rows 1 and 2, and the new row 1, $(2, 1, 1)$, has a nonzero entry two places right of the diagonal. The pivot row of step $k$ comes from one of the rows $k$ to $k + w$ of $A$, so its nonzero entries reach at most column $k + 2w$. The changes of a row by earlier pivot rows keep this limit. [@golubvanloan2013, Section 4.3] gives the full argument.
:::
