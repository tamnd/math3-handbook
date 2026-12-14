---
title: Exercises
---

::: exercise exr:lsq-normal-small {level=1}
Write the normal equations, find the least squares solution $\hat{\mathbf{x}}$ and the residual $\mathbf{r}$, and check that $A^{\mathsf T}\mathbf{r} = \mathbf{0}$.

1. $A = \begin{bmatrix} 1 & 0 \\ 0 & 1 \\ 1 & 1 \end{bmatrix}$ and $\mathbf{b} = (1, 2, 4)$.
2. $A = \begin{bmatrix} 1 & 2 \\ 1 & 0 \\ 1 & 1 \\ 1 & 3 \end{bmatrix}$ and $\mathbf{b} = (3, 1, 2, 5)$.
3. $A$ is the single column $(1, 2, 2)$ and $\mathbf{b} = (3, 0, 3)$.
:::

::: exercise exr:lsq-regression-points {level=1}
Find the regression line $y = \hat c + \hat d\,t$ of the points, with the formulas @eq:lsq-regression-line, and the sum of the squared residuals.

1. $(1, 1)$, $(2, 3)$ and $(3, 4)$.
2. $(-1, 0)$, $(0, 1)$, $(1, 3)$ and $(2, 4)$.
3. $(0, 5)$, $(1, 3)$, $(2, 2)$, $(3, 0)$ and $(4, 0)$.
:::

::: exercise exr:lsq-is-solution {level=1}
Let $A$ have the columns $(1, 1, 1)$ and $(0, 1, 2)$, and let $\mathbf{b} = (0, 3, 3)$. Decide which of $\mathbf{x} = (1, 1)$, $\mathbf{x} = (\tfrac12, \tfrac32)$ and $\mathbf{x} = (0, 2)$ is a least squares solution, without solving the normal equations. Use the test $A^{\mathsf T}(\mathbf{b} - A\mathbf{x}) = \mathbf{0}$.
:::

::: exercise exr:lsq-through-origin {level=1}
Hooke's law says that a spring with no weight has length 0 beyond its rest length, so the stretch is $y = d\,t$ for the weight $t$. Fit this model to the data $(1, 0.9)$, $(2, 2.1)$, $(3, 2.9)$ and $(4, 4.2)$ with @ex:lsq-through-origin. Then fit $y = c + d\,t$ as well and compare the two sums of squared residuals. Which is smaller, and why must it be?
:::

::: exercise exr:lsq-parabola {level=2}
Fit a parabola $y = c_0 + c_1 t + c_2 t^2$ to the points $(-1, 2)$, $(0, 0)$, $(1, 1)$ and $(2, 4)$. Write $A$, $A^{\mathsf T}A$ and $A^{\mathsf T}\mathbf{y}$, solve the normal equations, and find the sum of the squared residuals. Why is it smaller than the sum for the regression line of the same points?
:::

::: exercise exr:lsq-projection-matrix {level=2}
Let $A$ have the columns $(1, 1, 1)$ and $(0, 1, 2)$.

1. Compute $P = A(A^{\mathsf T}A)^{-1}A^{\mathsf T}$, and check that $P^2 = P$ and $P^{\mathsf T} = P$.
2. Compute $I - P$ and show that it is the projection matrix on the line through $(1, -2, 1)$. Why is that line $C(A)^{\perp}$?
3. Use $P$ to find the fit $A\hat{\mathbf{x}}$ and the residual for $\mathbf{b} = (0, 3, 3)$.
:::

::: exercise exr:lsq-weighted {level=2}
In weighted least squares the equation $i$ has a weight $w_i > 0$, and $\hat{\mathbf{x}}$ makes $\sum_i w_i r_i^2$ least. Let $W$ be the diagonal matrix of the weights.

