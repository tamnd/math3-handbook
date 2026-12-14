---
title: Solutions
---

## Check yourself

::: answer chk:inconsistent-systems
1. The mean $3$. The errors are $-2$, $-1$ and $3$, so the least sum is $4 + 1 + 9 = 14$.
2. The point $(0, 0)$ gives $c = 0$, and $(1, 1)$ then gives $d = 1$. The point $(2, 1)$ asks for $c + 2d = 1$, but $c + 2d = 2$.
3. Then $A^{\mathsf T}\mathbf{b} = \mathbf{0}$ and $\mathbf{p} = \mathbf{0}$. The least squares solutions are the $\mathbf{x}$ with $A\mathbf{x} = \mathbf{0}$, that is the null space $N(A)$, and $\mathbf{x} = \mathbf{0}$ is one of them.
:::

::: answer chk:normal-equations
1. $A$ has the rows $(1, 0)$, $(0, 1)$ and $(1, 1)$, and $\mathbf{b} = (1, 1, 0)$. The normal equations are $2x_1 + x_2 = 1$ and $x_1 + 2x_2 = 1$, so $\hat{\mathbf{x}} = (\tfrac13, \tfrac13)$.
2. $(A^{\mathsf T}A)^{\mathsf T} = A^{\mathsf T}(A^{\mathsf T})^{\mathsf T} = A^{\mathsf T}A$ by @prop:transpose-product.
3. The solutions form $\hat{\mathbf{x}} + N(A)$, and $\dim N(A) = 3 - 2 = 1$ by @thm:rank-nullity. So they form a line in $\mathbb{R}^3$.
4. $A^{\mathsf T}A = \begin{bmatrix} 4 & 2 \\ 2 & 2 \end{bmatrix}$ has the determinant $4$, so the area is $2$.
:::

::: answer chk:fitting
1. $\bar t = 1$ and $\bar y = \tfrac23$. The sums are $\sum (t_i - \bar t)(y_i - \bar y) = \tfrac23 + 0 + \tfrac13 = 1$ and $\sum (t_i - \bar t)^2 = 2$, so $\hat d = \tfrac12$, $\hat c = \tfrac16$, and the line is $y = \tfrac16 + \tfrac12 t$.
2. The first normal equation says that the residuals add up to 0, and division by $m$ gives $\bar y - \hat c - \hat d\,\bar t = 0$.
3. The rows are $(1, t_i, t_i^2)$: $(1, -1, 1)$, $(1, 0, 0)$, $(1, 1, 1)$ and $(1, 2, 4)$.
4. The rows $(2x_i, 2y_i, 1)$ and the right sides $x_i^2 + y_i^2$ give $c = 0$, $4a + c = 4$, $4b + c = 4$ and $4a + 4b + c = 8$. This system has the exact solution $a = b = 1$ and $c = 0$: the four points lie on the circle with center $(1, 1)$ and radius $\sqrt2$.
:::

::: answer chk:least-squares-qr
1. $Q^{\mathsf T}\mathbf{b} = \tfrac12(1 + 0 + 1 + 2, 1 - 0 + 1 - 2) = (2, 0)$. Back substitution in $2x_1 + x_2 = 2$, $x_2 = 0$ gives $\hat{\mathbf{x}} = (1, 0)$.
2. $\lVert \mathbf{c}_2 \rVert^2$ is the least sum of squared errors, and it is $0$ when $\mathbf{b}$ is in $C(A)$. So $\mathbf{c}_2 = \mathbf{0}$.
3. Next to $1$, the double precision numbers are spaced $2^{-52} \approx 2.2 \cdot 10^{-16}$ apart. The number $1 + 10^{-16}$ is less than half a space above $1$, so it rounds to $1$. The number $1 + 10^{-8}$ is millions of spaces above $1$.
:::

