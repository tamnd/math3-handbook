---
title: Solutions
---

## Check yourself

::: answer chk:linm-opening
1. $46.217 - 7.647 \cdot 4 = 15.63$ miles per gallon.
2. The residual vector is orthogonal to the column space, and the column of ones lies in it. So $\mathbf{1}^{\mathsf T} e = \sum_i e_i = 0$.
3. The coefficient of the weight measures the change of the fit when the weight grows and the other predictors stay fixed. The weight and the horsepower have the correlation 0.865, so with the horsepower in the model, part of the effect of the weight moves to the horsepower.
:::

::: answer chk:linm-computing
1. If $X = U \Sigma V^{\mathsf T}$, then $X^{\mathsf T} X = V \Sigma^2 V^{\mathsf T}$, whose singular values are the $\sigma_i^2$. So its condition number is $\sigma_1^2/\sigma_p^2 = \kappa_2(X)^2$.
2. Here $m = 1$ and $v = 1$, so $\kappa + 1/\kappa = 3$ and $\kappa = (3 + \sqrt 5)/2 \approx 2.618$.
3. The intercept changes, since it becomes the fit at the mean weight. The slope and the residuals do not change, since the column space is the same.
:::

::: answer chk:linm-basis
1. $3 + 1 + 4 = 8$.
2. It is a combination of fixed basis functions, so the fit depends linearly on the coefficients. Only the linearity in $\beta$ matters for least squares.
3. $B_{j,3}$ is nonzero only on $(t_j, t_{j+4})$, so the B-splines with $j = 2, 3, 4, 5$.
:::

::: answer chk:linm-categorical
1. Six: the intercept, $d_{\mathrm E}$, $d_{\mathrm J}$, $x$, $x d_{\mathrm E}$ and $x d_{\mathrm J}$. A seventh indicator $d_{\mathrm{USA}}$ and its product would make the columns dependent, since $d_{\mathrm{USA}} + d_{\mathrm E} + d_{\mathrm J} = \mathbf{1}$ and the same holds after a product with $x$.
2. A Japanese car and an American car of the same weight: the Japanese car is fitted 2.327 miles per gallon higher.
3. In part 1 the shift changes $x d_g$ by a multiple of $d_g$, which is in the column space, so the column space and the fit do not change. In part 2 the indicators are missing, so $x d_g - c\, d_g$ leaves the old column space.
:::

::: answer chk:linm-diagnostics
1. A curve shows as a systematic bend of the residuals against the fitted values, with runs of signs. An unequal variance shows as a band of residuals that widens or narrows, a funnel.
2. Cook's distance grows with the residual and with the hat value (@eq:ols-cook-formula). A car near the mean of the predictors has a small hat value, so even a large residual moves the fit little.
3. $e^{-0.35} - 1 = -0.295$, so $y$ falls by about 29.5 percent.
:::

::: answer chk:linm-robust
1. $\rho_2(1) = 0.5$, $\rho_2(5) = 2 \cdot 5 - 2 = 8$ and $\psi_2(5) = 2$.
2. The standard deviation of the residuals is itself pulled up by the outliers, which then fall inside the quadratic part of the loss. The MAD has breakdown point near $1/2$, so a few outliers do not change it much.
3. The points with $\lvert r_i \rvert \le c$, those in the quadratic part of the loss.
:::

::: answer chk:linm-quantile
1. $\rho_{0.9}(2) = 1.8$ and $\rho_{0.9}(-2) = 0.2$.
2. $n\tau = 1.5$ is not an integer, so the only minimizer is $y_{(2)} = 2$.
3. By @eq:linm-quantile-count, $b \le 25 \le b + 3$ for the number $b$ below. So $b$ is 22, 23, 24 or 25.
:::

## Solutions

::: solution exr:linm-spline-dim
A spline of degree $k$ with $K$ knots has $k + 1 + K$ coefficients (@prop:linm-spline-dimension), so $3 + 1 + 5 = 9$. The basis is $1, x, x^2, x^3, (x - \xi_1)_+^3, \ldots, (x - \xi_5)_+^3$. A linear spline has $1 + 1 + 5 = 7$ coefficients.
:::

