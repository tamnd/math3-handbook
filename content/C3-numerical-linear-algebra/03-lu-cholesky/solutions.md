---
title: Solutions
---

## Check yourself

::: answer chk:luc-opening
1. $L = \begin{pmatrix} 1 & 0 & 0 \\ -1 & 1 & 0 \\ -1 & -1 & 1 \end{pmatrix}$ and $U = \begin{pmatrix} 1 & 0 & 1 \\ 0 & 1 & 2 \\ 0 & 0 & 4 \end{pmatrix}$. Row 2 of $LU$ is $-(1, 0, 1) + (0, 1, 2) = (-1, 1, 1)$, and row 3 is $-(1, 0, 1) - (0, 1, 2) + (0, 0, 4) = (-1, -1, 1)$.
2. Every integer of size at most $2^{53}$ is exactly representable in double precision, so $2^{52} + 1$ is representable. Between $2^{53}$ and $2^{54}$ the gap is 2, so $2^{53} + 2$ is representable and $2^{53} + 1$ is not.
3. The rows of $W_4^{-1}$ are $(\frac12, -\frac14, -\frac18, -\frac18)$, $(0, \frac12, -\frac14, -\frac14)$, $(0, 0, \frac12, -\frac12)$ and $(\frac12, \frac14, \frac18, \frac18)$. Each has the sum of sizes 1, and the product with $W_4$ is $I$.
:::

::: answer chk:luc-lu
1. The multipliers are $4/2 = 2$ and $8/2 = 4$. The active block is $\begin{pmatrix} 3 & 3 \\ 7 & 9 \end{pmatrix} - \begin{pmatrix} 2 \\ 4 \end{pmatrix} (1, 1) = \begin{pmatrix} 1 & 1 \\ 3 & 5 \end{pmatrix}$.
2. It does $2n^{2}$ flops, one multiplication and one subtraction per entry. It reads $A$, $x$ and $y$ and writes $A$, which are $2n^{2} + 2n$ numbers. It is level 2, with a ratio below 1.
3. It is level 3. It reads $T$, about $n^{2}/2$ numbers, reads $B$ and writes $X$, so it moves about $\frac{5}{2} n^{2}$ numbers, and the ratio is about $2n/5$.
:::

::: answer chk:luc-pivoting
1. Partial pivoting exchanges the rows and gets $\begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$, with the multiplier $\frac12$ and $u_{22} = \frac32$. The largest entry of all stages is 2, as in $A$, so $\rho_2 = 1$. Complete pivoting takes the first entry of size 2 as the pivot, the entry $(1, 2)$, and exchanges the columns. It gets the same matrix and $\rho_2 = 1$.
2. The scan of column 1 gives the entry 2 at $(2, 1)$. The scan of row 2 finds no larger entry, so the search stops after 2 scans with the pivot 2. It is not the largest entry of the matrix, which is 3.
3. $f(3) = \sqrt{3} \, (2 \cdot 3^{1/2})^{1/2} \approx 3.22$.
:::

::: answer chk:luc-schur
1. $S = 5 - 2 \cdot \frac14 \cdot 2 = 4$, and $\det A = 4 \cdot 4 = 16$.
2. If $A$ is symmetric, then $A_{11}$ and $A_{22}$ are symmetric and $A_{21} = A_{12}^{\mathsf T}$. So $S^{\mathsf T} = A_{22}^{\mathsf T} - A_{12}^{\mathsf T} A_{11}^{-\mathsf T} A_{21}^{\mathsf T} = A_{22} - A_{21} A_{11}^{-1} A_{12} = S$.
3. All 5. Each pivot is the entry $(1, 1)$ of a Schur complement, and these are positive definite by @thm:luc-schur-spd.
:::

::: answer chk:luc-symmetric
1. In column 1, $\lambda = 1$ with $r = 2$, and $\lvert a_{11} \rvert = 0$, so cases 1 and 2 fail. In column 2, $\sigma = 1$, and $\lvert a_{22} \rvert = 0 < \alpha$, so case 3 fails. Case 4 takes $J$ itself as a pivot of order 2: $L = I$ and $D = J$.
2. $\alpha = (1 + 4.1231)/8 \approx 0.6404$ and $1 + 1/\alpha \approx 2.56$.
3. If $A^{\mathsf T} = A$, then $(P A P^{\mathsf T})^{\mathsf T} = P A^{\mathsf T} P^{\mathsf T} = P A P^{\mathsf T}$.
:::

