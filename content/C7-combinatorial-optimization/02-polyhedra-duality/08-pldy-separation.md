---
title: Optimizing over many inequalities
---

Let $n = 20$, and look at the inequalities $x(S) \le 20 + 19 + \dots + (21 - |S|)$ for all nonempty sets $S$ of coordinates. There are $2^{20} - 1$ of them, more than a million. Is one of them violated at a given point $y$? We do not need to test all. Sort the coordinates of $y$. Among all sets with $k$ elements, the $k$ largest coordinates have the largest sum. So 20 tests are enough.

This section shows that such a short answer is enough for optimization.

## The separation problem

::: definition def:pldy-separation-problem (Separation problem)
Let $K \subseteq \mathbb{R}^n$ be a convex set. The **separation problem** for $K$ is: given a point $y \in \mathbb{R}^n$, say that $y \in K$, or find a row $c$ with $cx < cy$ for all $x \in K$. A *separation routine* for $K$ is an algorithm that solves this problem.
:::

::: lean def:pldy-separation-problem
:::

For a closed convex set such a row exists for each $y \notin K$ by @thm:cvxs-separation. For a polyhedron given by a family of inequalities, a violated member $ax \le \beta < ay$ is an answer. The routine is often a combinatorial algorithm. For example, take a point $x \ge 0$ and the constraints "$x(\delta(U)) \ge 1$ for each set $U$ that contains $s$ and not $t$". One computation of a smallest cut between $s$ and $t$, with the capacities $x$, separates them.

## One step

The **ellipsoid method** finds a point of $K$ with a routine and nothing else. It keeps an ellipsoid that contains $K$ and asks the routine about its center $z$. If $z \notin K$, then $K$ lies in the half $\{x : cx \le cz\}$ of the ellipsoid. A new and smaller ellipsoid contains this half.

Let $M$ be a symmetric [[positive-definite|positive definite]] matrix. The *ellipsoid* with the center $z$ and the matrix $M$ is
$$ E(z, M) = \{x \in \mathbb{R}^n : (x - z)^{\mathsf{T}} M^{-1} (x - z) \le 1\} . $$
We have $M = LL^{\mathsf{T}}$ with an invertible matrix $L$, and then $E(z, M) = \{z + Lu : |u| \le 1\}$. So an ellipsoid is the image of the unit ball under an affine map. The ball with the radius $R$ has $M = R^2 I$. @fig:pldy-ellipsoid shows one step.

::: figure fig:pldy-ellipsoid {fig=c7-pldy-ellipsoid width=0.95}
One step in the plane. Left: the unit disk, the half with $u_1 \ge 0$ (light), and the ellipse of the step (thick) with the center $(1/3, 0)$ and the half axes $2/3$ and $2/\sqrt{3}$. It passes through $(1, 0)$ and $(0, \pm 1)$. Right: the same picture after an affine map. In both pictures the dashed line goes through the old center. The triangle is the set $K$ that we look for.
:::

