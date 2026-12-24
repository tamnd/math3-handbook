---
title: Which figure encloses the most?
---

Lay a closed rope of length $L$ on the floor. Which shape encloses the largest area $A$? The number $\frac{4 \pi A}{L^2}$ does not change if we scale the figure, and it is $1$ for a circle: $4\pi \cdot \pi r^2 = (2\pi r)^2$. So the question is whether another figure has a larger number.

::: example ex:isop-quotients (Four polygons)
A regular polygon with $k$ sides whose inscribed circle has the radius $\rho$ consists of $2k$ right triangles with the angle $\frac\pi k$ at the center. So $L = 2k \rho \tan \frac\pi k$ and $A = \frac12 \rho L$. The quotient is
$$ \frac{4\pi A}{L^2} = \frac{2 \pi \rho}{L} = \frac{\pi}{k \tan(\pi / k)} . $$ {#eq:isop-quotient}

| $k$ | $3$ | $4$ | $6$ | $12$ | circle |
| --- | --- | --- | --- | --- | --- |
| $4\pi A / L^2$ | $0.605$ | $0.785$ | $0.907$ | $0.977$ | $1$ |
| area for $L = 2\pi$ | $1.899$ | $2.467$ | $2.849$ | $3.069$ | $3.142$ |

Because $\tan x > x$ for $0 < x < \frac\pi2$, all these quotients are less than $1$. They tend to $1$ for $k \to \infty$.
:::

## The argument of Steiner

Jakob Steiner gave geometric proofs around 1838 [@steiner1838]. They have the following form. If a figure is not a disc, then we can change it to a figure of the same area with a shorter boundary. The change is a symmetrization, and Section 7.2 studies it. So no figure other than the disc can be the best one.

Is this a proof? Compare it with the following argument. If a whole number $k \ge 1$ is not $1$, then $k^2 > k$, so $k$ is not the largest whole number. Hence $1$ is the largest whole number. The first sentence is right, and the conclusion is false. What is missing is a proof that a largest number exists. In the same way Steiner's argument shows that a best figure must be a disc, if there is a best figure.

For convex figures in the plane the results of Chapter 6 close the gap. A convex figure whose boundary has the length $L$ has the diameter at most $\frac L2$, because its boundary goes from one of two points to the other one and back. So after translations all these figures lie in one disc. Take a sequence of them whose areas tend to the supremum $A_0$ of all areas. By part 3 of @thm:fper-compactness a subsequence converges to a set $E$ with $|E| = A_0$ and $P(E) \le L$.

In $\mathbb{R}^n$ and for sets that are not convex there is a new problem: parts of the sets can move to infinity, and then the limit loses volume. We take another way. Section 7.3 compares each set with the ball directly, so it needs no existence theorem. Symmetrization comes back when we ask which sets give equality.

## The inequality that we want

Let $E \subset \mathbb{R}^n$ have the volume of a ball of radius $r$, so $|E| = \omega_n r^n$. The claim is $P(E) \ge n \omega_n r^{n-1}$. Without the radius it says
$$ P(E) \ge n \omega_n^{1/n} \, |E|^{(n-1)/n} . $$ {#eq:isop-goal}
For $n = 2$ this is $P(E)^2 \ge 4\pi |E|$. By @cor:fper-isoperimetric we have the inequality with the smaller constant $2 \sqrt n$ in place of $n \omega_n^{1/n}$. For $n = 2$ the two constants are $2.828$ and $3.545$, and for $n = 3$ they are $3.464$ and $4.836$.

::: check chk:isop-opening
1. Two figures have the same shape and different sizes. How do their quotients $4 \pi A / L^2$ compare?
2. Which statement does Steiner's argument prove, and which one does it need in addition?
3. Why is the diameter of a set in $\mathbb{R}^3$ not bounded by its perimeter, even for convex sets?
:::
