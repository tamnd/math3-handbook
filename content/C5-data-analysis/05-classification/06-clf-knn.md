---
title: Nearest neighbours
---

The third way to estimate the Bayes classifier uses no model at all. Points near $x$ should have about the same posterior $p_k(x)$, so the classes of the training points near $x$ estimate it.

## The rule

::: definition def:clf-knn (k-nearest neighbour classifier)
Let $x_1, \dots, x_n$ be training points with classes $y_1, \dots, y_n$, and let $1 \le k \le n$. For a new point $x$, order the training points by their Euclidean distance to $x$, with ties broken by the index, and let $N_k(x)$ be the first $k$. The **k-nearest neighbour classifier** (**k-NN**) assigns to $x$ the class that occurs most often in $N_k(x)$. A tie in this vote goes to the tied class with the nearest point in $N_k(x)$.
:::

::: lean def:clf-knn
:::

For two classes, the fraction $\hat p(x)$ of class 1 in $N_k(x)$ estimates $p(x)$, and the rule calls class 1 when $\hat p(x) > 1/2$, up to ties. With $k = 1$ the rule copies the class of the nearest training point.

::: algorithm alg:clf-knn (The k-nearest neighbour classifier)
Input: training points $x_i \in \mathbb{R}^p$ with classes $y_i$, a number $k \le n$, a new point $x$.
1. For each $i$, compute $d_i = |x - x_i|^2$.
2. Sort the indices by $d_i$, ties by the index, and keep the first $k$.
3. Count the votes for each class among the $k$ kept points.
4. Return the class with the most votes. If several classes tie, return the one whose first point comes earliest in the order of step 2.
:::

There is nothing to fit, but each new point costs $O(n p)$ operations for the distances and $O(n \log n)$ for the sort. The function `KNN` of the package `classify` follows these steps.

## The choice of k

@fig:clf-knn shows the effect of $k$. With $k = 1$ the boundary winds around every training point, and the training error is 0. As $k$ grows the boundary becomes smoother and nearer to the Bayes boundary. On 2000 new points from the same law (seed 20260604), the test errors are 407 for $k = 1$, 326 for $k = 5$ and 304 for $k = 25$, and the training errors are 0, 21 and 24. The Bayes error of this law is $\Phi(-1.5/\sqrt 2) = 0.1444$, about 289 errors in 2000.

::: figure fig:clf-knn {fig=c5-clf-knn width=0.95}
The k-NN regions for $k = 1$, 5 and 25 (left to right) on simulated data (seed 20260504). Class 0 has 100 points (filled), normal with mean $(0, 0)$ and covariance $I$, and class 1 has 100 (hollow), normal with mean $(1.5, 1.5)$ and covariance $I$. The shaded part is called class 1. The dashed line is the Bayes boundary $x_1 + x_2 = 1.5$.
:::

A small $k$ follows the noise of the training set, and a large $k$ averages over regions where $p(x)$ changes. In the limit $k = n$ the rule calls every point the majority class. Even $k = 1$ is not hopeless, as Cover and Hart showed.

::: proposition prop:clf-cover-hart (Cover and Hart) {lean="none: Mathlib has no convergence of the nearest neighbour in a sample to the query point, on which the limit of the 1-NN error rests"}
Let the training pairs be independent copies of $(X, Y)$, with two classes, posterior $p(x)$ and any law of $X$ on $\mathbb{R}^p$. As $n \to \infty$, the expected error rate of the 1-NN classifier tends to $R_{\mathrm{NN}} = E[2 p(X) (1 - p(X))]$, and
$$ R^* \le R_{\mathrm{NN}} \le 2 R^* (1 - R^*) \le 2 R^* . $$
:::

Cover and Hart proved the limit for class densities that are continuous almost everywhere, and the general case is in [@devroye1996, Chapter 5]. We do not prove it here; @exr:clf-cover-hart derives the bounds from it. The new point and its nearest neighbour have nearly the same posterior, and the rule errs when their two classes, drawn independently, differ. That has probability $2 p (1 - p)$. In the simulation the 1-NN test error 0.2035 lies between $R^* = 0.1444$ and $2 R^* (1 - R^*) = 0.2471$.

## Scaling and dimension

Distances depend on the units. On the 10 mean measurements of the tumours in their raw units, the area runs from 143.5 to 2501 and the smoothness from 0.05 to 0.16. So the area decides almost every distance. On the test tumours, k-NN makes these errors:

| $k$ | 1 | 3 | 5 | 9 | 15 | 25 | 51 |
|---|---|---|---|---|---|---|---|
| standardized | 14 | 13 | 12 | 10 | 10 | 9 | 7 |
| raw units | 26 |  | 17 |  | 17 |  |  |

Standardizing with the training means and standard deviations (@def:dmx-standardized) cuts the errors of 1-NN from 26 to 14. The table should not be used to pick $k$: a $k$ chosen on the test set makes its test error too optimistic. Choosing $k$ honestly is the work of cross-validation in the next chapter.

The digits have 64 pixels, and @sec:dmx-dimension warned that distances in high dimension can all look alike. For the digits they do not: the median ratio of the largest to the smallest distance is 4.12, against about 1.61 for independent uniform coordinates. So nearest neighbours should work, and they do. With the split of @sec:clf-irls, 1-NN makes 7 errors on the 597 test digits, three of them eights called ones. 3-NN and 5-NN make 9 each. The simple rule beats the multinomial logistic model, with its 23 errors, because the boundaries between the digits are far from linear in the pixels.

::: check chk:clf-knn
1. Why is the training error of 1-NN always 0 when no two training points coincide?
2. What does k-NN with $k = n$ predict?
3. If $R^* = 0.05$, what range does @prop:clf-cover-hart allow for $R_{\mathrm{NN}}$?
:::