::: answer chk:luc-estimate
1. From $x = (\frac12, \frac12)$: $y = (1, \frac12)$, $\gamma = \frac32$, $\xi = (1, 1)$ and $z = (2, 1)$. Since $\lVert z \rVert_\infty = 2 > z^{\mathsf T} x = \frac32$, the method moves to $e_1$. There $y = (2, 0)$, $\gamma = 2$, $\xi = (1, 1)$ by the rule for a zero entry, and $z = (2, 1)$. Now $z^{\mathsf T} e_1 = 2 = \lVert z \rVert_\infty$, and the method stops with $\gamma = 2 = \lVert B \rVert_1$.
2. The unit ball of the 1-norm is a polytope with $2n$ vertices, so the largest value of the convex function $\lVert B x \rVert_1$ is at a vertex, and the value at a vertex is a column sum. The ball of the 2-norm has no vertices, and $\lVert B \rVert_2$ is a singular value, which needs an iteration of its own.
3. By @thm:dls-wilkinson the relative error can be as large as about $\kappa_1(A) u \approx 10^{12} \cdot 1.1 \cdot 10^{-16} \approx 10^{-4}$, so only about 4 digits can be trusted. The estimate is a lower bound, so the true $\kappa_1(A)$ may be larger and the loss worse.
:::

::: answer chk:luc-refinement
1. $(10^{-15} + \frac34 \cdot 10^{-16})/(1 - \frac12) = 2.15 \cdot 10^{-15}$.
2. The theorem needs $c_n u_f \kappa(A) < \frac12$, so $\kappa(A)$ must be well below $1/(2u_f) = 1024$, at most a few hundred.
3. The limit $(\varphi + (1 - \eta)\psi)/(1 - 2\eta)$ comes from the errors $\varphi$ of the residual and $\psi$ of the update, which are made in the working precision. The precision $u_f$ enters only through $\eta$, which sets the speed of the convergence and changes the limit by at most the factor $1/(1 - 2\eta)$.
:::

## Exercises

::: solution exr:luc-two-by-two
1. $l_{21} = 6/4 = \frac32$ and $u_{22} = 3 - \frac32 \cdot 3 = -\frac32$, so $L = \begin{pmatrix} 1 & 0 \\ \frac32 & 1 \end{pmatrix}$ and $U = \begin{pmatrix} 4 & 3 \\ 0 & -\frac32 \end{pmatrix}$.
2. The larger entry of column 1 is 6, so $P = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ and $P A = \begin{pmatrix} 6 & 3 \\ 4 & 3 \end{pmatrix}$. Then $l_{21} = \frac23$ and $u_{22} = 3 - \frac23 \cdot 3 = 1$, so $L = \begin{pmatrix} 1 & 0 \\ \frac23 & 1 \end{pmatrix}$ and $U = \begin{pmatrix} 6 & 3 \\ 0 & 1 \end{pmatrix}$.
3. $P b = (9, 7)$. Forward substitution gives $y = (9, 7 - 6) = (9, 1)$, and back substitution gives $x_2 = 1$ and $x_1 = (9 - 3)/6 = 1$. Check: $4 + 3 = 7$ and $6 + 3 = 9$.
:::