::: answer chk:approximation
1. $\mathbf{c}_0 = (1, 1, 1, 1)$, $\mathbf{c}_1 = (1, 0, -1, 0)$ and $\mathbf{s}_1 = (0, 1, 0, -1)$. The three dot products are $1 - 1 = 0$, $1 - 1 = 0$ and $0$.
2. $a_0 = \tfrac14(1 + 2 + 3 + 2) = 2$, $a_1 = \tfrac24(1 - 3) = -1$ and $b_1 = \tfrac24(2 - 2) = 0$.
3. The vectors are orthogonal, so the coefficient of each one is $(\mathbf{f} \cdot \mathbf{v})/(\mathbf{v} \cdot \mathbf{v})$, which does not depend on the other vectors.
:::

::: answer chk:conditioning
1. $\lVert A\mathbf{x} \rVert^2 = 4x_1^2 + 0.0001x_2^2$, so $\sigma_{\max} = 2$, $\sigma_{\min} = 0.01$ and $\kappa(A) = 200$.
2. When $\mathbf{b}$ is orthogonal to $C(A)$, that is when $A^{\mathsf T}\mathbf{b} = \mathbf{0}$. Then $\hat{\mathbf{x}} = \mathbf{0}$ if the columns are independent, and the relative bound says nothing.
3. QR loses about 6 of the 16 digits and keeps about 10. The normal equations lose about 12 and keep about 4.
:::

## Exercises

::: solution exr:lsq-normal-small
1. $A^{\mathsf T}A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ and $A^{\mathsf T}\mathbf{b} = (5, 6)$, so $\hat{\mathbf{x}} = (\tfrac43, \tfrac73)$ and $\mathbf{r} = (-\tfrac13, -\tfrac13, \tfrac13)$. Check: $-\tfrac13 + \tfrac13 = 0$ twice.
2. $A^{\mathsf T}A = \begin{bmatrix} 4 & 6 \\ 6 & 14 \end{bmatrix}$ and $A^{\mathsf T}\mathbf{b} = (11, 23)$, so $\hat{\mathbf{x}} = (\tfrac45, \tfrac{13}{10})$ and $\mathbf{r} = (-0.4, 0.2, -0.1, 0.3)$. Check: the entries add up to 0, and $2(-0.4) + 0 - 0.1 + 3(0.3) = 0$.
3. $A^{\mathsf T}A = 9$ and $A^{\mathsf T}\mathbf{b} = 9$, so $\hat x = 1$ and $\mathbf{r} = (2, -2, 1)$. Check: $2 - 4 + 2 = 0$.
:::

::: solution exr:lsq-regression-points
1. $\bar t = 2$, $\bar y = \tfrac83$, $\hat d = 3/2$ and $\hat c = -\tfrac13$. The line is $y = -\tfrac13 + \tfrac32 t$, with the residuals $-\tfrac16$, $\tfrac13$, $-\tfrac16$ and the sum of squares $\tfrac16$.
2. $\bar t = 0.5$, $\bar y = 2$, $\hat d = 7/5 = 1.4$ and $\hat c = 1.3$. The line is $y = 1.3 + 1.4t$, with the residuals $0.1$, $-0.3$, $0.3$, $-0.1$ and the sum of squares $0.2$.
3. $\bar t = 2$, $\bar y = 2$, $\hat d = -13/10 = -1.3$ and $\hat c = 4.6$. The line is $y = 4.6 - 1.3t$, with the residuals $0.4$, $-0.3$, $0$, $-0.7$, $0.6$ and the sum of squares $1.1$.
:::

::: solution exr:lsq-is-solution
$A^{\mathsf T}\mathbf{r}$ has the entries $r_1 + r_2 + r_3$ and $r_2 + 2r_3$.

1. $\mathbf{x} = (1, 1)$: $\mathbf{r} = (-1, 1, 0)$ and $A^{\mathsf T}\mathbf{r} = (0, 1)$. Not a least squares solution.
2. $\mathbf{x} = (\tfrac12, \tfrac32)$: $\mathbf{r} = (-\tfrac12, 1, -\tfrac12)$ and $A^{\mathsf T}\mathbf{r} = (0, 0)$. A least squares solution, and the only one, since the columns are independent.
3. $\mathbf{x} = (0, 2)$: $\mathbf{r} = (0, 1, -1)$ and $A^{\mathsf T}\mathbf{r} = (0, -1)$. Not a least squares solution.
:::

