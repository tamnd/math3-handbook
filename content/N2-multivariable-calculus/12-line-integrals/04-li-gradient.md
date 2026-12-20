---
title: The gradient theorem
---

The fundamental theorem of calculus says that $\int_a^b g'(t) \, dt = g(b) - g(a)$. To integrate a derivative we need only the values at the two ends. The same is true for line integrals: if the field is a gradient, the line integral depends only on the start and the end of the curve. This is the **gradient theorem**, also called the fundamental theorem for line integrals.

::: theorem thm:gradient-theorem (Gradient theorem)
Let $U \subseteq \mathbb{R}^n$ be open, let $f \colon U \to \mathbb{R}$ be of class $C^1$, and let $\boldsymbol{\gamma} \colon [a, b] \to U$ be a piecewise smooth curve. Then
$$ \int_{\boldsymbol{\gamma}} \nabla f \cdot d\mathbf{r} = f(\boldsymbol{\gamma}(b)) - f(\boldsymbol{\gamma}(a)) . $$ {#eq:li-gradient-theorem}
In particular the line integral of $\nabla f$ along each closed piecewise smooth curve in $U$ is 0.
:::

::: proof
First let $\boldsymbol{\gamma}$ be of class $C^1$ on $[a, b]$. Let $g(t) = f(\boldsymbol{\gamma}(t))$. By the chain rule (@thm:chain-rule-rn), $g$ is differentiable and
$$ g'(t) = \nabla f(\boldsymbol{\gamma}(t)) \cdot \boldsymbol{\gamma}'(t) . $$
The right side is continuous in $t$, since $\nabla f$, $\boldsymbol{\gamma}$ and $\boldsymbol{\gamma}'$ are continuous. So $g$ is of class $C^1$, and by the second fundamental theorem (@thm:ftc-second)
$$ \int_{\boldsymbol{\gamma}} \nabla f \cdot d\mathbf{r} = \int_a^b g'(t) \, dt = g(b) - g(a) = f(\boldsymbol{\gamma}(b)) - f(\boldsymbol{\gamma}(a)) . $$
At the ends of the interval the derivative of $\boldsymbol{\gamma}$ is one-sided, and so is the derivative of $g$. This does not change the argument.

Now let $\boldsymbol{\gamma}$ be piecewise smooth with the partition $t_0 < t_1 < \dots < t_k$. Apply the first case to each piece and add:
$$ \int_{\boldsymbol{\gamma}} \nabla f \cdot d\mathbf{r} = \sum_{i=1}^k \big( f(\boldsymbol{\gamma}(t_i)) - f(\boldsymbol{\gamma}(t_{i-1})) \big) = f(\boldsymbol{\gamma}(t_k)) - f(\boldsymbol{\gamma}(t_0)) . $$
The sum telescopes: each inner value is added once and taken away once. If $\boldsymbol{\gamma}$ is closed, the two ends are equal, and the result is 0.
:::

::: lean thm:gradient-theorem
:::

@fig:li-gradient-contours shows the theorem at work. The gradient is orthogonal to the level curves of $f$ and points to higher values. A curve gains $\nabla f \cdot \boldsymbol{\gamma}' \, dt$ in each short time, which is the change of $f$ along that short piece. The total gain is the change of $f$ from the start to the end, and it does not depend on the path between them.

::: figure fig:li-gradient-contours {fig=n2-gradient-field-contours width=0.85}
The gradient field of $f(x, y) = \frac{x^2}{2} + y^2$ with the level curves of $f$. Two curves run from $A = (1, 0)$, where $f = 0.5$, to $B = (-1, \sqrt{1.5})$, where $f = 2$. The arrows of $\nabla f$ cross the level curves at right angles. Along each curve the line integral of $\nabla f$ is $f(B) - f(A) = 1.5$.
:::

::: example ex:li-gradient-check (Using a potential)
Let $\mathbf{F}(x, y) = (2xy, \, x^2 + 3y^2)$ and let $\boldsymbol{\gamma}(t) = (\cos t, \, t^2)$ for $0 \le t \le \pi$. A direct computation needs the integral of $-2t^2 \cos t \sin t + 2t(\cos^2 t + 3t^4)$, which is long. But $\mathbf{F} = \nabla f$ for $f(x, y) = x^2 y + y^3$, since $\partial f / \partial x = 2xy$ and $\partial f / \partial y = x^2 + 3y^2$. The curve starts at $(1, 0)$ and ends at $(-1, \pi^2)$, so
$$ \int_{\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r} = f(-1, \pi^2) - f(1, 0) = \pi^2 + \pi^6 \approx 971.2 . $$
:::

To find $f$ in such an example, integrate the first component in $x$: $\int 2xy \, dx = x^2 y + h(y)$, where $h$ is a function of $y$ only. Then differentiate in $y$ and compare with the second component: $x^2 + h'(y) = x^2 + 3y^2$, so $h(y) = y^3$ plus a constant. @sec:li-conservative explains when this method works.

## Work of a central force

A force field $\mathbf{F}$ on $\mathbb{R}^3 \setminus \{\mathbf{0}\}$ is a central field if $\mathbf{F}(\mathbf{x}) = g(\lVert \mathbf{x} \rVert) \, \mathbf{x} / \lVert \mathbf{x} \rVert$ for a continuous function $g$ on $(0, \infty)$. It points along the line through the origin, and its strength depends only on the distance $r = \lVert \mathbf{x} \rVert$. The gravity field of @ex:li-gravity is a central field with $g(r) = -GMm/r^2$.

::: proposition prop:li-central (Central fields have a potential)
Let $g$ be continuous on $(0, \infty)$, let $h$ be an antiderivative of $g$, and let $\mathbf{F}(\mathbf{x}) = g(\lVert \mathbf{x} \rVert) \, \mathbf{x} / \lVert \mathbf{x} \rVert$ on $\mathbb{R}^n \setminus \{\mathbf{0}\}$. Then $\mathbf{F} = \nabla f$ with $f(\mathbf{x}) = h(\lVert \mathbf{x} \rVert)$. So the work of $\mathbf{F}$ along a piecewise smooth curve from $\mathbf{p}$ to $\mathbf{q}$ that does not pass through $\mathbf{0}$ is $h(\lVert \mathbf{q} \rVert) - h(\lVert \mathbf{p} \rVert)$.
:::

::: proof
The function $r(\mathbf{x}) = \lVert \mathbf{x} \rVert = \sqrt{x_1^2 + \dots + x_n^2}$ is of class $C^1$ on $\mathbb{R}^n \setminus \{\mathbf{0}\}$ with $\partial r / \partial x_i = x_i / r$, so $\nabla r = \mathbf{x} / \lVert \mathbf{x} \rVert$. By the chain rule $\nabla (h \circ r) = h'(r) \, \nabla r = g(\lVert \mathbf{x} \rVert) \, \mathbf{x} / \lVert \mathbf{x} \rVert = \mathbf{F}$. This gradient is continuous, so $f$ is of class $C^1$, and @thm:gradient-theorem gives the work.
:::

For gravity, $g(r) = -GMm/r^2$ and $h(r) = GMm/r$. A body of mass $m$ that moves from the distance $r_1$ to the distance $r_2$ from the centre of the Earth receives the work $GMm(1/r_2 - 1/r_1)$, along any path. If $r_2 < r_1$ the work is positive: the body falls and gains speed. The function $-h(r) = -GMm/r$ is the potential energy of physics. Physicists put a minus sign in front of the potential, so that the force points to lower potential energy.

::: remark rem:li-energy (Conservation of energy)
Let a particle of mass $m$ move along a curve $\boldsymbol{\gamma}$ of class $C^2$ under a force $\mathbf{F} = \nabla f$, so that Newton's law $m \boldsymbol{\gamma}'' = \nabla f(\boldsymbol{\gamma})$ holds. The work from time $a$ to time $b$ is
$$ \int_a^b m \boldsymbol{\gamma}''(t) \cdot \boldsymbol{\gamma}'(t) \, dt = \int_a^b \frac{d}{dt} \Big( \frac{m}{2} \lVert \boldsymbol{\gamma}'(t) \rVert^2 \Big) dt = \frac{m}{2} \lVert \boldsymbol{\gamma}'(b) \rVert^2 - \frac{m}{2} \lVert \boldsymbol{\gamma}'(a) \rVert^2 . $$
By @thm:gradient-theorem it is also $f(\boldsymbol{\gamma}(b)) - f(\boldsymbol{\gamma}(a))$. So the sum $\frac{m}{2} \lVert \boldsymbol{\gamma}' \rVert^2 - f(\boldsymbol{\gamma})$ of the kinetic energy and the potential energy has the same value at all times. This is why a field with a potential is called conservative.
:::

::: pitfall pit:li-gradient-ends
The gradient theorem needs a potential on an open set that contains the whole curve. The angle field of @sec:li-winding is the gradient of the polar angle $\theta$ on the plane without the negative $x$-axis. A curve that crosses this half line leaves the set where $\theta$ is a potential, and the formula $\theta(\text{end}) - \theta(\text{start})$ gives a wrong answer for it.
:::

::: check chk:li-gradient
1. Compute $\int_{\boldsymbol{\gamma}} y \, dx + x \, dy$ along any curve from $(1, 2)$ to $(3, 4)$.
2. Let $f(x, y, z) = xyz$. What is the work of $\nabla f$ around the circle $(\cos t, \sin t, 1)$, $0 \le t \le 2\pi$?
3. For which constant $c$ is $(x^2 + c y, \, x)$ a gradient field?
:::
