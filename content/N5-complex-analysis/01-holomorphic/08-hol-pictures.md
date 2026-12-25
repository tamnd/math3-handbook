---
title: Pictures of complex functions
---

The graph of a function $\mathbb{C} \to \mathbb{C}$ lies in a space of four real dimensions, so we cannot draw it. Two other pictures work well. The first draws a grid in the $z$-plane and its image in the $w$-plane, as in @fig:hol-opening. The second draws the level curves of $u = \operatorname{Re} f$ and $v = \operatorname{Im} f$ in the $z$-plane. For holomorphic functions both pictures show small squares that stay nearly square, and curves that meet at right angles.

## Images of grids

A grid line is a segment $t \mapsto z_0 + t d$, and its image is the curve $t \mapsto f(z_0 + td)$. For $f(z) = z^2$ and the vertical line $x = a \neq 0$ we get $u = a^2 - t^2$ and $v = 2at$, so the image is the parabola $u = a^2 - v^2/4a^2$, which opens to the left. The horizontal line $y = b \neq 0$ goes to the parabola $u = v^2/4b^2 - b^2$, which opens to the right. At the image of the point $a + bi$ the two parabolas meet at a right angle, as the two lines do.

For $f(z) = 1/z$ the images are circles. Write $w = 1/z$, so $z = 1/w$, and let $w = u + iv$. The line $x = a$ with $a \neq 0$ is the set where $\operatorname{Re}(1/w) = u/(u^2 + v^2) = a$, that is $u^2 + v^2 - u/a = 0$. This is the circle with center $1/(2a)$ and radius $1/(2|a|)$, without the point $0$. In the same way the line $y = b$ goes to the circle with center $-i/(2b)$ through $0$. @fig:hol-inversion shows these images. On the Riemann sphere of @sec:hol-riemann-sphere the missing point is the image of $\infty$, and @thm:hol-stereographic-circles says that the line and the circle are both circles on the sphere.

::: figure fig:hol-inversion {fig=n5-hol-inversion width=0.85}
(a) The lines $x = a$ and $y = b$ for $a, b = \pm\tfrac12, \pm1, \pm2$. (b) Their images under $z \mapsto 1/z$: circles through $0$ with centers $1/(2a)$ on the real axis and $-i/(2b)$ on the imaginary axis. The line $x = \tfrac12$ goes to the circle $|w - 1| = 1$, and the line $x = 2$ to the circle $|w - \tfrac14| = \tfrac14$.
:::

A program draws such pictures for any map. It samples each grid line at many points, maps the samples, and joins the images by segments. Near a point where $f$ is not defined, such as $0$ for $1/z$, two images of neighbouring samples can lie far apart, and the segment between them would be a false line across the picture. The program cuts the polyline there.

::: algorithm alg:hol-grid-image (Images of grid lines)
1. given $f$, a segment from $a$ to $b$, a number $n$ of steps and a bound $J$ for the length of one step of the image
2. for $k = 0, 1, \dots, n$
3. | compute $z = a + (b - a) k / n$ and $w = f(z)$
4. | if $w$ is not finite, or the last point of the current piece is farther than $J$ from $w$, close the current piece
5. | if $w$ is finite, add $w$ to the current piece
6. return the pieces with at least two points
:::

The loop of steps 2 to 5 is the following code.

```go file=examples/N5/cplx/cplx.go region=sample
for k := 0; k <= n; k++ {
    z := a + (b-a)*complex(float64(k)/float64(n), 0)
    w := f(z)
    if !finite(w) || (len(cur) > 0 && cmplx.Abs(w-cur[len(cur)-1]) > jump) {
        if len(cur) > 1 {
            out = append(out, cur)
        }
        cur = nil
        if !finite(w) {
            continue
        }
    }
    cur = append(cur, w)
}
```

The tests of the package check the images of $x = 1$ under $z^2$ and $1/z$, and that the image of the imaginary axis under $1/z$ comes back in two pieces. The package also estimates $u_x$, $u_y$, $v_x$ and $v_y$ by central difference quotients and reports the defect $|u_x - v_y| + |u_y + v_x|$ of @eq:hol-cauchy-riemann. With the step $10^{-5}$ the defect is below $10^{-8}$ for $z^2$, and it is $2$ for $\bar z$ at each point.

## Level curves

The second picture draws the curves $u = c$ and $v = d$ for several constants. For $f(z) = z^2$ these are the hyperbolas $x^2 - y^2 = c$ and $2xy = d$, as in @fig:hol-level-curves.

::: figure fig:hol-level-curves {fig=n5-hol-level-curves width=0.42}
The level curves of $u = x^2 - y^2$ and of $v = 2xy$ for the levels $0$, $\pm\tfrac12$, $\pm1$ and $\pm2$. Away from $0$ each curve $u = c$ meets each curve $v = d$ at a right angle. At $0$, where the derivative $2z$ vanishes, the level sets $u = 0$ (the diagonals) and $v = 0$ (the axes) meet at the angle $\pi/4$.
:::

::: corollary cor:hol-orthogonal-levels (Level curves meet at right angles)
Let $f = u + iv$ be holomorphic on $U$, and let $a \in U$ with $f'(a) \neq 0$. Then the gradients of $u$ and $v$ at $a$ are orthogonal, nonzero and of the same length $|f'(a)|$. So the level curves of $u$ and $v$ through $a$ meet at a right angle.
:::

::: proof
By @eq:hol-cauchy-riemann the gradients are $\nabla u = (u_x, u_y)$ and $\nabla v = (v_x, v_y) = (-u_y, u_x)$. Their dot product is $0$, and both have the length $\sqrt{u_x^2 + u_y^2} = |f'(a)|$, which is not $0$. The level curve of a function through a point is orthogonal to its gradient there, by N2 (@cor:inv-level-set-graph and @prop:tangent-space-kernel), so the two level curves meet at a right angle.
:::

::: lean cor:hol-orthogonal-levels
:::

The two pictures show one fact. A holomorphic map with $f'(a) \neq 0$ turns all directions at $a$ by the same angle, so it keeps the angles between curves. Chapter 9 calls such maps conformal.

::: check chk:hol-pictures
1. Find the image of the line $y = x$ under $z^2$ and under $1/z$.
2. Find the level curves of $\operatorname{Re}(1/z)$ and $\operatorname{Im}(1/z)$, and check that they meet at right angles.
3. What does the program of @alg:hol-grid-image draw for the image of the real axis under $1/z$, sampled from $-1$ to $1$ with an even number of steps?
:::