::: solution exr:linm-huber-value
For $\lvert r \rvert > 1.5$, $\rho_c(r) = 1.5 \lvert r \rvert - 1.125$. So the values are $4.875$, $0.5$, $0.125$ and $3.375$, with the sum $8.875$. The values of $\psi_c$ are $-1.5$, $-1$, $0.5$ and $1.5$, and the weights are $0.375$, $1$, $1$ and $0.5$. Note that $w_i r_i = \psi_c(r_i)$.
:::

::: solution exr:linm-median-compute
The sorted values have $y_{(196)} = 22.5$ and $y_{(197)} = 23.0$. Since $n/2 = 196$ is an integer, every $q$ in $[22.5, 23.0]$ minimizes $\sum_i \lvert y_i - q \rvert$, with the minimum 2557.4. The usual median 22.75 is one of them. The mean 23.45 gives 2565.9. For $\tau = 0.1$, $n\tau = 39.2$, so the minimizer is $y_{(40)} = 14.0$. There are 33 values below 14.0 and 52 values at most 14.0, and $33 \le 39.2 \le 52$. The many ties at 14 make the gap wide.
:::

::: solution exr:linm-centring
With $T = n(1 + v + m^2)$ and $D = n^2 v$, the eigenvalues are $\lambda_{1,2} = \frac12 \bigl( T \pm \sqrt{T^2 - 4D} \bigr)$. So
$$ \kappa_2(X) = \sqrt{\frac{\lambda_1}{\lambda_2}} = \frac{1 + v + m^2 + \sqrt{(1 + v + m^2)^2 - 4v}}{2\sqrt v} , $$
the larger root of $\kappa^2 - \frac{1 + v + m^2}{\sqrt v} \kappa + 1 = 0$, which is @eq:linm-centring. The function $\kappa \mapsto \kappa + 1/\kappa$ increases for $\kappa \ge 1$, so $\kappa_2$ is least when $(1 + v + m^2)/\sqrt v$ is, that is, at $m = 0$. For a centred $x$ scaled by $s$, the variance is $s^2 v$, so $\kappa + 1/\kappa = (1 + s^2 v)/(s\sqrt v) = s\sqrt v + 1/(s\sqrt v)$, which is 2 if and only if $s\sqrt v = 1$. Then $\kappa = 1$. For the weight in pounds, $\sqrt v = 848.3$, so after centring $\kappa_2 = 848.3$. In 1000 pounds, $\sqrt v = 0.8483$ and $\kappa_2 = 1/0.8483 = 1.179$.
:::

::: solution exr:linm-huber-convex
On $\lvert r \rvert < c$, $\rho_c'(r) = r$, and on $\lvert r \rvert > c$, $\rho_c'(r) = c \operatorname{sign}(r)$. At $r = \pm c$ both pieces have the value $c^2/2$ and the slope $\pm c$, so $\rho_c$ is differentiable there too, with $\rho_c' = \psi_c$. The function $\psi_c$ is continuous, nondecreasing and bounded by $c$. A differentiable function of one variable with a nondecreasing derivative is convex. Each $\beta \mapsto \rho_c(y_i - x_i^{\mathsf T}\beta)$ is a convex function of an affine map, so it is convex, and the sum $F$ is convex. Its gradient is $-\sum_i \psi_c(y_i - x_i^{\mathsf T}\beta)\, x_i$. A differentiable convex function lies above its tangent planes, $F(\beta') \ge F(\beta) + \nabla F(\beta)^{\mathsf T} (\beta' - \beta)$. So if $\nabla F(\beta) = 0$, then $F(\beta') \ge F(\beta)$ for all $\beta'$. Conversely, at a minimizer of a differentiable function the gradient is 0. This is @eq:linm-huber-equations.
:::

::: solution exr:linm-breakdown-median
Let $k = \lceil n/2 \rceil$ and replace $m < k$ of the numbers. Then $n - m > n/2$ of the old numbers remain, and they are all in $[a, b]$, the range of the old data. A middle value of the new data has at most $\lfloor n/2 \rfloor$ values on each strict side. If it were above $b$, all $n - m > n/2$ old values would be below it, and the median would be above more than half of the data. So the middle values, and their mean, lie in $[a, b]$. The median stays bounded, whatever the replaced values are.

