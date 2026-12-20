---
title: Solutions
---

## Check yourself

::: answer chk:dmx-opening
1. $n = 342$ and $p = 4$. The entry $x_{23}$ is the flipper length of the second bird of the matrix, 186 mm.
2. Column $j$ of $X_c$ sums to $\sum_i x_{ij} - n \bar{x}_j = 0$, by the definition of $\bar{x}_j$.
3. In square grams, g², because it is a mean of squared deviations of masses.
:::

::: answer chk:dmx-variables
1. With the columns a, b, c, the rows are $(1, 0, 0)$, $(0, 1, 0)$, $(1, 0, 0)$, $(0, 0, 1)$, $(0, 1, 0)$.
2. The three island columns add up to the intercept column, so the design matrix has dependent columns and $X^{\mathsf T} X$ is singular (@prop:dmx-one-hot-rank).
3. Numerical if we expect a steady trend over the months; ordinal if only the order matters; categorical if the months act as seasons, since December is then as near to January as to November.
:::

::: answer chk:dmx-scaling
1. $(2 - 10)/4 = -2$ and $(16 - 10)/4 = 1.5$.
2. Its diagonal entries are $s_{jj}/(s_j s_j) = 1$.
3. Row and column 3 of $S$ are divided by 10, and $s_{33}$ by 100. $R$ does not change, by @prop:dmx-correlation-scaling. The first principal direction of $S$ changes.
:::

::: answer chk:dmx-distances
1. $x - y = (-1, 2, 1)$, so the Euclidean distance is $\sqrt 6$ and the Manhattan distance is 4. The cosine is $4/(3\sqrt 5) \approx 0.596$.
2. $\sqrt{2^2/4 + 3^2/9} = \sqrt 2$.
3. $d_{12} = g_1 + g_2 - 2 g_{12} = 2$.
:::

::: answer chk:dmx-missing
1. Missing not at random: the chance of a hole depends on the missing income.
2. Before: mean 4 and variance $8/2 = 4$. After filling two 4s: the squared deviations still add to 8, so the variance is $8/4 = 2 = \frac{2}{4} \cdot 4$.
3. Under MAR the holes depend on observed values, so the complete rows overrepresent some values of those columns. In Auto MPG the light cars lack the horsepower, so the complete cars are heavier on average.
:::

::: answer chk:dmx-dimension
1. $\pi/4 \approx 0.785$.
2. $\xi - \xi'$ has mean 0 and variance $\sigma^2 + \sigma^2$, and the mean of its square is its variance.
3. No. The coordinates are not independent, and all distances are $10 \lvert \xi - \xi' \rvert$, so the ratio behaves as in dimension 1.
:::

::: answer chk:dmx-plots
1. $6 \cdot 5/2 = 15$.
2. Each axis is scaled to its range, so the value $t$ of one column becomes $1 - t$ on the next axis. All lines cross at one point halfway between the axes.
3. Yes. Put one cloud near each corner of $\{-1, 1\}^3$, one group at the corners with $x y z = 1$ and the other at the corners with $x y z = -1$. Each coordinate plane shows both groups at all four corners of the square, and in space each corner of one group is at distance at least 2 from the other group.
:::

## Solutions

::: solution exr:dmx-encode-three
With the columns red, green, blue, the rows of $E$ are $(1, 0, 0)$, $(0, 1, 0)$, $(0, 0, 1)$, $(0, 1, 0)$, $(1, 0, 0)$, $(1, 0, 0)$. The design matrix needs the intercept and two indicators, 3 columns. $[\mathbf{1} \ E]$ has rank 3, by @prop:dmx-one-hot-rank.
:::

::: solution exr:dmx-mahalanobis-2x2
$\det S = 8$ and $S^{-1} = \frac18 \begin{bmatrix} 3 & -2 \\ -2 & 4 \end{bmatrix}$. Then $x^{\mathsf T} S^{-1} x = \frac18 (12 - 8 + 4) = 1$, so $d_M(x, y) = 1$, against $\lVert x \rVert_2 = \sqrt 5 \approx 2.24$. The eigenvalues of $S$ are $(7 \pm \sqrt{17})/2$, about 5.56 and 1.44. The vector $x$ points almost along the eigenvector of 5.56, the direction in which the data spread most, so a step of this length is not unusual.
:::

