---
title: Continuous is not enough
---

## A logarithm in the way

In one dimension $-u'' = f$ with $f$ continuous gives $u \in C^2$. In the plane the equation gives the sum of two second derivatives, and the difference can misbehave. We look for a function with $\Delta u$ continuous and $\partial_{12} u$ not bounded.

Start with $xy$. It is harmonic, and its mixed derivative is $1$. Multiply it by a function $g(r)$ that goes to infinity at $0$, but so slowly that $\Delta(xy \, g)$ does not notice. A computation (@exr:esc-product-laplacian) gives
$$ \Delta \big( xy \, g(r) \big) = xy \Big( g''(r) + \frac{5 g'(r)}{r} \Big) . $$ {#eq:esc-product-laplacian}
For $g(r) = r^{-\beta}$ the bracket has the size $r^{-\beta-2}$, which is too large. We need a function with $r g'(r) \to 0$ and $g(r) \to \infty$. The logarithm has $r g' = \pm 1$, and a root of it is slower.

::: proposition prop:esc-counterexample (A continuous Laplacian with an unbounded Hessian)
In the disc $B_{1/4} \subset \mathbb{R}^2$ let $u(0) = 0$ and $u = xy \, \sqrt{s}$ with $s = -\log r$ for $r > 0$. Then $u$ is of class $C^1$ on $B_{1/4}$ and smooth outside $0$. Its Laplacian extends to a continuous function on $B_{1/4}$ with the value $0$ at $0$, and $u$ is a weak solution of $-\Delta u = f$ with this function $f = -\Delta u$. But $\partial_{12} u \to +\infty$ at $0$.
:::

::: proof
Let $g(r) = s^{1/2}$. Since $s'(r) = -\frac1r$,
$$ g' = -\frac{1}{2r} \, s^{-1/2} , \qquad g'' = \frac{1}{2r^2} \, s^{-1/2} - \frac{1}{4r^2} \, s^{-3/2} . $$
With @eq:esc-product-laplacian
$$ f = -\Delta u = \frac{xy}{r^2} \Big( 2 s^{-1/2} + \frac14 \, s^{-3/2} \Big) . $$ {#eq:esc-counter-f}
Here $\big| \frac{xy}{r^2} \big| \le \frac12$, and $s \to \infty$ as $r \to 0$. So $f \to 0$. For the mixed derivative, $\partial_1 u = y g + x^2 y \, \frac{g'}{r}$, and
$$ \partial_{12} u = g + r g' + x^2 y^2 \, \frac1r \Big( \frac{g'}{r} \Big)' = s^{1/2} - \frac12 \, s^{-1/2} + \frac{x^2 y^2}{r^4} \Big( s^{-1/2} - \frac14 \, s^{-3/2} \Big) . $$ {#eq:esc-counter-mixed}
All terms except $s^{1/2}$ are bounded, so $\partial_{12} u \to \infty$.

The first derivatives are at most $C r \, s^{1/2}$ and go to $0$. So $u \in C^1(B_{1/4})$ with $\nabla u(0) = 0$. For a test function $\varphi$ integrate by parts outside $B_\varepsilon$. The integral over the circle is at most $C \varepsilon \cdot \varepsilon (-\log \varepsilon)^{1/2} \to 0$. Hence $\int \nabla u \cdot \nabla \varphi \, dx = \int f \varphi \, dx$.
:::

::: example ex:esc-counter-numbers (How slow is slow?)
On the diagonal $x = y$ we have $\frac{xy}{r^2} = \frac12$, and the two formulas give the following values.

| $r$ | $s = -\log r$ | $-\Delta u$ | $\partial_{12} u$ |
| --- | --- | --- | --- |
| $10^{-2}$ | $4.605$ | $0.479$ | $2.02$ |
| $10^{-6}$ | $13.82$ | $0.271$ | $3.65$ |
| $10^{-12}$ | $27.63$ | $0.191$ | $5.21$ |

From a centimeter to a hundredth of the width of an atom the second derivative grows by the factor $2.6$. No numerical experiment would call this function singular. But a theorem that says "$D^2 u$ is bounded by a multiple of $\sup |f| + \sup |u|$" is false.
:::

Is $u$ perhaps the wrong solution, and another solution of the same equation is better? No. Two weak solutions differ by a harmonic function, which is smooth. So *no* function of class $C^2$ solves $-\Delta v = f$ near $0$ (@exr:esc-no-solution).

## A coefficient that is only continuous

The same function shows that continuous coefficients are not enough either, even if $f = 0$.

::: example ex:esc-continuous-coefficient (An equation with the right side 0)
Let $u$ be the function of @prop:esc-counterexample. By @eq:esc-counter-mixed $\partial_{12} u > 0$ in $B_{1/4}$. Indeed, $s \ge \log 4 > 1.38$ there, so $s^{1/2} - \frac12 s^{-1/2} \ge 0.75$, and the last bracket is positive. Put
$$ \eta = \frac{f}{2 \, \partial_{12} u} , \qquad A = \begin{pmatrix} 1 & \eta \\ \eta & 1 \end{pmatrix} . $$
Then $\sum_{i,j} a_{ij} \, \partial_{ij} u = \Delta u + 2\eta \, \partial_{12} u = 0$. By @eq:esc-counter-f $|f| \le s^{-1/2} + \frac18 s^{-3/2} \le 0.93$, so $|\eta| \le 0.93 / 1.5 < 0.63$. The eigenvalues of $A$ are $1 \pm \eta$, so $A$ is uniformly elliptic. Near $0$ we have $|\eta| \le \frac{C}{s} = \frac{C}{|\log r|}$, so $A$ is continuous with $A(0) = I$. Hence $u$ solves a homogeneous elliptic equation with continuous coefficients at each point except $0$, and $D^2 u$ is not bounded.
:::

The coefficient $\eta$ changes near $0$ by about $\frac{1}{|\log r|}$, and this is slower than each power $r^\gamma$. The right condition on a modulus of continuity $\omega$ is that $\int_0^1 \frac{\omega(r)}{r} \, dr$ is finite. It fails for $\frac{1}{|\log r|}$, and it holds for each power. @exr:esc-dini treats this condition. The powers are enough for nearly all applications, and they give more: $D^2 u$ has the *same* power as $f$.

## What can be hoped for

::: example ex:esc-gamma-zero (The price of a small exponent)
In polar coordinates of the plane, $\Delta (r^m \sin 2\theta) = (m^2 - 4) \, r^{m-2} \sin 2\theta$. So for $\gamma > 0$
$$ u = \frac{r^{2+\gamma} \sin 2\theta}{\gamma (4 + \gamma)} \qquad \text{satisfies} \qquad \Delta u = r^\gamma \sin 2\theta . $$ {#eq:esc-gamma-family}
The right side has size $1$ in the unit disc and is Hölder continuous with the exponent $\gamma$. The second derivatives are also of the form $r^\gamma$ times a smooth function of $\theta$, so they have the same exponent. But their size is about $\frac{1}{2\gamma}$ for small $\gamma$. Thus the estimate that we want has a constant that goes to infinity as $\gamma \to 0$.

For $\gamma \to 1$ there is a second limit. The equation with $m = 3$ is harmless, but $r^3 \log r \, \sin 3\theta$ has the Laplacian $6 r \sin 3\theta$. This is a Lipschitz function, and the second derivatives of $u$ are of the size $r |\log r|$, so they are not Lipschitz. The exponent $1$ is excluded.
:::

So the theorem must hold for $0 < \gamma < 1$ and break at both ends. The constant counts the scales: near a point there are infinitely many balls $B_{2^{-k}}$, each scale adds an error of the size $2^{-k\gamma}$, and the sum of these errors is about $\frac1\gamma$.

::: check chk:esc-opening
1. Where in the proof of @prop:esc-counterexample would $g(r) = -\log r$ fail?
2. Give a function on $\mathbb{R}^3$ with a continuous Laplacian and an unbounded second derivative.
3. In @ex:esc-continuous-coefficient, is $\eta$ Hölder continuous at $0$?
4. Compute $\partial_{11} (xy \, g)$ for $g = \sqrt{-\log r}$ on the axis $y = 0$ and on the diagonal. Is it bounded?
:::
