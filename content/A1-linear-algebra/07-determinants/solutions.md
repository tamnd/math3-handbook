---
title: Solutions
---

## Check yourself

::: answer chk:volume
1. $2 \cdot 3 - 5 \cdot 1 = 1$ for $(2, 5)$, $(1, 3)$, and $1 \cdot 5 - 3 \cdot 2 = -1$ in the other order.
2. With $\mathbf{u} = (a, b)$, $D(\mathbf{u}, 3\mathbf{u}) = a \cdot 3b - b \cdot 3a = 0$. The parallelogram is flat: it is a segment on the line of $\mathbf{u}$.
3. $(0, 2, 0) \times (1, 1, 3) = (6, 0, -2)$, and the triple product is $(1, 0, 0) \cdot (6, 0, -2) = 6$. The volume is 6.
:::

::: answer chk:three-rules
1. The rows are $3\mathbf{e}_2$ and $2\mathbf{e}_1$. By rule 1, the determinant is $6\, D(\mathbf{e}_2, \mathbf{e}_1)$, and $D(\mathbf{e}_2, \mathbf{e}_1) = -D(\mathbf{e}_1, \mathbf{e}_2) = -1$. So it is $-6$, which agrees with $ad - bc = 0 - 6$.
2. $\det(2A) = 2^3 \cdot 5 = 40$, $\det(-A) = (-1)^3 \cdot 5 = -5$, and the exchange gives $-5$.
3. Subtract row 1 and row 2 from row 3. This does not change the determinant, and it makes row 3 zero. So $\det A = 0$.
:::

::: answer chk:det-elimination
1. $R_2 \to R_2 - 2R_1$ and $R_3 \to R_3 - R_1$ give $(0, 1, 1)$ and $(0, 2, 6)$, and $R_3 \to R_3 - 2R_2$ gives $(0, 0, 4)$. The determinant is $1 \cdot 1 \cdot 4 = 4$.
2. $(-1)^2 \cdot 3 \cdot (-1) \cdot 2 = -6$.
3. By @prop:triangular-det the determinant is the product of the diagonal entries, and one factor is 0. In the picture, the parallelepiped on the rows is flat.
:::

::: answer chk:permutations
1. The inversions are $2 > 1$, $4 > 1$ and $4 > 3$. There are three, so the sign is $-1$.
2. The permutation $3, 1, 2$, with the two inversions $3 > 1$ and $3 > 2$. The term is $+a_{13}a_{21}a_{32}$.
3. $1 \cdot 1 \cdot 1 + 0 \cdot 0 \cdot 0 + 2 \cdot 3 \cdot 2 - 1 \cdot 0 \cdot 2 - 0 \cdot 3 \cdot 1 - 2 \cdot 1 \cdot 0 = 13$.
:::

::: answer chk:cofactors
1. $M_{23} = \begin{vmatrix} 1 & 2 \\ 7 & 8 \end{vmatrix} = -6$, and $C_{23} = (-1)^5 (-6) = 6$.
2. Along row 1: $5 \cdot \begin{vmatrix} 2 & 3 \\ 0 & 1 \end{vmatrix} = 10$.
3. $C_{11} = d$ and $C_{12} = -c$, so $aC_{11} + bC_{12} = ad - bc$.
:::

::: answer chk:product-rule
1. $\det(AB) = -6$, $\det(A^{-1}B) = -\tfrac23$, $\det(A^{\mathsf T}B^2) = 3 \cdot 4 = 12$, and $\det(2A) = 2^4 \cdot 3 = 48$.
2. $\det(A^{\mathsf T}A) = \det A^{\mathsf T} \det A = (\det A)^2 \ge 0$.
3. No. It would give $(\det A)^2 = \det(-I) = (-1)^3 = -1$, which no real number satisfies.
:::

::: answer chk:cramer
1. $\det A = 1$, $\operatorname{adj} A = \begin{bmatrix} 1 & -3 \\ -1 & 4 \end{bmatrix}$, and $A^{-1} = \operatorname{adj} A$.
2. $\det A = -1 - 6 = -7$, $x = \begin{vmatrix} 4 & 2 \\ 5 & -1 \end{vmatrix} / (-7) = 2$ and $y = \begin{vmatrix} 1 & 4 \\ 3 & 5 \end{vmatrix} / (-7) = 1$.
3. $\det A \det(\operatorname{adj} A) = \det(2I) = 2^3$, so $\det(\operatorname{adj} A) = 4$.
:::

