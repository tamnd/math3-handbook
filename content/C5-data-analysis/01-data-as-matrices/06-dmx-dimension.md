---
title: The curse of dimensionality
---

The penguins live in $\mathbb{R}^4$, a digit image in $\mathbb{R}^{64}$, and a gene expression profile in $\mathbb{R}^{20000}$. Pictures in the plane guide our thinking about distances, and in high dimensions several of these pictures are wrong. R. Bellman called the trouble the **curse of dimensionality** [@bellman1961]. He meant that a grid with 10 points along each axis has $10^d$ points, so filling a space with data takes a count of items that grows exponentially with $d$. This section shows two more faces of the curse.

## Most of a cube is in its corners

Let $V_d$ be the volume of the unit ball in $\mathbb{R}^d$. The ball fits inside the cube $[-1, 1]^d$, which has volume $2^d$.

::: proposition prop:dmx-ball-volume (The ball in the cube)
The volume of the unit ball in $\mathbb{R}^d$ is
$$ V_d = \frac{\pi^{d/2}}{\Gamma(d/2 + 1)} , $$
with the [[gamma-function|gamma function]] $\Gamma$. The fraction $V_d / 2^d$ of the cube $[-1, 1]^d$ inside the ball decreases to 0 as $d \to \infty$, and $V_d \to 0$ as well.
:::

::: lean prop:dmx-ball-volume
:::

@exr:dmx-ball-volume proves the formula by induction on $d$ and the limits by Stirling's formula. The fractions are 0.785 in the plane, 0.524 in space, 0.164 for $d = 5$, 0.0025 for $d = 10$ and $2.5 \times 10^{-8}$ for $d = 20$. A point drawn uniformly from the cube in $\mathbb{R}^{20}$ almost never lands in the ball. It lies near the boundary and toward a corner, and a corner is at distance $\sqrt{d}$ from the centre while the faces are at distance 1.

## Distances concentrate

The second face concerns the distances between random points. In high dimensions all of them are nearly equal.

::: theorem thm:dmx-distance-concentration (Concentration of distances) {lean="none: Mathlib has the laws of large numbers for one sequence, but not the limit in the dimension of the ratio of the largest and the smallest of n distances, with new coordinates for each d"}
Let $\xi$ be a random variable with variance $\sigma^2 > 0$ and $\operatorname{E} \xi^4 < \infty$. For each $d$, let $q$ and $x_1, \ldots, x_n$ be independent random vectors in $\mathbb{R}^d$ whose $(n + 1)d$ coordinates are independent copies of $\xi$. Let $D_{\max}$ and $D_{\min}$ be the largest and the smallest of the distances $\lVert x_i - q \rVert_2$. Then for fixed $n$ and every $\varepsilon > 0$,
$$ \lim_{d \to \infty} P\Big( \frac{D_{\max}}{D_{\min}} > 1 + \varepsilon \Big) = 0 . $$
:::

::: proof
Plan: each squared distance divided by $d$ is a mean of $d$ independent terms, so it is near its expected value by Chebyshev's inequality, and a union bound handles all $n$ distances at once.

Fix $i$ and write $\lVert x_i - q \rVert_2^2 = \sum_{k = 1}^{d} y_k$ with $y_k = (x_{ik} - q_k)^2$. The $y_k$ are independent, with the law of $(\xi - \xi')^2$ for an independent copy $\xi'$. Their mean is $\operatorname{E}(\xi - \xi')^2 = 2\sigma^2$. Since $(a - b)^4 \le 8(a^4 + b^4)$, their variance $\tau^2$ is at most $\operatorname{E}(\xi - \xi')^4 \le 16 \operatorname{E} \xi^4 < \infty$. The mean $\frac1d \sum_k y_k$ has mean $2\sigma^2$ and variance $\tau^2/d$. Let $\delta > 0$. By Chebyshev's inequality (@thm:chebyshev-inequality),
$$ P\Big( \Big\lvert \frac{\lVert x_i - q \rVert_2^2}{d} - 2\sigma^2 \Big\rvert \ge \delta \Big) \le \frac{\tau^2}{d \delta^2} . $$
The probability that this happens for at least one of the $n$ points is at most $n \tau^2/(d \delta^2)$. Outside this event, with $\delta < 2\sigma^2$, all squared distances lie between $d(2\sigma^2 - \delta)$ and $d(2\sigma^2 + \delta)$, so
$$ \frac{D_{\max}}{D_{\min}} \le \sqrt{\frac{2\sigma^2 + \delta}{2\sigma^2 - \delta}} . $$
Given $\varepsilon$, choose $\delta$ so small that the right side is at most $1 + \varepsilon$. Then $P(D_{\max}/D_{\min} > 1 + \varepsilon) \le n \tau^2/(d \delta^2)$, which tends to 0 as $d \to \infty$.
:::

The proof gives more than the limit. For coordinates uniform on $[0, 1]$, $2\sigma^2 = \frac16$ and $\tau^2 = \frac{7}{180}$, so the squared distances divided by $d$ have relative spread $\sqrt{7/180}/(1/6)/\sqrt{d} \approx 1.18/\sqrt{d}$. The ratio approaches 1 at the rate $1/\sqrt{d}$. The bound also allows $n$ to grow, as long as $n/d \to 0$, and @exr:dmx-distance-concentration improves this. @fig:dmx-concentration shows a simulation.

::: figure fig:dmx-concentration {fig=c5-dmx-concentration width=0.85}
The ratio of the largest to the smallest distance from a random point to 100 other random points, all with coordinates uniform on $[0, 1]$, against the dimension $d$. The curve is the median over 50 trials and the band runs from the 10th to the 90th percentile. Both axes are logarithmic.
:::

The median ratio is 16.5 for $d = 2$, 2.56 for $d = 10$, 1.34 for $d = 100$ and 1.09 for $d = 1000$.

## What this means for nearest neighbours

A nearest neighbour method predicts the label of a new item from the items nearest to it. If all distances are nearly equal, the nearest items are hardly more similar to the new one than the others, and the method guesses. The theorem assumes independent coordinates with one law, and real data does not satisfy this. The pixels of a digit image are strongly dependent, and the images lie near a set of much lower dimension than 64.

The digits show the difference. For each of the 1797 images, take the ratio of the largest to the smallest distance to the other 1796 images. The median of this ratio is 4.12, and 80 percent of the images have a ratio between 3.03 and 5.57. For 1797 points with 64 independent uniform coordinates, the median is about 1.61. So the digits behave like data in a much lower dimension, and nearest neighbours work well on them. Chapter 5 uses this, and Part IV of the volume returns to data whose dimension is high and whose structure is low.

::: check chk:dmx-dimension
1. What fraction of the square $[-1, 1]^2$ lies in the unit disc?
2. In the proof, why is the mean of $(\xi - \xi')^2$ equal to $2\sigma^2$?
3. The coordinates of a point in $\mathbb{R}^{100}$ are 100 copies of one random number. Does the theorem apply?
:::
