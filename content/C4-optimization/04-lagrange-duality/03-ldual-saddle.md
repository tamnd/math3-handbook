---
title: Saddle points and minimax
---

The primal and the dual problem can both be written with the Lagrange function. The constraints of the primal disappear into a supremum over the prices.

::: proposition prop:ldual-sup-lagrange (The primal as a supremum)
For $x \in D$,
$$ \sup_{\lambda \ge 0, \, \nu} \mathcal{L}(x, \lambda, \nu) = \begin{cases} f(x) & \text{if } x \text{ is feasible,} \\ +\infty & \text{otherwise.} \end{cases} $$
So $p^* = \inf_{x \in D} \sup_{\lambda \ge 0, \nu} \mathcal{L}(x, \lambda, \nu)$ and $d^* = \sup_{\lambda \ge 0, \nu} \inf_{x \in D} \mathcal{L}(x, \lambda, \nu)$.
:::

::: proof
If $g_i(x) > 0$ for some $i$, let $\lambda_i \to \infty$ with the other prices $0$. If $h_j(x) \ne 0$, let $\nu_j \to \pm\infty$ with the sign of $h_j(x)$. In both cases $\mathcal{L} \to +\infty$. If $x$ is feasible, then each $\lambda_i g_i(x) \le 0$ and each $h_j(x) = 0$, so $\mathcal{L}(x, \lambda, \nu) \le f(x)$, with equality at $\lambda = 0$. The formula for $d^*$ is the definition of $q$.
:::

::: lean prop:ldual-sup-lagrange
:::

So the primal asks a minimizer to move first, against an opponent who then picks the prices. The dual lets the prices move first. Weak duality says that moving second is never worse, and this holds for every function of two variables.

::: proposition prop:ldual-minimax-inequality (The minimax inequality)
Let $X$ and $Y$ be any sets and $F \colon X \times Y \to \mathbb{R}$. Then
$$ \sup_{y \in Y} \inf_{x \in X} F(x, y) \le \inf_{x \in X} \sup_{y \in Y} F(x, y) . $$
:::

::: proof
For all $x' \in X$ and $y' \in Y$, $\inf_x F(x, y') \le F(x', y') \le \sup_y F(x', y)$. The left side does not depend on $x'$, and the right side does not depend on $y'$. Take the supremum over $y'$ on the left and the infimum over $x'$ on the right.
:::

::: lean prop:ldual-minimax-inequality
:::

## Saddle points

Equality in the minimax inequality, with both values attained, means a pair of points where neither side wants to move.

