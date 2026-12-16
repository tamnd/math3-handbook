---
title: Solutions
---

## Check yourself

::: answer chk:dls-lu
1. $y_1 = 3$ and $y_2 = 4 - 2 \cdot 3 = -2$.
2. $\frac{2}{3} \cdot 100^{3} \approx 6.7 \cdot 10^{5}$ flops.
3. The factorization costs $\frac{2}{3} \cdot 300^{3} = 1.8 \cdot 10^{7}$ flops, and the 50 solves cost $50 \cdot 2 \cdot 300^{2} = 9 \cdot 10^{6}$. The factorization is twice as large.
:::

::: answer chk:dls-pivoting
1. Exchange the rows: $P = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$, $L = \begin{pmatrix} 1 & 0 \\ \frac{1}{2} & 1 \end{pmatrix}$ and $U = \begin{pmatrix} 4 & 1 \\ 0 & \frac{1}{2} \end{pmatrix}$.
2. The last column of $U$ is $(1, 2, 4)^{\mathsf T}$, so $\rho_3 = 4$.
3. The pivot is the largest entry of its column, so each multiplier is an entry divided by a larger one. But a step adds a multiple of the pivot row to the other rows, and the entries can still double at each step.
:::

::: answer chk:dls-backward
1. The proof bounds the error of each entry by the sizes of the terms that were added, which are the products $\hat{l}_{ik} \hat{u}_{kj}$. These can be much larger than $a_{ij}$ when the entries grow, and a bound by $\lvert A \rvert$ would then be false.
2. The relative error is about $\kappa u \approx 10^{6} \cdot 1.1 \cdot 10^{-16} \approx 10^{-10}$, so about 10 correct digits. A growth factor of 4 changes this by less than one digit.
3. Neither would change much. The growth of partial pivoting is already small for these matrices, so the backward error stays near $u$, and the forward error is set by $\kappa$.
:::

::: answer chk:dls-refinement
1. It reuses the factors: the residual costs $2n^{2}$ flops and the two triangular solves another $2n^{2}$.
2. $\varphi/(1 - 2\eta) = 10^{-16}/(1/2) = 2 \cdot 10^{-16}$.
3. Then $\eta$ is not below $\frac{1}{2}$: the computed corrections can be wrong in every digit, and the hypothesis of @thm:dls-refinement fails.
:::

::: answer chk:dls-band
1. Lower bandwidth 0 and upper bandwidth 1.
2. $8 \cdot 1{,}000 - 7 = 7{,}993$ flops.
3. By rows, yes: $3 > 2$ in every row. By columns, no: the first column has $3 = 1 + 2$.
:::

::: answer chk:dls-sparse
1. `Val` $= (1, 1, 1)$, `Col` $= (0, 1, 2)$ and `RowPtr` $= (0, 1, 2, 3)$.
2. Vertex 2 has the neighbours 1 and 3, so the one fill edge $\{1, 3\}$ appears.
3. A leaf has degree 1, the smallest degree of a connected tree with more than one vertex, and every tree has leaves. Eliminating a leaf joins its one neighbour to nothing, and the rest is again a tree. So there is no fill at all.
:::

::: answer chk:dls-least-squares
1. The normal equations give an error of about $\kappa^{2} u \approx 10^{-6}$, so about 6 digits; QR gives about $\kappa u \approx 10^{-11}$, so about 11 digits.
2. The reflections applied to $b$ give $Q^{\mathsf T} b$ directly. Forming $Q$ would cost more flops and $m^{2}$ or $mn$ numbers of storage, and it is not needed.
3. When $\operatorname{fl}(1 + \epsilon^{2}) = 1$, that is when $\epsilon^{2} \le u$, or $\epsilon \lesssim 1.05 \cdot 10^{-8}$.
:::

## Exercises

::: hint exr:dls-lu-3x3
The first pivot is 8, in the third row. At the second step compare the sizes of the two entries in column 2.
:::

