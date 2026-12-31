---
title: Three bundles of grain
---

The eighth chapter of the Nine Chapters opens with a problem about grain. In Mikami's English of 1913 it begins [@mikami1913, p. 18]:

> There are three classes of corn, of which three bundles of the first class, two of the second and one of the third make 39 measures.

Two bundles of the first class, three of the second and one of the third make 34 measures. One, two and three bundles make 26 measures. The problem asks for the measures of grain in one bundle of each class. Let $x$, $y$ and $z$ be these three numbers. Then
$$ 3x + 2y + z = 39, \qquad 2x + 3y + z = 34, \qquad x + 2y + 3z = 26. $$ {#eq:cnin-grain}
Before you read on, solve the system in your own way. A1 solves it by elimination on rows (@ex:nine-chapters).

## The board

The Nine Chapters write no equations. The numbers of one condition stand in one column of a board, from top to bottom, and the number of measures stands at the foot. Mikami prints the board with the first condition in the right column and the third in the left [@mikami1913, p. 18]. Two pages later he adds a remark (p. 20):

> The Chinese manipulation appears however without doubt to have been carried on with the calculating pieces, not in a written scheme.

So the board of @fig:cnin-board is our picture of the numbers, not a page of a book.

The rule works on whole columns. Its first move uses the right column, whose top number is 3, to clear the top of the other two:

1. multiply the middle column $(2, 3, 1, 34)$ by 3 and take away the right column twice: $(6, 9, 3, 102) - (6, 4, 2, 78) = (0, 5, 1, 24)$;
2. multiply the left column $(1, 2, 3, 26)$ by 3 and take away the right column once: $(0, 4, 8, 39)$.

The second move uses the new middle column, with 5 in the second place. Five times the left column, less four times the middle column, gives $(0, 0, 36, 99)$. Now the left column says $36z = 99$, so $z = 11/4$. The middle column says $5y + z = 24$, so $y = 17/4$, and the right column gives $3x = 39 - 2y - z = 111/4$, so $x = 37/4$. In measures,
$$ x = 9\tfrac14, \qquad y = 4\tfrac14, \qquad z = 2\tfrac34, $$
and these are the numbers that Mikami's translation gives (p. 20). Every number on the board stays an integer until the last division. That is the point of the cross multiplication: a column is multiplied by the pivot before the subtraction, so no fraction appears.

## What the chapter asks

The board is an algorithm with a proof hidden in it. In @sec:cnin-fangcheng we prove that its moves are row operations on the transposed system, and so always give the solution when there is one. The same pattern runs through the chapter. A text gives a rule with numbers. We state the rule in modern terms and prove it, and then we ask what the restatement leaves out. @sec:cnin-nine-chapters says how the Nine Chapters reached us, and @sec:cnin-liu-hui turns to Liu Hui's circle and Zu Chongzhi's values of $\pi$. @sec:cnin-remainders and @sec:cnin-kuttaka treat remainders in China and in India. @sec:cnin-zero reads Brahmagupta's zero and the dates of the Bakhshali manuscript, and @sec:cnin-bhavana his work on $x^2 - Ny^2 = 1$. @sec:cnin-kerala ends with the Kerala series for $\pi/4$.

::: check chk:cnin-opening

1. Check that $(37/4, 17/4, 11/4)$ satisfies all three equations of @eq:cnin-grain.
2. In the first move, why does the rule multiply the middle column by 3 before it takes away the right column?
3. Put the second condition in the right column, and repeat the first move. Which numbers appear?

:::
