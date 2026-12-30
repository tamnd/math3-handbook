---
title: Games with two strategies each
---

A game of two players with two strategies each can be solved completely by hand. The solution shows a pattern that holds much more generally: a game in general position has an odd number of equilibria.

Let $(A, B)$ be a $2 \times 2$ bimatrix game. Let the row player play row $1$ with probability $p$, and the column player play column $1$ with probability $q$. Put
$$ e_1 = a_{11} - a_{21} , \quad f_1 = a_{12} - a_{22} , \quad e_2 = b_{11} - b_{12} , \quad f_2 = b_{21} - b_{22} . $$
The advantage of row $1$ over row $2$ for the row player, and of column $1$ over column $2$ for the column player, are
$$ d_1(q) = e_1 q + f_1 (1 - q) , \qquad d_2(p) = e_2 p + f_2 (1 - p) . $$ {#eq:sgam-advantage}
The best responses follow from the signs: the row player takes $p = 1$ if $d_1(q) > 0$, $p = 0$ if $d_1(q) < 0$, and any $p$ if $d_1(q) = 0$; in the same way for the column player with $d_2(p)$. @fig:sgam-two-by-two draws the two graphs of the best responses in the square of the pairs $(p, q)$, and the equilibria are the points where they meet.

::: figure fig:sgam-two-by-two {fig=c21-sgam-two-by-two width=0.9}
The best responses of the row player (ink) and of the column player (accent) in the square of the pairs $(p, q)$. Here $p$ and $q$ are the probabilities of the first row and of the first column. (a) The battle of the sexes, with the equilibria $(0, 0)$, $(\frac23, \frac13)$ and $(1, 1)$. (b) Matching pennies, with the single equilibrium $(\frac12, \frac12)$.
:::

::: proposition prop:sgam-two-by-two-odd (Equilibria of $2 \times 2$ games) {lean="none: no Lean tie is planned"}
Let $(A, B)$ be a $2 \times 2$ bimatrix game with $e_1$, $f_1$, $e_2$ and $f_2$ all nonzero.

1. The pure profile $(1, 1)$ is an equilibrium if and only if $e_1 > 0$ and $e_2 > 0$, and $(1, 2)$ if and only if $f_1 > 0$ and $e_2 < 0$. The profile $(2, 1)$ is an equilibrium if and only if $e_1 < 0$ and $f_2 > 0$, and $(2, 2)$ if and only if $f_1 < 0$ and $f_2 < 0$.
2. An equilibrium in which some player mixes exists if and only if $e_1 f_1 < 0$ and $e_2 f_2 < 0$. It is unique, with
$$ p^* = \frac{f_2}{f_2 - e_2} , \qquad q^* = \frac{f_1}{f_1 - e_1} . $$
3. The game has one or three equilibria, and three exactly when $e_1 f_1 < 0$, $e_2 f_2 < 0$ and $e_1 e_2 > 0$.
:::

::: proof
Part 1. Row $1$ is the unique best response to column $1$ if $a_{11} > a_{21}$, that is $e_1 > 0$, and row $2$ is if $e_1 < 0$. Column $1$ is the unique best response to row $1$ if $e_2 > 0$. This gives the test for $(1, 1)$, and the other three tests follow in the same way from $f_1$, $e_2$ and $f_2$.

Part 2. If the row player mixes, $0 < p < 1$, then by @prop:sgam-support he is indifferent: $d_1(q) = 0$. As $d_1(0) = f_1 \ne 0$ and $d_1(1) = e_1 \ne 0$, this needs $0 < q < 1$, so the column player mixes too, and then $d_2(p) = 0$ in the same way. The same argument with the players exchanged starts from a column player who mixes. So in such an equilibrium both players mix. The affine function $d_1$ has a zero in $(0, 1)$ if and only if $e_1$ and $f_1$ have opposite signs, and then the zero is $q^*$. In the same way $d_2$ has the zero $p^* \in (0, 1)$ if and only if $e_2 f_2 < 0$. Conversely, $(p^*, q^*)$ makes both players indifferent, so it is an equilibrium by @prop:sgam-support.

Part 3. If $e_1 f_1 > 0$, row $1$ (if both are positive) or row $2$ (if both are negative) is strictly dominant. By part 1 no pure equilibrium uses the other row, and exactly one column completes the dominant row to one, as $e_2 \ne 0$ and $f_2 \ne 0$. By part 2 there is no other equilibrium. The case $e_2 f_2 > 0$ is the same. Let $e_1 f_1 < 0$ and $e_2 f_2 < 0$, so part 2 gives one mixed equilibrium. If $e_1 > 0$, then $f_1 < 0$, and part 1 leaves only $(1, 1)$, which needs $e_2 > 0$, and $(2, 2)$, which needs $f_2 < 0$. If $e_2 > 0$, then $f_2 < 0$, and both are equilibria; if $e_2 < 0$, neither is. The case $e_1 < 0$ is the same with $(1, 2)$ and $(2, 1)$. So the count is three when $e_1 e_2 > 0$ and one when $e_1 e_2 < 0$.
:::

In the battle of the sexes $e_1 = 2$, $f_1 = -1$, $e_2 = 1$ and $f_2 = -2$. Part 2 gives $p^* = \frac23$ and $q^* = \frac13$, and part 3 gives three equilibria. In matching pennies $e_1 = 2$, $f_1 = -2$, $e_2 = -2$ and $f_2 = 2$, so $e_1 e_2 < 0$ and the fair coins are the only equilibrium. In the prisoner's dilemma $e_1 = -2$ and $f_1 = -1$, so row $D$ is dominant.

The hypothesis that $e_1$, $f_1$, $e_2$ and $f_2$ are nonzero matters. In the game with $A = B = 0$ every profile is an equilibrium. Chapter 4 shows, with the Lemke-Howson algorithm, that every nondegenerate bimatrix game has an odd number of equilibria.

::: check chk:sgam-two-by-two
1. Compute $e_1$, $f_1$, $e_2$ and $f_2$ for the game of chicken with the payoffs $(6, 6)$, $(2, 7)$, $(7, 2)$ and $(0, 0)$, with row and column $1$ the strategy that swerves. How many equilibria does it have?
2. Draw the best responses of the prisoner's dilemma in the square. Where do they meet?
3. Give a $2 \times 2$ game with $e_1 = 0$ that has infinitely many equilibria.
:::
