---
title: Two variables
---

Often each unit of a study gives two numbers: the height and the weight of a person, or the sleep of a patient with each of two drugs. The data are pairs $(x_1, y_1), \ldots, (x_n, y_n)$, and the model is an i.i.d. sample of random pairs $(X_i, Y_i)$ from one joint law. The two numbers of a pair may depend on each other; different pairs are independent. The first picture is the scatter plot, one point for each pair.

## Sample covariance and correlation

The summaries of one variable carry over to each coordinate. A new summary measures how the two vary together.

The sample covariance and the sample correlation are
$$ s_{xy} = \frac{1}{n - 1} \sum_{i=1}^n (x_i - \bar{x})(y_i - \bar{y}) , \qquad r = \frac{s_{xy}}{s_x s_y} , $$
where $s_x$ and $s_y$ are the sample standard deviations of the two coordinates. The number $r$ is the correlation coefficient of S22. It is also the [[correlation]] of P1 for the empirical joint law, which puts the mass $\frac1n$ on each data point, since the factors $\frac{1}{n-1}$ cancel in the ratio. So the rules of P1 hold for it: $-1 \le r \le 1$, and $r = \pm 1$ exactly when all the points lie on one line that is not horizontal or vertical (@prop:correlation-bounds).

The facts about the sample variance carry over too. The proof of @prop:desc-variance-identity, with products in place of squares, gives
$$ \sum_{i=1}^n (x_i - \bar{x})(y_i - \bar{y}) = \sum_{i=1}^n x_i y_i - n \bar{x} \bar{y} , \qquad \mathbb{E}[S_{XY}] = \operatorname{Cov}(X, Y) , $$
where $S_{XY}$ is the random version of $s_{xy}$. If $X$ and $Y$ have finite variances, the strong law applied to $X_i$, $Y_i$, $X_i^2$, $Y_i^2$ and $X_i Y_i$ shows that $r$ converges almost surely to the correlation $\rho$ of the joint law. Welford's method extends to the covariance, with the update $C_k = C_{k-1} + (x - m^x_{k-1})(y - m^y_k)$.

::: example ex:desc-sleep-pairs (The two columns of the sleep data)
Student's table gives, for each patient, the extra sleep with the first drug,
$$ 0.7, \; -1.6, \; -0.2, \; -1.2, \; -0.1, \; 3.4, \; 3.7, \; 0.8, \; 0.0, \; 2.0 , $$
and with the second drug,
$$ 1.9, \; 0.8, \; 1.1, \; 0.1, \; -0.1, \; 4.4, \; 5.5, \; 1.6, \; 4.6, \; 3.4 . $$
The means are 0.75 and 2.33, and the sample variances are 3.201 and 4.009. The sample covariance is 2.848, so $r = \frac{2.848}{1.789 \cdot 2.002} = 0.795$. A patient who sleeps more with one drug tends to sleep more with the other.

The differences of Section 1 have the sample variance $3.201 + 4.009 - 2 \cdot 2.848 = 1.513$, by the rule for the variance of a difference. Without the positive covariance it would be 7.21. This is why the study gave both drugs to each patient: the comparison within a patient removes the large differences between patients.
:::

## The sample covariance matrix

With $d$ variables, the data form the [[data-matrix|data matrix]] $X$ of A1, with $n$ rows and $d$ columns. Let $X_c$ be the [[centred-data|centred data]], with the mean of each column subtracted. The [[sample-covariance|sample covariance matrix]]
$$ S = \frac{1}{n - 1} X_c^\top X_c $$
has $s_{jj}$, the sample variance of column $j$, on its diagonal and the sample covariances off it. It is symmetric and positive semidefinite, because $v^\top S v = \frac{1}{n-1} \lVert X_c v \rVert^2 \ge 0$. The number $v^\top S v$ is the sample variance of the combined variable $\sum_j v_j x_{ij}$. A1 found the directions of the largest variance as eigenvectors of $S$, the principal components. Chapter 12 uses $S$ for the normal linear model.

## Correlation is not the whole story

A correlation is one number, and clouds of different shapes can give the same number. Frank Anscombe made four sets of 11 pairs with the same means, the same variances and the same correlation 0.816 [@anscombe1973]. One set is a linear cloud. One is a smooth curve with no noise. One is a perfect line except for one point. In one, ten points share the same $x$ and a single point far away makes the correlation. The summaries do not tell these apart, and the scatter plots do.

::: pitfall pit:desc-zero-correlation (Zero correlation, strong dependence)
Let $x$ take the values $-2, -1, 0, 1, 2$ and let $y = x^2$. Then $\bar{x} = 0$ and $\sum x_i y_i = \sum x_i^3 = 0$, so $r = 0$. But $y$ is a function of $x$. The correlation measures how close the points are to a line, and a parabola is not a line. Look at the scatter plot before you trust $r$.
:::

Groups inside the data can reverse a correlation. S22 met this as Simpson's paradox for rates. The same happens for $r$: in each of two groups $y$ can fall as $x$ rises, while the pooled data, with one group higher in both coordinates, show $y$ rising with $x$. A summary of pooled data describes the pooled data. It does not say what happens inside each group.

::: check chk:desc-bivariate
1. Find $s_{xy}$ and $r$ for the pairs $(1, 2)$, $(2, 1)$, $(3, 4)$, $(4, 3)$.
2. If every $y_i$ is replaced by $a + b y_i$ with $b < 0$, what happens to $s_{xy}$ and to $r$?
3. Show that $\frac{1}{n-1} \sum_i \bigl( (x_i - \bar{x}) - (y_i - \bar{y}) \bigr)^2 = s_x^2 + s_y^2 - 2 s_{xy}$.
:::
