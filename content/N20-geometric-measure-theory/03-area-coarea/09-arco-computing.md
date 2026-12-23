---
title: Computing
---

The area formula turns the area of a parametrized surface into an integral over a flat domain. The coarea formula gives the area of a level set without any parametrization.

## Areas from a parametrization

The program below adds $\sqrt{|a|^2 |b|^2 - (a \cdot b)^2}$ over the cells of a grid. The vectors $a$ and $b$ are differences of $f$ between the midpoints of opposite sides of the cell. So each term is the area of a parallelogram that is nearly tangent to the surface.

```go file=examples/N20/areaformula/areaformula.go region=area
AREALISTING
```

For the torus of @ex:arco-torus with $R = 2$ and $a = 1$ and $100 \times 100$ cells it returns $78.92$, against $8 \pi^2 = 78.96$. The result is the area *with multiplicity*. If the parameters run over the square $[0, 4\pi] \times [0, 2\pi]$, the program returns twice the area.

## Areas of level sets

Let $u \colon \mathbb{R}^n \to \mathbb{R}$ be Lipschitz, and let $\varphi_\delta(\tau) = \frac1\delta \max \big( 0, 1 - \frac{|\tau|}{\delta} \big)$, a hat function with the integral $1$. The formula @eq:arco-coarea-change with $g(x) = \varphi_\delta(u(x) - t)$ is
$$ \int_{\mathbb{R}^n} \varphi_\delta(u(x) - t) \, |Du(x)| \, dx = \int_{-\infty}^\infty \varphi_\delta(\tau - t) \, \mathcal{H}^{n-1}(\{u = \tau\}) \, d\tau . $$ {#eq:arco-strip}
The right side is a mean of the areas of the level sets between $t - \delta$ and $t + \delta$. The left side is an integral over space, and a sum over a grid approximates it.

::: algorithm alg:arco-level-area (The area of a level set from a grid)
Input: the values of $u$ at the corners of the cubes of a grid with the edge $h$, a level $t$ and a number $\delta > 0$. Output: an estimate of $\mathcal{H}^{n-1}(\{u = t\})$ in the region of the grid.

1. For each cube let $\bar u$ be the mean of the $2^n$ values at its corners.
2. If $|\bar u - t| < \delta$, let $D_i$ be the mean of the differences of $u$ along the $2^{n-1}$ edges in the direction $i$, divided by $h$.
3. Return the sum of $\varphi_\delta(\bar u - t) \, \big( D_1^2 + \dots + D_n^2 \big)^{1/2} \, h^n$ over these cubes.
:::

```go file=examples/N20/areaformula/areaformula.go region=level
LEVELLISTING
```

For $u(x) = |x|$, $t = 1$ and $\delta = 2h$ the exact values are $2\pi = 6.283$ in the plane and $4\pi = 12.566$ in space. The program gives (rounded)

| $h$ | $n = 2$ | $n = 3$ |
| --- | --- | --- |
| $\frac1{10}$ | T21 | T31 |
| $\frac1{20}$ | T22 | T32 |
| $\frac1{40}$ | T23 | T33 |

::: pitfall pit:arco-thin-strip (A strip that is too thin)
The number $\delta$ must be larger than the change of $u$ over one cube. If $\delta < h|Du|$ near the level set, some places of the strip $|u - t| < \delta$ contain no center of a cube. For $u = (x^2 - 1)^2 + y^2$ on $[-4, 4]^2$ and $t = 9$ the level line has the length BADEXACT. With $h = \frac1{25}$ and $\delta = \frac1{20}$ the program returns BADVALUE. On the line $|Du|$ goes up to $24$. Take $\delta$ at least $2h \max |Du|$ near the level set, and make $h$ smaller if this $\delta$ is too large.
:::

The method needs no list of the pieces of the level set. It works at a level where the pieces join, but then the error is larger. For almost every $t$ the right side of @eq:arco-strip tends to $\mathcal{H}^{n-1}(\{u = t\})$ for $\delta \to 0$, if $|Du|$ is integrable. This is Lebesgue's differentiation theorem (@thm:ldiff-lebesgue-differentiation).

## Mean shadows

The shadow of a convex polyhedron is the convex hull of the projections of its corners. By @ex:arco-archimedes a uniform grid in the height $z$ and the angle $\theta$ gives directions that are spread evenly over the sphere. With $50$ heights and $100$ angles the program of this chapter returns $1.501$ for the mean shadow of the unit cube. By @ex:arco-cube the exact value is $\frac32$.

::: check chk:arco-computing
1. Why does the first program not need the exact derivative of $f$?
2. For $u(x) = |x|$ in the plane and $\delta < t$, what is the exact value of the right side of @eq:arco-strip?
3. What does @alg:arco-level-area return if no value $\bar u$ is within $\delta$ of $t$?
:::