Now replace $k$ numbers by a large $t$. For odd $n = 2k - 1$, the middle value $y_{(k)}$ is one of the $k$ values $t$ once $t$ exceeds the old data, so the median is $t$. For even $n = 2k$, the values $t$ fill the positions $k + 1, \ldots, 2k$, so the two middle values are an old value and $t$, and the median is at least $t/2 + a/2$. In both cases it tends to $\infty$ with $t$. So $\varepsilon^* = k/n$.
:::

::: solution exr:linm-quantile-lp-write
The variables are $(\beta_0^+, \beta_1^+, \beta_0^-, \beta_1^-, u_1, u_2, u_3, v_1, v_2, v_3) \ge 0$. With $X = \begin{bmatrix} 1 & 0 \\ 1 & 1 \\ 1 & 2 \end{bmatrix}$, the constraints are $[X \ {-X} \ I \ {-I}]\, z = (1, 0, 4)$, and the cost is $(0, 0, 0, 0, \frac12, \frac12, \frac12, \frac12, \frac12, \frac12)$. By @thm:linm-quantile-lp, some optimal line passes through two of the points. The line through $(0, 1)$ and $(1, 0)$ is $1 - x$, with the residual 5 at the third point. The line through $(1, 0)$ and $(2, 4)$ is $-4 + 4x$, with the residual 5 at $x = 0$. The line through $(0, 1)$ and $(2, 4)$ is $1 + 1.5x$, with the residual $-2.5$ at $x = 1$. So the median line is $1 + 1.5x$, with the sum of absolute residuals 2.5 and the objective $1.25$. The least squares line is $\frac16 + 1.5x$, with the residuals $\frac56$, $-\frac53$ and $\frac56$ and the sum of absolute values $\frac{10}{3} \approx 3.33$.
:::

::: solution exr:linm-irls-general
The proof of @thm:linm-irls-descent uses only that $g$ is concave and differentiable on $(0, \infty)$ with $g'(r^2) = \rho'(r)/(2r) = \frac12 w(r)$. The tangent line inequality for the concave $g$ gives $\rho(r) \le \rho(r_0) + \frac12 w(r_0)(r^2 - r_0^2)$. Adding over $i$ gives a weighted quadratic $G \ge F$ with $G(\beta^t) = F(\beta^t)$, minimized by the step, and $F(\beta^{t+1}) \le G(\beta^{t+1}) \le G(\beta^t) = F(\beta^t)$. The finite limit $w(0)$ gives each residual 0 a weight, and since all weights are positive and $X$ has rank $p$, the matrix $X^{\mathsf T} W X$ is positive definite, so the step is unique.

For the Huber loss the proof of the theorem shows that $g$ is concave, with $w = \min(1, c/\lvert r \rvert)$. For $\rho(r) = \sqrt{1 + r^2} - 1$, $g(u) = \sqrt{1 + u} - 1$ has $g''(u) = -\frac14 (1 + u)^{-3/2} < 0$, and $w(r) = 1/\sqrt{1 + r^2}$. For $\rho(r) = \log(1 + r^2)$, $g(u) = \log(1 + u)$ has $g'' = -(1 + u)^{-2} < 0$, and $w(r) = 2/(1 + r^2)$. The last loss is not convex, so IRLS still goes downhill but may stop at a local minimum.
:::

::: solution exr:linm-quantile-subgradient
The function $\rho_\tau$ is convex with the derivative $\tau$ for $u > 0$ and $\tau - 1$ for $u < 0$, and its subdifferential at 0 is $[\tau - 1, \tau]$. By the rules of C4 Chapter 2, the subdifferential of $F_\tau$ at $\beta$ is the set of $-\sum_i d_i x_i$ with $d_i = \tau$ if $r_i > 0$, $d_i = \tau - 1$ if $r_i < 0$ and $d_i \in [\tau - 1, \tau]$ if $r_i = 0$. A convex function has a minimum at $\beta$ if and only if 0 is a subgradient there, so if and only if $X^{\mathsf T} d = 0$ for such $d$. Put $a = d + (1 - \tau)\mathbf{1}$. Then $a_i = 1$ for $r_i > 0$, $a_i = 0$ for $r_i < 0$, $a_i \in [0, 1]$ for $r_i = 0$, and $X^{\mathsf T} d = 0$ reads $X^{\mathsf T} a = (1 - \tau) X^{\mathsf T} \mathbf{1}$.