::: solution exr:luc-blocked-cost
1. The panel of $m$ rows and $b$ columns has, at its column $t$, about $m - t$ multipliers and an update of about $(m - t)(b - t)$ entries. To leading order in $m$ this is $\sum_t 2 m (b - t) \approx m b^{2}$ flops. The orders are $m = n, n - b, \dots, b$, so the panels cost $b^{2} \cdot b (1 + 2 + \dots + k) \approx \frac12 b^{3} k^{2} = \frac12 n^{2} b$. The solve with the unit lower $L_{11}$ costs about $b^{2}$ flops per right side, and $b^{2} (m - b)$ in all, which also sums to about $\frac12 n^{2} b$.
2. The update costs $2 b (m - b)^{2}$ flops, with $m - b = i b$ for $i = 0, \dots, k - 1$. So the total is $2 b^{3} \sum_{i < k} i^{2} = 2 b^{3} \frac{(k - 1) k (2k - 1)}{6} = \frac23 b^{3} k^{3} - b^{3} k^{2} + \frac13 b^{3} k = \frac23 n^{3} - n^{2} b + \frac13 n b^{2}$.
3. The panels do $\frac12 n^{2} b$ of the $\frac23 n^{3}$ flops, the fraction $3b/(4n)$. For $n = 1000$ and $b = 64$ it is $0.048$. The test `TestBlockedFlops` counts 0.049.
:::

::: solution exr:luc-schur-three
1. $\begin{pmatrix} 5 & 1 \\ 1 & 6 \end{pmatrix} - \frac14 \begin{pmatrix} 2 \\ 2 \end{pmatrix} (2, 2) = \begin{pmatrix} 4 & 0 \\ 0 & 5 \end{pmatrix}$.
2. $A_{11}^{-1} = \frac{1}{16} \begin{pmatrix} 5 & -2 \\ -2 & 4 \end{pmatrix}$, so $(2, 1) A_{11}^{-1} = (\frac12, 0)$ and $S = 6 - (\frac12, 0) \cdot (2, 1) = 5$.
3. The Schur complement of 4 in $\begin{pmatrix} 4 & 0 \\ 0 & 5 \end{pmatrix}$ is 5, as part 3 of @prop:luc-schur-det says. So $\det A = 4 \cdot 20 = 80$ from part 1, and $\det A = \det A_{11} \cdot 5 = 16 \cdot 5 = 80$ from part 2.
:::

::: solution exr:luc-blas-levels
1. About $2n$ flops on $2n + 1$ numbers, level 1, with a ratio near 1.
2. Each of the $n^{2}$ entries of $A_{22}$ receives $b$ products and $b$ subtractions, so $2 n^{2} b$ flops. It reads $A_{22}$, $L_{21}$ and $U_{12}$ and writes $A_{22}$, which are $2 n^{2} + 2 n b$ numbers. It is level 3.
3. $2 n^{2} b/(2 n^{2} + 2 n b) = n b/(n + b)$. For $n = 1000$ and $b = 64$ it is $64000/1064 \approx 60.2$, close to $b$.
:::

::: solution exr:luc-small-pivot
1. $d_1 = \varepsilon$, $l_{21} = 1/\varepsilon$ and $d_2 = 0 - l_{21}^{2} d_1 = -1/\varepsilon$. The reduced entry $-1/\varepsilon$ is $1/\varepsilon$ times the largest entry of $A_\varepsilon$, so the growth tends to infinity.
2. $\lambda = 1$ with $r = 2$, and $\lvert a_{11} \rvert = \varepsilon < \alpha$. Then $\sigma = 1$, so case 2 asks $\varepsilon \ge \alpha$ and fails, and case 3 asks $0 \ge \alpha$ and fails. Case 4 takes $A_\varepsilon$ as a pivot of order 2, with $L = I$, $D = A_\varepsilon$ and no growth.
3. $\lambda = 2$ with $r = 3$, and $a_{11} = 0$, so cases 1 and 2 fail. In column 3, $\sigma = 3$, and $a_{33} = 0$, so case 3 fails. Case 4 exchanges rows and columns 2 and 3 and takes $E = \begin{pmatrix} 0 & 2 \\ 2 & 0 \end{pmatrix}$, with $E^{-1} = \begin{pmatrix} 0 & \frac12 \\ \frac12 & 0 \end{pmatrix}$. The Schur complement is $0 - (1, 3) E^{-1} (1, 3)^{\mathsf T} = -(\frac32 + \frac32) = -3$. So $\det A = \det E \cdot (-3) = (-4)(-3) = 12$, and expansion along the first row gives $0 - 1 \cdot (0 - 6) + 2 \cdot (3 - 0) = 12$.
:::