1. Multiply equation $i$ by $\sqrt{w_i}$, and show that the ordinary least squares solution of the new system makes $\sum w_i r_i^2$ least. Deduce the weighted normal equations $A^{\mathsf T}WA\hat{\mathbf{x}} = A^{\mathsf T}W\mathbf{b}$.
2. Find the weighted least squares solution of $x = 5.1$, $x = 4.9$, $x = 5.3$ with the weights $1$, $1$ and $2$.
3. Explain the result of @pit:lsq-scaling with weights: which weight does the equation $2x = 6$ give to $x = 3$?
:::

::: exercise exr:lsq-qr-hand {level=2}
Let $A$ have the columns $(1, 2, 2)$ and $(3, 0, 3)$, and let $\mathbf{b} = (1, 1, 1)$.

1. Find $A = QR$ by Gram-Schmidt.
2. Solve $R\hat{\mathbf{x}} = Q^{\mathsf T}\mathbf{b}$, and check the answer with the normal equations.
3. Find the least sum of squared errors as $\lVert \mathbf{b} \rVert^2 - \lVert Q^{\mathsf T}\mathbf{b} \rVert^2$, and explain this formula with @eq:lsq-qr-split.
:::

::: exercise exr:lsq-exponential {level=2}
A quantity grows like $y = C e^{kt}$. The data are $(0, 2)$, $(1, 3)$ and $(2, 7)$.

1. Take logarithms to get the linear model $\ln y = \ln C + k\,t$, and fit it by a regression line. Give $C$ and $k$ to three digits.
2. The fit of part 1 makes the errors of $\ln y$ small, not those of $y$. Explain why it gives more weight to the small values of $y$ than a fit of $y$ itself would.
:::

::: exercise exr:lsq-fourier-small {level=2}
Take $N = 6$ and the samples $\mathbf{f} = (3, 1, 1, 1, 1, 1)$ at $t_k = k\pi/3$.

1. Find the discrete Fourier coefficients $a_0$, $a_1$, $b_1$, $a_2$ and $b_2$.
2. Find the sum of squared errors of the best trigonometric polynomials of degree 1 and of degree 2, with @thm:lsq-best-trigonometric.
3. The rest of $\mathbf{f}$ after degree 2 is a multiple of $\mathbf{c}_3 = (1, -1, 1, -1, 1, -1)$. Find the multiple, and explain with @pit:lsq-aliasing why the coefficient of $\mathbf{c}_3$ is $\frac{1}{N}\mathbf{f} \cdot \mathbf{c}_3$ and not $\frac{2}{N}\mathbf{f} \cdot \mathbf{c}_3$.
:::

::: exercise exr:lsq-gram-volume {level=2}
Find the 3-dimensional volume of the parallelotope in $\mathbb{R}^4$ with the edges $(1, 0, 0, 1)$, $(0, 1, 0, 1)$ and $(0, 0, 1, 1)$ by @prop:lsq-gram-determinant. Then find the area of the face with the first two edges, and check it with the formula $\lVert \mathbf{a}_1 \rVert^2\lVert \mathbf{a}_2 \rVert^2 - (\mathbf{a}_1 \cdot \mathbf{a}_2)^2$.
:::

::: exercise exr:lsq-condition-diagonal {level=2}
Let $A$ have the columns $(2, 0, 0)$ and $(0, \tfrac12, 0)$.

1. Find $\sigma_{\max}$, $\sigma_{\min}$ and $\kappa(A)$.
2. For $\mathbf{b} = (2, 0, 1)$ find $\hat{\mathbf{x}}$ and $\mathbf{p}$. For $\delta\mathbf{b} = (0, 0.01, 0)$ find $\delta\hat{\mathbf{x}}$, and show that @eq:lsq-sensitivity holds with equality.
3. Show that a matrix whose columns are orthogonal and all of the same length has $\kappa(A) = 1$.
:::

::: exercise exr:lsq-normal-proof {level=3 lean=true}
Prove @thm:normal-equations without @prop:lsq-projection. Let $\mathbf{r} = \mathbf{b} - A\hat{\mathbf{x}}$, and expand $\lVert \mathbf{b} - A(\hat{\mathbf{x}} + \mathbf{y}) \rVert^2$ for each $\mathbf{y}$ in $\mathbb{R}^n$. Show that $\hat{\mathbf{x}}$ is a least squares solution exactly when $A^{\mathsf T}\mathbf{r} = \mathbf{0}$.
:::

