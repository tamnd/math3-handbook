---
title: Fitting lines and curves
---

A spring stretches when you hang weights on it. You hang 0, 1, 2 and 3 units of weight and read the lengths 1, 2, 2 and 4. Hooke's law says the length is $c + dt$ for the weight $t$, but the readings carry errors, and no line passes through all four points. You want the line that the data support best. This is the problem of @eq:lsq-four-points, and its answer is the line $y = 0.9 + 0.9t$ of @ex:lsq-normal-line. This section fits lines, polynomials, circles and orbits in the same way.

## The regression line

::: definition def:regression-line (Regression line)
Let $(t_1, y_1), \dots, (t_m, y_m)$ be points of the plane, not all with the same $t_i$. The **regression line** of the points is the line $y = \hat c + \hat d\,t$ for which $(\hat c, \hat d)$ is the least squares solution of the system $c + d\,t_i = y_i$ for $i = 1, \dots, m$.
:::

::: lean def:regression-line
:::

The matrix of the system has the columns $\mathbf{1} = (1, \dots, 1)$ and $\mathbf{t} = (t_1, \dots, t_m)$. They are independent because not all $t_i$ are equal, so by @thm:least-squares-unique the regression line is unique. Its slope and intercept have a short formula in terms of the means $\bar t = (t_1 + \dots + t_m)/m$ and $\bar y = (y_1 + \dots + y_m)/m$.

