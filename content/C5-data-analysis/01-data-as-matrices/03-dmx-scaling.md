---
title: Centring, scaling and correlation
---

The four penguin columns have different units. A bill is a few centimetres long, a flipper is about 20 centimetres, and a body mass is a few kilograms written in grams. In @sec:dmx-opening the variance of the mass was 643131 g², and the variance of the bill depth was 3.90 mm². These numbers cannot be compared, and a method that adds them, as principal component analysis does, gives a result that depends on the units.

## Standardized data

Let $s_j = \sqrt{s_{jj}}$ be the [[standard-deviation|standard deviation]] of column $j$, and let $D_s = \operatorname{diag}(s_1, \ldots, s_p)$.

::: definition def:dmx-standardized (Standardized data)
Let $X \in \mathbb{R}^{n \times p}$ have mean $\bar{x}$ and column standard deviations $s_1, \ldots, s_p$, all positive. The **standardized data** is the matrix
$$ Z = X_c D_s^{-1} , \qquad z_{ij} = \frac{x_{ij} - \bar{x}_j}{s_j} . $$
The entry $z_{ij}$ is the z-score of item $i$ in variable $j$.
:::

Each column of $Z$ has mean 0 and variance 1, and it has no unit. A z-score of 2 says that the item lies 2 standard deviations above the mean of its column. The first penguin of the file has a flipper of 181 mm and a mass of 3750 g, so its z-scores are $(181 - 200.92)/14.06 = -1.42$ and $(3750 - 4201.75)/801.95 = -0.56$.

::: definition def:dmx-correlation-matrix (Sample correlation matrix)
Let $S$ be the sample covariance matrix of $X$, with positive diagonal. The **sample correlation matrix** of $X$ is
$$ R = D_s^{-1} S D_s^{-1} , \qquad r_{jk} = \frac{s_{jk}}{s_j s_k} . $$
:::

Its entry $r_{jk}$ is the sample version of the [[correlation]] of P1, and it lies in $[-1, 1]$ by the Cauchy-Schwarz inequality for the columns of $X_c$. The diagonal of $R$ is all ones. For the penguins, with the columns in the order bill length, bill depth, flipper length and body mass,
$$ R = \begin{bmatrix} 1 & -0.235 & 0.656 & 0.595 \\ -0.235 & 1 & -0.584 & -0.472 \\ 0.656 & -0.584 & 1 & 0.871 \\ 0.595 & -0.472 & 0.871 & 1 \end{bmatrix} . $$
The strongest pair is the flipper and the mass, with $r_{34} = 0.871$.

::: proposition prop:dmx-correlation-scaling (Correlation does not see units)
Let $X \in \mathbb{R}^{n \times p}$ have positive column standard deviations.

1. The sample covariance matrix of $Z$ is the sample correlation matrix $R$ of $X$.
2. Let $A$ be a diagonal matrix with positive diagonal, let $c \in \mathbb{R}^p$, and let $Y = XA + \mathbf{1} c^{\mathsf T}$. Then $S_Y = A S_X A$ and $R_Y = R_X$.
:::

::: proof
The columns of $Z$ have mean 0, so $Z$ is its own centred matrix. Its covariance is
$$ \frac{1}{n - 1} Z^{\mathsf T} Z = D_s^{-1} \Big( \frac{1}{n - 1} X_c^{\mathsf T} X_c \Big) D_s^{-1} = D_s^{-1} S D_s^{-1} = R . $$
For the second part, the mean of $Y$ is $A \bar{x} + c$, so $Y_c = Y - \mathbf{1}(A\bar{x} + c)^{\mathsf T} = X_c A$, because $A$ is symmetric. Then $S_Y = \frac{1}{n - 1} A X_c^{\mathsf T} X_c A = A S_X A$. The diagonal of $S_Y$ is $a_j^2 s_{jj}$, so the standard deviations of $Y$ are $a_j s_j$ and $D_{s,Y} = A D_s$. Diagonal matrices commute, so
$$ R_Y = (A D_s)^{-1} A S_X A (A D_s)^{-1} = D_s^{-1} A^{-1} A S_X A A^{-1} D_s^{-1} = R_X . $$
:::

The proposition needs $A$ positive. A negative $a_j$ changes the sign of row and column $j$ of $R$, and a matrix $A$ that is not diagonal mixes the variables. Exercise @exr:dmx-rescaled-copy looks at the sign.

## Scaling changes the principal components

The covariance does see units, and so does everything built from its eigenvectors. A1 warned about this (@pit:pca-units). The penguins show how large the effect is. @fig:dmx-scaling draws the first [[principal-direction|principal direction]] of the raw data and of the standardized data.