::: solution exr:dmx-rescaled-copy
The centred columns satisfy $v_c = a u_c$, so $s_{uv} = a s_u^2$ and $s_v = \lvert a \rvert s_u$. Then $r = a s_u^2/(s_u \cdot \lvert a \rvert s_u) = a/\lvert a \rvert$.
:::

::: solution exr:dmx-one-hot-rank
Let $c_j \ge 1$ count the items at level $j$. Then $E^{\mathsf T} E = \operatorname{diag}(c)$, since two different columns of $E$ never have a 1 in the same row. This matrix is invertible, so $E$ has rank $k$. The Gram matrix of $[\mathbf{1} \ E]$ is $\begin{bmatrix} n & c^{\mathsf T} \\ c & \operatorname{diag}(c) \end{bmatrix}$, and its first row is the sum of the others because $\sum_j c_j = n$. So it has rank $k$, and a matrix has the rank of its Gram matrix.

For two variables, $\mathbf{1} = E \mathbf{1}$, so $[\mathbf{1} \ E \ F]$ and $[E \ F]$ have the same rank. Let $E a + F b = 0$. The row of an item with levels $(i, j)$ gives $a_i + b_j = 0$. All pairs occur, so $a_i = -b_j$ for all $i$ and $j$, and $a = \alpha \mathbf{1}$, $b = -\alpha \mathbf{1}$. The null space of $[E \ F]$ has dimension 1, so the rank is $k + l - 1$.
:::

::: solution exr:dmx-mahalanobis-invariance
The rows satisfy $y_i - \bar{y} = A(x_i - \bar{x})$, so $S_Y = A S_X A^{\mathsf T} = A L_X L_X^{\mathsf T} A^{\mathsf T}$. Then
$$ Q Q^{\mathsf T} = L_Y^{-1} A L_X L_X^{\mathsf T} A^{\mathsf T} L_Y^{-\mathsf T} = L_Y^{-1} S_Y L_Y^{-\mathsf T} = I . $$
For $x, x'$, the difference of the images is $A(x - x')$, and $L_Y^{-1} A (x - x') = Q L_X^{-1}(x - x')$. By @prop:dmx-whitening and the orthogonality of $Q$,
$$ d_{M,Y}(A x + b, A x' + b) = \lVert Q L_X^{-1}(x - x') \rVert_2 = \lVert L_X^{-1}(x - x') \rVert_2 = d_{M,X}(x, x') . $$
:::

::: solution exr:dmx-gram-distance
$X^{\mathsf T} e_i = x_i$, so $(e_i - e_j)^{\mathsf T} X X^{\mathsf T} (e_i - e_j) = \lVert x_i - x_j \rVert_2^2 = d_{ij}$. Expanding the left side gives $g_{ii} + g_{jj} - 2 g_{ij}$.

$J \mathbf{1} = \mathbf{1} - \frac1n \mathbf{1} (\mathbf{1}^{\mathsf T} \mathbf{1}) = 0$, and $J$ is symmetric, so $\mathbf{1}^{\mathsf T} J = 0$. Then $J g \mathbf{1}^{\mathsf T} J = 0$ and $J \mathbf{1} g^{\mathsf T} J = 0$, so $J D J = -2 J G J$. Finally $J X = X - \mathbf{1} \bar{x}^{\mathsf T} = X_c$, so $J G J = J X (J X)^{\mathsf T} = X_c X_c^{\mathsf T}$.
:::

::: solution exr:dmx-mean-imputation
Let $\Delta = \bar{x}_m - c$. The filled column has mean $\mu = (m \bar{x}_m + (n - m) c)/n$, so $\bar{x}_m - \mu = (n - m)\Delta/n$ and $c - \mu = -m \Delta/n$. The observed values give $\sum_{i \le m}(x_i - \mu)^2 = (m - 1) s_m^2 + m (\bar{x}_m - \mu)^2$. Adding the $n - m$ filled values,
$$ (m - 1) s_m^2 + \frac{m (n - m)^2 + (n - m) m^2}{n^2} \Delta^2 = (m - 1) s_m^2 + \frac{m (n - m)}{n} \Delta^2 . $$
The least value is at $c = \bar{x}_m$, the mean imputation.
:::