::: answer chk:volume-scaling
1. The area is $|-3| \cdot 2 = 6$. The sign is negative, so $A$ reverses the orientation.
2. The ellipse is the image of the unit disk under $\begin{bmatrix} 2 & 0 \\ 0 & 3 \end{bmatrix}$, so its area is $6\pi$.
3. The matrix with these rows is $P_{23}$, with determinant $-1$. The list is not right-handed.
:::

## Exercises

::: solution exr:det-two-by-two
1. $6 - 5 = 1$.
2. $36 - 36 = 0$.
3. $\cos^2 t + \sin^2 t = 1$.
4. $akb - bka = 0$.

The first and the third are invertible. The third matrix turns the plane by the angle $t$. A rotation keeps areas and the order of the sides, so the determinant is $+1$.
:::

::: solution exr:det-three-by-three
By @eq:det-three, $\det A = 1 + 0 + 0 - 8 - 6 - 0 = -13$. By elimination, $R_2 \to R_2 - 3R_1$ gives $(0, -5, 4)$, and $R_3 \to R_3 + \tfrac25 R_2$ gives $(0, 0, \tfrac{13}{5})$. The product of the pivots is $1 \cdot (-5) \cdot \tfrac{13}{5} = -13$.

By @eq:det-three, $\det B = 6 + 0 + 1 - 4 - 0 - 3 = 0$. By elimination, $R_2 \to R_2 - \tfrac12 R_1$ and $R_3 \to R_3 - \tfrac12 R_1$ give $(0, 3, \tfrac32)$ and $(0, 1, \tfrac12)$, and $R_3 \to R_3 - \tfrac13 R_2$ gives a zero row. Following the steps back, $\mathbf{r}_3 - \tfrac12\mathbf{r}_1 - \tfrac13(\mathbf{r}_2 - \tfrac12\mathbf{r}_1) = \mathbf{0}$, that is, $\mathbf{r}_1 + \mathbf{r}_2 - 3\mathbf{r}_3 = \mathbf{0}$. Check: $(2 + 1 - 3, 0 + 3 - 3, 1 + 2 - 3) = (0, 0, 0)$.
:::

::: solution exr:triangle-area
1. $\tfrac12 |4 \cdot 3 - 1 \cdot 1| = \tfrac{11}{2}$.
2. The sides from $(1, 2)$ are $(2, 3)$ and $(4, 6)$, and $2 \cdot 6 - 3 \cdot 4 = 0$. The area is 0: the three points lie on one line.
3. The parallelepiped on $(1, 0, 0)$, $(0, 2, 0)$, $(1, 1, 3)$ has volume 6 (@chk:volume), and the tetrahedron has one sixth of it: volume 1.
:::

::: solution exr:row-operations-effect
1. An exchange: $-4$.
2. Rule 1: $3 \cdot 4 = 12$.
3. An addition of a multiple of a row: $4$.
4. The factor 2 gives $2\det(\mathbf{r}_3, \mathbf{r}_1, \mathbf{r}_2)$. Two exchanges turn $\mathbf{r}_3, \mathbf{r}_1, \mathbf{r}_2$ into $\mathbf{r}_1, \mathbf{r}_2, \mathbf{r}_3$, so the sign does not change, and the answer is $8$.
:::

::: solution exr:det-from-pivots
1. Subtract row 1 from rows 2, 3 and 4, then row 2 from rows 3 and 4, then row 3 from row 4. The result is upper triangular with the pivots $1, 1, 1, 1$, and there was no exchange. The determinant is 1.
2. Exchange rows 1 and 2. Then $R_3 \to R_3 - 2R_1$ gives $(0, -1, -1)$, and $R_3 \to R_3 + R_2$ gives $(0, 0, 1)$. The pivots are $3, 1, 1$ with one exchange, so the determinant is $-3$.
:::