::: definition def:ldual-saddle-point (Saddle point of the Lagrange function)
A **saddle point of the Lagrange function** is a triple $(x^*, \lambda^*, \nu^*)$ with $x^* \in D$ and $\lambda^* \ge 0$ such that
$$ \mathcal{L}(x^*, \lambda, \nu) \le \mathcal{L}(x^*, \lambda^*, \nu^*) \le \mathcal{L}(x, \lambda^*, \nu^*) \quad \text{for all } x \in D , \ \lambda \ge 0 , \ \nu . $$ {#eq:ldual-saddle}
:::

::: lean def:ldual-saddle-point
:::

The point $x^*$ minimizes $\mathcal{L}(\cdot, \lambda^*, \nu^*)$, and the prices $(\lambda^*, \nu^*)$ maximize $\mathcal{L}(x^*, \cdot, \cdot)$. A [[saddle-point|saddle point]] of N2 has the same shape, a minimum in some directions and a maximum in others, but there it was a critical point of a smooth function. Here the two sets of variables play fixed roles, and no derivative is needed.

::: theorem thm:ldual-saddle (Saddle points and zero gap)
A triple $(x^*, \lambda^*, \nu^*)$ is a saddle point of the Lagrange function if and only if $x^*$ is primal optimal, $(\lambda^*, \nu^*)$ is dual optimal, and $p^* = d^*$.
:::

::: proof
Let $(x^*, \lambda^*, \nu^*)$ be a saddle point. By the first inequality of @eq:ldual-saddle, the supremum of $\mathcal{L}(x^*, \cdot, \cdot)$ over the prices is the finite number $\mathcal{L}(x^*, \lambda^*, \nu^*)$. By @prop:ldual-sup-lagrange, $x^*$ is feasible and this number is $f(x^*)$. By the second inequality, $q(\lambda^*, \nu^*) = \mathcal{L}(x^*, \lambda^*, \nu^*)$. So $q(\lambda^*, \nu^*) = f(x^*)$, and @cor:ldual-certificate gives the three claims. The converse is @exr:ldual-saddle-proof.
:::

::: lean thm:ldual-saddle
:::

@fig:ldual-saddle shows the saddle point of the running example @eq:ldual-running as a crossing of level curves. The point $(x^*, \lambda^*) = (2, 2)$ is also a saddle point in the sense of N2, a critical point of $\mathcal{L}$ that is no local extremum. But the maximum over $\lambda$ is not strict. The constraint is active, so $g(2) = 0$, and on the line $x = 2$ the function $\mathcal{L}(2, \lambda) = 5 + \lambda g(2) = 5$ is constant.

::: figure fig:ldual-saddle {fig=c4-ldual-saddle width=0.75}
The level curves of $\mathcal{L}(x, \lambda) = x^2 + 1 + \lambda (x - 2)(x - 4)$ for the levels $3, 4, 5, 6$ and $7$. The level curve $\mathcal{L} = 5$, in the accent colour, is the line $x = 2$ together with the curve $\lambda = (x + 2)/(4 - x)$, and the two cross at the saddle point $(2, 2)$. Along the line $\lambda = 2$, the function $3(x - 2)^2 + 5$ has its minimum at $x = 2$.
:::

## Games

The minimax inequality was first a statement about games. Two players choose at the same time. The row player picks a row $i$ of an $m \times n$ matrix $A$, the column player picks a column $j$, and the column player pays $A_{ij}$ to the row player. The row player wants to make the payment large, and the column player wants it small. A mixed strategy is a probability vector, $y \in \Delta_m$ for the row player and $x \in \Delta_n$ for the column player, and the expected payment is $\langle y, Ax \rangle$.

If the row player announces $y$ first, the column player answers with the best $x$, and the row player can make sure of $\max_y \min_x \langle y, Ax \rangle$. If the column player announces first, the payment is $\min_x \max_y \langle y, Ax \rangle$. By @prop:ldual-minimax-inequality the first number is at most the second.

::: theorem thm:ldual-von-neumann (von Neumann's minimax theorem)
For every real $m \times n$ matrix $A$,
$$ \max_{y \in \Delta_m} \min_{x \in \Delta_n} \langle y, Ax \rangle = \min_{x \in \Delta_n} \max_{y \in \Delta_m} \langle y, Ax \rangle . $$
:::

::: lean thm:ldual-von-neumann
:::

The maxima and minima exist, since the simplices are compact and the functions are continuous. J. von Neumann proved the theorem in 1928 [@vonneumann1928a]. Chapter 5 proves it again as the duality of two linear programs, and @exr:ldual-von-neumann proves it by a separating hyperplane. The common value is the value of the game. Each player has a strategy that secures it, and no announcement can help the opponent.

*Matching pennies.* Each player shows a coin. If the two coins match, the column player pays $1$, and otherwise the row player pays $1$. So $A$ has the rows $(1, -1)$ and $(-1, 1)$. With pure strategies, $\max_i \min_j A_{ij} = -1$ and $\min_j \max_i A_{ij} = 1$, a gap of $2$: the player who announces first loses. With mixed strategies, let the row player show heads with probability $s$ and the column player with probability $r$. The expected payment is
$$ F(s, r) = sr + (1 - s)(1 - r) - s(1 - r) - (1 - s) r = (2s - 1)(2r - 1) . $$
For a fixed $s$, the column player can make it $-\lvert 2s - 1 \rvert$, so the row player secures at most $0$, with $s = \frac12$. In the same way the column player secures $0$ with $r = \frac12$. The value is $0$, and $(\frac12, \frac12)$ is a saddle point of $F$, shown in @fig:ldual-pennies.

::: figure fig:ldual-pennies {fig=c4-ldual-pennies width=0.6}
The expected payment $F(s, r) = (2s - 1)(2r - 1)$ of matching pennies on the square $[0, 1]^2$. It is positive on the two tinted squares, where the row player gains. The level curves $F = \pm \frac14$ and $F = \pm \frac12$ are hyperbolas, and the level curve $F = 0$ is the cross through the saddle point $(\frac12, \frac12)$.
:::

::: check chk:ldual-saddle
Let $F(x, y) = \sin(x + y)$ on $\mathbb{R} \times \mathbb{R}$. Compute both sides of the minimax inequality.
:::