::: solution exr:luc-schur-spd-converse
1. Let $M = \begin{pmatrix} I & 0 \\ A_{21} A_{11}^{-1} & I \end{pmatrix}$. Since $A_{12} = A_{21}^{\mathsf T}$, the product $M \operatorname{diag}(A_{11}, S) M^{\mathsf T}$ has the blocks $A_{11}$, $A_{12}$, $A_{21}$ and $A_{21} A_{11}^{-1} A_{12} + S = A_{22}$.
2. $M$ is invertible, so $w = M^{\mathsf T} x$ runs over all vectors as $x$ does, and $w \ne 0$ exactly when $x \ne 0$. Since $x^{\mathsf T} A x = w_1^{\mathsf T} A_{11} w_1 + w_2^{\mathsf T} S w_2$, the matrix $A$ is positive definite if and only if $\operatorname{diag}(A_{11}, S)$ is. Since $A_{11}$ is positive definite, this holds if and only if $S$ is: take $w_1 = 0$ for one direction.
3. The same argument with $\ge 0$ in place of $> 0$.
:::

::: solution exr:luc-wilkinson-four
1. By @thm:luc-wilkinson-matrix the last column of $U$ is $(1, 2, 4, 8)$ and all other entries have size at most 1. So $\rho_4 = 8/1 = 8$.
2. Every entry of column 1 has size 1, so the search takes $a_{11}$. The scan of row 1 finds $a_{14} = 1$, which is not larger, so the first pivot is $a_{11}$. After step 1 the active block is $\begin{pmatrix} 1 & 0 & 2 \\ -1 & 1 & 2 \\ -1 & -1 & 2 \end{pmatrix}$ in columns 2 to 4. The scan of column 2 takes its entry 1 in row 2. The scan of row 2 finds 2 in column 4, and the scan of column 4 finds no larger entry. So the second pivot is 2, at the place $(2, 4)$ of $W_4$. The remaining steps have the pivots $-2$ and $-2$, and no entry of any stage exceeds 2 in size. So $\rho_4 = 2$.
3. At step 1 all entries have size 1, and the first is $a_{11}$. At step 2 the largest entries have size 2, all in column 4, and the first is in row 2. From there complete pivoting makes the same choices as rook pivoting, and $\rho_4 = 2$. So partial pivoting gives 8, rook and complete pivoting give 2.
:::

::: solution exr:luc-alpha
1. The roots of $4\alpha^{2} - \alpha - 1 = 0$ are $(1 \pm \sqrt{17})/8$, and the positive one is $(1 + \sqrt{17})/8 \approx 0.6404$.
2. Multiply $(1 + 1/\alpha)^{2} = 1 + 2/(1 - \alpha)$ by $\alpha^{2}(1 - \alpha) > 0$. It becomes $(1 + \alpha)^{2} (1 - \alpha) = \alpha^{2}(1 - \alpha) + 2\alpha^{2}$, that is $1 + \alpha - \alpha^{2} - \alpha^{3} = 3\alpha^{2} - \alpha^{3}$, which is $4\alpha^{2} - \alpha - 1 = 0$.
3. The proof bounds the growth per column eliminated. A step of order 1 grows the largest entry by at most $1 + 1/\alpha$, which decreases with $\alpha$. A step of order 2 grows it by at most $1 + 2/(1 - \alpha)$ over two columns, which increases with $\alpha$. The bound per column is the larger of $1 + 1/\alpha$ and $(1 + 2/(1 - \alpha))^{1/2}$, and it is smallest where the two are equal, which is the equation of part 2.
:::

::: solution exr:luc-schur-inverse
1. By @prop:luc-schur-det, $\det A = \det A_{11} \det S$, so $\det S \ne 0$.
2. Block elimination gives $A = \begin{pmatrix} I & 0 \\ A_{21} A_{11}^{-1} & I \end{pmatrix} \begin{pmatrix} A_{11} & A_{12} \\ 0 & S \end{pmatrix}$. The inverse of the second factor is $\begin{pmatrix} A_{11}^{-1} & -A_{11}^{-1} A_{12} S^{-1} \\ 0 & S^{-1} \end{pmatrix}$, and that of the first is $\begin{pmatrix} I & 0 \\ -A_{21} A_{11}^{-1} & I \end{pmatrix}$. Multiply them in the reverse order. The block $(2, 2)$ of the product is $S^{-1}$.
3. The product is
$$ A^{-1} = \begin{pmatrix} A_{11}^{-1} + A_{11}^{-1} A_{12} S^{-1} A_{21} A_{11}^{-1} & -A_{11}^{-1} A_{12} S^{-1} \\ -S^{-1} A_{21} A_{11}^{-1} & S^{-1} \end{pmatrix} . $$
:::