If $X$ has a column of ones, that row of the equation is $\sum_i a_i = (1 - \tau) n$. The sum is at least the number $A$ of points above and at most the number of points above or on. So $A \le (1 - \tau)n \le n - B$ with $B$ the number below, which gives $B \le n\tau$, and $(1 - \tau)n \ge A = n - B - Z$ with $Z$ the number on the fit gives $n\tau \le B + Z$. This is @eq:linm-quantile-count.
:::

::: solution exr:linm-quantile-dual
In standard form, @eq:linm-quantile-lp has $A = [X \ {-X} \ I \ {-I}]$, $b = y$ and $c = (0, 0, \tau\mathbf{1}, (1 - \tau)\mathbf{1})$. The dual of @def:lpsx-dual is to maximize $y^{\mathsf T} d$ subject to $A^{\mathsf T} d \le c$. The four blocks give $X^{\mathsf T} d \le 0$, $-X^{\mathsf T} d \le 0$, $d \le \tau\mathbf{1}$ and $-d \le (1 - \tau)\mathbf{1}$. The first two say $X^{\mathsf T} d = 0$, and the last two say $\tau - 1 \le d_i \le \tau$. So $a = d + (1 - \tau)\mathbf{1}$ has $0 \le a_i \le 1$ and $X^{\mathsf T} a = X^{\mathsf T} d + (1 - \tau) X^{\mathsf T}\mathbf{1} = (1 - \tau)X^{\mathsf T}\mathbf{1}$.

For $X = \mathbf{1}$ the constraint is $\sum_i a_i = (1 - \tau)n$, and the objective $y^{\mathsf T} a$ minus a constant is largest when the weight goes to the largest $y_i$. So an optimal $a$ puts $a_i = 1$ on the largest values until the sum $(1 - \tau)n$ is used up. If $\tau \le (R_i - 1)/n$, then $(1 - \tau)n \ge n - R_i + 1$, so the weight 1 goes to all of the top $n - R_i + 1$ values, and $y_i$ is one of them. So $a_i = 1$. If $\tau \ge R_i/n$, the $n - R_i$ larger values use up the sum, so $a_i = 0$. In between, the $n - R_i$ larger values have the weight 1 and $a_i = (1 - \tau)n - (n - R_i) = R_i - n\tau$. So
$$ \int_0^1 a_i(\tau)\, d\tau = \frac{R_i - 1}{n} + \int_{(R_i - 1)/n}^{R_i/n} (R_i - n\tau)\, d\tau = \frac{R_i - 1}{n} + \frac{1}{2n} = \frac{R_i - 1/2}{n} . $$
:::

::: solution exr:linm-bases-same
Expand $(x - y)^k = \sum_{r=0}^{k} \binom{k}{r} x^r (-y)^{k-r}$. Both sides of Marsden's identity are polynomials in $y$, so their coefficients of $y^{k-r}$ agree. The coefficient on the right is $\sum_j c_{j,r} B_{j,k}(x)$, where $c_{j,r}$ is the coefficient of $y^{k-r}$ in $\psi_j(y)$. So $\binom{k}{r} (-1)^{k-r} x^r$ is a combination of the B-splines, and so is $x^r$.

Now let $y = \xi_m = t_q$, a simple interior knot. Then $\psi_j(t_q) = 0$ when $q$ is among $j + 1, \ldots, j + k$, that is, for $q - k \le j \le q - 1$. The remaining terms split into $j \le q - k - 1$ and $j \ge q$. A B-spline with $j \le q - k - 1$ is 0 on $[t_q, b]$, since its support $[t_j, t_{j+k+1}]$ ends at or before $t_q$. A B-spline with $j \ge q$ is 0 on $[a, t_q]$. Let $s(x) = \sum_{j \ge q} \psi_j(t_q) B_{j,k}(x)$. For $x \le t_q$, $s(x) = 0$. For $x \ge t_q$, the terms with $j \le q - k - 1$ vanish, so $s(x) = (x - t_q)^k$. So $s = (x - \xi_m)_+^k$.