::: proposition prop:regression-line (Formulas for the regression line)
The regression line of the points $(t_1, y_1), \dots, (t_m, y_m)$ passes through the mean point $(\bar t, \bar y)$, and its slope is
$$ \hat d = \frac{\sum_{i=1}^{m} (t_i - \bar t)(y_i - \bar y)}{\sum_{i=1}^{m} (t_i - \bar t)^2}, \qquad \hat c = \bar y - \hat d\,\bar t . $$ {#eq:lsq-regression-line}
The residuals $r_i = y_i - \hat c - \hat d\,t_i$ add up to $0$.
:::

::: proof
The normal equations say $\mathbf{1} \cdot \mathbf{r} = 0$ and $\mathbf{t} \cdot \mathbf{r} = 0$ for the residual $\mathbf{r}$. The first says that the residuals add up to 0. It is $\sum y_i - m\hat c - \hat d \sum t_i = 0$, and division by $m$ gives $\hat c + \hat d\,\bar t = \bar y$. So the line passes through $(\bar t, \bar y)$. Subtract $\bar t$ times the first equation from the second to get $\sum (t_i - \bar t)\,r_i = 0$. With $\hat c = \bar y - \hat d\,\bar t$, the residual is $r_i = (y_i - \bar y) - \hat d\,(t_i - \bar t)$, so
$$ \sum_{i=1}^{m} (t_i - \bar t)(y_i - \bar y) - \hat d \sum_{i=1}^{m} (t_i - \bar t)^2 = 0 . $$
The second sum is positive because not all $t_i$ equal $\bar t$, and division by it gives $\hat d$.
:::

::: lean prop:regression-line
:::

::: example ex:lsq-regression (The spring)
For the points $(0, 1)$, $(1, 2)$, $(2, 2)$ and $(3, 4)$, the means are $\bar t = 1.5$ and $\bar y = 2.25$. The deviations $t_i - \bar t$ are $-1.5, -0.5, 0.5, 1.5$, and the deviations $y_i - \bar y$ are $-1.25, -0.25, -0.25, 1.75$. So
$$ \hat d = \frac{1.875 + 0.125 - 0.125 + 2.625}{2.25 + 0.25 + 0.25 + 2.25} = \frac{4.5}{5} = 0.9, \qquad \hat c = 2.25 - 0.9 \cdot 1.5 = 0.9 . $$
The residuals are $0.1$, $0.2$, $-0.7$ and $0.4$. They add up to 0, and the sum of their squares is $0.70$. @fig:regression-line draws the line and the residuals.
:::

::: figure fig:regression-line {fig=a1-regression-line width=0.7}
The regression line $y = 0.9 + 0.9t$ of the four points $(0, 1)$, $(1, 2)$, $(2, 2)$ and $(3, 4)$. The vertical segments are the residuals $0.1$, $0.2$, $-0.7$ and $0.4$. The line passes through the mean point $(\bar t, \bar y) = (1.5, 2.25)$.
:::

The name "least squares" has a picture. Draw a square on each residual, with the residual as one side. The squared length $\lVert \mathbf{r} \rVert^2$ is the total area of the squares, and the regression line makes this area least. Any other line has more area, as @fig:residuals-squares shows for the line $y = 1 + 0.8t$, whose residuals are $0$, $0.2$, $-0.6$ and $0.6$.

::: figure fig:residuals-squares {fig=a1-residuals-squares width=0.95}
The squares on the residuals. Left: the regression line, total area $0.70$. Right: the line $y = 1 + 0.8t$, total area $0.76$. No line has a smaller total area than the regression line.
:::

::: example ex:lsq-regression-nonexample (Points above one another)
If all $t_i$ are equal, say $t_i = 2$, then the columns $\mathbf{1}$ and $\mathbf{t} = 2\cdot\mathbf{1}$ are dependent. Each line through the point $(2, \bar y)$ is a least squares fit, since its value at $t = 2$ is $\bar y$, and the mean is the best single value by @ex:lsq-mean. So there is no single regression line. The data contain no information about the slope.
:::

## Polynomials

A line may not fit the data. A model $y = c_0 + c_1 t + \dots + c_d t^d$ with $d + 1$ unknown coefficients is still linear in the unknowns, although it is not linear in $t$. Each point gives one equation $c_0 + c_1 t_i + \dots + c_d t_i^d = y_i$, and the matrix of the system has the rows $(1, t_i, t_i^2, \dots, t_i^d)$. This is a [Vandermonde matrix]{.idx}.

::: proposition prop:lsq-vandermonde (The polynomial fit is unique)
If at least $d + 1$ of the numbers $t_1, \dots, t_m$ are different, the $m \times (d + 1)$ matrix with the rows $(1, t_i, \dots, t_i^d)$ has independent columns. Then there is exactly one polynomial of degree at most $d$ that fits the points $(t_i, y_i)$ in least squares.
:::

::: proof
Let $A\mathbf{c} = \mathbf{0}$. Then the polynomial $c_0 + c_1 t + \dots + c_d t^d$ has the value 0 at each $t_i$, so it has at least $d + 1$ different roots. A nonzero polynomial of degree at most $d$ has at most $d$ roots, so all $c_j$ are 0. Thus $N(A) = \{\mathbf{0}\}$, and @thm:least-squares-unique gives the rest.
:::

::: lean prop:lsq-vandermonde
:::

::: algorithm alg:polyfit (Polynomial fit)
1. if $m \le d$: stop, there are too few points
2. for $i = 1, \dots, m$ and $j = 0, \dots, d$:
3. | $a_{ij} \leftarrow t_i^{\,j}$
4. return the least squares solution of $A\mathbf{c} = \mathbf{y}$ by QR (@alg:lsq-qr)
:::

The Go function `PolyFit` of the package `lsq` follows these steps. It calls the function `QR` of @sec:least-squares-qr, and its test fits the line of @ex:lsq-regression.

```go file=examples/A1/lsq/fit.go region=polyfit
if len(t) <= d {
    return nil, ErrTooFewPoints
}
a := qr.Zero(len(t), d+1)
for i, ti := range t {
    p := 1.0
    for j := 0; j <= d; j++ {
        a[i][j] = p // the entry t_i^j of the matrix
        p *= ti
    }
}
return QR(a, y)
```

A higher degree always fits the data at least as well, because the polynomials of degree $d$ are among those of degree $d + 1$. With $m$ points and degree $m - 1$, the square Vandermonde matrix is invertible, and the polynomial passes through all the points, with residual $\mathbf{0}$. @fig:polyfit-degrees shows that this is not always what you want.

::: figure fig:polyfit-degrees {fig=a1-polyfit-degrees width=1}
Ten noisy samples of $\sin 2\pi t$ on $[0, 1]$, fitted by polynomials of degree 1, 3 and 9. The sums of squared residuals are $2.48$, $0.18$ and $0$. The degree 9 polynomial passes through every point, but it swings far from the curve between them.
:::

::: pitfall pit:lsq-overfitting
A small residual does not prove that a model is good. The degree 9 fit in @fig:polyfit-degrees has residual $\mathbf{0}$, yet it follows the noise, and it predicts the values between the points worse than the cubic. Keep the number of unknowns well below the number of data points, and test a model on data that you did not use to fit it.
:::

## Circles and orbits

A model can be linear in the unknowns after a change of unknowns. A circle with center $(a, b)$ and radius $\rho$ is the set of points with $(x - a)^2 + (y - b)^2 = \rho^2$. This equation is not linear in $a$, $b$ and $\rho$. Expand it and move the terms:
$$ 2a\,x + 2b\,y + c = x^2 + y^2, \qquad c = \rho^2 - a^2 - b^2 . $$
Now the unknowns $a$, $b$ and $c$ enter linearly. Each point $(x_i, y_i)$ gives one equation with the row $(2x_i, 2y_i, 1)$ and the right side $x_i^2 + y_i^2$.

::: example ex:lsq-circle (A circle through five points)
Fit a circle to the points $(1, 0)$, $(-1, 0)$, $(0, 1)$, $(0, -1)$ and $(1, 1)$. The system and its normal equations are
$$ \begin{bmatrix} 2 & 0 & 1 \\ -2 & 0 & 1 \\ 0 & 2 & 1 \\ 0 & -2 & 1 \\ 2 & 2 & 1 \end{bmatrix} \begin{bmatrix} a \\ b \\ c \end{bmatrix} = \begin{bmatrix} 1 \\ 1 \\ 1 \\ 1 \\ 2 \end{bmatrix}, \qquad \begin{bmatrix} 12 & 4 & 2 \\ 4 & 12 & 2 \\ 2 & 2 & 5 \end{bmatrix} \begin{bmatrix} a \\ b \\ c \end{bmatrix} = \begin{bmatrix} 4 \\ 4 \\ 6 \end{bmatrix} . $$
Subtract the second normal equation from the first to get $8a - 8b = 0$, so $a = b$. Then $16a + 2c = 4$ and $4a + 5c = 6$ give $a = \tfrac19$ and $c = \tfrac{10}{9}$. The center is $(\tfrac19, \tfrac19)$, and $\rho^2 = c + a^2 + b^2 = \tfrac{92}{81}$, so $\rho = \sqrt{92}/9 \approx 1.066$. The fifth point pulls the circle a little up and to the right from the unit circle through the first four, as @fig:circle-fit shows.
:::

::: figure fig:circle-fit {fig=a1-circle-fit width=0.6}
The least squares circle of the five points $(\pm 1, 0)$, $(0, \pm 1)$ and $(1, 1)$, with the center $(\tfrac19, \tfrac19)$ and the radius $\sqrt{92}/9 \approx 1.066$. The dashed curve is the unit circle through the first four points.
:::

This fit makes the errors $x_i^2 + y_i^2 - 2a x_i - 2b y_i - c$ small. Each such error is $d_i^2 - \rho^2$, where $d_i$ is the distance from the point to the center. That is not the distance $|d_i - \rho|$ from the point to the circle, and the two fits are a little different. Minimizing the true distances leads to equations that are not linear. The linear fit is a good first answer, and a computer can improve it.

The same idea finds an orbit. A planet moves on an ellipse, and an ellipse is a conic
$$ a\,x^2 + b\,xy + c\,y^2 + d\,x + e\,y = 1 $$
when it does not pass through the origin. Each observed position $(x_i, y_i)$ gives one linear equation in the five unknowns $a, b, c, d, e$. With more than five observations, least squares gives the conic. This is the kind of problem that Gauss solved for the dwarf planet Ceres in 1801. The notes tell that story. @fig:orbit-fit fits a conic to 15 simulated observations along a part of an orbit.

::: figure fig:orbit-fit {fig=a1-orbit-fit width=0.7}
A conic fitted by least squares to 15 simulated observations, with small errors, along 150 degrees of the orbit $r = 2/(1 + 0.25\cos\theta)$ around the sun at the origin. The fitted ellipse (solid) stays within $0.02$ of the true orbit (dashed) along the observations and drifts by up to $0.09$ on the far side, where there are no data.
:::

::: check chk:fitting
1. Find the regression line of the points $(0, 0)$, $(1, 1)$ and $(2, 1)$.
2. Why does the regression line always pass through $(\bar t, \bar y)$?
3. Which matrix do you use to fit $y = c_0 + c_1 t + c_2 t^2$ to the points $(-1, 2)$, $(0, 0)$, $(1, 1)$ and $(2, 5)$?
4. Write the linear system for a circle through the points $(0, 0)$, $(2, 0)$, $(0, 2)$ and $(2, 2)$.
:::