::: solution exr:dls-lu-3x3
1. Step 1 brings row 3 to the top, with the multipliers $\frac{1}{4}$ and $\frac{1}{2}$. Step 2 exchanges the remaining rows, since $\lvert -\frac{3}{4} \rvert > \lvert -\frac{1}{2} \rvert$. The result is
$$ P = \begin{pmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{pmatrix} , \quad L = \begin{pmatrix} 1 & 0 & 0 \\ \frac{1}{4} & 1 & 0 \\ \frac{1}{2} & \frac{2}{3} & 1 \end{pmatrix} , \quad U = \begin{pmatrix} 8 & 7 & 9 \\ 0 & -\frac{3}{4} & -\frac{5}{4} \\ 0 & 0 & -\frac{2}{3} \end{pmatrix} . $$
2. The entries below the diagonal are $\frac{1}{4}$, $\frac{1}{2}$ and $\frac{2}{3}$.
3. $Pb = (24, 4, 10)^{\mathsf T}$. Forward substitution gives $y = (24, -2, -\frac{2}{3})^{\mathsf T}$, and back substitution gives $x = (1, 1, 1)^{\mathsf T}$.
:::

::: hint exr:dls-forward-cost
Row $i$ needs $i - 1$ products, $i - 1$ subtractions and one division.
:::

::: solution exr:dls-forward-cost
1. Row $i$ costs $2(i - 1) + 1 = 2i - 1$ flops, and $\sum_{i = 1}^{n} (2i - 1) = n^{2}$.
2. With ones on the diagonal there is no division, so the cost is $n^{2} - n$.
:::

::: hint exr:dls-thomas-4
Here $a_i = c_i = -1$ and $b_i = 2$, so $m_i = -1/u_{i - 1}$ and $u_i = 2 + m_i$.
:::

::: solution exr:dls-thomas-4
The forward sweep gives $u = (2, \frac{3}{2}, \frac{4}{3}, \frac{5}{4})$, $m = (-\frac{1}{2}, -\frac{2}{3}, -\frac{3}{4})$ for $i = 2, 3, 4$, and $y = (1, \frac{1}{2}, \frac{1}{3}, \frac{5}{4})$. The back sweep gives $x_4 = 1$, $x_3 = (\frac{1}{3} + 1)/\frac{4}{3} = 1$, $x_2 = (\frac{1}{2} + 1)/\frac{3}{2} = 1$ and $x_1 = (1 + 1)/2 = 1$. Check: $2 - 1 = 1$, $-1 + 2 - 1 = 0$ twice, and $-1 + 2 = 1$.
:::

::: hint exr:dls-growth-given
List all the entries of $A$ and of every matrix of the elimination, and take the largest.
:::

::: solution exr:dls-growth-given
1. Without pivoting, the entry $(2, 2)$ becomes $1 - 10 \cdot 1 = -9$, so $\rho_2 = 9$. With partial pivoting the rows are exchanged, the entry becomes $1 - 0.1 = 0.9$, and $\rho_2 = 1$.
2. The candidates in column 1 have equal size, so there is no exchange. The entry $(2, 2)$ becomes $-2 - 2 = -4$, so $\rho_2 = 4/2 = 2$.
:::

::: hint exr:dls-no-pivot-fails
For part 2, work out the spacing of the floating point numbers near $1/\epsilon$, and when $1$ or $2$ is less than half of it.
:::

::: solution exr:dls-no-pivot-fails
1. $LU$ has the entry $(1, 1)$ equal to $u_{11}$, so $u_{11} = 0$. The entry $(2, 1)$ is $l_{21} u_{11} = 0$, but it must be 1.
2. The multiplier is $1/\epsilon = 2^{k}$ with $k \ge 55$. Below $2^{k}$ the spacing of the floating point numbers is $2^{k - 53} \ge 4$. So $\operatorname{fl}(1 - 2^{k}) = -2^{k}$, and $\operatorname{fl}(2 - 2^{k}) = -2^{k}$ as well, since 2 is at most half the spacing and a tie goes to the even neighbour $-2^{k}$. Then $\hat{x}_2 = 1$ and $\hat{x}_1 = (1 - 1)/\epsilon = 0$. For $\epsilon = u/2 = 2^{-54}$ the spacing below $2^{54}$ is 2, so $2^{54} - 2$ is exact while $1 - 2^{54}$ is a tie and rounds to $-2^{54}$. Then $\hat{x}_2 = 1 - 2^{-53}$ and $\hat{x}_1 = 2^{-53}/2^{-54} = 2$, again wrong.
3. $A_\epsilon^{-1} = \frac{1}{\epsilon - 1} \begin{pmatrix} 1 & -1 \\ -1 & \epsilon \end{pmatrix}$, so $\lVert A_\epsilon \rVert_\infty = 2$, $\lVert A_\epsilon^{-1} \rVert_\infty = 2/(1 - \epsilon)$ and $\kappa_\infty \approx 4$. The problem is well conditioned, and elimination with partial pivoting solves it to full accuracy. The error comes from the growth $\rho_2 \approx 1/\epsilon$.
:::

::: hint exr:dls-wilkinson-growth
At each step the pivot row has a 1 on the diagonal, zeros to its right except in the last column.
:::

::: solution exr:dls-wilkinson-growth
1. $W_4 = \begin{pmatrix} 1 & 0 & 0 & 1 \\ -1 & 1 & 0 & 1 \\ -1 & -1 & 1 & 1 \\ -1 & -1 & -1 & 1 \end{pmatrix}$. All the candidates in column 1 have size 1, so the first row stays. Adding row 1 to rows 2, 3 and 4 gives the rows $(0, 1, 0, 2)$, $(0, -1, 1, 2)$ and $(0, -1, -1, 2)$. Step 2 adds the new row 2 to the last two rows: $(0, 0, 1, 4)$ and $(0, 0, -1, 4)$. Step 3 gives $(0, 0, 0, 8)$. So the last column of $U$ is $(1, 2, 4, 8)^{\mathsf T}$.
2. Adding the pivot row $j$ to a row below it changes only the column $j$, which becomes 0, and the last column, since the pivot row is zero elsewhere. So the entries $-1$ in column $k$ below the diagonal are unchanged until step $k$. There the pivot is 1, and the multipliers are $-1$.
:::

::: hint exr:dls-dominance-columns
The first column has $\lvert a_{11} \rvert > \sum_{i \ge 2} \lvert a_{i1} \rvert$.
:::

::: solution exr:dls-dominance-columns
1. $\lvert a_{11} \rvert > \sum_{i \ge 2} \lvert a_{i1} \rvert \ge \lvert a_{i1} \rvert$ for each $i \ge 2$, so $a_{11}$ is the largest candidate and there is no exchange.
2. The formula $a'_{ij} = a_{ij} - a_{i1} a_{1j}/a_{11}$ is unchanged when $A$ is replaced by $A^{\mathsf T}$ and $(i, j)$ by $(j, i)$. So the remaining block of $A^{\mathsf T}$ is the transpose of the remaining block of $A$. Since $A^{\mathsf T}$ is strictly diagonally dominant by rows, so is its remaining block by @thm:dls-diagonal-dominance, and the remaining block of $A$ is strictly diagonally dominant by columns.
3. By induction, parts 1 and 2 apply at every step.
:::

::: hint exr:dls-band-pivot
Prove that at the start of step $k$ the rows in the positions $k, \dots, k + p$ have nonzeros only up to the column $k + p + q$, and that the rows below position $k + p$ have not been touched.
:::

::: solution exr:dls-band-pivot
1. At step 1 the rows $1, \dots, p + 1$ of $A$ have nonzeros only up to column $p + 1 + q$, and the rows below have not been touched. Suppose the claim of the hint holds at step $k$. Only the rows in the positions $k, \dots, k + p$ can have a nonzero in column $k$, because a row of $A$ with index $i > k + p$ has zeros in the columns $j < i - p$. So the pivot row is one of them, and it has nonzeros only up to column $k + p + q$; it becomes row $k$ of $U$, with upper bandwidth at most $p + q$. The rows $k + 1, \dots, k + p$ receive multiples of the pivot row, so they too end at column $k + p + q$ at the latest, and row $k + p + 1$ of $A$ ends at column $k + 1 + p + q$. This is the claim at step $k + 1$. The multipliers of step $k$ are in the rows $k + 1, \dots, k + p$.
2. Step 1 exchanges rows 1 and 2, since $2 > 1$: the pivot row $(2, 1, 1)$ has a nonzero in column 3. The second row becomes $(0, \frac{1}{2}, -\frac{1}{2})$. Step 2 exchanges it with $(0, 1, 1)$, and the last row becomes $(0, 0, -1)$. So $U = \begin{pmatrix} 2 & 1 & 1 \\ 0 & 1 & 1 \\ 0 & 0 & -1 \end{pmatrix}$, with upper bandwidth $2 = p + q$.
:::

::: hint exr:dls-triangular-2
Use the second form of the standard model, $\operatorname{fl}(x \mathbin{\mathrm{op}} y) = (x \mathbin{\mathrm{op}} y)/(1 + \delta)$, for the subtraction and the divisions.
:::

::: solution exr:dls-triangular-2
$\hat{y}_1 = b_1 / (l_{11}(1 + \delta_1))$. For the second row, $p = l_{21} \hat{y}_1 (1 + \delta_2)$, $s (1 + \delta_3) = b_2 - p$ and $\hat{y}_2 = s/(l_{22}(1 + \delta_4))$. Then $b_1 = l_{11}(1 + \delta_1) \hat{y}_1$ and $b_2 = l_{21}(1 + \delta_2) \hat{y}_1 + l_{22}(1 + \delta_3)(1 + \delta_4) \hat{y}_2$. So $\Delta l_{11} = \delta_1 l_{11}$, $\Delta l_{21} = \delta_2 l_{21}$ and $\Delta l_{22} = ((1 + \delta_3)(1 + \delta_4) - 1) l_{22}$. The first two have size at most $u \lvert l_{ij} \rvert \le \gamma_2 \lvert l_{ij} \rvert$, and the last at most $\gamma_2 \lvert l_{22} \rvert$ by @lem:nla-gamma.
:::

::: hint exr:dls-inverse-cost
If the one of $Pe_j$ is in position $k$, then $y_1 = \dots = y_{k - 1} = 0$.
:::

::: solution exr:dls-inverse-cost
1. Forward substitution starts at row $k$, and rows $k, \dots, n$ cost about $(n - k)^{2}$ flops. Each $k$ occurs once, so the total is about $\sum_{k} (n - k)^{2} \approx \frac{1}{3} n^{3}$.
2. The factorization costs $\frac{2}{3} n^{3}$, the forward substitutions $\frac{1}{3} n^{3}$ and the $n$ back substitutions $n \cdot n^{2} = n^{3}$. The total is $2n^{3}$, three times $\frac{2}{3} n^{3}$.
3. With the factors: $\frac{2}{3} n^{3} + 2kn^{2}$. With the inverse: $2n^{3} + 2kn^{2}$. The inverse never wins, and it is less accurate (@pit:dls-inverse).
:::

::: hint exr:dls-cholesky-solve
For part 1 compare $(1 + \gamma_a)(1 + \gamma_b) = 1/((1 - au)(1 - bu))$ with $1 + \gamma_{a + b}$.
:::

::: solution exr:dls-cholesky-solve
1. $(1 - au)(1 - bu) = 1 - (a + b)u + abu^{2} \ge 1 - (a + b)u$, so $(1 + \gamma_a)(1 + \gamma_b) \le 1 + \gamma_{a + b}$, which is the first inequality. The second follows, since $\gamma_a \gamma_b \ge 0$.
2. By the proof of @thm:dls-cholesky-stable, $\hat{L} \hat{L}^{\mathsf T} = A + \Delta A_0$ with $\lvert \Delta A_0 \rvert \le \gamma_{n + 1} \lvert \hat{L} \rvert \lvert \hat{L} \rvert^{\mathsf T}$. By @thm:dls-triangular-backward, $(\hat{L} + \Delta L_1) \hat{y} = b$ and $(\hat{L}^{\mathsf T} + \Delta L_2) \hat{x} = \hat{y}$ with $\lvert \Delta L_1 \rvert \le \gamma_n \lvert \hat{L} \rvert$ and $\lvert \Delta L_2 \rvert \le \gamma_n \lvert \hat{L} \rvert^{\mathsf T}$. So $(A + \Delta A_0 + \Delta L_1 \hat{L}^{\mathsf T} + \hat{L} \Delta L_2 + \Delta L_1 \Delta L_2) \hat{x} = b$, and the error is at most $(\gamma_{n + 1} + 2\gamma_n + \gamma_n^{2}) \lvert \hat{L} \rvert \lvert \hat{L} \rvert^{\mathsf T} \le (\gamma_{n + 1} + \gamma_{2n}) \lvert \hat{L} \rvert \lvert \hat{L} \rvert^{\mathsf T} \le \gamma_{3n + 1} \lvert \hat{L} \rvert \lvert \hat{L} \rvert^{\mathsf T}$ by part 1.
3. As in the proof of @thm:dls-cholesky-stable, $(\lvert \hat{L} \rvert \lvert \hat{L} \rvert^{\mathsf T})_{ij} \le \lVert \ell_i \rVert_2 \lVert \ell_j \rVert_2 \le \sqrt{a_{ii} a_{jj}}/(1 - \gamma_{n + 1})$. So $\lvert \Delta a_{ij} \rvert \le \gamma_{3n + 1} \sqrt{a_{ii} a_{jj}}/(1 - \gamma_{n + 1})$.
:::

::: hint exr:dls-cholesky-positive
For part 1, take $x = (t, y)$ with $t = -\sum_{j \ge 2} a_{1j} y_j / a_{11}$ and compute $x^{\mathsf T} A x$.
:::

::: solution exr:dls-cholesky-positive
1. $a_{11} = e_1^{\mathsf T} A e_1 > 0$. Write $c = (a_{12}, \dots, a_{1n})^{\mathsf T}$ and $B$ for the lower right block. With $x$ as in the hint, $x^{\mathsf T} A x = a_{11} t^{2} + 2t c^{\mathsf T} y + y^{\mathsf T} B y = y^{\mathsf T} B y - (c^{\mathsf T} y)^{2}/a_{11} = y^{\mathsf T} S y$, where $S$ is the remaining block. For $y \ne 0$ also $x \ne 0$, so $y^{\mathsf T} S y > 0$. $S$ is symmetric because $A$ is.
2. $a'_{ii} = a_{ii} - a_{i1}^{2}/a_{11} \le a_{ii}$. The $2 \times 2$ principal submatrix in the rows and columns $i$ and $j$ is positive definite, so its determinant $a_{ii} a_{jj} - a_{ij}^{2}$ is positive.
3. By induction every remaining block is positive definite, so every pivot is positive. Its entries are at most $\sqrt{a'_{ii} a'_{jj}} \le \max_i a_{ii}$ in size, and every entry of $U$ is an entry of such a block. So no entry exceeds $\max_i a_{ii} \le \max_{i, j} \lvert a_{ij} \rvert$, and $\rho_n \le 1$.
:::

::: hint exr:dls-arrow-fill
In the first order, step 1 adds a multiple of the full first row to every other row.
:::

::: solution exr:dls-arrow-fill
1. Step 1 sets $a'_{ij} = a_{ij} - a_{i1} a_{1j} / a_{11}$ for $i, j \ge 2$, and $a_{i1} a_{1j} \ne 0$ for all of them. Without cancellation the remaining block is full, so $L$ and $U$ are full. The fill consists of all the zeros of $A$: $n^{2} - (3n - 2) = (n - 1)(n - 2)$ entries.
2. Now the dense row and column are last. At step $k < n$ the only nonzero below the pivot is in row $n$, and the pivot row has a nonzero only in column $n$ besides the pivot. So the step changes only the entry $(n, n)$, which is already nonzero.
3. The first order costs about $\frac{2}{3} n^{3}$ flops. The second costs one division, one product and one subtraction for each $k < n$, so $3(n - 1)$ flops.
4. The graph is a star with the centre 1. Eliminating the centre joins all the other $n - 1$ vertices to each other, which makes $(n - 1)(n - 2)/2$ new edges, each giving one entry of $L$ and one of $U$. Eliminating a leaf joins its single neighbour to nothing, so there is no fill.
:::

::: hint exr:dls-lauchli
$A^{\mathsf T} A = \epsilon^{2} I + \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$.
:::

::: solution exr:dls-lauchli
1. The matrix of ones has the eigenvalues 2 and 0, so $A^{\mathsf T} A$ has $2 + \epsilon^{2}$ and $\epsilon^{2}$. The singular values of $A$ are their square roots, and $\kappa_2(A) = \sqrt{2 + \epsilon^{2}}/\epsilon$.
2. $A (1, 1)^{\mathsf T} = (2, \epsilon, \epsilon)^{\mathsf T} = b$.
3. For $\epsilon \le 2^{-27}$, $\epsilon^{2} \le 2^{-54} = u/2$, and $1 + \epsilon^{2}$ is at most half way from 1 to the next floating point number, so it rounds to 1. The computed $A^{\mathsf T} A$ is the matrix of ones, which is singular. For $\epsilon = 10^{-6}$, $\kappa_2(A) \approx 1.4 \cdot 10^{6}$ and $\kappa_2(A)^{2} u \approx 2 \cdot 10^{12} \cdot 1.1 \cdot 10^{-16} \approx 2 \cdot 10^{-4}$. In other words, the stored $1 + \epsilon^{2}$ keeps only about 4 digits of $\epsilon^{2}$, and the solution depends on exactly these digits.
:::

::: hint exr:dls-compute-growth
Fill the matrices with `rand.NormFloat64` from `math/rand/v2` with a fixed seed, and call `Growth` on each.
:::

::: solution exr:dls-compute-growth
1. One run on the test machine gave the means 1.54, 3.53, 6.01, 8.25 and 12.5 for $n = 10, 50, 100, 200$ and $500$, and the largest value 18.3 for $n = 500$. Other seeds change the means by a few percent.
2. The least squares line through $(\log n, \log \bar{\rho}_n)$ has the slope $\alpha \approx 0.55$, close to the slope 0.54 of the means in @fig:dls-growth. So $\rho_n$ grows roughly like $\sqrt{n}$.
3. $2^{499} \approx 1.6 \cdot 10^{150}$, while the observed growth is below 20. The worst case says nothing about random matrices.
:::