::: figure fig:dmx-scaling {fig=c5-dmx-scaling width=0.85}
The four entries of the first principal direction of the penguins. Left, from the covariance of the raw data, where the body mass in grams takes 99.99 percent of the variance. Right, from the covariance of the standardized data, which is the correlation matrix, where all four measurements take part and the first component has 68.84 percent of the variance.
:::

For the raw data the first direction is $(0.0040, -0.0012, 0.0153, 0.9999)$. It is almost the mass axis, and its eigenvalue is 99.99 percent of the trace of $S$. PCA of the raw data reports that the penguins vary in mass and in nothing else. Write the mass in kilograms instead, and the first direction becomes $(0.265, -0.078, 0.960, 0.048)$, with 91.97 percent of the variance. Now the flipper length dominates, because its variance of 197.7 mm² is the largest number in the new $S$.

The standardized data has covariance $R$. Its eigenvalues are 2.7538, 0.7725, 0.3652 and 0.1085, and their sum is 4. The shares are 68.84, 19.31, 9.13 and 2.71 percent. The first direction is $(0.455, -0.400, 0.576, 0.548)$: a large bird has a long bill, a long flipper and a high mass, and a shallow bill. This answer does not change if we measure in inches or pounds, by @prop:dmx-correlation-scaling.

Standardization is a choice and not a rule. If all columns share one unit and their spreads carry meaning, as the 64 pixel intensities of a digit image do, then scaling a column with little variance up to variance 1 amplifies noise. In the 1797 digit images, pixel 56 at a corner is 0 in all images but one. Standardizing it gives this one speck the same weight as a pixel on the strokes, and three other pixels are 0 in every image, so the algorithm below stops on them.

## The standardize algorithm

::: algorithm alg:dmx-standardize (Standardize the columns)
**Input:** a matrix $X \in \mathbb{R}^{n \times p}$ with $n \ge 2$.

1. For each column $j$, compute the mean $\bar{x}_j$.
2. For each column $j$, compute $s_j$ as the square root of $\frac{1}{n - 1} \sum_i (x_{ij} - \bar{x}_j)^2$. If $s_j = 0$, stop: the column is constant.
3. Return $z_{ij} = (x_{ij} - \bar{x}_j)/s_j$, with $\bar{x}$ and $s$.

**Output:** $Z$, $\bar{x}$ and $s$. The cost is $O(np)$.
:::

The Go function computes the deviations from the mean in a second pass. It does not use the one-pass formula $\sum x^2 - n \bar{x}^2$, which loses digits when the mean is large against the spread.

```go file=examples/C5/describe/describe.go region=standardize
n, p := len(X), len(X[0])
m = Mean(X)
s = make([]float64, p)
for _, x := range X {
    for j := range x {
        s[j] += (x[j] - m[j]) * (x[j] - m[j])
    }
}
for j := range s {
    s[j] = math.Sqrt(s[j] / float64(n-1)) // the sample standard deviation
    if s[j] == 0 {
        return nil, nil, nil, errors.New("describe: a constant column")
    }
}
Z = make([][]float64, n)
for i, x := range X {
    Z[i] = make([]float64, p)
    for j := range x {
        Z[i][j] = (x[j] - m[j]) / s[j]
    }
}
```

The program keeps $\bar{x}$ and $s$, because a new item must be scaled with the numbers of the training data and not with its own.

## Robust scaling

The mean and the standard deviation move with a single bad value. Suppose that the mass of the first penguin was typed as 37500 g instead of 3750 g. The standard deviation of the mass rises from 802 g to 1971 g, and the correlation of the flipper and the mass falls from 0.871 to 0.283. One typo in 342 rows hides the strongest relation in the data.

The [[median-absolute-deviation|median absolute deviation]] of P2 (@def:desc-mad) resists such values. Robust scaling replaces the mean by the median $m_j$ of column $j$ and the standard deviation by $1.4826 \cdot \operatorname{MAD}_j$:
$$ z_{ij} = \frac{x_{ij} - m_j}{1.4826 \cdot \operatorname{MAD}_j} . $$
The factor makes $1.4826 \cdot \operatorname{MAD}$ estimate $\sigma$ for normal data. For the penguins the medians are 44.45 mm, 17.3 mm, 197 mm and 4050 g, and the MADs are 4.75 mm, 1.5 mm, 11 mm and 600 g. The mass is scaled by $1.4826 \cdot 600 = 889.6$ g, near the standard deviation 802 g. After the typo the median and the MAD of the mass do not change at all. The bad value gets a robust z-score of 37.6, against an ordinary z-score of 16.8, so it is easier to find.

::: check chk:dmx-scaling
1. A column has mean 10 and standard deviation 4. What are the z-scores of the values 2 and 16?
2. Why is the trace of the correlation matrix equal to $p$?
3. We measure the flipper in centimetres instead of millimetres. Which of $S$, $R$ and the first principal direction of $S$ change?
:::