::: solution exr:singular-parameter
Expansion along row 1 gives $1 \cdot (1 - t^2) - t \cdot (t - 0) = 1 - 2t^2$. The matrix is singular exactly when $t = \tfrac{1}{\sqrt 2}$ or $t = -\tfrac{1}{\sqrt 2}$.
:::

::: solution exr:block-triangular
The product $\begin{bmatrix} I & 0 \\ 0 & D \end{bmatrix} \begin{bmatrix} A & B \\ 0 & I \end{bmatrix}$ is $\begin{bmatrix} A & B \\ 0 & D \end{bmatrix}$ by @prop:block-product. As a function of the rows of $D$, the determinant of $\begin{bmatrix} I & 0 \\ 0 & D \end{bmatrix}$ satisfies the three rules for size $q$. It is linear in each row of $D$, two equal rows of $D$ give two equal rows of the big matrix, and $D = I$ gives $I$. By @thm:det-unique it is $\det D$. In $\begin{bmatrix} A & B \\ 0 & I \end{bmatrix}$, subtract multiples of the last $q$ rows from the first $p$ rows to clear $B$. This does not change the determinant, and it leaves $\begin{bmatrix} A & 0 \\ 0 & I \end{bmatrix}$, whose determinant is $\det A$ by the same argument with the rows of $A$. The product rule gives $\det D \det A$.
:::

::: solution exr:tridiagonal
1. Row 1 of $K_n$ is $(2, -1, 0, \dots, 0)$, so $\det K_n = 2M_{11} + M_{12}$. Here $M_{11} = \det K_{n-1}$. The matrix of $M_{12}$ has the first column $(-1, 0, \dots, 0)$, and without its first row and column it is $K_{n-2}$. Expansion along that column gives $M_{12} = -\det K_{n-2}$. So $\det K_n = 2\det K_{n-1} - \det K_{n-2}$. If $\det K_{n-1} = n$ and $\det K_{n-2} = n - 1$, then $\det K_n = 2n - (n - 1) = n + 1$, and by induction $\det K_n = n + 1$ for each $n$.
2. In the same way, $\det F_n = 1 \cdot \det F_{n-1} - 1 \cdot M_{12}$, and $M_{12} = -\det F_{n-2}$. So $\det F_n = \det F_{n-1} + \det F_{n-2}$, with $\det F_1 = 1$ and $\det F_2 = 1 + 1 = 2$. The values are $1, 2, 3, 5, 8, 13, 21$: the Fibonacci numbers.
:::

::: solution exr:cramer-two
1. $\det A = 3 + 8 = 11$, $x = \begin{vmatrix} 1 & -2 \\ 6 & 1 \end{vmatrix} / 11 = \tfrac{13}{11}$ and $y = \begin{vmatrix} 3 & 1 \\ 4 & 6 \end{vmatrix} / 11 = \tfrac{14}{11}$. Check: $3 \cdot 13 - 2 \cdot 14 = 11$ and $4 \cdot 13 + 14 = 66$.
2. $x = \dfrac{ed - bf}{ad - bc}$ and $y = \dfrac{af - ce}{ad - bc}$.
3. $\det A = 7$, and the three determinants $\det B_1, \det B_2, \det B_3$ are $7$, $14$ and $21$. So $(x, y, z) = (1, 2, 3)$. Check: $1 + 2 + 3 = 6$, $1 - 2 + 6 = 5$ and $2 + 2 - 3 = 1$.
:::

::: solution exr:scalar-multiple
The matrix $cA$ has the rows $c\mathbf{r}_1, \dots, c\mathbf{r}_n$. Rule 1 takes the factor $c$ out of each of the $n$ rows, so $\det(cA) = c^n \det A$. For $c = -1$ and odd $n$, $(-1)^n = -1$. For $n = 2$, $A = I$ gives $\det(-I) = 1 = \det I$.
:::

::: solution exr:inverse-adjugate
1. $\det A = 2 \cdot 3 - 1 \cdot 2 = 4$ and $\operatorname{adj} A = \begin{bmatrix} 3 & -2 & 1 \\ -2 & 4 & -2 \\ 1 & -2 & 3 \end{bmatrix}$, so $A^{-1} = \tfrac14 \operatorname{adj} A$. Row 1 of $A$ times the three columns gives $\tfrac14(6 - 2) = 1$, $\tfrac14(-4 + 4) = 0$ and $\tfrac14(2 - 2) = 0$, and the other rows check in the same way.
2. By @prop:adjugate and the product rule, $\det A \det(\operatorname{adj} A) = \det((\det A) I) = (\det A)^n$. Divide by $\det A \neq 0$.
:::

