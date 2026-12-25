---
title: Duality for linear programs
---

Chapter 4 wrote the dual of a linear program (@eq:ldual-lp-dual) and proved weak duality for it. Strong duality came from Slater's condition, or from the remark that affine constraints need only a feasible point. This section proves strong duality for linear programs directly, twice: once from Farkas's lemma and once from the last tableau of the simplex method. The second proof computes the dual solution.

## The dual problem

::: definition def:lpsx-dual (The dual of a linear program)
The dual of the problem @eq:lpsx-standard is
$$ \text{maximize } \ \langle b, y \rangle \quad \text{subject to} \quad A^{\mathsf T} y \le c , \qquad y \in \mathbb{R}^m . $$ {#eq:lpsx-dual}
The problem @eq:lpsx-standard is then called the primal problem. Its value is $p^*$, and the value of the dual is $d^*$, with $d^* = -\infty$ if the dual is infeasible.
:::

::: lean def:lpsx-dual
:::

The dual has one variable for each equation of the primal and one constraint for each variable of the primal. For a problem with inequalities the same pairing holds. The primal and the dual
$$ \begin{gathered} \text{minimize } \langle c, x \rangle \ \text{ s.t. } \ Ax \ge b , \ x \ge 0 \\ \text{and} \qquad \text{maximize } \langle b, y \rangle \ \text{ s.t. } \ A^{\mathsf T} y \le c , \ y \ge 0 \end{gathered} $$ {#eq:lpsx-dual-inequality}
are a pair, since the surplus variables of $Ax - s = b$ add the columns $-e_i$ to the matrix, and their constraints $-y_i \le 0$ make $y \ge 0$. In general the rules are these, for a primal problem that minimizes.

| Primal | Dual |
|---|---|
| constraint $\langle a_i, x \rangle = b_i$ | variable $y_i$ free |
| constraint $\langle a_i, x \rangle \ge b_i$ | variable $y_i \ge 0$ |
| constraint $\langle a_i, x \rangle \le b_i$ | variable $y_i \le 0$ |
| variable $x_j \ge 0$ | constraint $\langle A_j, y \rangle \le c_j$ |
| variable $x_j$ free | constraint $\langle A_j, y \rangle = c_j$ |
| variable $x_j \le 0$ | constraint $\langle A_j, y \rangle \ge c_j$ |

Here $a_i$ is the row $i$ and $A_j$ is the column $j$ of $A$. Each rule follows from @def:lpsx-dual after the conversions of @sec:lpsx-programs. The dual of the dual is the primal: write @eq:lpsx-dual as "minimize $\langle -b, y \rangle$ subject to $-A^{\mathsf T} y \ge -c$, $y$ free", and the table gives "maximize $\langle -c, x \rangle$ subject to $-Ax = -b$, $x \ge 0$".

::: proposition prop:lpsx-weak-duality (Weak duality)
If $x$ is feasible for @eq:lpsx-standard and $y$ is feasible for @eq:lpsx-dual, then
$$ \langle c, x \rangle - \langle b, y \rangle = \sum_{j=1}^n x_j \, (c - A^{\mathsf T} y)_j \ge 0 . $$ {#eq:lpsx-gap}
So $d^* \le p^*$.
:::

::: proof
Since $Ax = b$, $\langle b, y \rangle = \langle Ax, y \rangle = \langle x, A^{\mathsf T} y \rangle$, which gives the identity. Each term is a product of two numbers $\ge 0$.
:::

::: lean prop:lpsx-weak-duality
:::

This is a special case of @thm:ldual-weak, with a one-line proof. The number @eq:lpsx-gap is the duality gap of the pair $x, y$.

## The duality theorem

::: theorem thm:lpsx-duality (Duality theorem of linear programming) {lean="none: Mathlib has no duality theorem for linear programs and no proof that a finitely generated cone is closed"}
If the primal problem @eq:lpsx-standard has a finite optimal value $p^*$, then the dual @eq:lpsx-dual has an optimal solution, and $d^* = p^*$. Both optimal values are attained.
:::

This is the **duality theorem of linear programming**. It needs no condition of Slater's kind. J. von Neumann described it to Dantzig in 1947, and the first published proof is due to D. Gale, H. Kuhn and A. Tucker [@gale1951].

::: proof
*From Farkas's lemma.* By weak duality it suffices to find a $y$ with $A^{\mathsf T} y \le c$ and $\langle b, y \rangle \ge p^*$. Suppose that there is none. Then the system $M y \le h$ with
$$ M = \begin{pmatrix} A^{\mathsf T} \\ -b^{\mathsf T} \end{pmatrix} , \qquad h = \begin{pmatrix} c \\ -p^* \end{pmatrix} $$
has no solution, and by @cor:cvxs-farkas-inequalities there are $x \in \mathbb{R}^n$ and $t \in \mathbb{R}$ with $x \ge 0$, $t \ge 0$, $Ax - tb = 0$ and $\langle c, x \rangle - t p^* < 0$. If $t > 0$, then $x / t$ is feasible for the primal with the cost $\langle c, x \rangle / t < p^*$, which is impossible. If $t = 0$, then $Ax = 0$, $x \ge 0$ and $\langle c, x \rangle < 0$. Since $p^*$ is finite, the primal has a feasible point $x_0$, and $x_0 + \lambda x$ is feasible for every $\lambda \ge 0$, with a cost that tends to $-\infty$. This is also impossible. So $y$ exists, and it is optimal for the dual with $\langle b, y \rangle = p^*$. The primal attains $p^*$ by @thm:lpsx-fundamental.

*From the simplex method.* Run the two-phase method with Bland's rule. Since $p^*$ is finite, @cor:lpsx-three-outcomes says that it ends with an optimal basis $B$, for the problem without its redundant rows. Let $y = A_B^{-\mathsf T} c_B$ be the multipliers of $B$, with $A_B$ taken from the original rows of $A$, and set $y_i = 0$ for each deleted row $i$. The reduced costs $c - A^{\mathsf T} y$ are $\ge 0$ in step 1 of @alg:lpsx-tableau, so $y$ is feasible for the dual. Its value is $\langle b, y \rangle = \langle c_B, x_B \rangle = p^*$, as in the proof of @prop:lpsx-cost-identity. By weak duality, $y$ is optimal.
:::

The second proof says more: the optimal dual solution can be read from the last tableau. In @eq:lpsx-diet-standard the column of the surplus variable $s_i$ is $-e_i$ with the cost $0$, so its reduced cost is $\bar c_{s_i} = 0 - \langle y, -e_i \rangle = y_i$. The last row of @fig:lpsx-tableau has the entries $1$, $1$ and $0$ under $s_1$, $s_2$ and $s_3$, and so $y = (1, 1, 0)$. These are the multipliers of the opening and of Chapter 4.

## Complementary slackness and the four cases

::: proposition prop:lpsx-complementary-slackness (Complementary slackness) {lean="none: the direction from optimality needs the duality theorem, which Mathlib does not have"}
Let $x$ be feasible for @eq:lpsx-standard and $y$ feasible for @eq:lpsx-dual. Then $x$ and $y$ are both optimal if and only if
$$ x_j \, (c - A^{\mathsf T} y)_j = 0 \quad \text{for all } j . $$ {#eq:lpsx-complementary}
For the pair @eq:lpsx-dual-inequality the condition is $x_j (c - A^{\mathsf T} y)_j = 0$ for all $j$ and $y_i (Ax - b)_i = 0$ for all $i$.
:::

::: proof
If both are optimal, then $\langle c, x \rangle = p^* = d^* = \langle b, y \rangle$ by @thm:lpsx-duality, so the sum @eq:lpsx-gap is $0$. Its terms are $\ge 0$, so each is $0$. Conversely, if each term is $0$, then $\langle c, x \rangle = \langle b, y \rangle$, and by weak duality no feasible $x'$ costs less than $\langle b, y \rangle$ and no feasible $y'$ gives more than $\langle c, x \rangle$. For the pair with inequalities, apply this to the standard form with surplus variables $s = Ax - b$, whose reduced costs are $y_i$.
:::

This is the condition of [[complementary-slackness|complementary slackness]] of Chapter 3, for linear programs. In words: a primal variable that is positive has a tight dual constraint, and a dual constraint with slack has a primal variable that is $0$. For the diet, $x = (1, 2)$ makes the third demand slack, $x_1 + 3x_2 = 7 > 6$, and indeed $y_3 = 0$. Both $x_1$ and $x_2$ are positive, and both dual constraints are tight: $2 + 1 + 0 = 3$ and $1 + 1 + 0 = 2$. A check of complementary slackness is the fastest way to confirm a guessed pair. @fig:lpsx-duality shows a small pair of problems with both feasible sets.

::: figure fig:lpsx-duality {fig=c4-lpsx-duality width=0.95}
A pair of dual problems. (a) The primal problem: minimize $2x_1 + 3x_2$ subject to $x_1 + x_2 \ge 2$, $x_1 + 3x_2 \ge 3$ and $x \ge 0$. Its feasible set is unbounded, and the dashed line of the cost $\frac92$ touches it at $(\frac32, \frac12)$. (b) The dual problem: maximize $2y_1 + 3y_2$ subject to $y_1 + y_2 \le 2$, $y_1 + 3y_2 \le 3$ and $y \ge 0$. The dashed line of the value $\frac92$ touches its feasible set at $(\frac32, \frac12)$. Both values are $\frac92$, and the four conditions of complementary slackness hold.
:::

::: proposition prop:lpsx-four-cases (The four cases) {lean="none: the proof needs the duality theorem, which Mathlib does not have"}
For a primal problem @eq:lpsx-standard and its dual @eq:lpsx-dual, exactly one of the following holds.

1. Both have optimal solutions, and $p^* = d^*$.
2. The primal is unbounded, $p^* = -\infty$, and the dual is infeasible.
3. The dual is unbounded, $d^* = +\infty$, and the primal is infeasible.
4. Both are infeasible.
:::

::: proof
If $p^*$ is finite, case 1 holds by @thm:lpsx-duality. If $p^* = -\infty$, then no $y$ is feasible for the dual, since each feasible $y$ would give the bound $\langle b, y \rangle \le p^*$. This is case 2. If the primal is infeasible and the dual is feasible, then $d^*$ is not finite. Otherwise @thm:lpsx-duality, applied to the dual, whose dual is the primal, would give a primal optimal solution. So $d^* = +\infty$, case 3. What remains is case 4.
:::

All four cases occur. The diet problem is case 1. For case 2, take "minimize $-x_1$ subject to $x_1 - x_2 = 0$, $x \ge 0$": the points $(t, t)$ have the cost $-t$, and the dual constraints $y \le -1$ and $-y \le 0$ contradict each other. Case 3 is case 2 with the roles exchanged. For case 4, take the constraints $x_1 - x_2 = 1$ and $-x_1 + x_2 = 1$ and the cost $c = (-1, -1)$. The two equations add up to $0 = 2$. The dual constraints $y_1 - y_2 \le -1$ and $-y_1 + y_2 \le -1$ add up to $0 \le -2$.

## Shadow prices

The dual solution measures how the optimal cost depends on $b$. Let $p^*(b)$ be the optimal value of @eq:lpsx-standard as a function of the right side.

::: proposition prop:lpsx-shadow-prices (Shadow prices) {lean="none: the proof needs the duality theorem and the stability of an optimal basis, which Mathlib does not have"}
1. Let $B$ be an optimal basis for the right side $b$, with $x_B = A_B^{-1} b > 0$, and let $y = A_B^{-\mathsf T} c_B$. Then $B$ stays optimal for all $b'$ near $b$, and $p^*(b') = \langle b', y \rangle$. In particular $\partial p^* / \partial b_i = y_i$.
2. If the dual feasible set is not empty, there are finitely many points $y^1, \dots, y^k$ of it such that $p^*(b) = \max_l \langle b, y^l \rangle$ for every $b$ with a finite $p^*(b)$. So $p^*$ is convex and piecewise linear there.
:::

::: proof
1. The point $A_B^{-1} b'$ depends continuously on $b'$, so it stays $> 0$ for $b'$ near $b$, and $B$ is a feasible basis for $b'$. Its reduced costs do not depend on $b'$, so they stay $\ge 0$, and $B$ is optimal. Its cost is $\langle c_B, A_B^{-1} b' \rangle = \langle y, b' \rangle$.
2. By @thm:lpsx-minkowski-weyl the dual feasible set is $\operatorname{conv} \{ y^1, \dots, y^k \} + \operatorname{cone} \{ z^1, \dots, z^l \}$. If $p^*(b)$ is finite, then by @thm:lpsx-duality it equals the maximum of $\langle b, y \rangle$ over this set. That maximum is finite, so $\langle b, z^j \rangle \le 0$ for each $j$, and it equals $\max_l \langle b, y^l \rangle$. A maximum of finitely many linear functions is convex and piecewise linear.
:::

The numbers $y_i$ are the **shadow prices** of the constraints: $y_i$ is the rate at which the optimal cost rises when $b_i$ rises. This is @thm:ldual-sensitivity for linear programs, where the rate holds in a whole neighbourhood. For the diet, let the first demand be $t$ in place of $4$. The optimal cost is
$$ p^*(t) = \max \Big\{ 6 , \ t + 3 , \ \frac{7t + 6}{5} , \ \frac{3t}{2} \Big\} , $$
the maximum over four points of the dual feasible set, $(0, 2, 0)$, $(1, 1, 0)$, $(\frac75, 0, \frac15)$ and $(\frac32, 0, 0)$. The shadow price of the first demand is $0$ for $t < 3$, where the demand is slack. It is $1$ on $(3, \frac92)$, $\frac75$ on $(\frac92, 12)$ and $\frac32$ for $t > 12$. At each corner of the graph the optimal basis changes. @fig:lpsx-shadow shows the graph, and @exr:ldual-diet-range found the same function in Chapter 4.

::: figure fig:lpsx-shadow {fig=c4-lpsx-shadow width=0.75}
The optimal cost of the diet as a function of the first demand $t$. It is $6$ up to $t = 3$, and then it rises with the slopes $1$, $\frac75$ and $\frac32$, with corners at $t = 3$, $\frac92$ and $12$. At $t = 4$ the cost is $7$, and the accent segment of slope $1$ is the shadow price $y_1 = 1$.
:::

The function is convex, as part 2 says: the prices rise as the demand grows, since each new unit must come from a dearer mix of foods.

The tableau also gives a second method. The dual simplex method works with bases whose reduced costs are $\ge 0$, so that $y$ is dual feasible, while some $x_{B(i)}$ are negative. It pivots to remove the negative entries, and it stops when $x_B \ge 0$. It is the simplex method applied to the dual, on the same tableau. It is the method of choice after a change of $b$ or after a new constraint, since the old optimal basis stays dual feasible; C7 uses it in this way for integer programs.

F4 proves Farkas's lemma by the elimination of Fourier and Motzkin, and its notes promise that the lemma gives the duality of linear programs in this volume. The first proof of @thm:lpsx-duality keeps that promise.

::: check chk:lpsx-duality
Use complementary slackness to show that $x = (1, 2)$ and $y = (1, 1, 0)$ are optimal for the diet problem in the form @eq:lpsx-dual-inequality. Then use the shadow price $y_2 = 1$ to estimate the optimal cost when the second demand is $3.1$ in place of $3$.
:::
