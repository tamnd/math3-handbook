---
title: Rounding an inequality
---

Go back to the workshop of @ex:tuni-plane. Its corner $(\frac94, \frac{15}{4})$ is not whole. We want an inequality that cuts it off and keeps all whole points. Take $\frac34$ of the row $x + y \le 6$ and $\frac14$ of the row $5x + 9y \le 45$, and add:
$$ 2x + 3y \le 15.75 . $$
For whole $x$ and $y$ the left side is a whole number. So it is at most 15, and we have proved $2x + 3y \le 15$. At the corner the left side is $15.75$, so the corner is gone. As @fig:tuni-rounding shows, this one line gives the whole hull. The new best corner is $(0, 5)$ with the value 40.

::: figure fig:tuni-rounding {fig=c7-tuni-rounding width=0.62}
The dashed line $2x + 3y = 15.75$ goes through the corner that is not whole. No whole point is between it and the solid line $2x + 3y = 15$, so we can move the inequality in.
:::

## The cut

::: definition def:tuni-chvatal-gomory (Chvátal-Gomory cut) {lean="none: Mathlib has no cutting planes"}
Let $P = \{x \in \mathbb{R}^n : Ax \le b, \ x \ge 0\}$ with integer $A$ and $b$. For each row $y \ge 0$ the inequality
$$ \lfloor yA \rfloor x \le \lfloor yb \rfloor $$ {#eq:tuni-cut}
is a **Chvátal-Gomory cut** of $P$. Here $\lfloor yA \rfloor$ is rounded down in each entry. The set $P'$ of the points of $P$ that satisfy all these cuts is the *first closure* of $P$. We put $P^{(0)} = P$ and $P^{(i + 1)} = (P^{(i)})'$, and we call each step a *round*. The polyhedron $P$ needs $t$ rounds if $t$ is the smallest number with $P^{(t)} = P_I$.
:::

::: proposition prop:tuni-closure (The first closure) {lean="none: a short consequence of the definition"}
The first closure is a polyhedron with integer data, and $P_I \subseteq P' \subseteq P$.
:::

::: proof
Let $x$ be an integer point of $P$. Since $x \ge 0$ and $y \ge 0$, we have $\lfloor yA \rfloor x \le yAx \le yb$. The left side is an integer, so it is at most $\lfloor yb \rfloor$. So $P'$ contains all integer points of $P$. It is convex, so it contains $P_I$.

Write $y = q + r$ with $q = \lfloor y \rfloor$. Then $\lfloor yA \rfloor = qA + \lfloor rA \rfloor$ and $\lfloor yb \rfloor = qb + \lfloor rb \rfloor$. So the cut of $y$ is the sum of the cut of $r$ and a combination of rows of $Ax \le b$. Hence only the $y$ with entries in $[0, 1)$ matter. For these the integers in $\lfloor yA \rfloor$ and $\lfloor yb \rfloor$ are bounded, so there are finitely many different cuts.
:::

The closure does not depend on the way in which we describe $P$. Let $P$ be nonempty, let $w$ be an integer row, and let $wx \le \delta$ hold on $P$. By @cor:pldy-valid there is a row $y \ge 0$ with $w \le yA$ and $yb \le \delta$. So $w \le \lfloor yA \rfloor$, and on $P'$ we have $wx \le \lfloor yA \rfloor x \le \lfloor yb \rfloor \le \lfloor \delta \rfloor$. In words: *each valid inequality with integer coefficients may round its right side down*.

## The blossom inequalities are cuts

In a triangle the three conditions $x(\delta(v)) \le 1$ with the weights $\frac12$ give $x_{12} + x_{13} + x_{23} \le \frac32$. After rounding, the right side is 1, and this is the inequality of the odd set of all three vertices.

::: proposition prop:tuni-blossom-cut (Blossom inequalities by one rounding) {lean="none: Mathlib has no matching polytope"}
Let $G = (V, E)$ be a graph without loops, and let $P$ be given by $x(\delta(v)) \le 1$ for $v \in V$ and $x \ge 0$. For each $U \subseteq V$ with an odd number of elements, the inequality $x(E[U]) \le \frac12 (\lvert U \rvert - 1)$ is a Chvátal-Gomory cut of $P$. So the first closure of $P$ is the matching polytope of $G$.
:::

::: proof
Give the weight $\frac12$ to the rows of the vertices in $U$ and the weight 0 to the others. An edge with both ends in $U$ gets the coefficient $\frac12 + \frac12 = 1$. An edge with one end in $U$ gets $\frac12$, which is rounded down to 0. The right side $\frac12 \lvert U \rvert$ is rounded down to $\frac12 (\lvert U \rvert - 1)$. By @thm:mpol-matching-polytope these inequalities and those of $P$ describe the matching polytope. So $P'$ is contained in it, and by @prop:tuni-closure it contains it.
:::

One round is enough here, although the number of odd sets is exponential in $\lvert V \rvert$. But we still have to *find* the right weights.

## Weights from the tableau

Gomory found weights that can be read from the final tableau of the simplex method [@gomory1958]. In the workshop let $s_1$ and $s_2$ be the slacks of the two rows. At the best corner the row of $y$ is
$$ y - \tfrac54 s_1 + \tfrac14 s_2 = \tfrac{15}{4} . $$
The fractional parts of the coefficients $-\frac54$ and $\frac14$ are $\frac34$ and $\frac14$. These are the weights from above.

::: proposition prop:tuni-gomory (Gomory's cut) {lean="none: Mathlib has no simplex method"}
Let $\bar x$ be a basic feasible solution of $Ax + s = b$, $x, s \ge 0$, with integer $A$ and $b$. Let $x_v$ be a basic unknown with a value $\bar x_v$ that is not an integer. Let $r_i$ be the coefficient of the slack $s_i$ in the row of $x_v$ in the tableau, and let $y_i = r_i - \lfloor r_i \rfloor$. Then the cut of $y$ is violated by $\bar x$.
:::

::: proof
The row of $x_v$ is the combination $r(Ax + s) = rb$ of the original equations, since its coefficients at the slacks are $r$. So $rb = \bar x_v$. From $y = r - \lfloor r \rfloor$ we get $\lfloor yA \rfloor = \lfloor rA \rfloor - \lfloor r \rfloor A$ and $\lfloor yb \rfloor = \lfloor \bar x_v \rfloor - \lfloor r \rfloor b$. Let $\bar s = b - A\bar x$. Then
$$ \lfloor yA \rfloor \bar x = \lfloor rA \rfloor \bar x - \lfloor r \rfloor (b - \bar s) = \bigl( \lfloor rA \rfloor \bar x + \lfloor r \rfloor \bar s \bigr) - \lfloor r \rfloor b . $$
In the row of $x_v$ the basic unknowns have the coefficients 1 for $x_v$ and 0 for the others, and rounding does not change them. The nonbasic unknowns are 0. So the bracket is $\bar x_v$. It is larger than $\lfloor \bar x_v \rfloor$, so the cut is violated.
:::

The **cutting-plane method** is the loop of @alg:pldy-cutting-loop with these cuts: solve the relaxation, stop if the solution is whole, otherwise add a cut and repair the solution with the dual simplex method of C4. For the workshop the choice of the row matters. From the row of $y$ one cut is enough. From the row of $x$ the program needs three:

| cuts so far | value |
| --- | --- |
| none | $41.25$ |
| $4x + 7y \le 35$ | $41$ |
| and $3x + 5y \le 25$ | $40.5$ |
| and $2x + 3y \le 15$ | $40$ |

With a careful choice of the rows and of the pivots, the method stops after finitely many cuts. We state this without proof [@schrijver1986, Chapter 23].

## How many rounds?

Do the rounds always end? Yes. For a polytope this is a theorem of Chvátal [@chvatal1973a], and Schrijver proved it for all rational polyhedra [@schrijver1980]: *there is a number $t$ with $P^{(t)} = P_I$*. We state it without proof. @exr:tuni-cube-rounds leads through a proof for polyhedra in the cube $0 \le x \le 1$, where $t$ is bounded by a polynomial in $n$ [@eisenbrandschulz2003]. Without the cube there is no bound that depends only on $n$. In @exr:tuni-long-triangle you find triangles in the plane that need as many rounds as you want.

::: pitfall pit:tuni-floor-sign (Rounding the left side needs a sign)
We may round down the coefficients on the left only because $x \ge 0$. If an unknown can be negative, its coefficient in $yA$ must be an integer from the start. From $\frac12 x \le -\frac12$ we would get $0 \le -1$, although $x = -1$ is a solution.
:::

::: check chk:tuni-chvatal-gomory
1. Which cut do you get from $3x + 5y \le 11$ with the weight $\frac13$? And with $\frac15$?
2. The weights $(\frac34, \frac14)$ gave the hull of the workshop. Which cut do the weights $(\frac74, \frac14)$ give, and why does it say nothing new?
3. For which cycles is the inequality $x(E) \le \frac12(k - 1)$ a new one, compared with $x(\delta(v)) \le 1$?
4. Why is $P' = P$ if $P$ is integral?
:::
