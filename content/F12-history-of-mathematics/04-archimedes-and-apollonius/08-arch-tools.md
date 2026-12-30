---
title: Conics as tools
---

Chapter 3 met the first use of conics. Menaechmus doubled the cube with two of them: the parabolas $x^2 = y$ and $y^2 = 2x$ meet where $x^3 = 2$ (@prop:eucl-menaechmus). A problem is solved by the point where two curves meet. @sec:eucl-problems listed the three problems that ruler and compass did not solve.

## Plane, solid and linear

Pappus sorted problems by the curves that they need. Heath reports [@heath1921v1, p. 218]: "The ancients, says Pappus, divided them into three classes, which they called plane, solid, and linear respectively." Plane problems need only straight lines and circles. Solid problems need conic sections. Linear problems need other curves, such as spirals, quadratrices, cochloids and cissoids. So the spiral of @sec:arch-spiral solves the trisection as a linear problem.

The trisection is also a solid problem. Let $c = \cos\theta$ and $k = \cos 3\theta$. Then
$$ 4c^3 - 3c = k. $$ {#eq:arch-trisection-cubic}
Substitute $y = x^2$ in $x(4y - 3) = k$. This gives $4x^3 - 3x = k$. So the parabola $y = x^2$ and the hyperbola $x(4y - 3) = k$, with the asymptotes $x = 0$ and $y = \frac34$, meet at the points with $x = \cos\theta$, $\cos(\theta + 120^\circ)$ and $\cos(\theta + 240^\circ)$. A given angle $3\theta$ gives $k$ by ruler and compass, and the meeting point gives $\cos\theta$. For $3\theta = 60^\circ$ the cubic is $4c^3 - 3c = \frac12$, and A5 shows that its root $\cos 20^\circ$ is not constructible (@thm:rcc-trisection).

So the doubling of the cube and the trisection are solid. The squaring of the circle is neither plane nor solid. Points where two conics meet have algebraic coordinates, and $\pi$ is not algebraic, by the theorem of Lindemann in A5. A later chapter of this volume, Chapter 6, follows the same method into Arabic: Khayyam solves cubic equations by two conics that meet.

## What the restatement loses

Pappus sorts problems by the curves that solve them. The restatement sorts them by the degree of an equation: a problem of degree 2 is plane, and one of degree 3 or 4 is solid. That link needs algebra with letters for unknown lines, which came many centuries after Pappus. It also needs proofs that a problem has no solution of a lower class, and no Greek text of this chapter gives one.

::: check chk:arch-tools

1. Check that $\theta = 20^\circ$ satisfies @eq:arch-trisection-cubic with $k = \frac12$, to four decimals.
2. Where do $y = x^2$ and $x(4y - 3) = 0$ meet? Which angle $3\theta$ does $k = 0$ give?
3. Is the doubling of the cube plane, solid or linear?
:::