So the $K + k + 1$ B-splines span all functions of @eq:linm-truncated-power, which form a basis of the spline space of dimension $K + k + 1$. They also lie in that space. A spanning set of $K + k + 1$ vectors in a space of that dimension is a basis, so the B-splines are linearly independent.
:::

::: solution exr:linm-koenker
Each statement follows from a change of variables in $F_\tau$.

1. $\rho_\tau(\lambda u) = \lambda \rho_\tau(u)$ for $\lambda > 0$, so $F_\tau(\lambda b; \lambda y) = \lambda F_\tau(b; y)$, and $b$ minimizes for $y$ if and only if $\lambda b$ minimizes for $\lambda y$.
2. $\rho_\tau(-u) = \rho_{1-\tau}(u)$, since $-u(\tau - \mathbf{1}[-u < 0]) = u(1 - \tau - \mathbf{1}[u < 0])$ for $u \ne 0$. So $F_\tau(-b; -y) = F_{1-\tau}(b; y)$.
3. $(y + X\gamma) - X(b + \gamma) = y - Xb$, so $F_\tau(b + \gamma; y + X\gamma) = F_\tau(b; y)$.
4. $XA(A^{-1}b) = Xb$, so $F_\tau(A^{-1}b; y, XA) = F_\tau(b; y, X)$.

In each case the map between the two sets of minimizers is a bijection, so a minimizer of one problem gives one of the other. If $y_i = x_i^{\mathsf T}\beta + e_i$ with errors independent of $x_i$ and a distribution function $G$, then the conditional $\tau$-quantile of $y$ at $x$ is $x^{\mathsf T}\beta + G^{-1}(\tau)$. With an intercept, all quantile lines have the same slope and differ by $G^{-1}(\tau)$ in the intercept. They are parallel. The lines of @fig:linm-quantile have the slopes $-5.83$, $-7.10$ and $-8.86$, so for the cars the spread of the errors changes with the weight, and the model with independent errors does not hold.
:::

::: solution exr:linm-huber
For $\lvert x \rvert > c$, $e^{-\rho_c(x)}/\sqrt{2\pi} = \varphi(c)\, e^{-c(\lvert x \rvert - c)}$, and $\int_c^\infty \varphi(c) e^{-c(x - c)}\, dx = \varphi(c)/c$. So
$$ \int f_0 = (1 - \varepsilon) \Bigl( 2\Phi(c) - 1 + \frac{2\varphi(c)}{c} \Bigr) = (1 - \varepsilon) \Bigl( 1 + \frac{2\varphi(c)}{c} - 2\Phi(-c) \Bigr) , $$
which is 1 exactly when $\varepsilon/(1 - \varepsilon) = 2\varphi(c)/c - 2\Phi(-c)$. Since $\rho_c(x) \le x^2/2$, $f_0 \ge (1 - \varepsilon)\varphi$. So $h = (f_0 - (1 - \varepsilon)\varphi)/\varepsilon$ is nonnegative with integral $(1 - (1 - \varepsilon))/\varepsilon = 1$, a density. The log likelihood of $\mu$ is $n \log(1 - \varepsilon) - \frac{n}{2}\log(2\pi) - \sum_i \rho_c(x_i - \mu)$, so the maximum likelihood estimator minimizes $\sum_i \rho_c(x_i - \mu)$. That is Huber's estimator. For $c = 1.345$, $2\varphi(c)/c - 2\Phi(-c) = 0.0615$, so $\varepsilon = 0.0615/1.0615 = 0.058$. So the usual cut-off is the best defence against about 6 percent of contamination.
:::

