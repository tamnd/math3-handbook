---
title: Solving matrix games
---

@alg:lpsx-game solves every matrix game with one linear program, and the function `Solve` of the package `examples/C21/zerosum` does this in exact arithmetic. Small games can also be solved by hand. The tools are a test for optimality, symmetry, and a picture for games with two rows. In this section $A$ is an $m \times n$ matrix with the value $v = \mathrm{val}(A)$.

::: proposition prop:zsum-equalizer (Test for optimal strategies) {lean="none: no Lean tie is planned"}
1. $X^* = \{ x \in \Delta_m : x^{\mathsf T} A \ge v \mathbf 1^{\mathsf T} \}$ and $Y^* = \{ y \in \Delta_n : A y \le v \mathbf 1 \}$. They are nonempty polytopes.
2. Let $x \in X^*$ and $y \in Y^*$. Then $(A y)_i = v$ for each $i$ with $x_i > 0$, and $(x^{\mathsf T} A)_j = v$ for each $j$ with $y_j > 0$.
3. Let $x \in \Delta_m$, $y \in \Delta_n$ and $w \in \mathbb{R}$ satisfy $x^{\mathsf T} A \ge w \mathbf 1^{\mathsf T}$ and $A y \le w \mathbf 1$. Then $w = v$, $x \in X^*$ and $y \in Y^*$.
:::

::: proof
Part 1 is @def:zsum-lower-upper-value with @eq:zsum-pure-reply. The sets are given by finitely many linear inequalities and lie in a simplex, so they are polytopes, and they are nonempty by @thm:zsum-minimax. For part 2, part 1 gives $v \le x^{\mathsf T} A y \le v$, so $v = \sum_i x_i (A y)_i$ is an average of numbers $(A y)_i \le v$ with the weights $x_i$, so $(A y)_i = v$ wherever $x_i > 0$. The other half is the same. For part 3, $w \le \min_j (x^{\mathsf T} A)_j \le v \le \max_i (A y)_i \le w$, so all four numbers are equal.
:::

Part 3 is the test that we use most: to check a guess, compute $x^{\mathsf T} A$ and $A y$. Part 2 says that against an optimal strategy of the other player, each pure strategy in the support of an optimal strategy gives exactly the value. This is the support condition of Chapter 1 for zero-sum games.

::: definition def:zsum-equalizing (Equalizing strategy) {lean="none: no Lean tie is planned"}
A strategy $x \in \Delta_m$ is an **equalizing strategy** of player 1 if all entries of $x^{\mathsf T} A$ are equal. A strategy $y \in \Delta_n$ is equalizing for player 2 if all entries of $A y$ are equal.
:::

If both players have equalizing strategies, part 3 shows that they are optimal and that the common entry is the value. In hide and seek with the find probabilities $d_1, \dots, d_m > 0$, the strategy with $x_i$ proportional to $1/d_i$ is equalizing for both players, with every entry equal to $1 / \sum_k (1/d_k)$. This proves the claims of @sec:zsum-opening. An equalizing strategy of only one player need not be optimal: with the rows $(1, 0)$, $(0, 1)$ and $(0, 0)$, the third row is equalizing with the payoff $0$, while the value is $\frac12$.

::: proposition prop:zsum-symmetric (Symmetric games) {lean="none: no Lean tie is planned"}
Let $A$ be a square matrix with $A^{\mathsf T} = -A$. Then $\mathrm{val}(A) = 0$, and the two players have the same optimal strategies.
:::

::: proof
For each $x$, $x^{\mathsf T} A x = (x^{\mathsf T} A x)^{\mathsf T} = -x^{\mathsf T} A x$, so $x^{\mathsf T} A x = 0$. Thus $\min_y x^{\mathsf T} A y \le 0$ for each $x$, and $v \le 0$. In the same way $\max_x x^{\mathsf T} A y \ge y^{\mathsf T} A y = 0$, and $v \ge 0$. A strategy $x$ is optimal for player 1 when $x^{\mathsf T} A y \ge 0$ for all $y$. Since $x^{\mathsf T} A y = -y^{\mathsf T} A x$, this holds exactly when $y^{\mathsf T} A x \le 0$ for all $y$, that is, when $x$ is optimal for player 2.
:::

A game in which the two players have the same strategies and exchange the roles fairly has such a matrix, and the proposition says that the game is fair.