::: solution exr:sign-of-permutation
1. $3, 1, 4, 2$ has the inversions $3 > 1$, $3 > 2$, $4 > 2$, so its sign is $-1$. $2, 3, 4, 5, 1$ has the four inversions with the final 1, so its sign is $+1$.
2. Each of the $\binom n2 = n(n-1)/2$ pairs is an inversion. This number is even exactly when $n$ leaves the remainder 0 or 1 on division by 4.
3. The proof of @thm:det-formula showed $D(\mathbf{e}_{\sigma(1)}, \dots, \mathbf{e}_{\sigma(n)}) = \operatorname{sgn} \sigma$. Row $i$ of $P_\sigma P_\tau$ is $\mathbf{e}_{\sigma(i)}^{\mathsf T} P_\tau$, which is row $\sigma(i)$ of $P_\tau$, that is, $\mathbf{e}_{\tau(\sigma(i))}^{\mathsf T}$. So $P_\sigma P_\tau = P_\rho$, and the product rule gives $\operatorname{sgn} \rho = \operatorname{sgn} \sigma \operatorname{sgn} \tau$.
:::

::: hint exr:vandermonde
For $k = n - 1, n - 2, \dots, 1$, subtract $x_1$ times column $k$ from column $k + 1$. Row $i$ becomes $(1, x_i - x_1, x_i(x_i - x_1), \dots, x_i^{n-2}(x_i - x_1))$, and row 1 becomes $(1, 0, \dots, 0)$. Expand along row 1, take the factor $x_i - x_1$ out of each row, and use induction on $n$. For the polynomial, the coefficients $c_0, \dots, c_{n-1}$ of $p$ solve a system whose matrix is the Vandermonde matrix.
:::

::: hint exr:skew-symmetric-odd
Use $\det A = \det A^{\mathsf T} = \det(-A) = (-1)^n \det A$. For size 2, try $\begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}$.
:::

::: hint exr:det-not-linear
1. Expand $(a_{11} + b_{11})(a_{22} + b_{22}) - (a_{12} + b_{12})(a_{21} + b_{21})$.
2. Try $\begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}$ and $\begin{bmatrix} 0 & 0 \\ 0 & 1 \end{bmatrix}$.
3. Such a rule would give $\det(A + B) = \det A + \det B$ for your two matrices in part 2.
:::

::: hint exr:integer-inverse
If $\det A = \pm 1$, use @eq:inverse-adjugate: the cofactors are determinants of integer matrices, so by @eq:det-formula they are integers. If $A^{-1}$ has integer entries, then $\det A$ and $\det A^{-1}$ are integers with product 1.
:::

::: hint exr:dodgson-condensation
1. The first step gives $\begin{bmatrix} -3 & -3 \\ -3 & 2 \end{bmatrix}$. The second gives $(-6 - 9)/5 = -3$, where 5 is the middle entry of $A$.
2. With integer entries every division is exact, so integer arithmetic gives the exact result. Compare with elimination after rounding.
3. Try $\begin{bmatrix} 1 & 1 & 1 \\ 1 & 0 & 1 \\ 1 & 1 & 0 \end{bmatrix}$, whose middle entry is 0, and exchange its last two rows; the exchange changes the sign of the result.
:::

::: hint exr:lindstrom-gessel-viennot
1. A path from $P$ to $Q$ is a word of $a$ steps $(1, 0)$ and $b$ steps $(0, 1)$.
2. $e(P_1, Q_1) = e(P_2, Q_2) = \binom42 = 6$ and $e(P_1, Q_2) = e(P_2, Q_1) = \binom41 = 4$, so the determinant is $36 - 16 = 20$.
3. A path from $P_1$ to $Q_2$ and a path from $P_2$ to $Q_1$ always meet. Exchanging the parts after the first common point does not move that point, so doing it twice gives back the start.
:::
