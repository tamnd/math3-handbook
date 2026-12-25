---
title: Edges
---

An edge is a line across which the gray value changes fast. We measure the change by a gradient.

::: definition def:imgp-gradient (Gradient of an image)
The gradient of an image $f$ at the pixel $(i, j)$ is the pair $\nabla f[i,j] = (d_x, d_y)$ of the central differences
$$ d_x = \tfrac12 \big( f[i, j+1] - f[i, j-1] \big) , \qquad d_y = \tfrac12 \big( f[i+1, j] - f[i-1, j] \big) , $$ {#eq:imgp-gradient}
with the nearest pixel for an index outside the image. Its size is $|\nabla f[i,j]| = \sqrt{d_x^2 + d_y^2}$.
:::

::: lean def:imgp-gradient
:::

## A derivative needs smoothing first

Let the image have white noise with standard deviation $\sigma$. A central difference then has the standard deviation $\frac{\sigma}{\sqrt 2}$. By @eq:ltis-noise-gain a filter multiplies the variance by the sum of its squared weights. We smooth first, with a Gaussian of width $s$. The difference of the smoothed noise is close to the noise filtered with $\frac{\partial G_s}{\partial x}$, and
$$ \int_{\mathbb{R}^2} \Big( \frac{\partial G_s}{\partial x} \Big)^2 dx \, dy = \int_{\mathbb{R}^2} \frac{x^2}{s^4} \, G_s^2 \, dx \, dy = \frac{1}{8\pi s^4} . $$ {#eq:imgp-derivative-noise}
So the noise falls to about $\frac{\sigma}{s^2 \sqrt{8\pi}}$. For $s = 2$ this is $0.0499 \, \sigma$, and the filter on the grid has $0.0470 \, \sigma$. The slope of an edge falls too, but more slowly.

::: proposition prop:imgp-edge (A smoothed step) {lean="none: the gradient of a smoothed step needs the convolution of a half plane indicator with the Gaussian and its derivative, which has no short proof from Mathlib"}
Let $\nu \in \mathbb{R}^2$ be a unit vector, $d \in \mathbb{R}$ and $A > 0$. Let $f(x) = b + A$ where $\langle x, \nu \rangle > d$, and $f(x) = b$ elsewhere. Then $u = G_s * f$ has
$$ \nabla u(x) = \frac{A}{s \sqrt{2\pi}} \, e^{-r^2/(2s^2)} \, \nu , \qquad \Delta u(x) = -\frac{A \, r}{s^3 \sqrt{2\pi}} \, e^{-r^2/(2s^2)} , \qquad r = \langle x, \nu \rangle - d . $$ {#eq:imgp-edge}
So $|\nabla u|$ is largest exactly on the edge line $r = 0$, the gradient points across the edge toward the bright side, and the Laplacian changes its sign on the line.
:::

::: proof
The Gaussian does not change under rotations, so we may choose coordinates with $\nu = (1, 0)$. Then $f$ depends only on $x_1$, and the integral over the second variable is $1$. So
$$ u(x) = b + A \int_{-\infty}^{x_1 - d} \frac{1}{s \sqrt{2\pi}} \, e^{-z^2/(2s^2)} \, dz . $$
One derivative in $x_1$ gives $\nabla u$, and a second one gives $\Delta u$.
:::

On the edge the slope is $\frac{A}{s\sqrt{2\pi}}$. Divided by the noise of @eq:imgp-derivative-noise this is $\frac{2sA}{\sigma}$, which grows with $s$. In the opening picture $A = 1$, $\sigma = 0.2$ and $s = 2$, and the ratio is $20$. For a single difference across the edge without smoothing, the slope is $\frac12$ and the noise is $0.141$, with the ratio $3.5$.

A large width has a price. It moves curved edges and joins edges that are close together. For a disc of radius $20$ in the plane and $s = 2$, the slope along a radius is largest at the distance $19.90$ from the center. The Laplacian changes its sign at $20.10$.

## The masks of Sobel

The *masks of Sobel* smooth across the direction of the difference with the weights $\frac14 (1, 2, 1)$:
$$ \frac18 \begin{pmatrix} 1 & 0 & -1 \\ 2 & 0 & -2 \\ 1 & 0 & -1 \end{pmatrix} , \qquad \frac18 \begin{pmatrix} 1 & 2 & 1 \\ 0 & 0 & 0 \\ -1 & -2 & -1 \end{pmatrix} . $$ {#eq:imgp-sobel}
In @eq:imgp-filter the first one gives a difference along the row. The entries $-1$ on its right side meet the pixels on the left.

::: example ex:imgp-sobel (A bar)
An image of $6 \times 6$ pixels is $8$ in the rows 1 to 4 and the columns 3 and 4, counted from 1, and $0$ elsewhere. So a bar hangs from the upper border. The first mask gives, row by row,
$$ \begin{pmatrix} 0 & 4 & 4 & -4 & -4 & 0 \\ 0 & 4 & 4 & -4 & -4 & 0 \\ 0 & 4 & 4 & -4 & -4 & 0 \\ 0 & 3 & 3 & -3 & -3 & 0 \\ 0 & 1 & 1 & -1 & -1 & 0 \\ 0 & 0 & 0 & 0 & 0 & 0 \end{pmatrix} . $$
In row 4, for example, the weights $\frac14 (1, 2, 1)$ meet the values $8, 8, 0$ of the bar and give $6$, and half of it is $3$. The second mask gives $(0, -1, -3, -3, -1, 0)$ in the rows 4 and 5 and $0$ in the others. In the rows 1 to 3 the size of the gradient is $4$ on the two long sides. At the corner, in row 4 and column 3, it is $\sqrt{3^2 + 3^2} = 4.24$, and the direction is diagonal.

The top end of the bar gives nothing: outside, the nearest pixel continues the bar.
:::

## Canny's detector

**Edge detection** marks the pixels on the edges. A threshold for $|\nabla f|$ does not suffice, because each edge then becomes a thick band. @prop:imgp-edge suggests a better rule: keep a pixel only if the size is largest across the edge. Canny adds a second one: weak edge pixels count only if they are linked to strong ones.

::: algorithm alg:imgp-canny (Canny's edge detector)
Input: an image $f$, a width $s$ and two thresholds `low` and `high`, with `low` at most `high`.

```go file=examples/C6/imaging/edges.go region=canny
dx, dy := Gradient(Smooth(f, s))
size := New(m, n, func(i, j int) float64 { return math.Hypot(dx[i][j], dy[i][j]) })
for i := range weak {
    for j := range weak[i] {
        // the step (a, b) to the neighbor nearest to the direction of the gradient
        t := math.Round(math.Atan2(dy[i][j], dx[i][j])*4/math.Pi) * math.Pi / 4
        a, b := int(math.Round(math.Sin(t))), int(math.Round(math.Cos(t)))
        z := size[i][j]
        weak[i][j] = z >= low && z > size.At(i+a, j+b) && z >= size.At(i-a, j-b)
    }
}
var follow func(i, j int)
follow = func(i, j int) {
    if !inside(i, j) || edge[i][j] || !weak[i][j] {
        return
    }
    edge[i][j] = true
    for k := 0; k < 9; k++ {
        follow(i+k/3-1, j+k%3-1)
    }
}
for i := range weak {
    for j := range weak[i] {
        if size[i][j] >= high {
            follow(i, j)
        }
    }
}
```
:::

Each pixel compares the size of its gradient with the two neighbors nearest to the direction of the gradient. If it is larger than the one ahead, at least as large as the one behind, and at least `low`, the pixel is a candidate. The last loop starts at the candidates with a size of at least `high` and follows the chains through all eight neighbors.

In @fig:imgp-edges we have $s = 2$, `low` $= 0.05$ and `high` $= 0.1$. Without noise the program finds $148$ pixels, each at most $0.70$ from the circle. With noise it finds $149$, each at most $0.80$ from it, and the largest gap in the angle is below $5$ degrees. The thresholds lie between the noise of about $0.01$ and the slope $0.20$ of the edge.

::: check chk:imgp-edges
1. Why does the gradient of a smoothed step point across the edge and not along it?
2. A constant is added to the image. What happens to the edges of @alg:imgp-canny? What if the image is multiplied by $2$?
3. Which pixels does the algorithm return if `high` is larger than every size of the gradient?
:::
