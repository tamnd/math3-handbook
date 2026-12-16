---
title: Histograms and kernel density estimates
---

When $F$ has a density $f$, the picture of $f$ shows more than the picture of $F$: where the values crowd, whether there is one peak or two, how fast the tails fall. The empirical distribution function has no density, so we must smooth it. This section studies the two common ways, the histogram and the kernel density estimate. Each has one number that sets the amount of smoothing, and each trades a bias for a variance.

## The histogram as an estimate

The histogram of S13 counts the values in bins of equal width. To make it an estimate of $f$, divide the count by $n$ and by the bin width $h$. Let the bins be the intervals $B_j = (a + (j-1)h, \, a + jh]$ for whole numbers $j$, and let $N_j$ be the number of sample values in $B_j$. The histogram estimate is
$$ \hat{f}(x) = \frac{N_j}{nh} \quad \text{for } x \in B_j . $$
It is a step function with the total area $\sum_j h \frac{N_j}{nh} = 1$, so it is a density.

Fix $x$ in the bin $B_j$, and let $p_j = F(a + jh) - F(a + (j-1)h)$ be the probability of the bin. The count $N_j$ is binomial with the parameters $n$ and $p_j$, as in @prop:desc-ecdf-moments. So
$$ \mathbb{E}[\hat{f}(x)] = \frac{p_j}{h}, \qquad \operatorname{Var}(\hat{f}(x)) = \frac{p_j (1 - p_j)}{n h^2} . $$
The mean $\frac{p_j}{h}$ is the mean of $f$ over the bin, not $f(x)$. If $f$ has a bounded derivative, it differs from $f(x)$ by at most $h \sup \lvert f' \rvert$. For a small $h$, $p_j \approx f(x) h$, and the variance is about $\frac{f(x)}{nh}$.

The two errors pull in opposite directions. A narrow bin has a small bias and few values, so the heights jump from bin to bin. A wide bin has many values and a large bias, so it flattens the peaks. The mean squared error is about $C_1 h^2 + \frac{C_2}{nh}$, which is smallest when $h$ is of the order $n^{-1/3}$. @fig:desc-histogram-bins shows the three cases on one simulated sample.

::: figure fig:desc-histogram-bins {fig=p2-desc-histogram-bins width=1}
Three histograms of one simulated sample of 200 values from a mixture of two normal laws. The weights are 0.6 on the mean 0 and 0.4 on the mean 2, and both laws have the standard deviation 0.5. The true density is dashed. (a) The bin width 0.1 gives a noisy picture. (b) The bin width 0.5 shows both peaks. (c) The bin width 2 hides the two peaks.
:::

The histogram has two more defects. Its value depends on the start $a$ of the bins, and moving $a$ by $\frac{h}{2}$ can change the shape. Its steps put jumps into the estimate where $f$ has none.

## Kernel density estimates

The kernel estimate puts a small smooth bump at each data value and adds the bumps. The bump is a density $K$, the kernel, scaled by a width $h$.

::: definition def:desc-kde (Kernel density estimate)
Let $K$ be a probability density on $\mathbb{R}$ and $h > 0$. The **kernel density estimate** from the sample $X_1, \ldots, X_n$ with the kernel $K$ and the **bandwidth** $h$ is
$$ \hat{f}_h(x) = \frac{1}{nh} \sum_{i=1}^n K\Bigl( \frac{x - X_i}{h} \Bigr) , \qquad x \in \mathbb{R} . $$
:::

The usual kernel is the standard normal density $K(u) = \frac{1}{\sqrt{2\pi}} e^{-u^2/2}$. Then each bump is a normal density with the mean $X_i$ and the standard deviation $h$, and the estimate is their mean. Murray Rosenblatt and Emanuel Parzen introduced these estimates and proved their first properties [@rosenblatt1956; @parzen1962].

::: proposition prop:desc-kde-density (A kernel estimate is a density)
The function $\hat{f}_h$ is a probability density for every sample. If the $X_i$ have the density $f$, then for every $x$
$$ \mathbb{E}[\hat{f}_h(x)] = \int_{\mathbb{R}} K(u) \, f(x - hu) \, du . $$
:::

::: proof
Each term is at least 0, so $\hat{f}_h \ge 0$. For one term, the substitution $u = \frac{x - X_i}{h}$, $dx = h \, du$ gives $\int \frac1h K(\frac{x - X_i}{h}) \, dx = \int K(u) \, du = 1$. The mean of $n$ such integrals is 1. For the mean, all terms have the same law, so
$$ \mathbb{E}[\hat{f}_h(x)] = \frac1h \int K\Bigl(\frac{x - y}{h}\Bigr) f(y) \, dy = \int K(u) \, f(x - hu) \, du , $$
with the substitution $y = x - hu$.
:::