::: solution exr:lsq-through-origin
$\mathbf{t} \cdot \mathbf{y} = 0.9 + 4.2 + 8.7 + 16.8 = 30.6$ and $\mathbf{t} \cdot \mathbf{t} = 30$, so $\hat d = 1.02$. The residuals are $-0.12$, $0.06$, $-0.16$ and $0.12$, with the sum of squares $0.058$. The full regression line is $y = -0.15 + 1.07t$, with the residuals $-0.02$, $0.11$, $-0.16$, $0.07$ and the sum of squares $0.043$. The full fit is never worse, since the lines through the origin are among all the lines: it minimizes over a larger set.
:::

::: solution exr:lsq-parabola
$A$ has the rows $(1, -1, 1)$, $(1, 0, 0)$, $(1, 1, 1)$ and $(1, 2, 4)$, and
$$ A^{\mathsf T}A = \begin{bmatrix} 4 & 2 & 6 \\ 2 & 6 & 8 \\ 6 & 8 & 18 \end{bmatrix}, \qquad A^{\mathsf T}\mathbf{y} = \begin{bmatrix} 7 \\ 7 \\ 19 \end{bmatrix} . $$
The solution is $(c_0, c_1, c_2) = (\tfrac{3}{20}, -\tfrac{11}{20}, \tfrac54)$. The residuals are $\tfrac{1}{20}$, $-\tfrac{3}{20}$, $\tfrac{3}{20}$ and $-\tfrac{1}{20}$, with the sum of squares $\tfrac{1}{20}$. The regression line $y = 1.4 + 0.7t$ has the sum $6.3$. A line is a parabola with $c_2 = 0$, so the best parabola is at least as good.
:::

::: solution exr:lsq-projection-matrix
1. $A^{\mathsf T}A = \begin{bmatrix} 3 & 3 \\ 3 & 5 \end{bmatrix}$ and $(A^{\mathsf T}A)^{-1} = \tfrac16\begin{bmatrix} 5 & -3 \\ -3 & 3 \end{bmatrix}$, so
$$ P = \frac16\begin{bmatrix} 5 & 2 & -1 \\ 2 & 2 & 2 \\ -1 & 2 & 5 \end{bmatrix} . $$
It is symmetric, and multiplying out gives $P^2 = P$.
2. $I - P = \tfrac16\begin{bmatrix} 1 & -2 & 1 \\ -2 & 4 & -2 \\ 1 & -2 & 1 \end{bmatrix} = \mathbf{u}\mathbf{u}^{\mathsf T}/(\mathbf{u}^{\mathsf T}\mathbf{u})$ with $\mathbf{u} = (1, -2, 1)$. The vector $\mathbf{u}$ is orthogonal to both columns, and $C(A)^{\perp}$ has dimension $3 - 2 = 1$, so it is the line through $\mathbf{u}$.
3. $P\mathbf{b} = (\tfrac12, 2, \tfrac72)$ and $(I - P)\mathbf{b} = (-\tfrac12, 1, -\tfrac12)$, as in @exr:lsq-is-solution.
:::

::: solution exr:lsq-weighted
1. The new system has the matrix $W^{1/2}A$ and the right side $W^{1/2}\mathbf{b}$, where $W^{1/2}$ is diagonal with the entries $\sqrt{w_i}$. Its residual has the entries $\sqrt{w_i}\,r_i$, and the squared length $\sum w_i r_i^2$. Its normal equations are $(W^{1/2}A)^{\mathsf T}W^{1/2}A\hat{\mathbf{x}} = (W^{1/2}A)^{\mathsf T}W^{1/2}\mathbf{b}$, that is $A^{\mathsf T}WA\hat{\mathbf{x}} = A^{\mathsf T}W\mathbf{b}$.
2. The weighted mean $(5.1 + 4.9 + 2 \cdot 5.3)/4 = 5.15$.
3. The residual of $2x = 6$ is $2(3 - x)$, and its square is $4(3 - x)^2$. So it is $x = 3$ with the weight 4, and the weighted mean is $(1 \cdot 1 + 4 \cdot 3)/5 = 2.6$.
:::

