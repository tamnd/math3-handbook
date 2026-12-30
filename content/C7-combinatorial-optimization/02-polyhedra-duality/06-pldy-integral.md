---
title: Integral polyhedra
---

Look at the polyhedron with the rows $x_1 + x_2 \le 1$, $x_1 - x_2 \le 1$ and $-x_1 \le 0$. It is a triangle. Each pair of rows gives one corner: $(1, 0)$, $(0, 1)$ and $(0, -1)$. All three are integer points, so each linear program over this triangle has an integer optimal solution. Now change one row to $2x_1 + x_2 \le 1$. The corners are $(2/3, -1/3)$, $(0, 1)$ and $(0, -1)$, and this is lost.

## The definition

::: definition def:pldy-integral-polyhedron (Integral polyhedron)
A polyhedron $P \subseteq \mathbb{R}^n$ is an **integral polyhedron** if each minimal face of $P$ contains a point of $\mathbb{Z}^n$.
:::

::: lean def:pldy-integral-polyhedron
:::

For a polytope this says that each corner is an integer point. The empty polyhedron has no minimal face, so it is integral. A polyhedron without corners can be integral: the strip $0 \le x_1 \le 1$ in the plane has the minimal faces $x_1 = 0$ and $x_1 = 1$, and both contain integer points. The line $2x_1 = 1$ in the plane is not integral.

The *integer hull* of a polyhedron $P$ is $P_I = \operatorname{conv}(P \cap \mathbb{Z}^n)$. A polytope is integral exactly when $P = P_I$. For if its corners are integer points, then $P$ is the hull of some points of $P \cap \mathbb{Z}^n$. Conversely, let $P = P_I$. Then $P$ is the hull of a finite set of integer points, and each corner of a hull is one of the points.

The polytope in @fig:pldy-integer-hull has four rows and is not integral. Its integer hull has six facets. The new ones are $-x_1 + x_2 \le 1$, $x_2 \le 2$, $x_1 + x_2 \le 4$ and $x_1 \le 3$, and none of the two old slanted rows is a facet. Chapter 7 shows how to find such rows by a general method.

::: figure fig:pldy-integer-hull {fig=c7-pldy-integer-hull width=0.8}
The polytope $x \ge 0$, $-x_1 + 2x_2 \le 3$, $2x_1 + x_2 \le 7$ (light, with a dashed border) and its integer hull (dark, with a solid border). The polytope has the corners $(0, 0)$, $(0, 3/2)$, $(11/5, 13/5)$, $(7/2, 0)$. It contains ten integer points, and their hull has the six corners marked with filled dots. The other four are hollow.
:::

Why do we want an integral polyhedron? By @cor:pldy-optimal-face a finite maximum of $cx$ is attained on a whole minimal face, and there is an integer point in this face. So a linear program over an integral polyhedron solves the integer problem.

## Integer solutions of equations

A minimal face is the solution set of a system of equations. So we need to know when linear equations have an integer solution. The equation $4x_1 + 6x_2 = 9$ has none. Multiply it by $1/2$: the left side $2x_1 + 3x_2$ is an integer for integer $x$, and the right side is $9/2$. The next lemma says that there is always such a proof.

::: lemma lem:pldy-integer-farkas (Integer solutions of rational equations) {lean="none: not in Mathlib"}
Let $A$ be a rational matrix and $b$ a rational column. The system $Ax = b$ has an integer solution $x$ if and only if $yb$ is an integer for each rational row $y$ for which $yA$ is an integer vector.
:::

::: proof
If $x$ is an integer solution and $yA$ is an integer vector, then $yb = (yA)x$ is an integer.

For the converse, assume the condition on $y$. We use induction on the number $m$ of equations, for all numbers $n \ge 0$ of unknowns. For $m = 0$ each integer point is a solution. Let $m \ge 1$, and write the first equation as $a_1 x = b_1$. We may multiply an equation by a positive rational number: this changes neither the solutions nor the condition, since the component of $y$ is divided by the same number. So let $a_1$ be an integer vector.

*Change the unknowns.* Do these steps with two columns of $A$: exchange them, change the sign of one, or subtract an integer multiple of one from the other. Such a step replaces $A$ by $AU$, where $U$ and $U^{-1}$ are integer matrices. The vector $x' = U^{-1}x$ is an integer vector exactly when $x$ is one, and $AUx' = Ax$. Also $yAU$ is an integer vector exactly when $yA$ is one. So a step changes neither the condition nor the question if there is an integer solution. As long as the first row has two entries that are not 0, subtract a multiple of the column with the smaller absolute value from the other one, as in the algorithm of Euclid. The sum of the absolute values in the first row gets smaller. So this stops, and the first row becomes $(d, 0, \dots, 0)$ with an integer $d \ge 0$. For $n = 0$ the row is empty, and we go on as for $d = 0$.

*The case $d = 0$.* The first equation is $0 = b_1$. For each rational $t$ the vector $y = (t, 0, \dots, 0)$ has $yA = 0$, so $t b_1$ is an integer. Hence $b_1 = 0$, and the equation is always true. The other $m - 1$ equations satisfy the condition of the lemma, and they have an integer solution by induction.

