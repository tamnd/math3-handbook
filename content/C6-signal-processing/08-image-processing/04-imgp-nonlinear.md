---
title: Filters that are not linear
---

A filter with a mask is linear. This section treats two useful operations that are not.

## Spreading the gray values

A dark photograph has most of its values in a small range near $0$. We look for an increasing function $T$ such that the values $T(f[i,j])$ fill the range from $0$ to $1$ evenly. **Histogram equalization** takes for $T(v)$ the share of the pixels with a value of at most $v$.

::: proposition prop:imgp-equalization (Equal shares) {lean="none: Mathlib has no theorem that F(X) is uniform for a continuous distribution function F, and the discrete part needs counting of pixels by values that has no short statement there"}
1. If a random variable $X$ has a continuous distribution function $F$, then $F(X)$ is uniform on $[0, 1]$.
2. Let an image have $n$ pixels, and let $T(v)$ be $\frac1n$ times the number of pixels with a value of at most $v$. For $0 \le t \le 1$ the share of the pixels with $T(f[i,j]) \le t$ is at most $t$. It equals $t$ if $t$ is one of the values $T(f[i,j])$.
:::

Part 1 is @exr:rv-probability-integral, with the [[distribution-function|distribution function]] in the role of $T$. Part 2 is the same argument with counts (@exr:imgp-equalization). On a grid the result is only nearly uniform, because pixels with equal values stay equal. For the $16$ values
$$ 1, 1, 2, 2, 2, 2, 2, 3, 3, 3, 3, 3, 3, 3, 3, 8 $$
the function $T$ takes the four values $\frac{2}{16}, \frac{7}{16}, \frac{15}{16}, 1$. The gap between $3$ and $8$ shrinks to $\frac1{16}$, because only one pixel has a value above $3$.

## The middle value

A wrong pixel spoils every mean that contains it. The [[median]] does better. The **median filter** with a window of $2r + 1$ pixels replaces each value by the middle one in the sorted window.

::: proposition prop:imgp-median (What a median keeps) {lean="none: Mathlib has no median of a finite list of reals as a function, so the median filter and its rules have no statement there"}
Consider the median filter with a window of $2r + 1$ pixels.

1. If $\varphi \colon \mathbb{R} \to \mathbb{R}$ is nondecreasing, then the median filter applied to $\varphi(f)$ gives $\varphi$ of the median filter applied to $f$.
2. In one dimension, with the window of the $2r + 1$ nearest places, a monotone sequence does not change.
3. If at most $r$ of the values in a window are changed, the median of the window stays between the smallest and the largest of the other values in it.
:::

The proof is @exr:imgp-median. Part 2 includes the ends, where the nearest value is repeated. It explains why the filter keeps an edge: a step is a monotone sequence. A mean of $2r + 1$ places puts $2r$ new values between the two sides of the step.

::: example ex:imgp-median (One wrong value beside an edge)
Take the row $(2, 2, 9, 2, 7, 7, 7)$, a step from $2$ to $7$ with a wrong value $9$. For the five inner places the windows of three are $(2, 2, 9)$, $(2, 9, 2)$, $(9, 2, 7)$, $(2, 7, 7)$ and $(7, 7, 7)$. The medians are $2, 2, 7, 7, 7$, and the means are $4.33, 4.33, 6, 5.33, 7$.

The medians have no $9$ and a sharp step. But it stands one place too far to the left, because the window $(9, 2, 7)$ holds two large values. In the means the wrong value has spread over three places.
:::

@fig:imgp-median shows this row, and then a picture of $32 \times 32$ pixels in which about one value in ten is wrong.

::: figure fig:imgp-median {fig=c6-imgp-median width=0.95}
Left: the row of @ex:imgp-median as bars, its medians (solid) and its means (dashed). Then an edge with values that are replaced by $0$ or $1$ at random, the median of $3 \times 3$ pixels, and the mean of $3 \times 3$ pixels.
:::

In this picture $104$ of $1024$ pixels are wrong by more than $0.05$. After the median one pixel is, and after the mean $408$ are.

The median has two weak sides. It rounds corners: at the corner pixel of a bright quadrant only $4$ of the $9$ pixels in the window are bright, so the pixel becomes dark. Against normal noise it is also weaker than the mean. For nine independent normal values with variance $\sigma^2$ the mean has the variance $\frac{\sigma^2}{9} = 0.111 \, \sigma^2$, and the median $0.166 \, \sigma^2$.

::: check chk:imgp-nonlinear
1. An image is equalized twice. What does the second time change?
2. A window of $3 \times 3$ pixels has four wrong values. Can the median be a wrong value? Can it lie outside the range of the correct ones?
3. Give a row on which the median of three changes a value although no value is wrong.
:::