::: solution exr:luc-lean-lu
`Matrix.mul_fin_two` writes the product of two matrices of order 2 entry by entry, and `norm_num` checks the eight rational identities.

```lean
import Mathlib

theorem lu_four_three :
    !![(4 : ℚ), 3; 6, 3] = !![(1 : ℚ), 0; 3 / 2, 1] * !![(4 : ℚ), 3; 0, -3 / 2] := by
  rw [Matrix.mul_fin_two]
  norm_num

theorem lu_four_three_pivot :
    !![(0 : ℚ), 1; 1, 0] * !![(4 : ℚ), 3; 6, 3] = !![(1 : ℚ), 0; 2 / 3, 1] * !![(6 : ℚ), 3; 0, 1] := by
  rw [Matrix.mul_fin_two, Matrix.mul_fin_two]
  norm_num
```
:::

::: solution exr:luc-refinement-steps
1. The theorem gives $\lVert e_{k + 1} \rVert \le c \lVert e_k \rVert + \beta$. By induction $\lVert e_k \rVert \le c^{k} \lVert e_0 \rVert + \beta (1 + c + \dots + c^{k - 1}) = c^{k} \lVert e_0 \rVert + \beta (1 - c^{k})/(1 - c)$.
2. $c = 0.05/0.95 = 1/19 \approx 0.0526$, and the limit is $(10^{-15} + 0.95 \cdot 10^{-16})/0.9 \approx 1.22 \cdot 10^{-15}$. The bound is below $10^{-14}$ when $c^{k} \cdot 10^{-3}$ is below about $8.8 \cdot 10^{-15}$. For $k = 8$, $c^{8} \cdot 10^{-3} \approx 5.9 \cdot 10^{-14}$ is too large, and for $k = 9$ the bound is $4.3 \cdot 10^{-15}$. So $k = 9$.
3. The bound $\lVert A^{-1} E_k \rVert \le \lVert A^{-1} \rVert \lVert E_k \rVert$ is reached only if $E_k$ maps $e_k$ into the direction that $A^{-1}$ stretches most, and if all rounding errors in $E_k$ add up with the same sign. Neither happens in practice: $\lVert E_k \rVert$ is usually far below $\gamma_{3n}^{f} \lVert \lvert \hat{L} \rvert \lvert \hat{U} \rvert \rVert$, as @sec:bks-precision explains for sums, and $E_k e_k$ has only a part of its size in the bad direction.
:::

