---
title: Exercises
---

::: exercise exr:det-two-by-two {level=1}
Compute each determinant.

1. $\begin{vmatrix} 3 & 5 \\ 1 & 2 \end{vmatrix}$
2. $\begin{vmatrix} 4 & 6 \\ 6 & 9 \end{vmatrix}$
3. $\begin{vmatrix} \cos t & -\sin t \\ \sin t & \cos t \end{vmatrix}$
4. $\begin{vmatrix} a & b \\ ka & kb \end{vmatrix}$

Which of the four matrices are invertible? What does the third one do to the plane, and why is its determinant the number you found?
:::

::: exercise exr:det-three-by-three {level=1}
Compute the determinants of $A = \begin{bmatrix} 1 & 2 & 0 \\ 3 & 1 & 4 \\ 0 & 2 & 1 \end{bmatrix}$ and $B = \begin{bmatrix} 2 & 0 & 1 \\ 1 & 3 & 2 \\ 1 & 1 & 1 \end{bmatrix}$ in two ways: by @eq:det-three and by elimination. Find a combination of the rows of $B$ that gives the zero vector.
:::

::: exercise exr:triangle-area {level=1}
1. Find the area of the triangle with the corners $(0, 0)$, $(4, 1)$ and $(1, 3)$.
2. Find the area of the triangle with the corners $(1, 2)$, $(3, 5)$ and $(5, 8)$. What does the answer say about the three points?
3. Find the volume of the tetrahedron with the corners $(0, 0, 0)$, $(1, 0, 0)$, $(0, 2, 0)$ and $(1, 1, 3)$. Use @pit:triangle-half.
:::

::: exercise exr:row-operations-effect {level=1}
A $3 \times 3$ matrix $A$ has the rows $\mathbf{r}_1$, $\mathbf{r}_2$, $\mathbf{r}_3$ and $\det A = 4$. Find the determinant of the matrix with the rows

1. $\mathbf{r}_2$, $\mathbf{r}_1$, $\mathbf{r}_3$;
2. $\mathbf{r}_1$, $3\mathbf{r}_2$, $\mathbf{r}_3$;
3. $\mathbf{r}_1$, $\mathbf{r}_2 + 5\mathbf{r}_1$, $\mathbf{r}_3$;
4. $2\mathbf{r}_3$, $\mathbf{r}_1$, $\mathbf{r}_2$.
:::

::: exercise exr:det-from-pivots {level=1}
Compute by elimination, and name the pivots and the row exchanges.

1. $\begin{bmatrix} 1 & 1 & 1 & 1 \\ 1 & 2 & 2 & 2 \\ 1 & 2 & 3 & 3 \\ 1 & 2 & 3 & 4 \end{bmatrix}$
2. $\begin{bmatrix} 0 & 1 & 2 \\ 3 & 4 & 5 \\ 6 & 7 & 9 \end{bmatrix}$
:::

::: exercise exr:singular-parameter {level=1}
For which numbers $t$ is $\begin{bmatrix} 1 & t & 0 \\ t & 1 & t \\ 0 & t & 1 \end{bmatrix}$ singular?
:::

::: exercise exr:block-triangular {level=2 lean=true}
Let $A$ be $p \times p$, $D$ be $q \times q$ and $B$ be $p \times q$. Prove that
$$ \det \begin{bmatrix} A & B \\ 0 & D \end{bmatrix} = \det A \det D . $$
Write the block matrix as $\begin{bmatrix} I & 0 \\ 0 & D \end{bmatrix} \begin{bmatrix} A & B \\ 0 & I \end{bmatrix}$, and find the determinant of each factor.
:::

::: exercise exr:tridiagonal {level=2}
1. Expand $\det K_n$ along its first row twice to show $\det K_n = 2\det K_{n-1} - \det K_{n-2}$. With $\det K_1 = 2$ and $\det K_2 = 3$, find $\det K_n$ again.
2. Let $F_n$ be the $n \times n$ matrix with 1 on the diagonal, 1 directly above the diagonal and $-1$ directly below it, and 0 elsewhere. Show that $\det F_n = \det F_{n-1} + \det F_{n-2}$, and find $\det F_1, \dots, \det F_7$. Which numbers are these?
:::

::: exercise exr:cramer-two {level=2}
1. Solve $3x - 2y = 1$, $4x + y = 6$ by Cramer's rule.
2. Solve $ax + by = e$, $cx + dy = f$ by Cramer's rule, when $ad - bc \neq 0$.
3. Solve $x + y + z = 6$, $x - y + 2z = 5$, $2x + y - z = 1$ by Cramer's rule.
:::

::: exercise exr:scalar-multiple {level=2 lean=true}
Prove from the three rules that $\det(cA) = c^n \det A$ for an $n \times n$ matrix $A$. Deduce that $\det(-A) = -\det A$ when $n$ is odd. For $n = 2$, find a matrix with $\det(-A) = \det A \neq 0$.
:::

::: exercise exr:inverse-adjugate {level=2}
1. Find $\operatorname{adj} A$ and $A^{-1}$ for $A = \begin{bmatrix} 2 & 1 & 0 \\ 1 & 2 & 1 \\ 0 & 1 & 2 \end{bmatrix}$, and check $A A^{-1} = I$.
2. Show that $\det(\operatorname{adj} A) = (\det A)^{n-1}$ for an invertible $n \times n$ matrix.
:::

