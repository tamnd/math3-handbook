---
title: Exercises
---

::: exercise exr:lag-practice {level=1}
Use the method of @sec:lag-theorem to find the largest and the smallest value, and the points where they are taken.

1. $f(x, y) = x^2 y$ on the circle $x^2 + y^2 = 3$.
2. $f(x, y, z) = x - 2y + 2z$ on the sphere $x^2 + y^2 + z^2 = 9$.
3. $f(x, y) = x^2 + y^2$ on the curve $x^4 + y^4 = 1$. Compare with @ex:lag-quartic.
:::

::: exercise exr:lag-ellipse-distance {level=1}
The curve $x^2 + xy + y^2 = 3$ is an ellipse. Find its points nearest to the origin and farthest from it, and the two distances.
:::

::: exercise exr:lag-can {level=1}
A closed can is a cylinder of radius $r$ and height $h$, with a top and a bottom. Its volume is a fixed number $V$. Show that the area of its surface is smallest when $h = 2r$, that is, when the height equals the diameter. First show that a smallest area exists.
:::

::: exercise exr:lag-two-constraints-practice {level=1}
Find the extreme values of $f(x, y, z) = x + 2y$ on the curve where the plane $x + y + z = 1$ meets the cylinder $y^2 + z^2 = 4$.
:::

::: exercise exr:lag-weighted-am-gm {level=2}
Let $w_1, \dots, w_n$ be positive numbers with $w_1 + \dots + w_n = 1$. Prove that for all positive $x_1, \dots, x_n$,
$$ x_1^{w_1} x_2^{w_2} \cdots x_n^{w_n} \le w_1 x_1 + w_2 x_2 + \dots + w_n x_n , $$
with equality only when all $x_i$ are equal. Follow the proof of @prop:lag-am-gm. The case $w_i = 1/n$ is that proposition.
:::

::: exercise exr:lag-plane-distance {level=2}
Let $\mathbf{a} \ne \mathbf{0}$ in $\mathbb{R}^n$, let $b$ be a number, and let $\mathbf{p}$ be a point. Use a multiplier to find the point of the hyperplane $\mathbf{a} \cdot \mathbf{x} = b$ closest to $\mathbf{p}$, and show that the distance is $|\mathbf{a} \cdot \mathbf{p} - b| / \lVert \mathbf{a} \rVert$. Compare with @prop:rn-distance-hyperplane.
:::

::: exercise exr:lag-snell {level=2}
Light goes from the point $A = (0, a)$ above the line $y = 0$ to the point $B = (d, -b)$ below it, with $a, b, d > 0$. Its speed is $v_1$ above the line and $v_2$ below it, and it takes the path of least time, straight on each side. Let $\theta_1$ and $\theta_2$ be the angles of the two straight pieces with the vertical.

1. Write the time $T$ as a function of $\theta_1$ and $\theta_2$, and write the condition that the path ends at $B$ as a constraint on $\theta_1$ and $\theta_2$.
2. Show by a multiplier that at the least time $\sin\theta_1 / v_1 = \sin\theta_2 / v_2$. This is the law of refraction of Snell.
:::

::: exercise exr:lag-entropy {level=2}
For $p_1, \dots, p_n > 0$ with $p_1 + \dots + p_n = 1$, the entropy is $H(\mathbf{p}) = -\sum_{i} p_i \ln p_i$.

1. Show that the only point where $\nabla H = \lambda \nabla g$, for $g = p_1 + \dots + p_n$, is $p_1 = \dots = p_n = 1/n$, and find $H$ there.
2. Extend $H$ to the closed set where all $p_i \ge 0$ by $0 \ln 0 = 0$, and show that it is continuous there. Prove by induction on $n$ that its largest value is $\ln n$. For the step, show that the largest value is not taken at a point with some $p_i = 0$.
:::

::: exercise exr:lag-multiplier-rate {level=2}
For each problem, find the largest value $M(c)$ as a function of $c > 0$, find the multiplier $\lambda(c)$ at the maximum point, and check @prop:lag-multiplier-rate, that is, $M'(c) = \lambda(c)$.

1. $f(x, y) = x + y$ on the circle $x^2 + y^2 = c$.
2. $f(x, y) = xy$ on the line $x + y = c$, with $x, y > 0$.
:::

::: exercise exr:lag-disc-practice {level=2}
Find the largest and the smallest value of $f(x, y) = x^2 - y^2 + y$ on the closed unit disc. Give the multiplier at each edge point that solves the equations, and check the signs against @prop:lag-boundary-sign. What kind of point is the critical point inside?
:::

::: exercise exr:lag-second-eigenvalue {level=3}
Let $A$ be a real symmetric $n \times n$ matrix and $Q(\mathbf{x}) = \mathbf{x} \cdot A\mathbf{x}$. Let $\mathbf{v}_1$ be a unit vector where $Q$ takes its largest value $\lambda_1$ on the unit sphere, as in @prop:rayleigh-quotient-extremum.

1. Show that $Q$ has a largest value $\lambda_2$ on the set $\{\lVert \mathbf{x} \rVert = 1, \ \mathbf{x} \cdot \mathbf{v}_1 = 0\}$, and that the two constraints have independent gradients there.
2. Let $\mathbf{u}$ be a point where $\lambda_2$ is taken. Show that $A\mathbf{u} = \lambda_2 \mathbf{u}$. Use $\mathbf{v}_1 \cdot A\mathbf{u} = A\mathbf{v}_1 \cdot \mathbf{u}$.
3. Find $\lambda_1$, $\mathbf{v}_1$, $\lambda_2$ and $\mathbf{u}$ for
$$ A = \begin{pmatrix} 4 & 1 & 0 \\ 1 & 4 & 0 \\ 0 & 0 & 2 \end{pmatrix} . $$
:::

