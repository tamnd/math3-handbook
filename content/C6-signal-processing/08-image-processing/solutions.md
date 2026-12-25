---
title: Solutions
---

## Check yourself

::: answer chk:imgp-opening
1. It has $307200$ pixels. The lower left corner is $(479, 0)$.
2. The mask with $h[0, 1] = 1$ and all other entries $0$: then $g[i, j] = f[i, j-1]$.
3. Directly $225$, and $30$ in two passes.
:::

::: answer chk:imgp-gaussian
1. It is not constant on circles: at $(1, 0)$ it is $e^{-1}$, and at $\frac{1}{\sqrt2}(1, 1)$ it is $e^{-\sqrt2}$.
2. $\sqrt{13^2 - 5^2} = 12$.
3. Both bounds of $f$ are the same number, so $u$ is this constant for all $t$.
:::

::: answer chk:imgp-edges
1. Along the edge the image does not change, so the derivative in this direction is $0$.
2. Differences do not see a constant, so the edges stay. If the image is multiplied by $2$, the gradients double. The edges stay the same if we double both thresholds, and with the old thresholds there can be more of them.
3. None, because each chain must start at a pixel with a size of at least `high`.
:::

::: answer chk:imgp-nonlinear
1. Nothing. The function $T$ keeps the order of the values, so the shares are the same the second time.
2. It can be a wrong value, if this value lies between two correct ones. It cannot lie outside their range, by part 3 of @prop:imgp-median with $r = 4$.
3. $(0, 0, 1, 0, 0)$: a bright line of one pixel disappears.
:::

::: answer chk:imgp-deblurring
1. $\hat v[k, l] = 0$. The data hold only noise at this frequency.
2. $\hat v[k, l] \to \frac{1}{\hat h[k, l]}$ at each frequency with $S_f[k, l] > 0$.
3. It doubles, since the error is $\hat w / \hat h$.
:::

::: answer chk:imgp-total-variation
1. $2 + \sqrt2$. The pixel itself has the differences $(-1, -1)$ of length $\sqrt2$, and its left and upper neighbors have one difference of size $1$ each.
2. $u = f$: both terms are $0$ there.
3. By $2 (\frac1{10} + \frac1{40}) = 0.25$.
:::

::: answer chk:imgp-jpeg
1. After the subtraction all values are $12$, so $Y[0,0] = 8 \cdot 12 = 96$ and all other coefficients are $0$. The step is $16$, and the file holds $6$ and then only zeros.
2. At most $12$, half a step.
3. $\frac{5}{\sqrt9} = 1.67$, or $2.22$ dB.
:::

::: answer chk:imgp-radon
1. It is $\hat f(0) = \int f$, by the slice theorem with $\sigma = 0$. It does not depend on $\varphi$.
2. At $s = \langle (1, 1), \theta \rangle$, which is $1$, $\sqrt2$ and $0$.
3. The three results on the right. Without the filter each edge would be smeared out, and the pictures would be blurred.
:::

::: answer chk:imgp-link-d12
1. $\frac12 + \frac14 + \frac18 + \frac1{16} + \frac1{16} = 1$.
2. The lengths are $2, 2, 2, 3, 3$, so it needs $20 \cdot 12 = 240$ bits.
3. With larger steps more numbers are rounded to $0$ and to other small values. These are more common, so they have the short words.
:::

## Solutions

::: solution exr:imgp-mean
Along a row with the nearest pixel outside, $(0, 0, 9, 9)$ becomes $(0, 3, 6, 9)$. The rows of zeros stay. The windows of three rows about the rows $0, 1, 2, 3$ hold $3, 2, 1, 0$ bright rows. So the second pass multiplies $(0, 3, 6, 9)$ by $1, \frac23, \frac13, 0$. The result is
$$ \begin{pmatrix} 0 & 3 & 6 & 9 \\ 0 & 2 & 4 & 6 \\ 0 & 1 & 2 & 3 \\ 0 & 0 & 0 & 0 \end{pmatrix} . $$
:::

