---
title: Two dimensions
---

## The method of descent

A function on $\mathbb{R}^2$ is also a function on $\mathbb{R}^3$ that does not depend on the third variable. The same holds for solutions of the wave equation. Hadamard called the passage from a formula in $n + 1$ dimensions to one in $n$ dimensions the **method of descent** [@hadamard1923]. We apply it to Kirchhoff's formula. The sphere $\partial B(x, t)$ in $\mathbb{R}^3$ then lies over the disc $B(x, t)$ in $\mathbb{R}^2$, as in @fig:pwv-descent, and an integral over the sphere becomes one over the disc.

::: theorem thm:pwv-poisson (Poisson's formula in two dimensions) {lean="none: needs Kirchhoff's formula and the method of descent, which Mathlib does not have"}
Let $g \in C^3(\mathbb{R}^2)$ and $h \in C^2(\mathbb{R}^2)$. There is exactly one function $u$ of class $C^2$ on $\mathbb{R}^2 \times [0, \infty)$ with $u_{tt} = \Delta u$, $u(x, 0) = g(x)$ and $u_t(x, 0) = h(x)$. For $t > 0$ it is
$$ u(x, t) = \frac{1}{2\pi} \frac{\partial}{\partial t} \int_{B(x, t)} \frac{g(y)}{\sqrt{t^2 - |y - x|^2}} \, dy + \frac{1}{2\pi} \int_{B(x, t)} \frac{h(y)}{\sqrt{t^2 - |y - x|^2}} \, dy . $$ {#eq:pwv-poisson}
Another form, without the derivative in $t$, is
$$ u(x, t) = \frac{1}{2\pi t} \int_{B(x, t)} \frac{g(y) + \nabla g(y) \cdot (y - x) + t \, h(y)}{\sqrt{t^2 - |y - x|^2}} \, dy . $$ {#eq:pwv-poisson-disc}
:::

This is **Poisson's formula for the wave equation**.

::: proof
*Existence.* For $w$ on $\mathbb{R}^2$ let $\bar w(x_1, x_2, x_3) = w(x_1, x_2)$. Then $\bar g \in C^3(\mathbb{R}^3)$ and $\bar h \in C^2(\mathbb{R}^3)$. Let $\bar u$ be the solution of @thm:pwv-kirchhoff for these data. The data do not change under a shift in $x_3$, so by @eq:pwv-kirchhoff $\bar u$ does not depend on $x_3$ either. Hence $u(x_1, x_2, t) = \bar u(x_1, x_2, 0, t)$ is of class $C^2$, has the right data, and $u_{tt} = \bar u_{tt} = \Delta \bar u = u_{x_1x_1} + u_{x_2x_2}$.

*Uniqueness.* If $u$ is a solution of class $C^2$, then $\bar u$ is a solution of class $C^2$ on $\mathbb{R}^3 \times [0, \infty)$ with the data $\bar g$ and $\bar h$. There is only one.

*The formula.* Let $x \in \mathbb{R}^2$, $w \in C(\mathbb{R}^2)$ and $\gamma(y) = \sqrt{t^2 - |y - x|^2}$ for $y \in B(x, t)$. The sphere $\partial B\big( (x, 0), t \big)$ in $\mathbb{R}^3$ consists of the two graphs $y_3 = \pm\gamma(y)$ and a circle, which has the area $0$. The gradient of $\gamma$ is $-\frac{y - x}{\gamma}$, so the area element of the graph is
$$ \sqrt{1 + |\nabla \gamma|^2} \, dy = \sqrt{1 + \frac{|y - x|^2}{\gamma^2}} \, dy = \frac{t}{\gamma(y)} \, dy . $$
The function $\bar w$ has the same values on both graphs. Therefore
$$ t \, M_{\bar w}\big( (x, 0), t \big) = \frac{t}{4\pi t^2} \cdot 2 \int_{B(x, t)} w(y) \, \frac{t}{\gamma(y)} \, dy = \frac{1}{2\pi} \int_{B(x, t)} \frac{w(y)}{\sqrt{t^2 - |y - x|^2}} \, dy . $$ {#eq:pwv-disc-mean}
With $w = g$ and $w = h$ in @eq:pwv-kirchhoff this is @eq:pwv-poisson. For the other form apply the same steps to @eq:pwv-kirchhoff-surface. On the sphere the function $\nabla \bar g(y) \cdot (y - x)$ does not contain $y_3$, since $\partial \bar g / \partial y_3 = 0$.
:::

::: figure fig:pwv-descent {fig=n9-pwv-descent width=0.75}
The disc $B(x, t)$ in the plane and the upper half of the sphere above it. The small patch of the sphere above $dy$ has the area $\frac{t}{\gamma} \, dy$, where $\gamma = \sqrt{t^2 - |y - x|^2}$ is its height. The weight is large near the edge of the disc.
:::

## Huygens' principle

The two formulas differ in one point. In $\mathbb{R}^3$ the integral is over a sphere, and in $\mathbb{R}^2$ it is over the whole disc. **Huygens' principle** is the statement that $u(x, t)$ depends only on the values of $g$, $\nabla g$ and $h$ at the points at distance exactly $ct$ from $x$.

::: proposition prop:pwv-huygens (Huygens' principle and finite speed) {lean="none: needs Kirchhoff's and Poisson's formulas for the wave equation, which Mathlib does not have"}
Let $c = 1$, and let $u$ be the solution of class $C^2$ for the data $g$ of class $C^3$ and $h$ of class $C^2$.

1. In $\mathbb{R}^3$ let $t > 0$. If $g$ and $h$ are $0$ in an open set that contains the sphere $\partial B(x, t)$, then $u(x, t) = 0$. In particular, if $g$ and $h$ are $0$ outside $B(0, a)$, then $u(x, t) = 0$ for $t \ge |x| + a$ and for $0 \le t \le |x| - a$.
2. In $\mathbb{R}^2$ let $g = 0$, and let $h \ge 0$ be $0$ outside $B(0, a)$ but not everywhere. Let $I = \int_{\mathbb{R}^2} h \, dy$. Then for all $x$ and all $t > |x| + a$
$$ 0 < \frac{I}{2\pi t} \le u(x, t) \le \frac{I}{2\pi \sqrt{t^2 - (|x| + a)^2}} . $$ {#eq:pwv-tail}
So Huygens' principle holds in $\mathbb{R}^3$ and fails in $\mathbb{R}^2$.
3. In both dimensions let $t > 0$. If $g$ and $h$ are $0$ in $B(x, t)$, then $u(x, t) = 0$. So no signal is faster than $1$.
:::

::: proof
*Part 1.* On the sphere $g$, $\nabla g$ and $h$ are $0$, and @eq:pwv-kirchhoff-surface gives $u(x, t) = 0$. For the second claim let $y \in \partial B(x, t)$. If $t > |x| + a$, then $|y| \ge t - |x| > a$. If $0 < t < |x| - a$, then $|y| \ge |x| - t > a$. In both cases the sphere lies in the open set $|y| > a$. The equality signs follow since $u$ is continuous.

*Part 2.* For $t > |x| + a$ the disc $B(x, t)$ contains $B(0, a)$. For $|y| < a$ we have $0 \le |y - x| \le |x| + a$, so the weight $\frac{1}{\sqrt{t^2 - |y - x|^2}}$ lies between $\frac1t$ and $\frac{1}{\sqrt{t^2 - (|x| + a)^2}}$. Multiply by $h \ge 0$ and integrate. We have $I > 0$, since $h$ is continuous, $\ge 0$ and not $0$. The circle $\partial B(x, t)$ meets no point with $h \ne 0$, but $u(x, t) \ne 0$.

*Part 3.* By continuity $g$, $\nabla g$ and $h$ are $0$ on the closed ball. So the integrals in @eq:pwv-kirchhoff-surface and @eq:pwv-poisson-disc are $0$.
:::

::: example ex:pwv-flat-sound (The same sound in the plane)
Let $g = 0$, and let $h = 1$ on the unit disc and $h = 0$ elsewhere. As in @ex:pwv-sound, @eq:pwv-poisson is the limit of solutions for smooth $h_k$. At the distance $5$ nothing is heard up to the time $4$. Then
$$ u(x, t) = \frac{1}{2\pi} \int_{B(0, 1) \cap B(x, t)} \frac{dy}{\sqrt{t^2 - |y - x|^2}} , \qquad |x| = 5 . $$
Numerical integration gives $u = 0.1736$ at $t = 5$, $0.1828$ at $t = 6$, $0.0580$ at $t = 10$ and $0.0258$ at $t = 20$. The integral $I$ is $\pi$, so for large $t$ the value is about $\frac{1}{2t}$. It never becomes $0$ again. @fig:pwv-sound compares the two sounds.
:::

::: figure fig:pwv-sound {fig=n9-pwv-sound width=0.85}
The solutions at the distance $5$ from the center for $g = 0$ and $h = 1$ on the unit ball of $\mathbb{R}^3$ (@ex:pwv-sound) and on the unit disc of $\mathbb{R}^2$ (@ex:pwv-flat-sound). In $\mathbb{R}^3$ the solution is $0$ for $t \le 4$ and for $t \ge 6$.
:::

There is a picture behind the tail. The disc in $\mathbb{R}^2$ corresponds to an infinite cylinder in $\mathbb{R}^3$. Sound from its far parts comes later, and there is always a part from which the sound arrives now.

On the line, d'Alembert's formula has the integral of $h$ over the whole interval. So the principle fails for $n = 1$ too, but it holds for solutions with $h = 0$. For odd $n \ge 3$ it holds, and for even $n$ it fails [@evans2010, Section 2.4.1]. @exr:pwv-five treats $n = 5$. For the speed $c$ replace $t$ by $ct$ and $h$ by $\frac hc$ in all formulas, as in @eq:pwv-scale.

::: check chk:pwv-poisson
1. Use @eq:pwv-poisson for $g = 0$, $h = 1$, and check that $u = t$.
2. The data in $\mathbb{R}^3$ are $0$ outside the ball $B(0, 2)$. During which times can $u(x, t) \ne 0$ at a point with $|x| = 7$?
3. A large flat membrane is hit once near its center. Its speed is $h \ge 0$ there. Does the center come to rest after some time? What does @prop:pwv-huygens say?
:::