::: lemma lem:pldy-ellipsoid-step (One step of the ellipsoid method) {lean="none: not in Mathlib"}
Let $E = E(z, M)$ be an ellipsoid in $\mathbb{R}^n$ with $n \ge 2$, and let $c \ne 0$ be a row. Put
$$ z' = z - \frac{1}{n + 1} \cdot \frac{Mc^{\mathsf{T}}}{\sqrt{cMc^{\mathsf{T}}}}, \qquad M' = \frac{n^2}{n^2 - 1} \left( M - \frac{2}{n + 1} \cdot \frac{Mc^{\mathsf{T}} cM}{cMc^{\mathsf{T}}} \right) . $$
Then $E' = E(z', M')$ is an ellipsoid that contains $\{x \in E : cx \le cz\}$, and
$$ \frac{\operatorname{vol} E'}{\operatorname{vol} E} = \frac{n}{n + 1} \left( \frac{n^2}{n^2 - 1} \right)^{(n-1)/2} \le e^{-1/(2(n+1))} . $$
For $n = 1$ the half $\{x \in E : cx \le cz\}$ is an interval with half the length, and $1/2 \le e^{-1/4}$.
:::

::: proof
*To the unit ball.* Let $M = LL^{\mathsf{T}}$. For an orthogonal matrix $U$ also $M = (LU)(LU)^{\mathsf{T}}$. So we can turn $L$ such that the row $cL$ points in the direction of $-e_1$: $cL = -\sigma e_1^{\mathsf{T}}$ with $\sigma = |cL| = \sqrt{cMc^{\mathsf{T}}} > 0$. For $x = z + Lu$ we have $c(x - z) = cLu = -\sigma u_1$. So the half of $E$ is the image of $\{u : |u| \le 1, \ u_1 \ge 0\}$.

*The ellipsoid for the half ball.* Let $\alpha = n/(n+1)$ and $s = n/\sqrt{n^2 - 1}$. Take the ellipsoid with the center $e_1/(n+1)$, the half axis $\alpha$ in the direction $e_1$, and the half axes $s$ in the other directions. Let $|u| \le 1$ and $t = u_1 \ge 0$, so $0 \le t \le 1$ and $u_2^2 + \dots + u_n^2 \le 1 - t^2$. The point $u$ is in the new ellipsoid because
$$ \begin{aligned} \frac{(n+1)^2}{n^2} \left( t - \frac{1}{n+1} \right)^2 + \frac{n^2 - 1}{n^2} (1 - t^2) &= \frac{((n+1)t - 1)^2 + (n^2 - 1)(1 - t^2)}{n^2} \\ &= 1 - \frac{2(n+1)\, t(1 - t)}{n^2} \le 1 . \end{aligned} $$

*Back.* The image under $u \mapsto z + Lu$ has the center $z + Le_1/(n+1)$. From $L^{\mathsf{T}} c^{\mathsf{T}} = -\sigma e_1$ we get $Mc^{\mathsf{T}} = LL^{\mathsf{T}} c^{\mathsf{T}} = -\sigma L e_1$. So $Le_1 = -Mc^{\mathsf{T}}/\sigma$, and the center is $z'$. The matrix of the image is $L D L^{\mathsf{T}}$, where $D$ is diagonal with the entries $\alpha^2, s^2, \dots, s^2$. Since $\alpha^2/s^2 = (n-1)/(n+1) = 1 - 2/(n+1)$,
$$ LDL^{\mathsf{T}} = s^2 \left( LL^{\mathsf{T}} - \frac{2}{n+1} Le_1 (Le_1)^{\mathsf{T}} \right) = M' . $$

*The volume.* The map multiplies all volumes by $|\det L|$ (@thm:det-volume). So the quotient is the quotient for the ball, $\alpha s^{n-1}$. Use $1 + t \le e^t$ twice: $\alpha = 1 - \frac{1}{n+1} \le e^{-1/(n+1)}$, and $s^2 = 1 + \frac{1}{n^2 - 1} \le e^{1/(n^2-1)}$. So
$$ \alpha\, (s^2)^{(n-1)/2} \le e^{-1/(n+1)} \, e^{1/(2(n+1))} = e^{-1/(2(n+1))} . $$
For $n = 1$ the claim is $1/2 \le e^{-1/4} = 0.7788\dots$, which is true.
:::

The factor is close to 1 in high dimensions:

| $n$ | 1 | 2 | 3 | 10 | 100 |
| --- | --- | --- | --- | --- | --- |
| factor | 0.5000 | 0.7698 | 0.8438 | 0.9511 | 0.9950 |
| bound | 0.7788 | 0.8465 | 0.8825 | 0.9556 | 0.9951 |

It does not depend on $K$, on $c$ or on the shape of $E$.

## The method

::: algorithm alg:pldy-ellipsoid-method (Ellipsoid method) {lean="none: a program with real arithmetic"}
Input: a radius $R$, a limit $N$, and a routine that says $y \in K$ or gives a row $c \ne 0$ with $cx \le cy$ for all $x \in K$.
1. Put $z = 0$ and $M = R^2 I$.
2. Ask the routine about $z$. If $z \in K$, return $z$.
3. If $N$ steps were made, stop with the answer "no point found".
4. Replace $z$ and $M$ by $z'$ and $M'$ of @lem:pldy-ellipsoid-step, and go to 2. For $n = 1$, take the half interval.
:::

::: theorem thm:pldy-ellipsoid (Number of steps of the ellipsoid method) {lean="none: not in Mathlib"}
Let $K \subseteq \mathbb{R}^n$ be a convex set in the ball with the center 0 and the radius $R$, and let $K$ contain a ball with the radius $r > 0$. Then @alg:pldy-ellipsoid-method, with exact arithmetic with real numbers and without the limit $N$, returns a point of $K$ after at most $2n(n+1) \ln(R/r)$ steps.
:::

::: proof
At the start $K \subseteq E(0, R^2 I)$. If $K \subseteq E$ and the center $z$ is not in $K$, then the routine gives a row $c \ne 0$ with $cx \le cz$ on $K$. So $K$ is contained in the half of $E$, and by the lemma in $E'$. After $N$ steps the volume is at most $e^{-N/(2(n+1))}$ times the volume of the first ball. It is at least the volume of a ball with the radius $r$. Volumes of balls are proportional to the $n$-th power of the radius, so
$$ r^n \le e^{-N/(2(n+1))} R^n, \qquad \text{hence} \quad N \le 2n(n+1) \ln \frac{R}{r} . $$
So the method makes at most this number of steps. It stops only with a point of $K$.
:::

If we do not know that $K$ is nonempty, take $N = \lfloor 2n(n+1) \ln(R/r) \rfloor$ as the limit. The answer "no point found" then proves that $K$ contains no ball with the radius $r$. The number of steps depends on the dimension and on $\ln(R/r)$, and *not on the number of inequalities*. Each step needs one call of the routine and $O(n^2)$ operations.

::: example ex:pldy-ellipsoid-run (Four steps in the plane)
Look for a point of the triangle $x_1 \ge 2$, $x_2 \ge 1$, $2x_1 + x_2 \le 6$, starting from the disk with the radius $R = 5$. The routine returns the first violated row.

| step | center | area | violated row |
| --- | --- | --- | --- |
| 0 | $(0, 0)$ | 78.54 | $x_1 \ge 2$ |
| 1 | $(1.667, 0)$ | 60.46 | $x_1 \ge 2$ |
| 2 | $(2.778, 0)$ | 46.54 | $x_2 \ge 1$ |
| 3 | $(2.778, 2.222)$ | 35.83 | $2x_1 + x_2 \le 6$ |
| 4 | $(2.131, 1.252)$ | 27.58 | none |

The areas fall by the factor 0.7698 each time. The largest disk in the triangle has the radius 0.191, and the theorem allows $\lfloor 12 \ln(5/0.191) \rfloor = 39$ steps. The method needs four.
:::

## From a point to the optimum

To find the best point of $K$, go on when the center $z$ is in $K$. Note it, and cut with the objective function. The better points $x$ satisfy $cx \ge cz$, so use the row $-c$ for the next step. The volume continues to fall. After enough steps no part of $K$ with a value much larger than the best noted value is left. So we get the optimum up to a small error.

For rational data we want the exact optimum in polynomial time. This needs three additions. The square roots are rounded, and each ellipsoid is enlarged a little so that it still contains $K$. Polyhedra without interior points, as the perfect matchings of four towns, must be treated. And from a good approximation the exact optimum must be found by rounding to a fraction with a small denominator. The book of Grötschel, Lovász and Schrijver [@grotschellovaszschrijver1988, Chapters 3 and 6] does this work, and we state the result. The size of rational data is the number of bits, as in Section 1.2.

::: theorem thm:pldy-gls (Separation and optimization, stated) {lean="none: stated with its source"}
Take a class of rational polyhedra. For each $P \subseteq \mathbb{R}^n$ in the class let a number $\varphi$ be given such that $P$ has a description by rational inequalities, each of a size of at most $\varphi$. Then the following are equivalent.

1. The separation problem for $P$ and rational points $y$ can be solved in time polynomial in $n$, $\varphi$ and the size of $y$.
2. For rational rows $c$ one can find in time polynomial in $n$, $\varphi$ and the size of $c$ an optimal solution of $\max \{cx : x \in P\}$, or say that $P$ is empty, or that the maximum is infinite.
:::

The answers in both parts are exact. The number of the inequalities plays no role. For the polytope of a combinatorial problem, whose corners have coordinates 0 and 1, there is such a $\varphi$ that is polynomial in $n$. So for a class of such problems, *a fast algorithm for the best set exists exactly when a fast separation routine for the polytopes exists*.

We use the theorem to learn that a problem is solvable in polynomial time. Where a proof of this volume depends on it, the text says so, as in Section 9.5. The algorithms that it gives are slow in practice, and for most problems of this volume we find better ones. @exr:pldy-polar proves one direction in a special case.

::: check chk:pldy-separation
1. Give a separation routine for the cube $[0, 1]^n$ and one for the ball $|x| \le 1$. Which row does the second one return?
2. In the unit disk, let $c = (0, 1)$. Compute $z'$ and $M'$ from the formulas.
3. Each inequality of a family is satisfied by the center $z$ of the ellipsoid. What does the method do, and what if we want to maximize $cx$?
:::
