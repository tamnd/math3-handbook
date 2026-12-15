---
title: Fair games
---

Mai and Leo toss two coins. Mai gets a point when the coins show the same face, and Leo gets a point when they show different faces. Leo is not happy. He sees three results, two heads, two tails and one of each, and two of them are good for Mai. Is the game fair to Leo?

## Equal chances to win

::: definition def:fair-game (Fair game) {lean="none: the school name for a game in which the players have equal probabilities of winning"}
A **fair game** is a game in which every player has the same probability of winning. A game that is not fair is unfair.
:::

A game can also end in a draw, when nobody wins. The definition compares only the probabilities of winning.

The table of two coins has four equally likely outcomes: HH, HT, TH and TT. Mai wins with HH and TT, and Leo wins with HT and TH. Each player wins with the probability $\tfrac{2}{4} = \tfrac{1}{2}$, so the game is fair. Leo's three results are not equally likely, because "one of each" contains two outcomes.

::: proposition prop:fair-half (Two players and one winner)
Suppose that each game of two players has exactly one winner. Then the game is fair exactly when each player wins with the probability $\tfrac{1}{2}$.
:::

::: proof
Leo wins exactly when Mai does not win, so "Leo wins" is the complementary event of "Mai wins". By @sec:prb-not, $P(\text{Leo wins}) = 1 - P(\text{Mai wins})$. If the game is fair, the two probabilities are equal; call them $p$. Then $p = 1 - p$, so $2 \times p = 1$ and $p = \tfrac{1}{2}$. If, on the other hand, Mai wins with the probability $\tfrac{1}{2}$, then Leo wins with $1 - \tfrac{1}{2} = \tfrac{1}{2}$, and the game is fair.
:::

::: example ex:fair-sum (An example: even and odd sums)
Two dice are rolled. Mai wins when the sum is even, and Leo wins when it is odd. In each row of the table of two dice, the second die runs from 1 to 6, so the sums are even and odd in turn. Each row has 3 even sums and 3 odd sums. So 18 of the 36 pairs give an even sum, and Mai wins with the probability $\tfrac{18}{36} = \tfrac{1}{2}$. By @prop:fair-half the game is fair.
:::

::: example ex:fair-product (A non-example: even and odd products)
Now Mai wins when the product of the two dice is even, and Leo wins when it is odd. A product is odd only when both numbers are odd. By the product rule there are $3 \times 3 = 9$ such pairs, so 27 pairs give an even product, as @fig:fair-opening shows. Mai wins with the probability $\tfrac{27}{36} = \tfrac{3}{4}$, and Leo with $\tfrac{1}{4}$. The game is not fair.
:::

## Games with draws

Mai and Leo look for a fair game with the two spinners of @fig:fair-spin-sums. Each spinner has four equal parts with the numbers 1 to 4.

::: figure fig:fair-spin-sums {fig=s13-fair-spin-sums width=0.9}
Two spinners with four equal parts, and the table of the 16 sums. Mai wins with a sum of 6 or more (shaded), and Leo wins with a sum of 4 or less (white). A sum of 5 is a draw (circled).
:::

::: example ex:fair-spinners (A game with draws)
Each player spins one spinner, and they add the two numbers. Mai wins with a sum of 6 or more, Leo wins with a sum of 4 or less, and a sum of 5 is a draw. Is the game fair?

Step 1. By the product rule, the table of outcomes has $4 \times 4 = 16$ equally likely pairs.

Step 2. Count the cells of each player. The sums 6, 7 and 8 fill $3 + 2 + 1 = 6$ cells, and the sums 2, 3 and 4 fill $1 + 2 + 3 = 6$ cells. The sum 5 fills the other 4 cells.

Step 3. Mai and Leo each win with the probability $\tfrac{6}{16} = \tfrac{3}{8}$, so the game is fair. A draw comes with the probability $\tfrac{4}{16} = \tfrac{1}{4}$.
:::

Here each player wins with the probability $\tfrac{3}{8}$, not $\tfrac{1}{2}$. @prop:fair-half does not apply, because a game can end with no winner. If a draw counted as a win for Leo, he would win with $\tfrac{10}{16}$ and the game would be unfair.

::: pitfall pit:fair-kinds (Kinds of results are not outcomes)
Leo counted three kinds of results for two coins, and Mai counted two kinds of products. Kinds of results are not always equally likely. To decide whether a game is fair, list the equally likely outcomes in a table or a tree, and count the outcomes of each player.
:::

::: check chk:fair-game
1. Mai and Leo roll one die. Mai wins with 1, 2 or 3, and Leo with 4, 5 or 6. Is the game fair?
2. Mai and Leo roll one die. Mai wins with 1 or 2, Leo wins with 6, and the other numbers are draws. Is the game fair?
3. Three coins are tossed. Mai wins when there are more heads than tails, and Leo when there are more tails than heads. Is the game fair?
4. Two dice are rolled. Mai wins when they show the same number, and Leo when they show different numbers. Find the probability that Mai wins. Is the game fair?
:::
