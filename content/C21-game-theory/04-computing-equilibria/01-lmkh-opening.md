---
title: Equilibria by hand
---

Take the bimatrix game (@def:sgam-bimatrix-game) with the payoff matrices
$$ A = \begin{pmatrix} 3 & 2 & 3 \\ 2 & 2 & 4 \\ 0 & 4 & 2 \end{pmatrix}, \qquad B = \begin{pmatrix} 3 & 4 & 1 \\ 3 & 3 & 4 \\ 3 & 2 & 4 \end{pmatrix}. $$ {#eq:lmkh-opening-game}
The row player picks a row and gets the entry of $A$; the column player picks a column and gets the entry of $B$. We want all Nash equilibria (@def:sgam-nash-equilibrium). By the support condition (@prop:sgam-support), a pair $(x, y)$ of mixed strategies is an equilibrium exactly when two conditions hold. Every row in the support of $x$ is a best response to $y$, and every column in the support of $y$ is a best response to $x$.

So we guess the supports, as in @sec:sgam-nash. Suppose the row player uses the rows $1$ and $3$, and the column player the columns $1$ and $2$. Then the column player must be indifferent between her two columns against $x$:
$$ 3 x_1 + 3 x_3 = 4 x_1 + 2 x_3 , $$
so $x_3 = x_1$ and $x = (\frac12, 0, \frac12)$. The row player must be indifferent between his two rows against $y$:
$$ 3 y_1 + 2 y_2 = 0 y_1 + 4 y_2 , $$
so $3 y_1 = 2 y_2$ and $y = (\frac25, \frac35, 0)$. Now check the strategies outside the supports. Against $y$ the rows give $\frac{12}5$, $2$ and $\frac{12}5$, so row $2$ is worse. Against $x$ the columns give $3$, $3$ and $\frac52$, so column $3$ is worse. So $(x, y)$ is an equilibrium, with the payoffs $\frac{12}5$ and $3$.

The same steps with all three rows and all three columns give $x = (\frac13, \frac13, \frac13)$ and $y = (\frac14, \frac12, \frac14)$. Here $A y = \frac52 \mathbf 1$, and each column of $B$ sums to $9$, so $B^{\mathsf T} x = 3 \cdot \mathbf 1$. Every strategy is a best response, and this is a second equilibrium. The third is pure: row $2$ and column $3$, with the payoffs $4$ and $4$. Row $2$ is the best row against column $3$, and column $3$ is the best column against row $2$.

For the supports $\{ 1, 2 \}$ and $\{ 1, 2 \}$ the equations give $x_1 = 0$, so no strategy has this support, and the pair fails. Other pairs fail in the check of the strategies outside the supports. @fig:lmkh-opening marks the $19$ pairs of supports of equal size and the three that carry an equilibrium. @sec:lmkh-supports proves that in a game like this one no other pairs need a test: the supports of an equilibrium have equal size, and each pair carries at most one equilibrium. So the game has exactly three equilibria.

This method is correct, but its cost is high. An $n \times n$ game has
$$ \sum_{k = 1}^{n} \binom{n}{k}^2 = \binom{2n}{n} - 1 $$
pairs of nonempty supports of equal size, and $\binom{2n}{n} \ge 4^n / (2n + 1)$, since it is the largest of the $2n + 1$ terms of the binomial sum for $(1 + 1)^{2n}$. For $n = 20$ this is more than $10^{11}$ pairs. Two questions follow, and they organize the chapter. Is there a method that does not try all supports? And how hard is the search in the worst case, measured by the size of the game?

The first answer is yes, for one equilibrium: the Lemke-Howson algorithm of @sec:lmkh-algorithm walks from a start point to an equilibrium and never looks at most of the supports. For the game @eq:lmkh-opening-game it has six start choices, and from each of them it reaches an equilibrium in at most five steps. It never reaches the equilibrium with full supports. The second answer is the class PPAD of @sec:lmkh-ppad. It does not say that the search is hard. It says that the search is as hard as a whole class of problems for which no fast method is known.

::: check chk:lmkh-opening
1. In the game @eq:lmkh-opening-game, is row $1$ and column $1$ an equilibrium?
2. How many pairs of supports of equal size does a $2 \times 2$ game have?
3. In the equilibrium with full supports, which payoff does each player get?
:::
