---
title: Digits in two numbers
---

The data of this chapter come from the optical digits of E. Alpaydin and C. Kaynak [@alpaydin1998]. Each of the 1797 rows is an image of 8 by 8 pixels of a handwritten digit, with a grey level from 0 to 16 in each pixel. Each of the ten digits has between 174 and 183 images. So the data matrix is $X \in \mathbb{R}^{1797 \times 64}$, and a label from 0 to 9 goes with each row. Three pixels at the edge are 0 in every image.

The question is this. Can we draw the 1797 images as points in the plane so that the ten digits separate? A point in the plane has two coordinates, so we must replace 64 numbers by 2. The two numbers should keep as much of the spread of the images as possible.

## Principal components recalled

A1 Chapter 14 answered the question for the data in general. We recall its results in the notation of this volume. The data matrix $X$ is $n \times p$, with rows $x_1^{\mathsf T}, \dots, x_n^{\mathsf T}$ and mean $\bar x$. The centred data $X_c$ has the rows $(x_i - \bar x)^{\mathsf T}$, and the sample covariance is $S = X_c^{\mathsf T} X_c / (n - 1)$. A1 writes $N \times d$ for the size and $\mathbf{w}_j$ for the directions; here they are $n \times p$ and $v_j$.

Let $S$ have the eigenvalues $\lambda_1 \ge \dots \ge \lambda_p \ge 0$ and orthonormal eigenvectors $v_1, \dots, v_p$. The variance of the data along a unit vector $v$ is $v^{\mathsf T} S v$. By @thm:pca-variance it is largest at $v = v_1$, with the value $\lambda_1$. Among the unit vectors perpendicular to $v_1, \dots, v_{k-1}$ it is largest at $v_k$, with the value $\lambda_k$. The vector $v_k$ is the [[principal-direction|principal direction]] number $k$, and the score of row $i$ on it is $z_{ik} = (x_i - \bar x)^{\mathsf T} v_k$ (@def:principal-score).

Two more results of A1 complete the picture. By @thm:pca-svd the directions are the right singular vectors of $X_c$, and $\lambda_k = \sigma_k^2 / (n - 1)$ with the singular values $\sigma_k$ of $X_c$. By @thm:best-subspace the span of $v_1, \dots, v_k$ is the subspace of dimension $k$ that is nearest to the centred rows in the sum of squared distances. The sum of the squared distances is then $(n - 1)(\lambda_{k+1} + \dots + \lambda_p)$.

## The digits in the plane

For the digits the total variance is $\operatorname{tr} S = 1202.15$, so the mean variance of a pixel is $18.78$. The largest six eigenvalues are 179.01, 163.72, 141.79, 101.10, 69.51 and 59.11. The first component holds the share $179.01 / 1202.15 = 14.89$ percent of the variance, and the second 13.62 percent. The three pixels that are always 0 give three zero columns of $X_c$. In fact $X_c$ has rank 61, so $\lambda_{62} = \lambda_{63} = \lambda_{64} = 0$.

@fig:eym-opening draws each image at its scores $(z_{i1}, z_{i2})$. The two scores hold 28.51 percent of the variance, and yet most digits form their own clouds. The zeros sit at the bottom, with the mean scores $(2.0, -21.1)$, and the fours at the right, with $(22.3, 0.6)$. The ones and sevens share the top, and the threes lie at the left. The fives and eights fall in the middle and overlap their neighbours.

A simple test measures how well the clouds separate. For each digit, take the mean of the scores of its images. Then call an image correct when it lies nearest to the mean of its own digit. On the two scores of @fig:eym-opening, 61.77 percent of the images are correct. On the first 13 scores the share is 89.26 percent, and on all 64 coordinates it is 90.48 percent.

So two numbers do not separate all the digits, but 13 numbers do almost as well as 64. The digits are close to a subspace of low dimension, and the rest of the chapter makes this precise. @sec:eym-choose explains where the number 13 comes from. @sec:eym-milestone proves that no subspace of dimension 13 does better in any reasonable sense.

::: check chk:eym-opening
1. Three pixels are 0 in every image. Why does $S$ have at least three zero eigenvalues, and what are the corresponding eigenvectors?
2. Every grey level is multiplied by 2. What happens to the eigenvalues of $S$, to the principal directions and to the shares of variance?
3. Can two orthonormal directions hold more than 28.51 percent of the variance of the digits? Which result of A1 answers this?
:::
