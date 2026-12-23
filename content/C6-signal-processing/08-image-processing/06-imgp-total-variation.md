---
title: Keeping the edges
---

Noise has large differences everywhere, and a picture of a few objects has them only on the outlines. So we look for an image that is close to the data and has a small sum of the sizes of its differences.

::: definition def:imgp-total-variation (Discrete total variation)
For an image $u$ with $M$ rows and $N$ columns let $(Du)[i, j] \in \mathbb{R}^2$ be the pair of the forward differences
$$ \big( u[i, j+1] - u[i, j], \; u[i+1, j] - u[i, j] \big) . $$
The first one is $0$ in the last column and the second one is $0$ in the last row. The **discrete total variation** of $u$ is
$$ \operatorname{TV}(u) = \sum_{i=0}^{M-1} \sum_{j=0}^{N-1} |(Du)[i, j]| . $$ {#eq:imgp-tv}
:::

::: lean def:imgp-total-variation
:::

For one row this is the sum of the $|u[j+1] - u[j]|$, as in @def:bv-variation. A step of height $h$ has the variation $h$, and so has every monotone ramp between the same ends. So this measure does not favor the ramp. A sum of squares would favor it: a ramp of $n$ equal parts has $n \cdot (\frac hn)^2 = \frac{h^2}{n}$.

**Total variation denoising** of $f$ with the parameter $\lambda > 0$ is the problem
$$ \min_u \; \tfrac12 \lVert u - f \rVert^2 + \lambda \operatorname{TV}(u) . $$ {#eq:imgp-rof}
Rudin, Osher and Fatemi proposed it in 1992, in a form with a constraint [@rudinosherfatemi1992]. Duality turns it into a smooth problem.

Let $D^{\mathsf T}$ be the transpose of the linear map $D \colon \mathbb{R}^{M \times N} \to (\mathbb{R}^2)^{M \times N}$. We call a field $p$ of vectors $p[i,j] \in \mathbb{R}^2$ *admissible* if $|p[i, j]| \le 1$ for all $i, j$.

::: theorem thm:imgp-chambolle (The dual of total variation denoising) {lean="none: the dual of total variation denoising needs convex duality for a problem in finite dimension with the projection onto a product of discs, which Mathlib does not give in this form"}
Let $f$ be an image and $\lambda > 0$.

1. The problem @eq:imgp-rof has exactly one solution $u^*$. It is $u^* = f - \lambda D^{\mathsf T} p^*$, where $p^*$ is any admissible field with the least value of
$$ F(p) = \tfrac12 \lVert f - \lambda D^{\mathsf T} p \rVert^2 . $$ {#eq:imgp-dual}
2. So $u^* = f - P(f)$, where $P$ is the orthogonal projection onto the compact convex set $\{ \lambda D^{\mathsf T} p : p \text{ admissible} \}$.
3. If $u = f - \lambda D^{\mathsf T} p$ with an admissible $p$, and $p[i,j] \cdot (Du)[i,j] = |(Du)[i,j]|$ for all $i, j$, then $u = u^*$.
:::

::: proof
The objective in @eq:imgp-rof is continuous, strictly convex, and tends to $\infty$ as $\lVert u \rVert \to \infty$. So it has exactly one minimizer $u^*$. We apply @thm:ldual-fenchel to $\frac12 \lVert u - f \rVert^2 + g(Du)$ with $g(z) = \lambda \sum |z[i,j]|$. The conjugate of the first term is $\frac12 \lVert w \rVert^2 + \langle w, f \rangle$. The conjugate $g^*(y)$ is $0$ if all $|y[i,j]| \le \lambda$, and $\infty$ otherwise. We write $y = -\lambda p$. The dual problem is to maximize
$$ -\tfrac12 \lVert \lambda D^{\mathsf T} p \rVert^2 + \langle \lambda D^{\mathsf T} p, f \rangle = \tfrac12 \lVert f \rVert^2 - \tfrac12 \lVert f - \lambda D^{\mathsf T} p \rVert^2 $$
over the admissible $p$. The admissible fields form a compact set, so a maximizer $p^*$ exists, and it is a minimizer of $F$. For every such $p^*$ the first condition in @eq:ldual-fenchel-kkt is $-\lambda D^{\mathsf T} p^* = u^* - f$. This is part 1.

The set in part 2 is the image of a compact convex set under a linear map, so it is compact and convex. By part 1, $\lambda D^{\mathsf T} p^*$ is its point nearest to $f$.

For part 3, let $v$ be any image. By the Cauchy-Schwarz inequality in $\mathbb{R}^2$, $\operatorname{TV}(v) \ge \sum p[i,j] \cdot (Dv)[i,j] = \langle D^{\mathsf T} p, v \rangle$, with equality for $v = u$. So $\lambda \operatorname{TV}(v) \ge \lambda \operatorname{TV}(u) + \langle f - u, v - u \rangle$. Add the identity $\frac12 \lVert v - f \rVert^2 = \frac12 \lVert u - f \rVert^2 + \langle u - f, v - u \rangle + \frac12 \lVert v - u \rVert^2$. The sum says that the objective at $v$ is at least the objective at $u$.
:::

The mean of the image is kept: $D$ maps constant images to $0$, so the entries of $D^{\mathsf T} p$ have the sum $0$.

::: example ex:imgp-step (A step without noise)
Let $f = (0, 0, 0, 0, 4, 4, 4, 4)$ be one row and $\lambda = 2$. We guess that the solution is a step at the same place. In one row the second components of $p$ do not matter, and we list the first ones. The field $p = (\frac14, \frac12, \frac34, 1, \frac34, \frac12, \frac14, 0)$ is admissible. Its last entry is $0$, because no difference belongs to it. With $p[-1] = 0$, $(D^{\mathsf T} p)[j] = p[j-1] - p[j]$ is $-\frac14$ in the left half and $\frac14$ in the right half. So
$$ u = f - 2 D^{\mathsf T} p = (0.5, 0.5, 0.5, 0.5, 3.5, 3.5, 3.5, 3.5) . $$
Its only difference is $3$, at the place where $p = 1$. By part 3 of @thm:imgp-chambolle this is the solution. The step has kept its place and has lost the height $1$ of $4$.
:::

The same field works for a step of height $h$ with $m_1$ entries on the left and $m_2$ on the right. If $\lambda (\frac{1}{m_1} + \frac{1}{m_2}) \le h$, the left side rises by $\frac{\lambda}{m_1}$ and the right side falls by $\frac{\lambda}{m_2}$. For a larger $\lambda$ the same field times $\frac{h}{\lambda} \big( \frac{1}{m_1} + \frac{1}{m_2} \big)^{-1} < 1$ is admissible and gives the constant mean. So by part 3 this mean is the solution.

## Computing the solution

The function $F$ is convex and smooth, with the gradient $-\lambda D u$ for $u = f - \lambda D^{\mathsf T} p$. The gradient has the Lipschitz constant $\lambda^2 \lVert D \rVert^2 \le 8 \lambda^2$, because $\lVert D \rVert \le \sqrt 8$ (@exr:imgp-gradient-norm). The projection onto the admissible fields divides each vector longer than $1$ by its length. So @def:prox-fista applies with the step $\frac{1}{8\lambda^2}$.

::: algorithm alg:imgp-chambolle (Total variation denoising)
Input: an image $f$ with $m$ rows and $n$ columns, the parameter $\lambda$ as `l`, and `steps`, the number of the steps. `Diff` is $D$ and `DiffT` is $D^{\mathsf T}$. The fields $p$ and $q$ start at $0$.

```go file=examples/C6/imaging/variation.go region=chambolle
primal := func(x, y Image) Image { // u = f - l D^T p
    v := DiffT(x, y)
    return New(m, n, func(i, j int) float64 { return f[i][j] - l*v[i][j] })
}
t := 1.0
for step := 0; step < steps; step++ {
    dx, dy := Diff(primal(qx, qy))
    next := (1 + math.Sqrt(1+4*t*t)) / 2
    for i := range px {
        for j := range px[i] {
            x := qx[i][j] + dx[i][j]/(8*l)
            y := qy[i][j] + dy[i][j]/(8*l)
            r := math.Max(1, math.Hypot(x, y))
            x, y = x/r, y/r // the projection onto the unit disc
            qx[i][j] = x + (t-1)/next*(x-px[i][j])
            qy[i][j] = y + (t-1)/next*(y-py[i][j])
            px[i][j], py[i][j] = x, y
        }
    }
    t = next
}
return primal(px, py)
```
:::

Let $p_k$ be the field after $k$ steps and $u_k = f - \lambda D^{\mathsf T} p_k$. The start $p_0 = 0$ has the distance at most $\sqrt{MN}$ from $p^*$, so @thm:prox-fista-rate gives
$$ F(p_k) - F(p^*) \le \frac{16 \, \lambda^2 M N}{(k+1)^2} , \qquad \lVert u_k - u^* \rVert \le \frac{\sqrt{32} \, \lambda \sqrt{MN}}{k + 1} . $$ {#eq:imgp-rate}
The second bound follows from the first one. Since $u^* = f - P(f)$, we have $\langle u^*, u_k - u^* \rangle \ge 0$, and so $\frac12 \lVert u_k - u^* \rVert^2 \le \frac12 \lVert u_k \rVert^2 - \frac12 \lVert u^* \rVert^2$. For the step of @ex:imgp-step the root of the mean square error is $0.157$ after $10$ steps and $0.0026$ after $50$ steps. The bound gives $1.03$ and $0.222$.

@fig:imgp-total-variation shows the method on a picture with two flat shapes.

::: figure fig:imgp-total-variation {fig=c6-imgp-total-variation width=0.9}
A disc of value $1$ and a corner of value $0.5$ with noise of $0.2$, the Gaussian filter of width $0.8$, and total variation denoising with $\lambda = 0.2$.
:::

The root of the mean square error is $0.101$ for the Gaussian filter. The width $0.8$ is the best of eight widths from $0.6$ to $2$. Total variation denoising has the error $0.044$. The total variation falls from $1510$ for the noisy picture to $164$, and the clean picture has $163$. But a picture with a smooth shading gets small stairs, and fine texture is lost with the noise.

::: check chk:imgp-total-variation
1. Compute $\operatorname{TV}$ of an image that is $0$ except for one inner pixel of value $1$.
2. What is the solution of @eq:imgp-rof if $f$ is constant?
3. A step has $m_1 = 10$, $m_2 = 40$ and the height $1$. By how much does it shrink for $\lambda = 2$?
:::