::: solution exr:lsq-qr-hand
1. $r_{11} = 3$ and $\mathbf{q}_1 = \tfrac13(1, 2, 2)$. Then $r_{12} = \mathbf{q}_1 \cdot (3, 0, 3) = 3$, $\mathbf{v}_2 = (3, 0, 3) - (1, 2, 2) = (2, -2, 1)$, $r_{22} = 3$ and $\mathbf{q}_2 = \tfrac13(2, -2, 1)$.
2. $Q^{\mathsf T}\mathbf{b} = (\tfrac53, \tfrac13)$. Then $3x_2 = \tfrac13$ gives $x_2 = \tfrac19$, and $3x_1 + 3x_2 = \tfrac53$ gives $x_1 = \tfrac49$. The normal equations $9x_1 + 9x_2 = 5$, $9x_1 + 18x_2 = 6$ give the same.
3. $3 - \tfrac{25}{9} - \tfrac19 = \tfrac19$. With the full orthogonal $Q$, $\lVert Q^{\mathsf T}\mathbf{b} \rVert^2 = \lVert \mathbf{b} \rVert^2$, so $\lVert \mathbf{c}_2 \rVert^2 = \lVert \mathbf{b} \rVert^2 - \lVert \mathbf{c}_1 \rVert^2$. Check: $\mathbf{r} = (\tfrac29, \tfrac19, -\tfrac29)$ has $\lVert \mathbf{r} \rVert^2 = \tfrac19$.
:::

::: solution exr:lsq-exponential
1. The data $\ln 2 = 0.693$, $\ln 3 = 1.099$ and $\ln 7 = 1.946$ at $t = 0, 1, 2$ give $\hat k = (1.946 - 0.693)/2 = 0.626$ and $\ln C = 1.246 - 0.626 = 0.620$, so $C = 1.86$ and $y \approx 1.86\,e^{0.626t}$.
2. A small change $\delta y$ changes $\ln y$ by about $\delta y / y$. So an error of a given size in $y$ counts more in $\ln y$ when $y$ is small. The log fit is close to a weighted fit of $y$ with the weights $1/y_i^2$.
:::

::: solution exr:lsq-fourier-small
1. With $\cos t_k = 1, \tfrac12, -\tfrac12, -1, -\tfrac12, \tfrac12$ and $\cos 2t_k = 1, -\tfrac12, -\tfrac12, 1, -\tfrac12, -\tfrac12$: $a_0 = \tfrac86 = \tfrac43$, $a_1 = \tfrac26(3 - 1) = \tfrac23$ and $a_2 = \tfrac26(3 - 1) = \tfrac23$. The sines give $b_1 = b_2 = 0$, because the samples $f(t_k)$ and $f(t_{6-k})$ are equal and the sines there are opposite.
2. $\lVert \mathbf{f} \rVert^2 = 14$ and $6a_0^2 = \tfrac{32}{3}$. Degree 1: $14 - \tfrac{32}{3} - 3 \cdot \tfrac49 = 2$. Degree 2: $2 - \tfrac43 = \tfrac23$.
3. The rest is $\tfrac13\mathbf{c}_3$: at $t_0$ the fit is $\tfrac43 + \tfrac23 + \tfrac23 = \tfrac83$ and $3 - \tfrac83 = \tfrac13$, and so on with alternating signs. The coefficient is $(\mathbf{f} \cdot \mathbf{c}_3)/(\mathbf{c}_3 \cdot \mathbf{c}_3) = \tfrac26$, and $\mathbf{c}_3 \cdot \mathbf{c}_3 = N$, not $N/2$, because $\cos^2(3t_k) = 1$ at each sample.
:::

::: solution exr:lsq-gram-volume
$A^{\mathsf T}A = \begin{bmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix}$ has the determinant $2 \cdot 3 - 1 \cdot 1 + 1 \cdot (-1) = 4$, so the volume is $2$. For the face, $2 \cdot 2 - 1^2 = 3$, and the area is $\sqrt3$.
:::

