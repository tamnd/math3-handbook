---
title: Compressing a picture
---

A picture of $4000 \times 3000$ pixels with three bytes for each pixel has $36$ million bytes. The file from a camera is often ten times smaller. **Transform coding** does this in three steps: write each block of pixels in a suitable orthonormal basis, round the coefficients, and store the rounded numbers with a code. JPEG uses blocks of $8 \times 8$ pixels.

## A basis of cosines

::: proposition prop:imgp-dct (Cosines diagonalize the second difference)
Let $N \ge 2$, and let $T$ be the $N \times N$ matrix of the map
$$ (Tx)[n] = 2x[n] - x[n-1] - x[n+1] , \qquad x[-1] = x[0] , \quad x[N] = x[N-1] . $$ {#eq:imgp-second-difference}
Let $\alpha_0 = \sqrt{1/N}$ and $\alpha_k = \sqrt{2/N}$ for $k \ge 1$. For $0 \le k < N$ the vector
$$ c_k[n] = \alpha_k \cos \Big( \frac{\pi k}{N} \Big( n + \frac12 \Big) \Big) , \qquad 0 \le n < N , $$ {#eq:imgp-cosines}
is an eigenvector of $T$ with the eigenvalue $2 - 2 \cos \frac{\pi k}{N}$. The vectors $c_0, \dots, c_{N-1}$ are an orthonormal basis of $\mathbb{R}^N$.
:::

::: lean prop:imgp-dct
:::

The rule at the ends mirrors the row, and the cosines have this symmetry. The eigenvalues are distinct and $T$ is symmetric, so the vectors are orthogonal (@exr:imgp-dct).

The map from $x$ to the numbers $\langle c_k, x \rangle$ is the **discrete cosine transform of type II**. The [[discrete-cosine-transform|discrete cosine transform]] of C1, Chapter 5, is the type I: it samples the cosines at the points $\frac{\pi j}{n}$ with both ends, and halves the terms at the ends.

Let $C$ be the matrix with the rows $c_0, \dots, c_7$. A block $F$ of $8 \times 8$ pixels has the coefficients $Y = C F C^{\mathsf T}$, and $F = C^{\mathsf T} Y C$. So $F$ is the sum of the $64$ blocks $c_k c_l^{\mathsf T}$ of @fig:imgp-cosines with the weights $Y[k, l]$.

::: figure fig:imgp-cosines {fig=c6-imgp-cosines width=0.62}
The $64$ blocks $c_k c_l^{\mathsf T}$, with $k$ from top to bottom and $l$ from left to right. White is the largest value of a block and black its opposite.
:::

## Which basis is best?

We want most of the energy of a random block in few coefficients.

::: theorem thm:imgp-karhunen-loeve (The best basis on average) {lean="none: the best basis on average needs the Ky Fan maximum principle for the eigenvalues of a covariance matrix, which Mathlib does not have"}
Let $X$ be a random vector in $\mathbb{R}^N$ with mean $0$ and finite second moments. Let its covariance matrix $\Sigma$ have the eigenvalues $\lambda_1 \ge \dots \ge \lambda_N$ with orthonormal eigenvectors $e_1, \dots, e_N$. For every orthonormal basis $g_1, \dots, g_N$ and every $k \le N$,
$$ \sum_{i=1}^{k} \mathbb{E} \langle g_i, X \rangle^2 \le \lambda_1 + \dots + \lambda_k , $$ {#eq:imgp-kl}
with equality for all $k$ if $g_i = e_i$ for all $i$.
:::

::: proof
We have $\mathbb{E} \langle g, X \rangle^2 = g^{\mathsf T} \Sigma g = \sum_j \lambda_j \langle g, e_j \rangle^2$. So the left side is $\sum_j \lambda_j w_j$ with $w_j = \sum_{i \le k} \langle g_i, e_j \rangle^2$. By Bessel's inequality $0 \le w_j \le 1$, and $\sum_j w_j = \sum_{i \le k} \lVert g_i \rVert^2 = k$. Hence
$$ \sum_{j \le k} \lambda_j - \sum_{j} \lambda_j w_j = \sum_{j \le k} \lambda_j (1 - w_j) - \sum_{j > k} \lambda_j w_j \ge \lambda_k \Big( k - \sum_j w_j \Big) = 0 . $$
For $g_i = e_i$ the left side of @eq:imgp-kl is $\sum_{i \le k} \lambda_i$.
:::

The coefficients in a basis of eigenvectors are the **Karhunen-Loève transform** of $X$. They are uncorrelated. A file would have to store the basis, since it depends on $\Sigma$. The cosines are fixed, and for pictures they come close.

As a model for one row of $8$ pixels take $\Sigma[j, k] = \rho^{|j-k|}$ with $\rho = 0.95$. The two largest eigenvalues hold $95.07$ percent of the energy, and the first two cosines $95.00$ percent. We can also compare the bases by the size of a file. Suppose that a basis has coefficients with the variances $v_1, \dots, v_N > 0$, and that all are rounded to multiples of one small step. A coefficient with twice the standard deviation then needs about one more bit. So the mean number of bits depends on the product $v_1 \cdots v_N$. The *coding gain* of the basis is
$$ \frac{\frac1N (v_1 + \dots + v_N)}{(v_1 \cdots v_N)^{1/N}} . $$ {#eq:imgp-coding-gain}
The numerator is $\frac1N \operatorname{tr} \Sigma$ for every basis. With the eigenvectors $e_j$ we have $v_i = \sum_j \lambda_j \langle g_i, e_j \rangle^2$, a mean of the $\lambda_j$ with weights of sum $1$. The logarithm is concave, so $\log v_i \ge \sum_j \langle g_i, e_j \rangle^2 \log \lambda_j$. The sum over $i$ gives $v_1 \cdots v_N \ge \lambda_1 \cdots \lambda_N = \det \Sigma$, with equality for the eigenvectors.

The gain is a ratio of variances, that is, of powers, so in decibels it is $10 \log_{10}$ of the ratio. For $\rho = 0.95$ and $N = 8$ the best gain is $(1 - \rho^2)^{-7/8} = 7.67$, or $8.846$ dB. The cosines have $8.826$ dB, and the pixels themselves have $0$ dB.

## One block

::: algorithm alg:imgp-jpeg (One block of JPEG and back)
Input: a block `f` of $8 \times 8$ gray values from $0$ to $255$, and a number `scale`. `Table` holds the steps that the standard gives as an example [@wallace1992]. They lie between $10$ and $121$ and are larger for high frequencies.

```go file=examples/C6/imaging/jpeg.go region=jpeg
c := Cosines(8)
step := func(k, l int) float64 { return math.Max(1, math.Round(scale*Table[k][l])) }
y := Mul(Mul(c, New(8, 8, func(i, j int) float64 { return f[i][j] - 128 })), T(c))
q = New(8, 8, func(k, l int) float64 { return math.Round(y[k][l] / step(k, l)) })
z := New(8, 8, func(k, l int) float64 { return q[k][l] * step(k, l) })
g = Mul(Mul(T(c), z), c)
g = New(8, 8, func(i, j int) float64 { return math.Max(0, math.Min(255, math.Round(g[i][j]+128))) })
```
:::

The rounded numbers `q` go into the file, and the last lines rebuild the block `g`. The fast cosines have large steps, because the eye sees fine changes less well.

::: example ex:imgp-block (A ramp)
Let all rows of a block be $100, 108, 116, 124, 132, 140, 148, 156$. After the subtraction of $128$ the row is odd about its middle, so only the odd cosines occur. All rows are equal, so only the first row of $Y$ is not $0$. It is
$$ (0, \; -145.77, \; 0, \; -15.24, \; 0, \; -4.55, \; 0, \; -1.15) . $$
The steps in the first row of the table are $16, 11, 10, 16, 24, 40, 51, 61$. Rounding the quotients gives $(0, -13, 0, -1, 0, 0, 0, 0)$. The reader multiplies them by the steps and has $-143$ and $-16$. Every row of the rebuilt block is
$$ 101, \; 108, \; 117, \; 125, \; 131, \; 139, \; 148, \; 155 , $$
and no pixel is wrong by more than $1$.
:::

@fig:imgp-jpeg applies the algorithm to all blocks of a picture.

::: figure fig:imgp-jpeg {fig=c6-imgp-jpeg width=0.95}
From left to right: a picture of $96 \times 96$ pixels, and the same picture after @alg:imgp-jpeg with the scales $0.4$, $2$ and $8$.
:::

Of the $9216$ coefficients $1370$, $745$ and $336$ are not $0$. The root of the mean square error is $3.05$, $7.05$ and $13.04$ gray values. At the scale $8$ ripples fill each block with an edge. The wavelets of @sec:wvlt-image avoid the blocks.

::: check chk:imgp-jpeg
1. All pixels of a block have the value $140$. What is $Y$, and what does the file hold for the scale $1$?
2. A coefficient has the step $24$. How large can its error be after the rounding?
3. The variances of two coefficients are $9$ and $1$. What is the coding gain?
:::