::: solution exr:dmx-distance-concentration
The proof of @thm:dmx-distance-concentration bounds the probability of the bad event by $n_d \tau^2/(d \delta^2)$, which tends to 0 when $n_d/d \to 0$. If $a \le \xi \le b$, then $0 \le y_k \le (b - a)^2$, and Hoeffding's inequality gives
$$ P\Big( \Big\lvert \frac1d \sum_k y_k - 2\sigma^2 \Big\rvert \ge \delta \Big) \le 2 \exp\Big( -\frac{2 d \delta^2}{(b - a)^4} \Big) . $$
The union bound over $n_d$ points gives $2 \exp(\log n_d - 2 d \delta^2/(b - a)^4)$, which tends to 0 when $\log(n_d)/d \to 0$.
:::

::: solution exr:dmx-whitening
The mean of the $w_i$ is $L^{-1}(\frac1n \sum_i x_i - \bar{x}) = 0$. Their covariance is
$$ \frac{1}{n - 1} \sum_i L^{-1} (x_i - \bar{x})(x_i - \bar{x})^{\mathsf T} L^{-\mathsf T} = L^{-1} S L^{-\mathsf T} = L^{-1} L L^{\mathsf T} L^{-\mathsf T} = I . $$
Since $w_i - w_j = L^{-1}(x_i - x_j)$, we get $\lVert w_i - w_j \rVert_2^2 = (x_i - x_j)^{\mathsf T} L^{-\mathsf T} L^{-1} (x_i - x_j) = (x_i - x_j)^{\mathsf T} S^{-1} (x_i - x_j)$. An orthogonal $Q$ keeps the mean 0, maps the covariance $I$ to $Q I Q^{\mathsf T} = I$ and keeps lengths.

Let $P = \Lambda^{-1/2} V^{\mathsf T}$, so that $P S P^{\mathsf T} = \Lambda^{-1/2} \Lambda \Lambda^{-1/2} = I$. Put $Q = P L$. Then $Q Q^{\mathsf T} = P L L^{\mathsf T} P^{\mathsf T} = P S P^{\mathsf T} = I$, and $P(x_i - \bar{x}) = Q L^{-1}(x_i - \bar{x}) = Q w_i$.
:::

::: solution exr:dmx-ball-volume
The slice of the unit ball at a fixed $(x_1, x_2)$ with $r^2 = x_1^2 + x_2^2 \le 1$ is a ball in $\mathbb{R}^{d-2}$ of radius $\sqrt{1 - r^2}$, with volume $V_{d-2}(1 - r^2)^{(d-2)/2}$. In polar coordinates,
$$ V_d = V_{d-2} \int_0^{2\pi} \!\! \int_0^1 (1 - r^2)^{(d-2)/2} \, r \, dr \, d\theta = V_{d-2} \cdot 2\pi \cdot \frac1d . $$
The formula gives $V_d / V_{d-2} = \pi \, \Gamma(d/2)/\Gamma(d/2 + 1) = 2\pi/d$, the same ratio. It holds for $d = 1$, since $\pi^{1/2}/\Gamma(3/2) = 2$, and for $d = 2$, since $\pi/\Gamma(2) = \pi$. Induction in steps of 2 proves it for all $d$.

Stirling's formula gives $\Gamma(d/2 + 1) \ge (d/(2e))^{d/2}$ for large $d$, so $V_d \le (2\pi e/d)^{d/2} \to 0$ and $V_d/2^d \le (\pi e/(2d))^{d/2} \to 0$. For the decrease, let $f_d = V_d/2^d$. Since $\log \Gamma$ is convex, $\Gamma(x + \frac12) \le \Gamma(x)^{1/2} \Gamma(x + 1)^{1/2} = \Gamma(x + 1) x^{-1/2}$. With $x = d/2$ this gives $f_d / f_{d-1} = \frac{\sqrt\pi}{2} \Gamma(\frac{d+1}{2})/\Gamma(\frac d2 + 1) \le \sqrt{\pi/(2d)} < 1$ for $d \ge 2$.
:::

::: solution exr:dmx-star
The triangles are of two kinds. For the centre and two leaves the sides are 1, 1 and 2, and $2 \le 1 + 1$. For three leaves the sides are 2, 2 and 2. So the triangle inequality holds.

Suppose that points $c, a_1, a_2, a_3$ in $\mathbb{R}^k$ have these distances. Then $\lVert a_1 - a_2 \rVert = 2 = \lVert a_1 - c \rVert + \lVert c - a_2 \rVert$. Equality in the triangle inequality of the Euclidean norm holds only when $a_1 - c$ and $c - a_2$ point in the same direction. So $c$ lies on the segment from $a_1$ to $a_2$ at distance 1 from both, and $c = \frac12(a_1 + a_2)$. In the same way $c = \frac12(a_1 + a_3)$. Hence $a_2 = a_3$, against $\lVert a_2 - a_3 \rVert = 2$.
:::