::: exercise exr:sign-of-permutation {level=2}
1. Find the signs of $3, 1, 4, 2$ and of $2, 3, 4, 5, 1$.
2. Count the inversions of $n, n - 1, \dots, 2, 1$. For which $n$ is it even?
3. Let $P_\sigma$ be the permutation matrix with the rows $\mathbf{e}_{\sigma(1)}^{\mathsf T}, \dots, \mathbf{e}_{\sigma(n)}^{\mathsf T}$. Explain why $\det P_\sigma = \operatorname{sgn} \sigma$. Show that $P_\sigma P_\tau = P_\rho$ with $\rho(i) = \tau(\sigma(i))$, and deduce $\operatorname{sgn} \rho = \operatorname{sgn} \sigma \operatorname{sgn} \tau$.
:::

::: exercise exr:vandermonde {level=3 lean=true}
The [Vandermonde matrix]{.idx} of the numbers $x_1, \dots, x_n$ has the rows $(1, x_i, x_i^2, \dots, x_i^{n-1})$. Prove that its determinant is
$$ \prod_{1 \le i < j \le n} (x_j - x_i) . $$
Deduce that for $n$ different numbers $x_i$ and any values $y_i$ there is exactly one polynomial of degree at most $n - 1$ with $p(x_i) = y_i$ for each $i$.
:::

::: exercise exr:skew-symmetric-odd {level=3 lean=true}
A real square matrix is skew-symmetric if $A^{\mathsf T} = -A$. Prove that a skew-symmetric matrix of odd size has $\det A = 0$. Show by an example that this fails for size 2.
:::

::: exercise exr:det-not-linear {level=3}
1. Show that for $2 \times 2$ matrices
$$ \det(A + B) = \det A + \det B + a_{11}b_{22} + a_{22}b_{11} - a_{12}b_{21} - a_{21}b_{12} . $$
2. Find two singular $2 \times 2$ matrices whose sum is invertible. So the singular matrices are not closed under addition, though each multiple of a singular matrix is singular.
3. Show that no rule $f$ on $2 \times 2$ matrices with $f(A + B) = f(A) + f(B)$ for all $A$ and $B$ can agree with $\det$ on all matrices.
:::

::: exercise exr:integer-inverse {level=3}
Let $A$ be a square matrix with integer entries. Prove that $A^{-1}$ exists and has integer entries exactly when $\det A = 1$ or $\det A = -1$.
:::

::: exercise exr:dodgson-condensation {level=4 compute=true source=dodgson1867}
In 1866 Charles Dodgson proposed a way to compute a determinant with $2 \times 2$ determinants only. From the $n \times n$ matrix $A$, form the $(n - 1) \times (n - 1)$ matrix of the $2 \times 2$ determinants of neighbouring entries, $a_{ij}a_{i+1,j+1} - a_{i,j+1}a_{i+1,j}$. From then on, each step forms the $2 \times 2$ determinants of neighbouring entries of the last matrix and divides each one by the entry in the middle of its block in the matrix two steps back. After $n - 1$ steps one number is left, and it is $\det A$.

1. Carry out the method by hand for $\begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \\ 7 & 8 & 10 \end{bmatrix}$, and check the result by elimination.
2. Write a program for the method, and compare its results with elimination on random $n \times n$ matrices with integer entries for $n \le 8$.
3. The method fails when it divides by 0. Find a $3 \times 3$ invertible matrix where this happens, and show how a change of the order of the rows avoids it.

The method rests on the identity $\det A \cdot \det A_{\mathrm{c}} = \det A_{11} \det A_{nn} - \det A_{1n} \det A_{n1}$, where $A_{\mathrm{c}}$ is $A$ without its first and last rows and columns, and $A_{ij}$ is $A$ without row $i$ and column $j$.
:::

::: exercise exr:lindstrom-gessel-viennot {level=4 source=gessel1985}
A lattice path goes from one point with integer coordinates to another by steps $(1, 0)$ and $(0, 1)$. Let $e(P, Q)$ be the number of lattice paths from $P$ to $Q$.

1. Show that $e(P, Q) = \binom{a + b}{a}$ when $Q - P = (a, b)$ with $a, b \ge 0$.
2. Let $P_1 = (0, 1)$, $P_2 = (1, 0)$, $Q_1 = (2, 3)$ and $Q_2 = (3, 2)$. Compute $\det \begin{bmatrix} e(P_1, Q_1) & e(P_1, Q_2) \\ e(P_2, Q_1) & e(P_2, Q_2) \end{bmatrix}$.
3. Prove that this determinant counts the pairs of paths, one from $P_1$ to $Q_1$ and one from $P_2$ to $Q_2$, that have no point in common. Exchange the parts of two paths after their first common point. This matches the pairs that meet, from $P_1$ to $Q_1$ and from $P_2$ to $Q_2$, with all the pairs from $P_1$ to $Q_2$ and from $P_2$ to $Q_1$.

The same holds for $n$ starting and $n$ ending points with an $n \times n$ determinant, under a condition on their positions. Lindström found it in 1973 [@lindstrom1973], and Gessel and Viennot used it to count families of paths.
:::

## Talk about it

- Explain to a friend why a map of the plane changes all areas by the same factor. Draw a grid, a matrix of your choice, and the image of the grid, and count squares inside a circle before and after.
- Discuss with a partner the three ways to compute a $3 \times 3$ determinant: elimination, the six terms, and expansion by cofactors. Which do you trust most when you compute by hand, and which would you program?
- Explain with a mirror why the sign of a determinant is useful. What does a mirror do to a clock, and what does a map with negative determinant do to the order of the sides of a triangle?
- A small project: time the cofactor method of @sec:cofactors on your computer for $n = 5, 6, \dots, 11$, and predict from your times how long $n = 20$ would take.