*The case $d > 0$.* The vector $y = (1/d, 0, \dots, 0)$ has $yA = (1, 0, \dots, 0)$. So $q = b_1 / d$ is an integer, and the first equation says $x_1 = q$. Write the other equations as $a' x_1 + A'' x'' = b''$, where $a'$ is a column and $x''$ are the other unknowns. It remains to solve $A'' x'' = b'' - q a'$. To use the induction, let $y''$ be rational with $y'' A''$ an integer vector. Put $t = -y'' a' / d$ and $y = (t, y'')$. Then $yA = (td + y'' a', \ y'' A'') = (0, y'' A'')$ is an integer vector. By the condition the number $yb = t b_1 + y'' b'' = y''(b'' - q a')$ is an integer. So the smaller system satisfies the condition, and it has an integer solution $x''$ by induction. Together with $x_1 = q$ it solves the system.
:::

The proof covers the case that $Ax = b$ has no solution at all. Then after some steps there is an equation $0 = b_1$ with $b_1 \ne 0$, and the condition fails for $y = 1/(2b_1)$ on this equation. The proof is also an algorithm. @exr:pldy-hermite turns it into a normal form for matrices.

## The theorem of Edmonds and Giles

::: theorem thm:pldy-edmonds-giles (Edmonds and Giles) {lean="none: not in Mathlib"}
Let $P = \{x \in \mathbb{R}^n : Ax \le b\}$ with rational $A$ and $b$. Then $P$ is an integral polyhedron if and only if for each integer row $c$ for which $\max \{cx : x \in P\}$ is finite, this maximum is an integer.
:::

::: proof
If $P$ is empty, then it is integral, and no maximum is finite. So let $P$ be nonempty.

Let $P$ be integral, and let $\max \{cx : x \in P\}$ be finite, with an integer row $c$. By @cor:pldy-optimal-face the maximum is attained at each point of some minimal face. This face contains an integer point $x$, and $cx$ is an integer.

Now suppose that $P$ is not integral. We look for an integer row $c$ with a finite maximum that is not an integer. Multiply the rows by positive integers so that $A$ and $b$ are integer. Let $F$ be a minimal face without an integer point. By @thm:pldy-faces, $F = \{x \in \mathbb{R}^n : A_I x = b_I\}$ for a set $I$ of rows. By @lem:pldy-integer-farkas there is a rational row $y$, with one entry for each row in $I$, such that $yA_I$ is an integer vector and $yb_I$ is not an integer. Add a large integer $k$ to each entry of $y$. This changes $yA_I$ by an integer vector and $yb_I$ by an integer, since $A_I$ and $b_I$ are integer. So we may assume that $y \ge 0$.

Let $c = yA_I$. For $x \in P$ we have $cx = yA_I x \le yb_I$, and equality holds for each $x \in F$. So $\max \{cx : x \in P\} = yb_I$, which is not an integer.
:::

So to prove that all corners are integer points, we do not need to know the corners. It is enough to know the optimal *value* for each integer row $c$, and often a duality argument or an algorithm gives it.

::: example ex:pldy-star (At most one element)
Let $E$ be a finite nonempty set and $P = \{x \in \mathbb{R}^E : x \ge 0, \ x(E) \le 1\}$. For an integer row $c$ let $\gamma = \max(0, \max_e c_e)$. For $x \in P$ we have $cx \le \gamma\, x(E) \le \gamma$. The value $\gamma$ is attained at 0 or at a unit vector. So each maximum is an integer, and $P$ is integral. For three elements this is the repaired polytope of Section 2.1, now without a list of corners.
:::

::: example ex:pldy-plane-values (The test on a polytope that is not integral)
For the polytope of @fig:pldy-integer-hull and $c = (1, 0)$ the maximum is $7/2$, at the corner $(7/2, 0)$. This one value proves that the polytope is not integral. For $c = (-1, 2)$ the maximum is the integer 3. The theorem speaks about all integer rows together.
:::

::: pitfall pit:pldy-irrational (Rational data are needed)
The proof scales the rows to integers. For real rows the theorem is false. Let $P \subset \mathbb{R}^2$ be the line $x_2 = \sqrt{2}\, x_1 + 1/2$, a polyhedron with two rows. It is its own minimal face. It has no integer point: for $x_1 = 0$ we get $x_2 = 1/2$, and for an integer $x_1 \ne 0$ the number $x_2$ is irrational. So $P$ is not integral. But a function $cx$ is bounded above on a line only if it is constant there, so $c$ is a multiple of $(-\sqrt{2}, 1)$. The only integer row of this kind is $c = 0$, and its maximum is the integer 0.
:::

::: check chk:pldy-integral
1. For which numbers $b$ is the polyhedron $\{x \in \mathbb{R}^2 : 4x_1 + 6x_2 = b\}$ integral?
2. The triangle with the corners $(0, 0)$, $(2, 0)$ and $(0, 1/2)$ is given. Find an integer row $c$ whose maximum is not an integer.
3. Is the half-plane $\{x \in \mathbb{R}^2 : 2x_1 + 2x_2 \le 3\}$ integral? What is its integer hull?
:::