::: solution exr:lsq-condition-diagonal
1. $\lVert A\mathbf{x} \rVert^2 = 4x_1^2 + \tfrac14 x_2^2$, so $\sigma_{\max} = 2$, $\sigma_{\min} = \tfrac12$ and $\kappa(A) = 4$.
2. $\hat{\mathbf{x}} = (1, 0)$ and $\mathbf{p} = (2, 0, 0)$. The change gives $\delta\hat{\mathbf{x}} = (0, 0.02)$. The left side of @eq:lsq-sensitivity is $0.02$, and the right side is $4 \cdot 0.01/2 = 0.02$.
3. If the columns are orthogonal with the length $L$, then $\lVert A\mathbf{x} \rVert^2 = \sum_j x_j^2 L^2 = L^2\lVert \mathbf{x} \rVert^2$, so every stretch is $L$, and $\kappa(A) = L/L = 1$.
:::

::: hint exr:lsq-normal-proof
The expansion is $\lVert \mathbf{r} - A\mathbf{y} \rVert^2 = \lVert \mathbf{r} \rVert^2 - 2\,\mathbf{y} \cdot A^{\mathsf T}\mathbf{r} + \lVert A\mathbf{y} \rVert^2$. If $A^{\mathsf T}\mathbf{r} = \mathbf{0}$, the middle term vanishes. If not, take $\mathbf{y} = s\,A^{\mathsf T}\mathbf{r}$ with a small $s > 0$: the middle term is $-2s\lVert A^{\mathsf T}\mathbf{r} \rVert^2$ and the last is $s^2$ times a constant.
:::

::: hint exr:lsq-ata-proof
1. See the proof of @thm:ata-invertible: $A^{\mathsf T}A\mathbf{x} = \mathbf{0}$ gives $\lVert A\mathbf{x} \rVert^2 = \mathbf{x}^{\mathsf T}A^{\mathsf T}A\mathbf{x} = 0$.
2. Both matrices have $n$ columns.
3. $C(A^{\mathsf T}A) \subseteq C(A^{\mathsf T})$ because $A^{\mathsf T}A\mathbf{x} = A^{\mathsf T}(A\mathbf{x})$. Both have the dimension $\operatorname{rank} A$, by part 2 and by $\operatorname{rank} A^{\mathsf T} = \operatorname{rank} A$.
:::

::: hint exr:lsq-mean-minimizes
1. Write $b_i - x = (b_i - \bar b) - (x - \bar b)$ and use $\sum (b_i - \bar b) = 0$.
2. The projection of $\mathbf{b}$ on the line through $\mathbf{1}$ is $\frac{\mathbf{b} \cdot \mathbf{1}}{\mathbf{1} \cdot \mathbf{1}}\mathbf{1} = \bar b\,\mathbf{1}$.
3. With $\bar t = 0$, $\mathbf{1} \cdot \mathbf{t} = m\bar t = 0$, and $A^{\mathsf T}A$ is diagonal.
:::

::: hint exr:lsq-residual-fit
1. $\mathbf{p}$ lies in $C(A)$ and $\mathbf{r}$ in $C(A)^{\perp}$. Then use the theorem of Pythagoras.
2. If $\mathbf{1}$ is in $C(A)$, then $\mathbf{1} \cdot \mathbf{r} = 0$.
3. Try the points $(1, 1)$ and $(2, 1)$: the slope is $\tfrac35$.
:::

::: hint exr:lsq-history
1. Legendre: a simple rule that balances the errors and gives the mean for one unknown. Gauss: the most probable values when the errors follow the normal law.
2. Gauss asked which law of errors makes the mean the most probable value, and found the normal law. With that law the most probable values make $\sum r_i^2$ least, by the exponent of the density.
3. Look at Stigler's discussion of Gauss's notebooks, his letters and the reports of other astronomers.
:::

::: hint exr:lsq-outlier
1. By @eq:lsq-regression-line the bad reading moves the slope by $20(t_9 - \bar t)/\sum (t_i - \bar t)^2 = 20 \cdot 4.5/82.5 \approx 1.1$.
2. There are 45 pairs. The best of them barely moves when $y_9$ changes, since it can pass through two good points and pay $|r_9|$ only once.
3. In least squares the effect of one point grows without bound with its error. In least absolute deviations it is bounded.
:::
