---
title: Comparing and ordering big numbers
---

To compare big numbers, we use the places again.

## More digits, greater number

Which is greater, $98\,765$ or $102\,345$? The first number has big digits, but it has only five digits. The second number has six digits. Look at the two numbers on the number line in @fig:s4-grp-more-digits.

::: figure fig:s4-grp-more-digits {fig=s4-grp-more-digits width=1}
A number line from 0 to $200\,000$. All the five-digit numbers are less than $100\,000$. All the six-digit numbers are from $100\,000$ on. So $98\,765$ is to the left of $102\,345$.
:::

::: proposition prop:grp-more-digits (More digits, greater number)
Take two whole numbers that do not start with 0. If one number has more digits than the other, then it is the greater number.
:::

::: proof (Why it works)
Every five-digit number is at most $99\,999$, so it is less than $100\,000$. Every six-digit number is at least $100\,000$. So every six-digit number is to the right of every five-digit number on the number line, as in @fig:s4-grp-more-digits. The same is true for any two lengths: a number with more digits has a digit in a place that the shorter number does not have.
:::

::: pitfall pit:grp-first-digit (Count the digits first)
Kim compares $98\,765$ and $102\,345$. She looks at the first digits, 9 and 1, and says that $98\,765$ is greater. But the first digits are not in the same place. The 9 is worth $90\,000$, and the 1 is worth $100\,000$. Count the digits first, or line up the numbers at the right.
:::

## Same number of digits: compare from the left

Lan and Ben count the steps on a long walk. Lan has $346\,012$ steps and Ben has $345\,678$ steps. Both numbers have six digits. Put them in one chart, one under the other, as in @fig:s4-grp-compare.

::: figure fig:s4-grp-compare {fig=s4-grp-compare width=1}
Lan's $346\,012$ over Ben's $345\,678$. From the left, the hundred thousands are the same and the ten thousands are the same. The first place that is not the same is the thousands: 6 is greater than 5.
:::

Start at the left, at the biggest place. The hundred thousands are 3 and 3: the same. The ten thousands are 4 and 4: the same. The thousands are 6 and 5. Here the numbers are not the same, and $6 > 5$. So $346\,012 > 345\,678$, and Lan has more steps.

Why do the other places not matter? Lan has at least $346\,000$ steps. Ben has fewer than $346\,000$, because his first three digits are 345. The places on the right are worth less than one thousand together.

::: example ex:grp-compare (Which is greater?)
Put $>$ or $<$ between $5\,090\,300$ and $5\,089\,999$.

*Answer.* Both have seven digits. The millions are 5 and 5, the same. The hundred thousands are 0 and 0, the same. The ten thousands are 9 and 8, and $9 > 8$. So $5\,090\,300 > 5\,089\,999$. The many 9s on the right do not matter.
:::

## Putting big numbers in order

To order several numbers, compare them two at a time. @fig:s4-grp-order shows four towns on a number line. Town A has $45\,230$ people, town B has $54\,320$, town C has $45\,032$ and town D has $50\,400$.

::: figure fig:s4-grp-order {fig=s4-grp-order width=1}
Four towns on a number line from $40\,000$ to $60\,000$. From the left: C ($45\,032$), A ($45\,230$), D ($50\,400$), B ($54\,320$).
:::

::: example ex:grp-order (Order the towns)
Put the four towns in order from the smallest to the biggest.

*Answer.* All four numbers have five digits, so look at the ten thousands. A and C have 4 ten thousands, and B and D have 5. So A and C are the two smallest. For A and C, the thousands are 5 and 5, the same, and the hundreds are 2 and 0. So C is less than A. For B and D, the thousands are 4 and 0, so D is less than B. The order is C, A, D, B, as on the line.
:::

## Game: Biggest number

A game for two or three players. You need ten cards with the digits 0 to 9, and a board of six places for each player, as in @fig:s4-grp-game.

1. Mix the cards and put them face down.
2. Take turns. Turn over one card. Each player writes the digit in one empty place on the board. You cannot move a digit later.
3. Put the card back and mix the cards again. Play until all six places are full.
4. Each player reads the number aloud. The greatest number wins the round.

::: figure fig:s4-grp-game {fig=s4-grp-game width=0.9}
(a) The six digits that came up in one round. (b) The greatest number that they can make, $975\,310$: the digits from the biggest to the smallest.
:::

A 9 goes in the left place, because that place is worth the most, and a 0 goes in the right place. But is a 6 big enough to go far to the left? For a new game, try to make the smallest number. A 0 cannot go first.

::: check chk:grp-compare
1. Which is greater, $99\,999$ or $100\,001$? Why?
2. Put $>$ or $<$ between $703\,519$ and $730\,159$.
3. Order from the smallest: $62\,500$, $26\,500$, $65\,200$, $56\,200$.
:::