::: solution exr:imgp-median-rows
The first window holds $1, 1, 1, 1, 1, 5, 5, 5, 9$, with the median $1$ and the mean $\frac{29}{9} = 3.22$. The second one holds $1, 1, 5, 5, 5, 5, 5, 5, 9$, with the median $5$ and the mean $\frac{41}{9} = 4.56$. So the medians restore the edge and remove the $9$.
:::

::: solution exr:imgp-binomial
Yes. It is $u u^{\mathsf T}$ with $u = (1, 2, 1)$. The sum of the entries is $16$, so we divide by $16$.
:::

::: solution exr:imgp-separable
A nonzero matrix $u v^{\mathsf T}$ has rank $1$, since all its columns are multiples of $u$ and one of them is not $0$. Conversely, let $h$ have rank $1$. All columns are multiples of one column $u$. Let $v[l]$ be the factor of column $l$. Then $h = u v^{\mathsf T}$.

Let $\pi(i)$ be the row nearest to $i$ in $0, \dots, M - 1$, and $\pi'(j)$ the same for columns. The pixel nearest to $(i, j)$ is $(\pi(i), \pi'(j))$. The first pass gives $q[i, j] = \sum_l v[l] \, f[i, \pi'(j - l)]$ for the rows $i$ of the image. The second pass gives
$$ \sum_k u[k] \, q[\pi(i - k), j] = \sum_k \sum_l u[k] v[l] \, f[\pi(i-k), \pi'(j-l)] , $$
which is the output of the mask $h$.
:::

::: solution exr:imgp-ramp
The central difference along the row is $\alpha$ in every row, and the weights $\frac14(1, 2, 1)$ keep it. So the first mask gives $\alpha$, and in the same way the second one gives $\beta$. The direction and the size of the gradient of a ramp are exact.

In the first column the pixel on the left is replaced by the pixel itself. The difference is $\frac12 (f[i, 1] - f[i, 0]) = \frac\alpha2$.
:::

::: solution exr:imgp-equalization
Let $t \in [0, 1]$, and let $v$ be the largest gray value in the image with $T(v) \le t$. If there is none, the share is $0$. Otherwise, because $T$ is nondecreasing, a pixel has $T(f[i,j]) \le t$ exactly if $f[i,j] \le v$. The share of these pixels is $T(v) \le t$. If $t = T(v')$ for a gray value $v'$ of the image, then $v \ge v'$, so $t = T(v') \le T(v) \le t$, and the share is $t$.

For a constant image $T = 1$ everywhere, and the share is $0$ for each $t < 1$.
:::

::: solution exr:imgp-median
Sort the window as $z_0 \le \dots \le z_{2r}$. The median is $z_r$.

1. For nondecreasing $\varphi$ also $\varphi(z_0) \le \dots \le \varphi(z_{2r})$, so the middle value is $\varphi(z_r)$.
2. Let the sequence be nondecreasing. With the nearest value outside it remains so on all integers. The window about $n$ is already sorted, and its middle value is the one at $n$. For a nonincreasing sequence the window is sorted in the opposite order, with the same middle.
3. At least $r + 1$ values are unchanged. If all of them were smaller than the median $z_r$, there would be $r + 1$ values below $z_r$. But only $z_0, \dots, z_{r-1}$ can lie below it. So $z_r$ is at most the largest unchanged value. In the same way it is at least the smallest one.

For the window $(0, 1)$ the lower middle value is $0$. With $\varphi(z) = -z$ the window is $(0, -1)$ with the lower middle value $-1$, and $\varphi(0) = 0$.
:::

::: solution exr:imgp-square
At $0^\circ$ the line $x_1 = s$ meets the square in the length $1$ for $|s| \le \frac12$. So the projection is $1$ there and $0$ outside, with the integral $1$.

At $45^\circ$ the square is a diamond with the corners at $s = \pm \frac{1}{\sqrt2}$. The line through $0$ is a diagonal of length $\sqrt2$, and the length falls linearly to $0$ at the corners. So the projection is $\sqrt2 - 2|s|$ for $|s| \le \frac{1}{\sqrt2}$. The integral is $\frac12 \cdot \sqrt2 \cdot \sqrt2 = 1$, the area of the square.
:::

::: solution exr:imgp-two-pixels
The eigenvalues are $1 + \rho$ and $1 - \rho$ with the vectors $\frac{1}{\sqrt2}(1, 1)$ and $\frac{1}{\sqrt2}(1, -1)$. So the transform gives the sum and the difference of the two values, divided by $\sqrt2$. For $N = 2$ the cosines are $c_0 = \frac{1}{\sqrt2}(1, 1)$ and $c_1 = (\cos\frac\pi4, \cos\frac{3\pi}{4}) = \frac{1}{\sqrt2}(1, -1)$, the same vectors. The gain is $\frac{1}{\sqrt{(1+\rho)(1-\rho)}} = (1 - \rho^2)^{-1/2}$. For $\rho = 0.95$ this is $3.20$, or $5.05$ dB.
:::

::: solution exr:imgp-ramp-kernel
The sine part of the exponential is odd in $\sigma$ and gives $0$. So $K(ld) = 2 \int_0^{1/(2d)} \sigma \cos(2\pi l d \sigma) \, d\sigma$. For $l = 0$ this is $\frac{1}{4d^2}$. For $l \ne 0$ let $b = 2\pi l d$. An antiderivative of $\sigma \cos(b\sigma)$ is $\frac{\sigma \sin(b\sigma)}{b} + \frac{\cos(b\sigma)}{b^2}$. At $\sigma = \frac{1}{2d}$ we have $b\sigma = \pi l$, so the sine is $0$ and the cosine is $(-1)^l$. Hence
$$ K(ld) = \frac{2 \big( (-1)^l - 1 \big)}{4\pi^2 l^2 d^2} , $$
which is $0$ for even $l$ and $-\frac{1}{\pi^2 l^2 d^2}$ for odd $l$.
:::

::: solution exr:imgp-dct
Let $\beta = \frac{\pi k}{N}$ and $x[n] = \cos(\beta(n + \frac12))$ for all integers $n$. Then $x[n-1] + x[n+1] = 2 \cos\beta \, x[n]$, so $2x[n] - x[n-1] - x[n+1] = (2 - 2\cos\beta) \, x[n]$. The rule at the ends holds: $x[-1] = \cos(-\frac\beta2) = x[0]$. Also $x[N] = \cos(\pi k + \frac\beta2)$ and $x[N-1] = \cos(\pi k - \frac\beta2)$ are equal, because $\cos(\pi k \pm z) = (-1)^k \cos z$. So $c_k$ is an eigenvector. It is not $0$, since $x[0] = \cos\frac\beta2 > 0$ for $0 \le k < N$.

The matrix $T$ is symmetric: its entries beside the diagonal are $-1$ in both directions, and the rule at the ends changes only the first and the last entry of the diagonal. The numbers $\frac{\pi k}{N}$ lie in $[0, \pi)$, where the cosine is strictly decreasing. So the $N$ eigenvalues are distinct and the vectors are orthogonal. It remains to find their lengths. For $k = 0$ the sum of the squares is $N \alpha_0^2 = 1$. For $k \ge 1$
$$ \sum_{n=0}^{N-1} \cos^2 \big( \beta (n + \tfrac12) \big) = \frac N2 + \frac12 \sum_{n=0}^{N-1} \cos(\beta(2n + 1)) = \frac N2 . $$
The last sum is $0$, because $2 \sin\beta \cos(\beta(2n+1)) = \sin(2\beta(n+1)) - \sin(2\beta n)$ adds up to $\sin(2\pi k) - 0 = 0$, and $\sin\beta \ne 0$. So $\alpha_k^2 \cdot \frac N2 = 1$.
:::

::: solution exr:imgp-gradient-norm
1. For each difference $(a - b)^2 \le 2a^2 + 2b^2$. A pixel occurs in at most four differences, with its neighbors on the right, on the left, below and above. So the sum of the squares of all differences is at most $4 \cdot 2 \lVert u \rVert^2$.

2. The differences along one row have the sum of squares $\langle x, Tx \rangle$ with the matrix $T$ of @prop:imgp-dct. So for $u = c_k c_l^{\mathsf T}$ the map $D^{\mathsf T} D$ applies $T$ along the columns and along the rows and adds the results. These $N^2$ images are an orthonormal basis of eigenvectors, with the eigenvalues $4 - 2\cos\frac{\pi k}{N} - 2\cos\frac{\pi l}{N}$. The largest one has $k = l = N - 1$. It is
$$ 4 + 4 \cos \frac\pi N = 8 \cos^2 \frac{\pi}{2N} . $$
This is the smallest constant. It is less than $8$ and tends to $8$ for $N \to \infty$.
:::

::: solution exr:imgp-box
We guess that all jumps stay. Let $p$ rise linearly from $0$ to $1$ over the $n_1$ zeros on the left. Over the box let it fall linearly from $1$ to $-1$, and over the $n_2$ zeros on the right let it rise to $0$. So $(D^{\mathsf T} p)[j] = p[j-1] - p[j]$ is $-\frac{1}{n_1}$, $\frac2w$ and $-\frac{1}{n_2}$ on the three parts. Then $u = f - \lambda D^{\mathsf T} p$ has the values
$$ \frac{\lambda}{n_1} , \qquad h - \frac{2\lambda}{w} , \qquad \frac{\lambda}{n_2} . $$
The field is admissible, with $p = 1$ at the step up and $p = -1$ at the step down. So part 3 of @thm:imgp-chambolle applies if $h - \frac{2\lambda}{w}$ is at least $\frac{\lambda}{n_1}$ and at least $\frac{\lambda}{n_2}$. This means $\lambda \big( \frac2w + \frac{1}{\min(n_1, n_2)} \big) \le h$. The narrower the box, the more height it loses.

In the example the condition is $1.25 \le 3$. The solution has $0.25$ on both sides and $2$ in the box.
:::

::: solution exr:imgp-wiener
We write $x, y, z$ for pixels and $k$ for frequencies, both with two components, and $e_k(x)$ for $\omega_M^{k_1 x_1} \omega_N^{k_2 x_2}$. So $\hat f[k] = \sum_x f[x] e_k(x)$.

1. With $y = x + z$ we get
$$ \mathbb{E} \, \overline{\hat f[k]} \, \hat f[k'] = \sum_x \sum_y r_f[y - x] \, \overline{e_k(x)} \, e_{k'}(y) = \sum_z r_f[z] \, e_{k'}(z) \sum_x \overline{e_k(x)} \, e_{k'}(x) . $$
The last sum is $0$ for $k \ne k'$ and $MN$ for $k = k'$. So the expectation is $MN \, S_f[k]$ for $k = k'$. The same holds for $w$, and all products of a coefficient of $f$ with one of $w$ have the expectation $0$.

2. The transform of $Vg - f$ is $\hat v \hat g - \hat f$ with $\hat g = \hat h \hat f + \hat w$. By part 1, $\mathbb{E} \, \overline{\hat g[k']} \, (\hat v \hat g - \hat f)[k] = 0$ for $k \ne k'$, and for $k = k'$ it is
$$ MN \big( \hat v \, (|\hat h|^2 S_f + S_w) - \overline{\hat h} \, S_f \big) = 0 $$
by the choice of $\hat v$. The entries of $Vg - f$ and of $g$ are linear combinations of these transforms, and $g$ is real. So $\mathbb{E}\,(Vg - f)[x] \, g[y] = 0$.

3. The mask $v$ is real, because $\hat h[-k] = \overline{\hat h[k]}$, and $S_f$ and $S_w$ are real and even. Write $Bg - f = (B - V)g + (Vg - f)$. The entries of $(B - V) g$ are linear combinations of the $g[y]$, so the mixed terms have the expectation $0$. This is the equation of part 3. So $V$ is a best map.

Let $B$ be another best map. Then $C = B - V$ has $\mathbb{E} \lVert Cg \rVert^2 = 0$. For each row $c$ of $C$ this gives $0 = \mathbb{E} \langle c, g \rangle^2 = \frac{1}{MN} \sum_k |\hat c[k]|^2 (|\hat h[k]|^2 S_f[k] + S_w[k])$, by part 1 and Parseval's identity. All factors in brackets are positive, so $\hat c = 0$ and $c = 0$. So $B = V$.

For the least error, let $q = |\hat h|^2 S_f + S_w$. Part 1 gives $\mathbb{E} |\hat v \hat g - \hat f|^2 = MN (|\hat v|^2 q - 2 \operatorname{Re}(\hat v \hat h) S_f + S_f) = MN \big( S_f - \frac{|\hat h|^2 S_f^2}{q} \big) = MN \frac{S_f S_w}{q}$. By Parseval's identity $\mathbb{E} \lVert Vg - f \rVert^2$ is $\frac{1}{MN}$ times the sum over $k$. Divide by the $MN$ pixels.
:::

::: hint exr:imgp-zero-crossings
For part 1 use @eq:imgp-heat and part 1 of @prop:imgp-scale-space with constant $f$. For part 2, $\Delta G_s$ is a sum of two separable masks, as in @eq:imgp-laplace-mask, and it is no product itself. For part 3 start from @sec:imgp-edges: for $R = 20$ and $s = 2$ the two distances are $19.90$ and $20.10$. Compute them for other values and compare the gap with $\frac{s^2}{R}$. For part 4 look for a point where the slope of a rising curve is smallest.
:::

::: hint exr:imgp-scale-axioms
For part 1 write $k = k_{1/n} * \dots * k_{1/n}$ with $n$ factors. So $k$ is the density of $\frac{1}{\sqrt n}(X_1 + \dots + X_n)$ with independent $X_i$ of the density $k$. Then let $n \to \infty$ in @thm:clt.
:::

::: solution exr:imgp-compute
The errors are $0.393$, $0.216$, $0.112$, $0.074$ and $0.063$. From about $64$ angles on the error falls slowly. What remains has three causes. The band $|\sigma| \le \frac{1}{2d}$ cannot show the jumps of the picture, the pixels form a grid, and the corners of the square lie outside the disc $|x| \le 1$ that the projections cover.

This code makes the picture `f` and its reconstruction `g` from `angles` projections, with $n = 64$. The error is `RMS(f, g)`.

```go file=examples/C6/imaging/radon.go region=rebuild
d := 1 / float64(n)
x := func(j int) float64 { return float64(2*j+1-n) * d }
back := BackProject(Sinogram(e, angles, n, d), d)
f = New(n, n, func(i, j int) float64 { return Value(e, x(j), -x(i)) })
g = New(n, n, func(i, j int) float64 { return back(x(j), -x(i)) })
```
:::

::: solution exr:imgp-lean
The lemma `Real.exp_add` turns the product into one exponential.

```lean
import Mathlib

example (x y : ℝ) :
    Real.exp (-x ^ 2) * Real.exp (-y ^ 2) = Real.exp (-(x ^ 2 + y ^ 2)) := by
  rw [← Real.exp_add]
  congr 1
  ring
```

It belongs to the converse, which is easy: the Gaussian is a product, and it depends only on $x^2 + y^2$. The theorem says that nothing else has both properties.
:::
