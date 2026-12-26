---
title: Approximation of functions
---

A sensor records a periodic signal 32 times in each period. You want to describe the signal by a few waves, a constant plus some terms $\cos jt$ and $\sin jt$, and you want the description that is closest to the 32 readings. This is a least squares problem with $2n + 1$ unknown coefficients. Its matrix has a special property: its columns are orthogonal, so the normal equations are diagonal, and each coefficient is a single dot product.

## Samples as vectors

Fix a whole number $N \ge 3$ and the $N$ equally spaced times $t_k = 2\pi k/N$ for $k = 0, 1, \dots, N - 1$ in one period $[0, 2\pi)$. A function $f$ of period $2\pi$ gives the vector of its samples
$$ \mathbf{f} = (f(t_0), f(t_1), \dots, f(t_{N-1})) \quad\text{in } \mathbb{R}^N . $$
Write $\mathbf{c}_j$ and $\mathbf{s}_j$ for the sample vectors of $\cos jt$ and $\sin jt$. Then $\mathbf{c}_0 = \mathbf{1}$ is the vector of ones. A trigonometric polynomial
$$ p(t) = A_0 + \sum_{j=1}^{n} (A_j \cos jt + B_j \sin jt) $$
has the sample vector $A_0\mathbf{c}_0 + \sum_j (A_j\mathbf{c}_j + B_j\mathbf{s}_j)$. So the best $p$ in least squares is given by the projection of $\mathbf{f}$ on the span of $\mathbf{c}_0, \mathbf{c}_1, \mathbf{s}_1, \dots, \mathbf{c}_n, \mathbf{s}_n$. In Chapter 10 the functions $1, \cos x, \sin x, \dots$ were orthogonal for an inner product given by an integral (@ex:orth-orthonormal-lists). Their samples are orthogonal too, for the plain dot product of $\mathbb{R}^N$.

The proof rests on one fact about points spaced evenly around a circle.

::: lemma lem:lsq-sum-zero (Sums over a full turn)
Let $m$ be a whole number with $0 < m < N$. Then
$$ \sum_{k=0}^{N-1} \cos(m t_k) = 0 \qquad\text{and}\qquad \sum_{k=0}^{N-1} \sin(m t_k) = 0 . $$
:::

::: proof
Let $\mathbf{z}_k = (\cos m t_k, \sin m t_k)$, a point of the unit circle at the angle $m t_k = 2\pi mk/N$, and let $\mathbf{S} = \mathbf{z}_0 + \dots + \mathbf{z}_{N-1}$. The rotation $R$ by the angle $\theta = 2\pi m/N$ maps $\mathbf{z}_k$ to $\mathbf{z}_{k+1}$, and it maps $\mathbf{z}_{N-1}$ to the point at the angle $2\pi m$, which is $\mathbf{z}_0$. So $R$ permutes the points, and $R\mathbf{S} = \mathbf{S}$, that is $(R - I)\mathbf{S} = \mathbf{0}$. The matrix $R - I$ has the determinant $(\cos\theta - 1)^2 + \sin^2\theta = 2 - 2\cos\theta$. This is not 0, since $0 < \theta < 2\pi$. So $R - I$ is invertible, and $\mathbf{S} = \mathbf{0}$. The two entries of $\mathbf{S}$ are the two sums.
:::

::: lean lem:lsq-sum-zero
:::

The sine sum is 0 for $m = 0$ too, and for $-N < m < 0$, since $\sin(-x) = -\sin x$ and $\cos(-x) = \cos x$, the cosine sum is 0 as well.

::: proposition prop:discrete-fourier (Sampled sines and cosines are orthogonal)
Let $N \ge 3$, and let $j$ and $l$ be whole numbers with $0 \le j, l < N/2$. Then the vectors $\mathbf{c}_0, \mathbf{c}_1, \mathbf{s}_1, \mathbf{c}_2, \mathbf{s}_2, \dots$ with index below $N/2$ are orthogonal, and
$$ \mathbf{c}_0 \cdot \mathbf{c}_0 = N, \qquad \mathbf{c}_j \cdot \mathbf{c}_j = \mathbf{s}_j \cdot \mathbf{s}_j = \frac{N}{2} \quad (1 \le j < N/2) . $$
:::