::: exercise exr:lag-degenerate {level=3}
Let $f(x, y) = x^2 + y^2$ and $g(x, y) = (x - 1)^3 - y^2$.

1. Show that the smallest value of $f$ on the curve $g = 0$ is 1, at the point $(1, 0)$.
2. Show that the system $\nabla f = \lambda \nabla g$, $g = 0$ has no solution at all.
3. Show that at $(1, 0)$ there are numbers $\mu$ and $\lambda$, not both 0, with $\mu \nabla f = \lambda \nabla g$. Prove that this weaker rule holds at each local extremum of $f$ on $\{g = c\}$, for $C^1$ functions $f$ and $g$ on an open set of $\mathbb{R}^n$, whether $\nabla g$ is zero there or not.
:::

::: exercise exr:lag-lean {level=3 lean=true}
Mathlib states the rule of Lagrange in the weak form of @exr:lag-degenerate. For one constraint it is `IsLocalExtrOn.exists_multipliers_of_hasStrictFDerivAt_1d`. Suppose that `f` has a local extremum at `a` on the set `{x | g x = g a}`, and that `f` and `g` have the derivatives `f'` and `g'` at `a`. Then there are numbers `μ` and `ν`, not both 0, with `μ • g' + ν • f' = 0`. Here `f'` and `g'` are linear maps from the space `E` to `ℝ`, not gradients, and `HasStrictFDerivAt` is a strong form of differentiability that each $C^1$ function has. Prove in Lean the form of @thm:lagrange-one-constraint: if moreover `g' ≠ 0`, then `f' = c • g'` for some real number `c`.
:::

::: lean exr:lag-lean
:::

::: exercise exr:lag-second-order {level=3}
Let $f$ and $g$ be of class $C^2$ on an open set of $\mathbb{R}^n$, let $\mathbf{a}$ be a point with $g(\mathbf{a}) = c$ and $\nabla f(\mathbf{a}) = \lambda \nabla g(\mathbf{a})$, and let $L = f - \lambda (g - c)$.

1. Let $\boldsymbol{\gamma}$ be a $C^2$ curve with values in $\{g = c\}$, with $\boldsymbol{\gamma}(0) = \mathbf{a}$ and $\boldsymbol{\gamma}'(0) = \mathbf{v}$. Show that
$$ \frac{d^2}{dt^2} f(\boldsymbol{\gamma}(t)) \Big|_{t=0} = \mathbf{v} \cdot H_L(\mathbf{a}) \, \mathbf{v} , $$
where $H_L$ is the Hessian (@def:hessian) of $L$ as a function of $\mathbf{x}$, with $\lambda$ fixed. Differentiate $g(\boldsymbol{\gamma}(t)) = c$ twice too.
2. Conclude that if $\mathbf{v} \cdot H_L(\mathbf{a}) \mathbf{v} < 0$, then $f(\boldsymbol{\gamma}(t))$ has a strict local maximum at $t = 0$.
3. Check part 1 for $f = xy$ and $g = x^2 + y^2 = 2$ at $(1, 1)$, with $\boldsymbol{\gamma}(t) = \big(\sqrt2 \cos(\pi/4 + t), \sqrt2 \sin(\pi/4 + t)\big)$.
:::

::: exercise exr:lag-isoperimetric-polygon {level=4 source=heath1921}
Zenodorus, a Greek geometer of the second century BC, proved that among the polygons with $n$ sides and a given perimeter, the regular one has the largest area. His work is lost, but Theon of Alexandria and Pappus kept its content. This exercise proves two cases with multipliers. Let $n \ge 3$.

1. A polygon inscribed in the unit circle that contains the centre has central angles $\theta_1, \dots, \theta_n$ in $[0, \pi]$ with $\theta_1 + \dots + \theta_n = 2\pi$, and its area is $A = \tfrac12 \sum_i \sin\theta_i$. Show that $A$ has a largest value on this set of angles, that it is not taken at a point with some $\theta_i = 0$ or $\theta_i = \pi$, and that all $\theta_i$ are equal there. So the regular $n$-gon has the largest area, $\tfrac{n}{2} \sin(2\pi/n)$.
2. A polygon with an inscribed circle of radius $r$ has the area $A = r^2 \sum_i \tan\alpha_i$ and the perimeter $p = 2r \sum_i \tan\alpha_i$. Here $\alpha_i$ is half the angle at the centre that the $i$-th side subtends, so $0 < \alpha_i < \pi/2$ and $\alpha_1 + \dots + \alpha_n = \pi$. Show that $A = p^2 / (4 \sum_i \tan\alpha_i)$.
3. Show that $F(\boldsymbol{\alpha}) = \sum_i \tan\alpha_i$ has a smallest value on this set, at a point with all $\alpha_i > 0$, and that all $\alpha_i$ are then equal. Conclude that $A \le p^2 / (4n \tan(\pi/n))$, with equality only for the regular $n$-gon.
4. Show that $n \tan(\pi/n) > \pi$, so each such polygon has a smaller area than the circle with the same perimeter, and that the bound tends to the area $p^2/(4\pi)$ of that circle as $n \to \infty$.
:::
