---
title: Covariance of a bounded vector
---

Many vectors have no good sub-Gaussian norm. The scaled basis vector $\sqrt n \, e_J$ of @ex:rvd-basis is isotropic, but its $K$ grows with $n$. For such vectors we replace the tails of the projections by a bound for the length. The trace of $\Sigma$ is $\mathbb{E} \lvert X \rvert^2$, and $r(\Sigma) = \operatorname{tr} \Sigma / \lVert \Sigma \rVert$ is the effective rank from @eq:mci-effective-rank.

::: theorem thm:aps-covariance-general (Covariance of a bounded vector) {lean="none: not in Mathlib"}
Let $\Sigma \ne 0$, and suppose that $\lvert X \rvert^2 \le K^2 \, \mathbb{E} \lvert X \rvert^2$ almost surely for a number $K > 0$. Then with $r = r(\Sigma) \le n$
$$ \mathbb{E} \lVert \Sigma_N - \Sigma \rVert \le \Big( \sqrt{\frac{2 K^2 r \log(2n)}{N}} + \frac{K^2 r \log(2n)}{3N} \Big) \lVert \Sigma \rVert . $$ {#eq:aps-covariance-general}
:::

::: proof
The mean of the hypothesis gives $K \ge 1$. Let $Y = XX^{\mathsf T} - \Sigma$. The matrix $XX^{\mathsf T}$ is positive semidefinite with the norm $\lvert X \rvert^2 \le K^2 \operatorname{tr} \Sigma$. So $-\Sigma \preceq Y \preceq XX^{\mathsf T}$, and
$$ \lVert Y \rVert \le \max\big( \lvert X \rvert^2 , \lVert \Sigma \rVert \big) \le K^2 \operatorname{tr} \Sigma = K^2 r \lVert \Sigma \rVert . $$
For the variance, $(XX^{\mathsf T})^2 = \lvert X \rvert^2 XX^{\mathsf T} \preceq K^2 (\operatorname{tr} \Sigma) \, XX^{\mathsf T}$. Hence
$$ 0 \preceq \mathbb{E} Y^2 = \mathbb{E} (XX^{\mathsf T})^2 - \Sigma^2 \preceq K^2 (\operatorname{tr} \Sigma) \, \Sigma , $$
and $\lVert \mathbb{E} Y^2 \rVert \le K^2 r \lVert \Sigma \rVert^2$.

The error $\Sigma_N - \Sigma$ is the sum of $N$ independent copies of $\frac1N Y$. Their norms are at most $\frac1N K^2 r \lVert \Sigma \rVert$, and the sum of their mean squares has a norm of at most $\frac1N K^2 r \lVert \Sigma \rVert^2$. So @cor:mci-expectation gives @eq:aps-covariance-general.
:::

Here $r$ takes the place of the dimension, which is left only in a logarithm. In the worst case $r = n$, and a sample of the order $K^2 n \log n$ is enough. The next example shows that the logarithm is needed.

::: example ex:aps-basis (The scaled basis)
Let $X = \sqrt n \, e_J$ with $J$ uniform on $\{1, \ldots, n\}$. Then $\lvert X \rvert^2 = n = \mathbb{E} \lvert X \rvert^2$, so $K = 1$, and $\Sigma = I$ has $r = n$. If the value $j$ occurs $N_j$ times in the sample, then $\Sigma_N$ is diagonal with the entries $\frac nN N_j$, and
$$ \lVert \Sigma_N - I \rVert = \max_j \Big\lvert \frac nN N_j - 1 \Big\rvert . $$ {#eq:aps-basis}
One value that does not occur makes the error at least $1$. To see all values is the problem of the coupon collector, which needs about $n \log n$ samples (@ex:rmn-coupon). For $n = 100$ this is $461$. With $N = 300$ samples at least one value is missing in $99.5$ percent of $10{,}000$ runs of the program, with $N = 461$ in $63.9$ percent, and with $N = 1{,}000$ in $0.4$ percent.
:::

@fig:aps-basis compares the scaled basis with a Gaussian vector, which has the same $\Sigma$. With $N = 5n$ samples the error of the basis grows with $n$, and the error of the Gaussian vector stays below $1.09$. In @thm:aps-covariance the basis vector has $K^2 = n/\log(n + 1)$, and the bound asks for more than $n^2$ samples.

::: figure fig:aps-basis {fig=p8-aps-basis width=0.75}
The error $\lVert \Sigma_N - I \rVert$ for $N = 5n$ samples against $n$, on a logarithmic scale. Solid: the scaled basis vector $\sqrt n \, e_J$. Dashed: the standard Gaussian vector, for $n$ up to $1{,}000$. Each line joins means of $20$ samples. The dotted horizontal line has the height $2/\sqrt5 + \frac15 = 1.09$, the value of $2\sqrt{n/N} + n/N$.
:::

The bound of the length can also fail. Then one can cut the vector at a large length and estimate the rest in another way, or ask for more moments (@exr:aps-four-moments).

::: check chk:aps-general
1. Which theorem gives the better bound for a point $X$ that is uniform on the sphere of radius $\sqrt n$?
2. The vector $X$ takes the values $\pm v$ for one $v \ne 0$. What does @eq:aps-covariance-general say, and what is the true error?
3. Where does the proof use that $\Sigma_N - \Sigma$ has the mean $0$?
:::