::: proof
The product formulas of trigonometry give
$$ \begin{aligned} \mathbf{c}_j \cdot \mathbf{c}_l &= \tfrac12 \sum_k \bigl(\cos((j - l)t_k) + \cos((j + l)t_k)\bigr), \\ \mathbf{s}_j \cdot \mathbf{s}_l &= \tfrac12 \sum_k \bigl(\cos((j - l)t_k) - \cos((j + l)t_k)\bigr), \\ \mathbf{s}_j \cdot \mathbf{c}_l &= \tfrac12 \sum_k \bigl(\sin((j + l)t_k) + \sin((j - l)t_k)\bigr). \end{aligned} $$
Since $j$ and $l$ are below $N/2$, the numbers $j + l$ and $j - l$ lie strictly between $-N$ and $N$. By @lem:lsq-sum-zero and the remark after it, each sine sum is 0, so $\mathbf{s}_j \cdot \mathbf{c}_l = 0$. Each cosine sum is 0 unless its multiple of $t_k$ is 0, and then it is $N$. For $j \neq l$ neither $j - l$ nor $j + l$ is 0, so $\mathbf{c}_j \cdot \mathbf{c}_l = \mathbf{s}_j \cdot \mathbf{s}_l = 0$. For $j = l \ge 1$ only $j - l$ is 0, which gives $N/2$. For $j = l = 0$ both are 0, and $\mathbf{c}_0 \cdot \mathbf{c}_0 = N$.
:::

::: lean prop:discrete-fourier
:::

## Fourier coefficients

::: definition def:fourier-coefficient (Fourier coefficient)
Let $\mathbf{f}$ be the vector of the samples of $f$ at the $N$ times $t_k$. Its discrete **Fourier coefficients** are
$$ a_0 = \frac{1}{N}\,\mathbf{f} \cdot \mathbf{c}_0, \qquad a_j = \frac{2}{N}\,\mathbf{f} \cdot \mathbf{c}_j, \qquad b_j = \frac{2}{N}\,\mathbf{f} \cdot \mathbf{s}_j \qquad (1 \le j < N/2) . $$
:::

::: lean def:fourier-coefficient
:::

So $a_0$ is the mean of the samples. Each coefficient is the coefficient $(\mathbf{f} \cdot \mathbf{v})/(\mathbf{v} \cdot \mathbf{v})$ of the projection of $\mathbf{f}$ on the line through one of the orthogonal vectors $\mathbf{v}$.

::: theorem thm:lsq-best-trigonometric (The best trigonometric polynomial)
Let $1 \le n < N/2$. Among all trigonometric polynomials $p$ of degree at most $n$, the sum of squares $\sum_k (f(t_k) - p(t_k))^2$ is least for
$$ p(t) = a_0 + \sum_{j=1}^{n} (a_j \cos jt + b_j \sin jt) , $$
with the Fourier coefficients of $\mathbf{f}$, and the least sum is
$$ \lVert \mathbf{f} \rVert^2 - N a_0^2 - \frac{N}{2}\sum_{j=1}^{n} (a_j^2 + b_j^2) . $$
:::

::: proof
The sample vector of $p$ runs through the span $W$ of the $2n + 1$ vectors $\mathbf{c}_0, \mathbf{c}_1, \mathbf{s}_1, \dots, \mathbf{c}_n, \mathbf{s}_n$, which are orthogonal and nonzero by @prop:discrete-fourier. By @prop:orth-projection-formula, applied to these vectors divided by their lengths, the projection of $\mathbf{f}$ on $W$ is the sum of the terms $\frac{\mathbf{f} \cdot \mathbf{v}}{\mathbf{v} \cdot \mathbf{v}}\,\mathbf{v}$, and these coefficients are $a_0$, $a_j$ and $b_j$. By @thm:best-approximation the projection $\mathbf{p}$ is the nearest point of $W$. Since $\mathbf{f} - \mathbf{p}$ is orthogonal to $\mathbf{p}$, $\lVert \mathbf{f} - \mathbf{p} \rVert^2 = \lVert \mathbf{f} \rVert^2 - \lVert \mathbf{p} \rVert^2$, and $\lVert \mathbf{p} \rVert^2$ is the sum of the squared lengths of the orthogonal terms, $N a_0^2 + \frac{N}{2}\sum (a_j^2 + b_j^2)$.
:::

::: lean thm:lsq-best-trigonometric
:::

The columns of the least squares matrix are orthogonal, so $A^{\mathsf T}A$ is diagonal, and solving the normal equations is one division per unknown. There is a second gain. When you add the terms of degree $n + 1$, the coefficients of degree up to $n$ stay the same. With columns that are not orthogonal, such as the powers $1, t, t^2, \dots$ of @sec:fitting, each new column changes all the old coefficients.