::: solution exr:linm-poly-table
The residual sums of squares and the mapped condition numbers agree with the table of @sec:linm-basis. In double precision the raw condition numbers come out as $322$, $1.29 \cdot 10^5$, $5.53 \cdot 10^7$, $2.73 \cdot 10^{10}$, $1.32 \cdot 10^{13}$ and $6.86 \cdot 10^{15}$ for $d = 1$ to 6, as in the table. For $d = 7$ to 10 they give $4.51 \cdot 10^{18}$, $9.71 \cdot 10^{20}$, $5.2 \cdot 10^{23}$ and $1.58 \cdot 10^{27}$, against $3.88 \cdot 10^{18}$, $2.30 \cdot 10^{21}$, $1.26 \cdot 10^{24}$ and $7.01 \cdot 10^{26}$. From $d = 7$ on, $\kappa_2$ is past $1/u \approx 9.0 \cdot 10^{15}$. The computed smallest singular value is then of the size $u\, \sigma_1$ and carries no correct digits, so the computed ratio has only the right size.
:::

::: solution exr:linm-lean
The lemma is `Submodule.sub_starProjection_mem_orthogonal`. Membership in `Kᗮ` is by definition orthogonality to every `w ∈ K`, so the second statement is the first one applied to `w`.

```lean
import Mathlib.Analysis.InnerProductSpace.Projection.Basic

open scoped InnerProductSpace

example {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (K : Submodule ℝ E) [K.HasOrthogonalProjection] (y : E) :
    y - K.starProjection y ∈ Kᗮ :=
  K.sub_starProjection_mem_orthogonal y

example {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (K : Submodule ℝ E) [K.HasOrthogonalProjection] (y w : E) (hw : w ∈ K) :
    ⟪w, y - K.starProjection y⟫_ℝ = 0 :=
  K.sub_starProjection_mem_orthogonal y w hw
```

For a design $X$ of rank $p$, take `K` the column space in `EuclideanSpace ℝ (Fin n)`. Then `K.starProjection y` is $Hy = \hat y$, and the residual $y - \hat y$ is orthogonal to every column.
:::

::: solution exr:linm-log-log
With both predictors, $\log y = 10.110 - 0.6735 \log w - 0.3598 \log \text{hp}$, with $R^2 = 0.796$. With $\log w$ only, $\log y = 11.515 - 1.0575 \log w$, with $R^2 = 0.765$. In the second fit a rise of 1 percent in the weight multiplies $y$ by $1.01^{-1.0575}$, a fall of about 1.05 percent. In the first fit, at a fixed horsepower, the fall is about 0.67 percent. The elasticity does not depend on the weight, which is the property that makes the logarithm the natural scale here.
:::

::: solution exr:linm-model-year
With the year, $\hat y = -13.719 - 6.4477\, x - 0.0050\, \text{hp} + 0.7487\, \text{year}$, with $\mathrm{RSS} = 4565.65$ and $R^2 = 0.808$, against 0.706 without the year. The horsepower now adds almost nothing. Without it, $\hat y = -14.347 - 6.6321\, x + 0.7573\, \text{year}$, with $\mathrm{RSS} = 4568.95$ and again $R^2 = 0.808$. So at a fixed weight the fuel economy rose by about 0.76 miles per gallon per year. The mean fuel economy rose from 17.69 for the 29 cars of 1970 to 32.0 for the 30 cars of 1982, about 1.19 per year. The difference is weight: the mean weight fell from 3373 to 2434 pounds over these years, which the model credits with $6.63 \cdot 0.939 = 6.2$ miles per gallon, beside $12 \cdot 0.757 = 9.1$ from the years. The model does not fit these two groups exactly, so the sum 15.3 is close to the observed 14.3 but not equal.
:::

::: solution exr:linm-quantile-fuel-use
The lines are $-0.6359 + 1.5333\, x$, $-0.2709 + 1.6894\, x$ and $0.0004 + 1.9288\, x$ in gallons per 100 miles. There are 38, 194 and 352 cars below them. The median line has 3 cars on it, and $194 \le 196 \le 197$. The gap between the 0.9 and the 0.1 line is 1.43 at 2000 pounds and 2.61 at 5000 pounds. In miles per gallon the lines came together for heavy cars, and in fuel use they part. The spreads of @sec:linm-diagnostics show the same reversal: on the scale $100/y$, the heavy cars with a high fuel use spread most. The steepest line is now the 0.9 line, the cars that use the most fuel for their weight.
:::
