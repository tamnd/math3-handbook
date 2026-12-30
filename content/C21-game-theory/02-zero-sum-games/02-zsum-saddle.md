---
title: Values and saddle points
---

We start with games of any kind, finite or infinite, because the later sections need this generality.

::: definition def:zsum-zero-sum-game (Zero-sum game) {lean="none: no Lean tie is planned"}
A **zero-sum game** of two players is a triple $(X, Y, u)$ of two nonempty sets $X$ and $Y$ and a function $u \colon X \times Y \to \mathbb{R}$. Player 1 chooses $x \in X$, player 2 chooses $y \in Y$ at the same time, and player 2 pays $u(x, y)$ to player 1. The **mixed game** of an $m \times n$ matrix $A$ is the zero-sum game $(\Delta_m, \Delta_n, u)$ with $u(x, y) = x^{\mathsf T} A y$.
:::

So player 1 wants $u$ large and player 2 wants $u$ small. A finite game in which the payoffs add to zero is a bimatrix game $(A, -A)$, and its mixed extension is the mixed game of $A$. The matrix games of @def:lpsx-matrix-game are mixed games in this sense, but C4 writes $P$ for the matrix, $y \in \Delta_m$ for the row player and $x \in \Delta_n$ for the column player. We write $A$, $x$ for the row player and $y$ for the column player, and we change to the C4 letters only when we quote C4.

::: definition def:zsum-lower-upper-value (Lower value, upper value and value) {lean="none: no Lean tie is planned"}
Let $(X, Y, u)$ be a zero-sum game. Its **lower value** and its **upper value** are
$$ \underline{v} = \sup_{x \in X} \inf_{y \in Y} u(x, y) , \qquad \overline{v} = \inf_{y \in Y} \sup_{x \in X} u(x, y) , $$ {#eq:zsum-values}
numbers in $[-\infty, \infty]$. If $\underline{v} = \overline{v}$ and this number $v$ is finite, then $v$ is the **value of the game**, and we say that the game has a value. Then $x^* \in X$ is an **optimal strategy** of player 1 if $\inf_y u(x^*, y) = v$, and $y^* \in Y$ is an optimal strategy of player 2 if $\sup_x u(x, y^*) = v$. We write $X^*$ and $Y^*$ for the sets of optimal strategies.
:::

The strategy $x$ guarantees player 1 the amount $\inf_y u(x, y)$ against every choice of player 2. So the lower value is the supremum of what player 1 can guarantee, and in the same way the upper value is the infimum of what player 2 can hold player 1 to. Always
$$ \underline{v} \le \overline{v} . $$ {#eq:zsum-lower-upper}
This is @prop:ldual-minimax-inequality with the letters $x$ and $y$ exchanged and $F(y, x) = u(x, y)$. In words: what player 1 can guarantee is at most what player 2 can hold him to.

::: definition def:zsum-saddle-point (Saddle point of a game) {lean="none: no Lean tie is planned"}
A **saddle point of a game** $(X, Y, u)$ is a pair $(x^*, y^*) \in X \times Y$ with
$$ u(x, y^*) \le u(x^*, y^*) \le u(x^*, y) \qquad \text{for all } x \in X , \ y \in Y . $$ {#eq:zsum-saddle}
:::

So $x^*$ is a best response to $y^*$ and $y^*$ is a best response to $x^*$: a saddle point is a pure [[nash-equilibrium|Nash equilibrium]] of the game with the payoffs $u$ and $-u$. The name has nothing to do with the critical points of calculus that are not extrema. It comes from the shape of the graph of $u$ near $(x^*, y^*)$: up in one direction and down in the other.

::: proposition prop:zsum-saddle (Saddle points and values) {lean="none: no Lean tie is planned"}
Let $(X, Y, u)$ be a zero-sum game.

1. The game has a saddle point if and only if it has a value and both players have optimal strategies.
2. In that case, the set of saddle points is $X^* \times Y^*$, and $u(x^*, y^*) = v$ at each saddle point.
:::

::: proof
Let $(x^*, y^*)$ be a saddle point, and let $c = u(x^*, y^*)$. By the right inequality of @eq:zsum-saddle, $\inf_y u(x^*, y) \ge c$, and $y = y^*$ shows that the infimum is $c$. So $\underline{v} \ge c$. In the same way $\sup_x u(x, y^*) = c$ and $\overline{v} \le c$. With @eq:zsum-lower-upper, $\underline{v} = \overline{v} = c$. So the game has the value $c$, and $x^* \in X^*$ and $y^* \in Y^*$.

Conversely, let the game have the value $v$, and let $x^* \in X^*$ and $y^* \in Y^*$. For all $x$ and $y$,
$$ u(x, y^*) \le \sup_{x'} u(x', y^*) = v = \inf_{y'} u(x^*, y') \le u(x^*, y) . $$
With $x = x^*$ and $y = y^*$ this gives $u(x^*, y^*) = v$, and then it is @eq:zsum-saddle. So every pair in $X^* \times Y^*$ is a saddle point, and by the first paragraph every saddle point lies in $X^* \times Y^*$ and has the payoff $v$.
:::

So all saddle points give the same payoff, and saddle points can be combined: if $(x, y)$ and $(x', y')$ are saddle points, so are $(x, y')$ and $(x', y)$. This is false for the equilibria of general games, as the battle of the sexes of Chapter 1 shows.

::: example ex:zsum-pure-saddle (A pure saddle point)
Let $X = Y = \{ 1, 2, 3 \}$ and $u(i, j) = a_{ij}$ with
$$ A = \begin{pmatrix} 4 & 1 & 3 \\ 2 & 0 & 1 \\ 5 & 1 & 2 \end{pmatrix} . $$
The row minima are $1$, $0$ and $1$, so $\underline{v} = 1$. The column maxima are $5$, $1$ and $3$, so $\overline{v} = 1$. The game has the value $1$ with $X^* = \{ 1, 3 \}$ and $Y^* = \{ 2 \}$, and the saddle points are $(1, 2)$ and $(3, 2)$: the entries that are the smallest in their row and the largest in their column.
:::

Most games have no saddle point in pure strategies. In matching pennies, with $A = \begin{pmatrix} 1 & -1 \\ -1 & 1 \end{pmatrix}$, every row has the minimum $-1$ and every column has the maximum $1$, so $\underline{v} = -1 < 1 = \overline{v}$. The player who must move first, or whose choice is known, loses. In the mixed game the coins $x = y = (\frac12, \frac12)$ give $u(x, y') = u(x', y) = 0$ for all $x'$ and $y'$, so they form a saddle point and the value is $0$. The next section shows that this always happens in mixed games.

::: check chk:zsum-saddle
1. Find $\underline{v}$ and $\overline{v}$ for the pure game with $A = \begin{pmatrix} 3 & 0 \\ 1 & 2 \end{pmatrix}$.
2. Why does the game $X = Y = \mathbb{N}$ with $u(x, y) = x$ have no value?
:::
