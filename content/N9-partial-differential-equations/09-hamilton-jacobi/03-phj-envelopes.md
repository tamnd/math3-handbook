---
title: Envelopes
---

Sometimes a family of solutions is known, and none of them fits the data. For a linear equation we would add them. For a nonlinear equation sums are of no use, but there is another way to combine solutions. The equation @eq:phj-general contains only the value and the slope of $u$ at a point. So a function that has at each point the same value and the same slope as some member of the family is a solution too.

::: proposition prop:phj-envelope (An envelope of solutions is a solution)
Let $N \subseteq \mathbb{R}^n$ and $A \subseteq \mathbb{R}^m$ be open, and let $u(x; a)$ be of class $C^1$ on $N \times A$. For each $a \in A$ let $u(\cdot; a)$ solve $F(\nabla u, u, x) = 0$ on $N$. Let $\phi \colon N \to A$ be of class $C^1$ with
$$ \frac{\partial u}{\partial a_k}(x; \phi(x)) = 0 \qquad (x \in N, \; 1 \le k \le m) . $$ {#eq:phj-envelope}
Then $v(x) = u(x; \phi(x))$ is a $C^1$ solution of the same equation. At each point $x$, $v$ has the same value and the same gradient as $u(\cdot; a)$ with $a = \phi(x)$.
:::

::: proof
By the chain rule $v_{x_i}(x) = u_{x_i}(x; \phi(x)) + \sum_k u_{a_k}(x; \phi(x)) \, (\phi_k)_{x_i}(x)$, and the sum is $0$. So $\nabla v(x) = \nabla u(x; a)$ with $a = \phi(x)$, and $F(\nabla v, v, x) = F(\nabla u(x; a), u(x; a), x) = 0$.
:::

The function $v$ is an **envelope of solutions**. If $u(\cdot; \cdot)$ is of class $C^2$ and the matrix of the second derivatives in $a$ is invertible at one point where @eq:phj-envelope holds, then the implicit function theorem gives $\phi$ near that point.

::: example ex:phj-planes (Circles from planes)
The functions $u(x; \theta) = x_1 \cos \theta + x_2 \sin \theta$ solve $|\nabla u| = 1$ in the plane. Their fronts are straight lines. The condition @eq:phj-envelope is $-x_1 \sin \theta + x_2 \cos \theta = 0$, so $(\cos \theta, \sin \theta) = \pm \frac{x}{|x|}$. The two envelopes are $v(x) = \pm |x|$ on the plane without the origin, and their fronts are circles.
:::

In this example $|x|$ is the maximum of the family over $\theta$. This is typical. Where a smooth family has a maximum or a minimum over the parameter $a$ at a point inside $A$, its derivative in $a$ is $0$. So a minimum over a family of solutions tends to be a solution. The formula of @sec:phj-hopf-lax is such a minimum.

## Clairaut's equation

The equation
$$ u = xu' + f(u') $$ {#eq:phj-clairaut}
for a function of one variable is Clairaut's equation. For each number $a$ the line $u = ax + f(a)$ is a solution, as we see at once by putting $u' = a$. The condition @eq:phj-envelope is $x + f'(a) = 0$.

::: example ex:phj-clairaut (Tangents of a parabola)
Let $f(a) = -\frac{a^2}{4}$. The lines are $u = ax - \frac{a^2}{4}$, and the condition gives $a = 2x$. The envelope is $u = 2x^2 - x^2 = x^2$. The lines are the tangents of this parabola, as @fig:phj-envelope shows. The equation $u = xu' - \frac14 u'^2$ is $(u' - 2x)^2 = 4(x^2 - u)$. So through a point below the parabola there are two solutions, the two tangents. Above the parabola there is no solution.
:::

::: figure fig:phj-envelope {fig=n9-phj-envelope width=0.7}
The lines $u = ax - \frac{a^2}{4}$ for $a = -3, -\frac52, \dots, 3$, all solutions of $u = xu' - \frac14 u'^2$, and their envelope $u = x^2$. Each line has the same value and the same slope as the envelope at the point $x = \frac a2$.
:::

At a point of the parabola two solutions meet with the same value and the same slope: the line and the envelope. A solution may also follow the parabola for a while and then leave it along a tangent. This function is of class $C^1$, and it satisfies the equation everywhere. So the initial value problem has infinitely many $C^1$ solutions there. This does not contradict the theory. Solving @eq:phj-clairaut for $u'$ near a solution needs $F_p = x + f'(p) \ne 0$ by the implicit function theorem, and $x + f'(a) = 0$ is exactly the condition for the envelope. In the language of @thm:phj-local, the points of the envelope are characteristic.

::: proposition prop:phj-clairaut (All solutions of Clairaut's equation)
Let $f \in C^2(\mathbb{R})$, and let $u$ be a $C^2$ solution of @eq:phj-clairaut on an interval $I$. Then at each point of $I$ we have $u'' = 0$ or $x + f'(u') = 0$. On each interval where $x + f'(u') \ne 0$, $u$ is one of the lines.
:::

::: proof
Differentiate @eq:phj-clairaut: $u' = u' + xu'' + f'(u')u''$, so $(x + f'(u'))u'' = 0$. Where the first factor is not $0$, $u' = a$ is constant on the interval, and the equation gives $u = ax + f(a)$.
:::

In more variables the family $u(x; a) = a \cdot x + f(a)$ of planes solves $u = x \cdot \nabla u + f(\nabla u)$, and envelopes of it give curved solutions (@exr:phj-clairaut-plane).

::: check chk:phj-envelopes
1. Find the envelope of the lines $u = ax + \frac1a$, $a > 0$, for $x > 0$. Which equation does it solve?
2. The functions $u(x, t; a) = ax - \frac{a^2}{2}t$ solve $u_t + \frac12 (u_x)^2 = 0$. Find their envelope for $t > 0$.
:::