::: example ex:lsq-square-wave (A square wave)
Let $f$ be the square wave with the value $1$ on $(0, \pi)$, $-1$ on $(\pi, 2\pi)$ and $0$ at $0$ and $\pi$, and take $N = 32$. Then $\lVert \mathbf{f} \rVert^2 = 30$, since two samples are 0. The function is odd, $f(-t) = -f(t)$, and the samples pair up so that each $a_j$ is 0. It also satisfies $f(t + \pi) = -f(t)$, which makes each $b_j$ with even $j$ equal to 0. The others are
$$ b_1 = 1.269, \qquad b_3 = 0.412, \qquad b_5 = 0.234, \qquad b_7 = 0.152 . $$
By @thm:lsq-best-trigonometric the sums of squared errors with the terms up to $\sin t$, up to $\sin 3t$ and up to $\sin 7t$ are $30 - 16 b_1^2 = 4.23$, then $1.51$, then $0.27$. @fig:fourier-square-wave draws the three trigonometric polynomials.
:::

::: figure fig:fourier-square-wave {fig=a1-fourier-square-wave width=1}
The best trigonometric polynomials for 32 samples of a square wave, with the terms up to $\sin t$, up to $\sin 3t$ and up to $\sin 7t$. The dots are the samples. The sums of squared errors at the samples are $4.23$, $1.51$ and $0.27$.
:::

The picture behind the computation is the one of the opening of this chapter, in $\mathbb{R}^{32}$ in place of $\mathbb{R}^3$. The vectors $\mathbf{s}_1/4$ and $\mathbf{s}_3/4$ are orthonormal and span a plane. The projection of $\mathbf{f}$ on it has the coordinates $\mathbf{f} \cdot \mathbf{s}_1/4 = 4b_1 = 5.08$ and $4b_3 = 1.65$, and the residual has the length $\sqrt{1.51} \approx 1.23$. These three numbers place $\mathbf{f}$ in a space of dimension 3, as @fig:fourier-projection shows.

::: figure fig:fourier-projection {fig=a1-fourier-projection width=0.7}
The sampled square wave $\mathbf{f}$ in $\mathbb{R}^{32}$, drawn in the three directions $\mathbf{s}_1/4$, $\mathbf{s}_3/4$ and the residual. Its projection on the plane of the sampled $\sin t$ and $\sin 3t$ is $5.08\,\mathbf{s}_1/4 + 1.65\,\mathbf{s}_3/4$, and the residual is orthogonal to the plane.
:::

As $N$ grows, the sums in the coefficients become integrals. The sum $\frac{2}{N}\sum_k f(t_k)\sin(j t_k)$ is $\frac{1}{\pi}$ times a Riemann sum of $f(t)\sin jt$ with the step $2\pi/N$, so for a function with few jumps it tends to $\frac{1}{\pi}\int_0^{2\pi} f(t)\sin jt\,dt$. For the square wave this limit is $4/(\pi j)$, which is $1.273$, $0.424$, $0.255$ and $0.182$ for $j = 1, 3, 5, 7$. The coefficients of the example are a little smaller. These limits are the classical Fourier coefficients, the coefficients of the projection in the space of functions with the inner product of @ex:orth-orthonormal-lists. Analysis studies the infinite sums in later volumes.

::: pitfall pit:lsq-aliasing
The samples cannot tell a fast wave from a slow one. For $N = 4$ the samples of $\sin 3t$ at $0, \tfrac{\pi}{2}, \pi, \tfrac{3\pi}{2}$ are $(0, -1, 0, 1)$, the samples of $-\sin t$. In general $\cos((N - j)t)$ and $\cos jt$ have the same samples. This is why @prop:discrete-fourier stops below $j = N/2$. At $j = N/2$ for even $N$ the vector $\mathbf{s}_{N/2}$ is $\mathbf{0}$, and $\mathbf{c}_{N/2} = (1, -1, 1, \dots)$ has the squared length $N$, not $N/2$.
:::

::: check chk:approximation
1. For $N = 4$, write the vectors $\mathbf{c}_0$, $\mathbf{c}_1$ and $\mathbf{s}_1$, and check that they are orthogonal.
2. Find the discrete Fourier coefficients $a_0$, $a_1$ and $b_1$ of the samples $\mathbf{f} = (1, 2, 3, 2)$ with $N = 4$.
3. Why do the old coefficients stay the same when you add a term $\cos(n + 1)t$?
:::
