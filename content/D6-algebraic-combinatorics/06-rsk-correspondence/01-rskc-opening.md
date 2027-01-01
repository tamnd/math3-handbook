---
title: A game with cards
---

Take eight cards with the numbers $3, 1, 4, 1, 5, 9, 2, 6$ and deal them one after another. Each card goes into row $1$ of a growing table by one rule. If no card of row $1$ is greater than the new card, the new card goes to the end of the row. Otherwise the new card takes the place of the leftmost card that is greater, and that card moves to row $2$ by the same rule. There it can push a card into row $3$, and so on. @fig:rskc-game shows the rows after each card.

::: figure fig:rskc-game {fig=d6-rskc-game width=0.97}
The rows after each of the eight cards $3, 1, 4, 1, 5, 9, 2, 6$. The shaded cells are those whose card changed in that step, and the lowest shaded cell is the new one. After the last card the rows are $1\,1\,2\,6$ and $3\,4\,5\,9$.
:::

Three steps need a closer look. The fourth card is $1$, and row $1$ holds $1\,4$. The leftmost card greater than $1$ is $4$, so the new card takes its place and $4$ moves to row $2$. There no card is greater than $4$, so $4$ goes to the end of row $2$. The seventh card $2$ takes the place of $5$ in the row $1\,1\,5\,9$, and $5$ goes to the end of row $2$. The last card $6$ pushes out $9$, and $9$ goes to the end of row $2$.

Two facts stand out at the end, and they hold after every step of the figure.

1. Each row increases weakly from left to right, and each column increases strictly from top to bottom. So the table is a semistandard tableau.
2. Row $1$ has four cards. The longest subsequences of $3\,1\,4\,1\,5\,9\,2\,6$ that never go down also have four cards, for example $1, 1, 5, 9$.

Row $1$ itself is $1\,1\,2\,6$, and here it is also a subsequence that never goes down. This is luck. For the cards $2, 3, 1$ the game ends with the rows $1\,3$ and $2$. But $1, 3$ is not a subsequence of $2\,3\,1$, since the card $1$ comes last. So row $1$ gives the right length, but in general not a subsequence of that length. Why is the length right? @thm:rskc-schensted answers this question, and @thm:rskc-greene explains the other rows too.

Now keep a record of the game. When the $k$-th card creates a new cell, write $k$ into that cell of a second table. Let $(i, j)$ be the cell in row $i$ and column $j$. The cells appear in the order $(1, 1)$, $(2, 1)$, $(1, 2)$, $(2, 2)$, $(1, 3)$, $(1, 4)$, $(2, 3)$, $(2, 4)$. So the record has the rows $1\,3\,5\,6 \mid 2\,4\,7\,8$. It is a standard tableau of the same shape as the table of cards.

The two tables together give back the cards. The entry $8$ of the record is in the cell $(2, 4)$, so the last card created this cell. The card $9$ in it came from row $1$. There it was pushed out by the last card, which took its place. That card is the rightmost card of row $1$ that is less than $9$, the card $6$. So the last card was $6$, and before it the rows were $1\,1\,2\,9 \mid 3\,4\,5$. The same step, repeated, gives back all cards in reverse order.

So the game matches each sequence of cards with a pair of tableaux of the same shape, and the match can be undone. This chapter studies this match. @sec:rskc-insertion states the rule exactly and proves the first fact. @sec:rskc-robinson-schensted proves the second fact and extends the game to words, and @sec:rskc-rsk extends it to matrices with entries in $\mathbb{N}$. Then the count of the pairs gives the Cauchy identity (@thm:schf-cauchy) again. @sec:rskc-symmetry shows what happens when the roles of the places and the numbers are exchanged. The last three sections count subsequences with the help of the tableaux.

::: check chk:rskc-opening
1. Play the game with the cards $2, 7, 1, 8, 2, 8$. Which rows do you get?
2. Find a longest subsequence of $2\,7\,1\,8\,2\,8$ that never goes down, and compare its length with the length of row $1$.
3. Write down the record of the game in item 1.
:::
