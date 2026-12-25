---
title: Linear programs
---

A linear program asks for the best value of a linear function on a set cut out by linear equations and inequalities. This section gives three examples and then writes all linear programs in one form, which the rest of the chapter uses.

::: definition def:lpsx-linear-program (Linear program)
A **linear program** is a problem of the form
$$ \begin{gathered} \text{minimize (or maximize) } \langle c, x \rangle \quad \text{subject to} \\ \langle a_i, x \rangle \le b_i \ (i \in I) , \quad \langle a_i, x \rangle \ge b_i \ (i \in J) , \quad \langle a_i, x \rangle = b_i \ (i \in E) , \end{gathered} $$
with $x \in \mathbb{R}^n$ and a cost vector $c \in \mathbb{R}^n$. The finitely many constraints are given by the vectors $a_i \in \mathbb{R}^n$, the numbers $b_i$ and three disjoint finite sets $I$, $J$, $E$ of indices. **Linear programming** is the study of such problems and of the methods that solve them.
:::

::: lean def:lpsx-linear-program
:::

The feasible set of a linear program is a polyhedron in the sense of @def:cvxs-polyhedron, since each equation is a pair of inequalities. It can be empty or unbounded. The optimal value $p^*$ is defined as in Chapter 3. It is $+\infty$ if the feasible set is empty, and $-\infty$ for a minimization if the cost has no lower bound on the feasible set. In these two cases the problem is called infeasible and unbounded.

## Three examples

The diet problem @eq:lpsx-diet is a linear program with $n = 2$ variables and five inequalities. We write its variables as $x_1$, $x_2$ from now on. With $m$ nutrients and $n$ foods, let $a_{ij}$ be the amount of nutrient $i$ in a unit of food $j$. Let $r_i$ be the demand for nutrient $i$, and let $c_j$ be the price of food $j$. The cheapest diet solves
$$ \text{minimize } \langle c, x \rangle \quad \text{subject to} \quad Ax \ge r , \quad x \ge 0 . $$
The inequalities between vectors hold entry by entry.

*Transport.* A company makes a product in two plants, with the supplies $30$ and $40$ units a week, and sells it in three markets, with the demands $20$, $25$ and $25$. A unit sent from plant $i$ to market $j$ costs $c_{ij}$, with
$$ (c_{ij}) = \begin{pmatrix} 4 & 6 & 9 \\ 5 & 3 & 7 \end{pmatrix} . $$
Let $x_{ij} \ge 0$ be the amount sent from plant $i$ to market $j$. Each plant ships its supply and each market receives its demand, since both add up to $70$.