The mean is a weighted average of $f$ near $x$, over a window of width about $h$. So the kernel estimate has the same trade-off as the histogram. Let $K$ be symmetric with $\int u^2 K(u) \, du = 1$, as the normal kernel is, and let $f$ have a bounded second derivative. A Taylor expansion of $f(x - hu)$ to the second order gives a bias of about $\frac{h^2}{2} f''(x)$; the first order term cancels, because $K$ is symmetric. The variance is about $\frac{f(x)}{nh} \int K^2$. The mean squared error is about $C_1 h^4 + \frac{C_2}{nh}$, which is smallest when $h$ is of the order $n^{-1/5}$.

## Choosing the bandwidth

The best constant in front of $n^{-1/5}$ depends on $f''$, which we do not know. A rule of thumb computes it for a normal $f$ with the standard deviation $\sigma$. For the normal kernel the result is $h = (\frac43)^{1/5} \sigma n^{-1/5} \approx 1.06 \, \sigma n^{-1/5}$. Bernard Silverman proposed a smaller version that also guards against values far out [@silverman1986]:
$$ h = 0.9 \, \min\Bigl( s, \frac{Q_3 - Q_1}{1.34} \Bigr) \, n^{-1/5} . $$
The rule is a good start for a law with one peak. For a law with two peaks it smooths too much, and it is wise to try half and double the value.

::: algorithm alg:desc-kde (Kernel density estimate)
Input: the data $x_1, \ldots, x_n$, a bandwidth $h > 0$ and a grid of points $z_1, \ldots, z_m$. Output: the values of $\hat{f}_h$ at the grid points.

1. If no $h$ is given, compute $s$ and the quartiles, and let $h$ be Silverman's value.
2. For each grid point $z$, let $S = 0$.
3. For each data value $x_i$, let $u = \frac{z - x_i}{h}$ and add $\frac{1}{\sqrt{2\pi}} e^{-u^2/2}$ to $S$.
4. Return $\hat{f}_h(z) = \frac{S}{nh}$.
:::

```go file=examples/P2/describe/describe.go region=kde
sum := 0.0
for _, xi := range xs {
    u := (x - xi) / h
    sum += math.Exp(-u*u/2) / math.Sqrt(2*math.Pi)
}
return sum / (float64(len(xs)) * h)
```

The work is $mn$ evaluations of the kernel. For large data the bumps are first binned on a fine grid and then added by the fast Fourier transform. The binning changes the result by a small amount that a finer grid makes smaller.

::: example ex:desc-kde-sleep (A kernel estimate of the sleep data)
For the sleep data, $s = 1.23$ and the linear quartiles are 1.05 and 1.7, so $\frac{Q_3 - Q_1}{1.34} = 0.485$. The minimum is 0.485, and $h = 0.9 \cdot 0.485 \cdot 10^{-1/5} = 0.28$. @fig:desc-kde shows the ten bumps, each of the height $\frac{1}{10 \cdot 0.28 \sqrt{2\pi}} = 0.14$, and their sum. The estimate has a tall peak near 1.3, where six values crowd, and a small separate bump at 4.6.
:::

::: figure fig:desc-kde {fig=p2-desc-kde width=1}
(a) The kernel estimate of the sleep data with the normal kernel and $h = 0.28$: ten bumps, thin, and their sum, the estimate. (b) Kernel estimates of the sample of @fig:desc-histogram-bins with the bandwidths 0.09 (thin), 0.34 (thick) and 1.4 (dash-dotted). The middle one is Silverman's value; the true density is dashed.
:::

::: pitfall pit:desc-kde-support (Mass outside the possible values)
Waiting times are positive, but a normal kernel at a value near 0 puts some mass below 0. The estimate is then too low near 0 and positive where $f$ is 0. For data with a bound, estimate the density of a transform, such as $\ln X$ for positive $X$, and transform back.
:::

::: check chk:desc-density
1. A histogram of 500 values has a bin of width 0.2 with 40 values. Find the height of the estimate on that bin.
2. Find Silverman's bandwidth for $n = 1000$ normal values with $s = 2$ and $Q_3 - Q_1 = 2.7$.
3. Why does the kernel estimate of @fig:desc-kde (a) have a total area 1, although it has ten bumps?
:::
