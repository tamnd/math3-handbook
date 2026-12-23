---
title: Envelopes
---

For a linear equation we add known solutions to build new ones. For a nonlinear equation sums are of no use, but there is another way. The equation @eq:phj-general contains only the value and the slope of $u$ at a point. Take a family of solutions. A function that has at each point the same value and the same slope as some member of the family is a solution too.

::: proposition prop:phj-envelope (An envelope of solutions is a solution) {lean="none: needs the chain rule with the condition on the derivative in the parameter, a computation not done here"}
Let $N \subseteq \mathbb{R}^n$ and $A \subseteq \mathbb{R}^m$ be open, and let $u(x; a)$ be of class $C^1$ on $N \times A$. For each $a \in A$ let $u(\cdot; a)$ solve $F(\nabla u, u, x) = 0$ on $N$. Let $\phi \colon N \to A$ be of class $C^1$ with
$$ \frac{\partial u}{\partial a_k}(x; \phi(x)) = 0 \qquad (x \in N, \; 1 \le k \le m) . $$ {#eq:phj-envelope}
Then $v(x) = u(x; \phi(x))$ is a $C^1$ solution of the same equation. At each point $x$, $v$ has the same value and the same gradient as $u(\cdot; a)$ with $a = \phi(x)$.
:::

::: proof
By the chain rule $v_{x_i}(x) = u_{x_i}(x; \phi(x)) + \sum_k u_{a_k}(x; \phi(x)) \, (\phi_k)_{x_i}(x)$, and the sum is $0$. So $\nabla v(x) = \nabla u(x; a)$ with $a = \phi(x)$, and $F(\nabla v, v, x) = F(\nabla u(x; a), u(x; a), x) = 0$.
:::

The function $v$ is an **envelope of solutions**. If $u(\cdot; \cdot)$ is of class $C^2$ and the matrix of the second derivatives in $a$ is invertible at one point where @eq:phj-envelope holds, then the implicit function theorem gives $\phi$ near that point.

Where a smooth family has a maximum or a minimum over $a$ at a point inside $A$, its derivative in $a$ is $0$. For example, the plane fronts $x_1 \cos \theta + x_2 \sin \theta$ solve $|\nabla u| = 1$, and so does their maximum $|x|$ over $\theta$ for $x \ne 0$. So a minimum over a family of solutions tends to be a solution. The formula of @sec:phj-hopf-lax is such a minimum.

## Clairaut's equation

The equation
$$ u = xu' + f(u') $$ {#eq:phj-clairaut}
for a function of one variable, with $f$ of class $C^1$, is Clairaut's equation. For each number $a$ the line $u = ax + f(a)$ is a solution, as we see at once by putting $u' = a$. The condition @eq:phj-envelope is $x + f'(a) = 0$.

::: example ex:phj-clairaut (Tangents of a parabola)
Let $f(a) = -\frac{a^2}{4}$. The lines are $u = ax - \frac{a^2}{4}$, and the condition gives $a = 2x$. The envelope is $u = 2x^2 - x^2 = x^2$. The lines are the tangents of this parabola, as @fig:phj-envelope shows. The equation $u = xu' - \frac14 u'^2$ is $(u' - 2x)^2 = 4(x^2 - u)$. So near a point below the parabola there are exactly two solutions through it, the two tangents. Above the parabola there is no solution.
:::

::: figure fig:phj-envelope {fig=n9-phj-envelope width=0.7}
The lines $u = ax - \frac{a^2}{4}$ for $a = -3, -\frac52, \dots, 3$, all solutions of $u = xu' - \frac14 u'^2$, and their envelope $u = x^2$. Each line has the same value and the same slope as the envelope at the point $x = \frac a2$.
:::

A solution may also follow the parabola for a while and then leave it along a tangent. This function is of class $C^1$, and it satisfies the equation everywhere. So the value at a point of the parabola does not determine a $C^1$ solution. We cannot solve @eq:phj-clairaut for $u'$ there, because $F_p = x + f'(p)$ is $0$ exactly on the envelope.

There are no other $C^2$ solutions than lines and envelopes. The derivative of @eq:phj-clairaut is $(x + f'(u'))u'' = 0$. Where the first factor is not $0$, $u'$ is constant and $u$ is a line.

In more variables the family $u(x; a) = a \cdot x + f(a)$ of planes solves $u = x \cdot \nabla u + f(\nabla u)$, and envelopes of it give curved solutions (@exr:phj-clairaut-plane).

::: check chk:phj-envelopes
1. Find the envelope of the lines $u = ax + \frac1a$, $a > 0$, for $x > 0$. Which equation does it solve?
2. The functions $u(x, t; a) = ax - \frac{a^2}{2}t$ solve $u_t + \frac12 (u_x)^2 = 0$. Find their envelope for $t > 0$.
:::