::: definition def:lpsx-transportation (Transportation problem)
Let $s_1, \dots, s_p \ge 0$ be the supplies and $d_1, \dots, d_q \ge 0$ the demands, with $\sum_i s_i = \sum_j d_j$, and let $c_{ij}$ be the unit costs. The **transportation problem** is
$$ \begin{gathered} \text{minimize } \sum_{i, j} c_{ij} x_{ij} \quad \text{subject to} \\ \sum_j x_{ij} = s_i \ (i = 1, \dots, p) , \quad \sum_i x_{ij} = d_j \ (j = 1, \dots, q) , \quad x \ge 0 . \end{gathered} $$ {#eq:lpsx-transport}
:::

::: lean def:lpsx-transportation
:::

The example has $6$ variables and $5$ equations. The equations are not independent: the sum of the two supply equations equals the sum of the three demand equations. @sec:lpsx-applications solves it. The best plan costs $350$, and @fig:lpsx-transport shows it.

::: figure fig:lpsx-transport {fig=c4-lpsx-transport width=0.75}
Two plants with the supplies $30$ and $40$ and three markets with the demands $20$, $25$ and $25$. The unit cost of each route is written near the plant. The four routes of the optimal plan are drawn thick, with the amounts $20$, $10$, $25$ and $15$ near the markets. The other two routes carry nothing. The total cost is $350$.
:::

*Flows in a network.* In @sec:networks the traffic around a block of four one-way streets (@fig:traffic-network) gave four equations with the general solution
$$ (x_1, x_2, x_3, x_4) = (200 + t, \ t - 200, \ t - 100, \ t) . $$
The flows cannot be negative, so $t \ge 200$. Suppose that the city wants the least total traffic in the block, $x_1 + x_2 + x_3 + x_4 = 4t - 100$. This is a linear program in $x$: minimize the sum subject to the four balance equations and $x \ge 0$. Its solution is $t = 200$, the flows $(400, 0, 100, 200)$ and the total $700$. In general the balance at the nodes of a network is a system $Ex = b$, where $E$ is the [[incidence-matrix|incidence matrix]] of the directed graph and $b$ gives what enters or leaves at each node. A flow of least cost minimizes $\langle c, x \rangle$ subject to $Ex = b$ and $x \ge 0$. The transportation problem is the case of a network with an arc from each plant to each market.

## The standard form

The algorithms of this chapter accept one form only.

::: definition def:lpsx-standard-form (Standard form)
The **standard form of a linear program** is the problem
$$ \text{minimize } \langle c, x \rangle \quad \text{subject to} \quad Ax = b , \quad x \ge 0 , $$ {#eq:lpsx-standard}
with an $m \times n$ matrix $A$, $b \in \mathbb{R}^m$ and $c \in \mathbb{R}^n$. Its feasible set is $P = \{ x \in \mathbb{R}^n : Ax = b , \ x \ge 0 \}$.
:::

::: lean def:lpsx-standard-form
:::

Every linear program can be brought to this form by four changes, which do not change the solutions in any essential way.

1. A maximization of $\langle c, x \rangle$ is a minimization of $\langle -c, x \rangle$.
2. An inequality $\langle a_i, x \rangle \le b_i$ becomes the equation $\langle a_i, x \rangle + s_i = b_i$ with a new variable $s_i \ge 0$.
3. An inequality $\langle a_i, x \rangle \ge b_i$ becomes $\langle a_i, x \rangle - s_i = b_i$ with $s_i \ge 0$.
4. A variable $x_j$ with no sign constraint is written as $x_j = x_j^+ - x_j^-$ with $x_j^+, x_j^- \ge 0$.

The new variable $s_i$ in steps 2 and 3 is a **slack variable**. It measures how far the constraint is from being active, and it has the cost $0$. A feasible point of the old problem gives a feasible point of the new one with the same cost, and back. In step 4 a point of the new problem gives $x_j = x_j^+ - x_j^-$, and a point of the old one gives $x_j^+ = \max(x_j, 0)$ and $x_j^- = \max(-x_j, 0)$.

For the diet problem, the three demands get the slack variables $s_1, s_2, s_3$, and the standard form has $n = 5$ variables $(x_1, x_2, s_1, s_2, s_3)$, with
$$ A = \begin{pmatrix} 2 & 1 & -1 & 0 & 0 \\ 1 & 1 & 0 & -1 & 0 \\ 1 & 3 & 0 & 0 & -1 \end{pmatrix} , \qquad b = \begin{pmatrix} 4 \\ 3 \\ 6 \end{pmatrix} , \qquad c = (3, 2, 0, 0, 0) . $$ {#eq:lpsx-diet-standard}
The optimal diet $(1, 2)$ becomes $(1, 2, 0, 0, 1)$: the first two demands are met exactly, and the third with $1$ unit to spare.

From now on we assume that the rows of $A$ are linearly independent, so that $A$ has rank $m$ and $m \le n$. This is no loss. If $Ax = b$ has a solution, a row that is a combination of the others can be deleted, and the solution set does not change. If $Ax = b$ has no solution, the problem is infeasible. @sec:lpsx-start finds and deletes such rows, as for the transportation problem.

## A convex problem

A linear program is a convex problem in the sense of @def:kkt-convex-problem, since a linear function is convex and the feasible set is a polyhedron. So every local minimizer is global (@prop:kkt-local-global). The constraints are linear, so the KKT conditions hold at each minimizer with no constraint qualification, by the argument of @sec:kkt-worked. For the standard form they say that some $y \in \mathbb{R}^m$ has
$$ c - A^{\mathsf T} y \ge 0 \quad \text{and} \quad x_j (c - A^{\mathsf T} y)_j = 0 \ \text{for all } j . $$
Here $y = -\nu$ for the multipliers $\nu$ of the equations $Ax - b = 0$, and $c - A^{\mathsf T} y$ is the vector $\lambda$ of multipliers of $x \ge 0$. The vector $y$ is a feasible point of the dual @eq:ldual-lp-dual of Chapter 4. @sec:lpsx-duality proves these facts again in the language of linear programs, and the simplex method computes $x$ and $y$ together.

Two things are special about linear programs. First, the optimal value is attained whenever it is finite (@thm:lpsx-fundamental), while $\inf_{x > 0} 1/x = 0$ is not attained. Second, an optimal point can always be found among finitely many points, the corners of $P$. The next section proves both.

::: check chk:lpsx-programs
Write the problem "maximize $x_1 - x_2$ subject to $x_1 + x_2 \le 2$ and $x_1 - x_2 \ge -1$, with $x_2 \ge 0$ and $x_1$ free" in standard form. What are $A$, $b$ and $c$?
:::
