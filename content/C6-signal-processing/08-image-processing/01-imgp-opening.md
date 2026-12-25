---
title: A picture as a table
---

A photograph in gray is a table of numbers, one number for each small square.

::: definition def:imgp-image (Digital image)
A **digital image** with $M$ rows and $N$ columns is a real function $f$ on the pairs $(i, j)$ with $0 \le i < M$ and $0 \le j < N$. The number $f[i,j]$ is the gray value in row $i$, counted from the top, and column $j$, counted from the left. Each pair $(i, j)$ is a **pixel**.
:::

::: lean def:imgp-image
:::

Here $0$ is usually black, and $1$ or $255$ is white. The *histogram* of an image counts how many pixels have each gray value. It forgets where the pixels are.

## Masks

A filter in the plane replaces each value by a weighted sum of its neighbors. The weights are the *mask* $h[k,l]$ with $|k| \le a$ and $|l| \le b$. The output is
$$ g[i,j] = \sum_{k=-a}^{a} \sum_{l=-b}^{b} h[k,l] \, f[i-k, \, j-l] . $$ {#eq:imgp-filter}
This is the convolution of @def:ltis-convolution with two indices. Near the border the sum asks for pixels outside the image. There we take the value of the nearest pixel. So a mask with the sum $1$ keeps every constant image.

The mean of $3 \times 3$ pixels has nine entries $\frac19$. The mask with the row $(\frac12, 0, -\frac12)$ gives $\frac12 (f[i, j+1] - f[i, j-1])$. It is $0$ where the picture is constant along the row, and large where the gray value changes along the row. @fig:imgp-masks shows three masks at work.

::: figure fig:imgp-masks {fig=c6-imgp-masks width=0.95}
From left to right: a picture of $64 \times 64$ pixels, the mean of $5 \times 5$ pixels, the Gaussian filter of width $2$ (@sec:imgp-gaussian), and the difference along the row. In the last picture $0$ is gray.
:::

## Two passes in place of one

::: definition def:imgp-separable (Separable filter)
A mask $h$ is separable if $h[k,l] = u[k] \, v[l]$ for two vectors $u$ and $v$. The filter with this mask is a **separable filter**.
:::

::: lean def:imgp-separable
:::

As a matrix, $h = u v^{\mathsf T}$ is a column times a row, as in @fig:imgp-separable. The mean of $3 \times 3$ pixels has $u = v = \frac13 (1, 1, 1)$.

::: figure fig:imgp-separable {fig=c6-imgp-separable width=0.6}
The mask of the Gaussian filter of width $1$ is a column times a row. Dark squares are large weights.
:::

::: proposition prop:imgp-separable (Separable masks have rank 1) {lean="none: this library has only one direction, from separable to rank 1, not the converse"}
A mask that is not $0$ is separable if and only if its matrix has rank $1$. If $h = u v^{\mathsf T}$, the filter with the mask $h$ is the filter with the row $v^{\mathsf T}$ followed by the filter with the column $u$.
:::

The first part is a fact on matrices. For the second part, sum over $l$ first in @eq:imgp-filter:
$$ g[i,j] = \sum_k u[k] \Big( \sum_l v[l] \, f[i-k, \, j-l] \Big) . $$ {#eq:imgp-two-passes}
You find the details, with the border, in @exr:imgp-separable. For $p$ rows and $q$ columns the two passes cost $p + q$ products a pixel, and the direct sum costs $pq$. For $9 \times 9$ this is $18$ in place of $81$.

A mask of rank $r$ is a sum of $r$ separable masks, so $r$ such pairs of passes are enough. The mask
$$ \begin{pmatrix} 0 & 1 & 0 \\ 1 & -4 & 1 \\ 0 & 1 & 0 \end{pmatrix} $$ {#eq:imgp-laplace-mask}
of the discrete Laplacian has rank $2$. It is the second difference $(1, -2, 1)$ along the rows plus the same along the columns.

::: check chk:imgp-opening
1. An image has $M = 480$ rows and $N = 640$ columns. How many pixels does it have, and which pixel is in the lower left corner?
2. Which mask moves the picture by one pixel to the right?
3. How many products a pixel does the mean of $15 \times 15$ pixels cost directly, and how many as a separable filter?
:::