::: hint exr:dmx-schoenberg
For one direction use @exr:dmx-gram-distance. For the other, factor $-\frac12 J D J = Y Y^{\mathsf T}$ with $Y \in \mathbb{R}^{n \times k}$, and show that the rows of $Y$ have the squared distances $d_{ij}$, using $d_{ii} = 0$.
:::

::: hint exr:dmx-rubin
Write the joint density as $f(X_{\mathrm{obs}}, X_{\mathrm{mis}} \mid \theta) \, g(R \mid X_{\mathrm{obs}}, X_{\mathrm{mis}}, \phi)$ and integrate over $X_{\mathrm{mis}}$. Under MAR the factor $g$ leaves the integral. For MNAR, let a value be missing exactly when it exceeds a threshold.
:::

::: solution exr:dmx-compute-shares
Load the penguins with `examples/C5/dataset` and keep the 342 complete birds. Call `Shares` and `FirstDirection` of `examples/C5/describe` on the covariance of each version of the data. The versions are $X$, $X$ with the mass column divided by 1000, and the output of `Standardize`. The test `TestFirstDirections` checks the numbers below.

| data | shares in percent | first direction |
| --- | --- | --- |
| raw | 99.989, 0.008, 0.0025, 0.0004 | $(0.004, -0.001, 0.015, 1.000)$ |
| mass in kg | 91.97, 6.94, 1.02, 0.07 | $(0.265, -0.078, 0.960, 0.048)$ |
| standardized | 68.84, 19.31, 9.13, 2.71 | $(0.455, -0.400, 0.576, 0.548)$ |

In grams the mass has the largest variance by far, and the first direction is the mass axis. In kilograms the flipper has the largest variance, 197.7 mm², and takes over. After standardization all variables count, and the first direction is the size of the bird.
:::

::: solution exr:dmx-lean
For real matrices the conjugate transpose $X^{\mathsf H}$ is the transpose, and `simpa` makes this rewrite. The lemma needs the real numbers as a star ordered ring, and the second import gives this instance.

```lean
import Mathlib.LinearAlgebra.Matrix.PosDef
import Mathlib.Algebra.Order.Star.Real

open Matrix

example {n p : ℕ} (X : Matrix (Fin n) (Fin p) ℝ) : (Xᵀ * X).PosSemidef := by
  simpa using Matrix.posSemidef_conjTranspose_mul_self X
```
:::

::: solution exr:dmx-iris-correlation
The largest correlation is between the petal length and the petal width, 0.963, followed by the sepal length and the petal length, 0.872. Within the species the petal correlation is 0.332 for setosa, 0.787 for versicolor and 0.322 for virginica. Most of the overall correlation comes from the differences between the species: small flowers of setosa against large flowers of virginica.
:::

::: solution exr:dmx-penguin-mahalanobis
The farthest birds are these.

| species | birds | largest $d_M$ | bill, depth, flipper, mass |
| --- | --- | --- | --- |
| Adelie | 151 | 3.92 | 34.6, 21.1, 198, 4400 |
| Chinstrap | 68 | 5.06 | 58.0, 17.8, 181, 3700 |
| Gentoo | 123 | 4.16 | 44.4, 17.3, 219, 5250 |

The Chinstrap bird has the longest bill of its species, 58.0 mm, and a flipper of 181 mm, near the shortest. In its species these two columns have correlation 0.47, so the pair is rare, though neither value is impossible. Only the field notes could say whether it is an error, and the Mahalanobis distance tells us which bird to check.
:::

::: solution exr:dmx-digits-ratio
Three random samples for each $d$ give these medians.

| $d$ | 8 | 9 | 10 | 11 |
| --- | --- | --- | --- | --- |
| median ratio | 5.06 to 5.09 | 4.49 to 4.51 | 4.03 to 4.08 | 3.70 to 3.73 |

The smallest $d$ is 10. In this sense the digit images have the spread of distances of about 10 independent coordinates, not 64. Their pixels are strongly dependent, and the images lie near a set of low dimension. So nearest neighbours still work on them. With 64 independent coordinates the median is near 1.61, and the ratio moves toward 1 as @thm:dmx-distance-concentration predicts.
:::