::: example ex:zsum-morra (Two-finger Morra)
Each player shows one or two fingers and at the same time calls a guess of the number of fingers of the other player. If exactly one player guesses right, the other player pays him the total number of fingers shown; otherwise nobody pays. A strategy is a pair (show, guess). With the order $(1, 1)$, $(1, 2)$, $(2, 1)$, $(2, 2)$,
$$ A = \begin{pmatrix} 0 & 2 & -3 & 0 \\ -2 & 0 & 0 & 3 \\ 3 & 0 & 0 & -4 \\ 0 & -3 & 4 & 0 \end{pmatrix} . $$
Here $A^{\mathsf T} = -A$, so the value is $0$. Let $x = (0, p, 1 - p, 0)$. Then $x^{\mathsf T} A = (3 - 5p, 0, 0, 7p - 4)$, which is $\ge 0$ exactly when $\frac47 \le p \le \frac35$. By part 1 of @prop:zsum-equalizer each of these strategies is optimal, and by @prop:zsum-symmetric for both players. So a good player shows one finger and guesses two, or shows two and guesses one, with the probability of the first between $\frac47$ and $\frac35$. Here the optimal sets are not single points.
:::

## Games with two rows

When $m = 2$, write $x = (t, 1 - t)$ with $t \in [0, 1]$. Against column $j$, player 1 gets $L_j(t) = t a_{1j} + (1 - t) a_{2j}$, a line in $t$. By @eq:zsum-pure-reply, the strategy $x$ guarantees the lower envelope $g(t) = \min_j L_j(t)$, and $v = \max_t g(t)$. The function $g$ is concave and piecewise linear, so its maximum is at $t = 0$, at $t = 1$ or where two lines cross. The lines through the top point show which columns player 2 should mix.

::: example ex:zsum-two-by-four (A $2 \times 4$ game)
Let
$$ A = \begin{pmatrix} 0 & 3 & 2 & 5 \\ 4 & 1 & 3 & 0 \end{pmatrix} , $$
so $L_1 = 4 - 4t$, $L_2 = 1 + 2t$, $L_3 = 3 - t$ and $L_4 = 5t$. @fig:zsum-two-by-n shows the envelope. Its top is at $t = \frac12$, where $L_1$ and $L_2$ cross with the value $2$, while $L_3 = L_4 = \frac52$ there. So we guess that player 2 mixes the columns $1$ and $2$, and the equation $3 (1 - q) = 4q + (1 - q)$ that equalizes the two rows gives $q = \frac13$. For $x = (\frac12, \frac12)$ and $y = (\frac13, \frac23, 0, 0)$,
$$ x^{\mathsf T} A = \left( 2, 2, \tfrac52, \tfrac52 \right) , \qquad A y = (2, 2)^{\mathsf T} , $$
so by part 3 of @prop:zsum-equalizer the value is $2$ and both strategies are optimal.
:::

::: figure fig:zsum-two-by-n {fig=c21-zsum-two-by-n width=0.7}
The four lines $L_j(t)$ of @ex:zsum-two-by-four and their lower envelope (accent). The top of the envelope is at $t = \frac12$ with the height $2$, where the lines of the columns $1$ and $2$ cross. This top is the value, and $x = (\frac12, \frac12)$ is the optimal strategy of player 1.
:::

The same picture solves games with two columns: then player 2 minimizes the upper envelope $\max_i$ of $m$ lines.

::: example ex:zsum-blotto (Colonel Blotto)
In a **Colonel Blotto game** two colonels divide their units among battlefields. Each field is won by the colonel with more units there, and a field with equal numbers is a draw. The payoff to colonel A is the number of fields that he wins minus the number that he loses. Let A have $3$ units and B have $2$ units on two fields. The strategies of A are $(3, 0)$, $(2, 1)$, $(1, 2)$, $(0, 3)$, and those of B are $(2, 0)$, $(1, 1)$, $(0, 2)$. The matrix is
$$ A = \begin{pmatrix} 1 & 0 & 0 \\ 1 & 1 & 0 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{pmatrix} . $$
The second row is at least the first, and the third is at least the fourth, so A loses nothing if he never puts all units on one field. Once these two rows are gone, the middle column is at least the other two, so B should not split his units. For $x = (0, \frac12, \frac12, 0)$ and $y = (\frac12, 0, \frac12)$ we get $x^{\mathsf T} A = (\frac12, 1, \frac12)$ and $A y = \frac12 \mathbf 1$. So the value is $\frac12$. The stronger colonel wins on average, but B keeps him to half a field by putting all his units on one field chosen with a fair coin.
:::

::: check chk:zsum-solving
1. Show that $x = (\frac12, \frac12)$ is equalizing for both players in matching pennies, and conclude that it is optimal.
2. In @ex:zsum-two-by-four, why does player 2 never use the columns $3$ and $4$ in an optimal strategy?
3. Find the value of the symmetric game rock, paper, scissors.
:::