::: solution exr:luc-hager-sign
1. At $x = e_j$, $y = B e_j = d_j D C e_j$, and $C e_j$ has positive entries, so $\xi = d_j d$. Then $z = B^{\mathsf T} \xi = d_j D C^{\mathsf T} D d = d_j D C^{\mathsf T} \mathbf{1}$, since $D d = \mathbf{1}$. So $\lvert z_l \rvert = \sum_i c_{il} = \lVert B e_l \rVert_1$, and $z^{\mathsf T} e_j = z_j = \lVert B e_j \rVert_1$. The test $\lVert z \rVert_\infty \le z_j$ holds exactly when column $j$ has the largest 1-norm. If it fails, the method moves to a column $l$ with the largest 1-norm, and the same computation at $e_l$ shows that it stops there with $\gamma = \lVert B \rVert_1$.
2. If the signs of $y = B x$ are $s d$ with $s = \pm 1$, then $\xi = s d$ and $z = s D C^{\mathsf T} \mathbf{1}$, so again $\lvert z_l \rvert = \lVert B e_l \rVert_1$. The method stops at $x$ only if $z^{\mathsf T} x = \frac{1}{n} \sum_l s d_l \lVert B e_l \rVert_1$ equals the largest column norm. That needs $s d_l = 1$ for all $l$ and all column norms equal, and then $\gamma = \lVert B x \rVert_1 = z^{\mathsf T} x = \lVert B \rVert_1$. Otherwise it moves to a column of largest norm and stops there by part 1, at the second step. When $D = I$, $y = C x$ has positive entries, so its signs are $d = \mathbf{1}$.
3. $y = B (\frac12, \frac12) = (1, 1)$, $\gamma = 2$, $\xi = (1, 1)$ and $z = (2, 2)$. Since $\lVert z \rVert_\infty = 2 = z^{\mathsf T} x$, the method stops with $\gamma = 2$, while the column sums of $\lvert B \rvert$ are 4. Here $d = (1, -1)$, and the signs $(1, 1)$ of $y$ are not $\pm d$. Near $x$ on the face $x_1 + x_2 = 1$, $f(x') = 2(x_1' + x_2')$ is constant, so $x$ is a local maximum that is not global. Higham's vector gives $B v = (5, -7)$ and $\lVert B v \rVert_1 / \lVert v \rVert_1 = 12/3 = 4 = \lVert B \rVert_1$.
:::

::: solution exr:luc-blocked-order
1. Use induction over the panels. In the unblocked form, column $j$ receives at steps $t = 1, \dots, k - 1$ the subtractions $- l_{it} u_{tj}$, one step at a time. In the blocked form, the panel of columns $k$ to $e - 1$ was part of $A_{22}$ in every earlier block step. Each update $A_{22} - L_{21} U_{12}$ applied the subtractions of its block to it for $t$ in increasing order. So before the panel is factored, its columns have received the same subtractions in the same order and hold the same numbers. Inside the panel the unblocked loops run, so the pivot searches see the same numbers and choose the same rows. The row exchanges act on whole rows in both forms.
2. An entry $(i, j)$ in a column $j \ge e$ to the right of the panel receives the subtractions for $t = k, \dots, e - 1$. If $i < e$ it gets them in the solve for $U_{12}$, in the order $t = k, \dots, i - 1$, with the final values $u_{tj}$ of the rows above it. If $i \ge e$ it gets them in the update, in the order $t = k, \dots, e - 1$, with the final $u_{tj}$ of $U_{12}$. In the unblocked form it gets them at steps $t = k, \dots, \min(i, e) - 1$, with the same $u_{tj}$ and the same multipliers $l_{it}$.
3. Each operation of IEEE arithmetic rounds its exact result in a fixed way, so the same operation on the same numbers gives the same result, and by induction all numbers agree. A fused multiply-add rounds $a - l u$ once instead of twice. If one form fuses and the other does not, the factors can differ in the last bits, and a near tie in a pivot search can then even choose a different row. Go allows the compiler to fuse $x y + z$ on some processors, and an explicit conversion `float64(x*y)` prevents it.
:::

::: solution exr:luc-rook-search
1. $B = \begin{pmatrix} 1 & 2 & 0 & 0 \\ 0 & 3 & 4 & 0 \\ 0 & 0 & 5 & 6 \\ 0 & 0 & 0 & 7 \end{pmatrix}$. The scans of column 1, row 1, column 2, row 2, column 3, row 3 and column 4 move to the entries 1, 2, 3, 4, 5, 6 and 7. The scan of row 4 finds no larger entry. That is 8 scans, and the pivot is 7.
2. Every scan after the first either moves to a strictly larger entry or ends the search, so the sizes of the current entries increase strictly. Suppose column $c$ is scanned twice. The first scan moved to the largest entry of column $c$, of size $s$, and every later current entry is larger than $s$. But the second scan starts from a current entry in column $c$, whose size is at most $s$. This is a contradiction. The same holds for rows. So there are at most $m$ scans of columns and $m$ of rows.
3. A scan of an active block of order $m$ costs $m - 1$ comparisons, so a step costs at most $2m(m - 1)$ and the whole factorization at most $\sum_{m \le n} 2m(m - 1) \approx \frac23 n^{3}$. The upper bidiagonal matrix of order $n$ with $b_{ii} = 2i - 1$ and $b_{i, i + 1} = 2i$ needs $2n$ scans at the first step, by the argument of part 1.
:::

::: solution exr:luc-complete-conjecture
1. Row and column exchanges of a Hadamard matrix give a Hadamard matrix $G$, so it suffices to consider elimination without exchanges on $G$, assuming that it runs to the end. The last pivot is $u_{nn} = \det G/\det G_{n - 1}$, where $G_{n - 1}$ is the leading block of order $n - 1$. By Cramer's rule, $(G^{-1})_{nn} = \det G_{n - 1}/\det G$. Since $G^{-1} = G^{\mathsf T}/n$, $(G^{-1})_{nn} = g_{nn}/n = \pm 1/n$, so $u_{nn} = \pm n$ and $\rho_n \ge n$, since all entries of $G$ have size 1. For $n = 2$, $\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$ gives $u_{22} = -1 - 1 = -2$. For the Hadamard matrix of order 4 with rows $(1, 1, 1, 1)$, $(1, -1, 1, -1)$, $(1, 1, -1, -1)$ and $(1, -1, -1, 1)$, complete pivoting gives the pivots $1, -2, -2, 4$.
2. Gould wrote the search as a problem of constrained optimization [@gould1991]. The unknowns are the entries of the matrix, and the objective is the last pivot. The constraints say that the entries have size at most 1 and that complete pivoting takes the diagonal entry at each step. He solved it numerically and found a matrix of order 13 with $\rho_{13} = 13.0205$. He also found matrices with $\rho_n > n$ for $n = 14$, 15 and 16. At the optimum many constraints hold with equality: the pivot ties with other entries. A rounding error can then change the order of the pivots, so the result of floating point arithmetic is not a proof. The check in exact arithmetic needed a small change of the rounded data, and then confirmed a growth above 13 [@edelman1992]. Higham tells the story in Section 9.4 of [@higham2002].
3. $f(13) \approx 30.9$, more than twice 13.02. The truth for $n = 13$ lies between the two numbers.
:::

::: solution exr:luc-benoit
1. If $A x = b$, then $x = x_0 + w$ with $x_0 = A^{\mathsf T} y$ and $w$ in the null space of $A$, which is orthogonal to the range of $A^{\mathsf T}$. So $\lVert x \rVert_2^{2} = \lVert x_0 \rVert_2^{2} + \lVert w \rVert_2^{2}$ is least for $w = 0$. The condition $A x_0 = b$ reads $A A^{\mathsf T} y = b$.
2. $A A^{\mathsf T}$ is symmetric, and $y^{\mathsf T} A A^{\mathsf T} y = \lVert A^{\mathsf T} y \rVert_2^{2} > 0$ for $y \ne 0$, because $A^{\mathsf T}$ has rank $m$ and so trivial null space. The steps are: form $G = A A^{\mathsf T}$; factor $G = L L^{\mathsf T}$ by @alg:cholesky; solve $L z = b$ and $L^{\mathsf T} y = z$; and set $x = A^{\mathsf T} y$.
3. Forming $G$ takes $\frac12 m(m + 1)$ inner products of length $n$, about $\frac12 m^{2} n$ multiplications. Cholesky's method takes about $\frac16 m^{3}$, and elimination that ignores the symmetry about $\frac13 m^{3}$. The solves and $x = A^{\mathsf T} y$ take $O(m^{2} + m n)$. For $m \ll n$ forming $G$ dominates. For $m = n$ it takes $\frac12 n^{3}$, more than the factorization, and the symmetry halves the cost of the factorization.
:::

::: solution exr:luc-growth-compute
The test `TestRandomGrowth` gives the mean growth factors $5.5$, $3.25$ and $2.29$ for partial, rook and complete pivoting at $n = 100$, as in @sec:luc-pivoting, and the program of the figure gives $6.27$, $3.41$ and $2.31$. The slopes of $\log \rho_n$ against $\log n$ from $n = 10$ to 500 are about 0.55, 0.46 and 0.39. They are a little below the rates $\frac23$ and $\frac12$ that Trefethen and Schreiber observed. Rook pivoting takes about 2.5 to 3.1 scans per step for $n$ from 10 to 200. So its search costs about three times that of partial pivoting, $O(n^{2})$ comparisons in all, against the $\frac13 n^{3}$ of complete pivoting.
:::