::: exercise exr:lsq-ata-proof {level=3 lean=true}
Prove @thm:ata-invertible in detail.

1. Show $N(A^{\mathsf T}A) = N(A)$.
2. Deduce $\operatorname{rank}(A^{\mathsf T}A) = \operatorname{rank} A$ from @thm:rank-nullity.
3. Show that $C(A^{\mathsf T}A) = C(A^{\mathsf T})$, and so $A^{\mathsf T}\mathbf{b}$ always lies in the column space of $A^{\mathsf T}A$. Explain why this gives a second proof that the normal equations always have a solution.
:::

::: exercise exr:lsq-mean-minimizes {level=3}
Let $b_1, \dots, b_m$ be numbers with mean $\bar b$.

1. Prove that $\sum_i (b_i - x)^2 = \sum_i (b_i - \bar b)^2 + m(x - \bar b)^2$ for each number $x$, and deduce that the mean is the unique least squares solution of $x = b_1, \dots, x = b_m$.
2. Show that this is @thm:best-approximation for the line through $\mathbf{1} = (1, \dots, 1)$ in $\mathbb{R}^m$.
3. Show that the regression line of @def:regression-line has $\hat c = \bar y$ when $\bar t = 0$, and explain why shifting $t$ to make $\bar t = 0$ makes the columns of $A$ orthogonal.
:::

::: exercise exr:lsq-residual-fit {level=3}
Let $\hat{\mathbf{x}}$ be a least squares solution of $A\mathbf{x} = \mathbf{b}$ with fit $\mathbf{p} = A\hat{\mathbf{x}}$ and residual $\mathbf{r}$.

1. Prove that $\mathbf{r} \cdot \mathbf{p} = 0$ and $\lVert \mathbf{b} \rVert^2 = \lVert \mathbf{p} \rVert^2 + \lVert \mathbf{r} \rVert^2$.
2. Prove that the residuals add up to 0 whenever $\mathbf{1}$ lies in $C(A)$, for example when the model has a constant term.
3. Give an example of a fit $y = d\,t$ whose residuals do not add up to 0.
:::

::: exercise exr:lsq-history {level=4 source=stigler1981}
Read the account of [@stigler1981] of the discovery of least squares.

1. Legendre and Gauss gave different reasons for the method. State each reason in a few sentences, in the language of this chapter where you can.
2. Gauss derived the normal law of errors from the assumption that the mean of several measurements of one quantity is its most probable value. Explain how @ex:lsq-mean fits into this argument.
3. Explain what evidence Stigler weighs for the claim that Gauss used the method before 1805, and what he concludes.
:::

::: exercise exr:lsq-outlier {level=4 compute=true source=huber1981}
Take the points $t_i = 0, 1, \dots, 9$ and $y_i = 1 + 2t_i$, and add a small error to each $y_i$. Then add $20$ to $y_9$, one bad reading.

1. Fit the regression line with and without the bad reading, and see how far it moves.
2. Fit a line by least absolute deviations, which makes $\sum |r_i|$ least. Use the fact that some best line passes through two of the data points: try all pairs. Compare with part 1.
3. Explain the difference with @ex:lsq-other-measures: how much can one point move each fit? [@huber1981] calls this the sensitivity to outliers and builds estimates between the two.
:::

## Talk about it

- Explain to a friend why the mean of several measurements is the best single value in least squares. Use the picture of the squares on the residuals in @fig:residuals-squares.
- Discuss with a partner when a fit with a smaller sum of squared residuals is a worse model. Use @fig:polyfit-degrees, and think about the prediction of a new point.
- Explain why squaring the errors, and not taking their absolute values, gives linear equations for the best fit.
- A small project: collect ten pairs of numbers that you think are related, such as the hours of daylight and the date, or the height and the arm span of people you know. Fit a line by @alg:polyfit, plot the residuals, and decide whether a line is a good model.
