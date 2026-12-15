---
title: Comparing with absolute value
---

Two divers swim under the same boat. Mai is at $-12$ m and Leo is at $-20$ m, as in @fig:opp-depths. Who is deeper? Leo is 20 m from the surface and Mai is 12 m from it, so Leo is deeper. As heights, $-20 < -12$, so Leo's height is the smaller number. The greater distance from 0 goes with the smaller number. How can we turn this into a rule that works for all numbers?

::: figure fig:opp-depths {fig=s10-opp-depths width=0.6}
Two divers under a boat. Mai is at $-12$ m and Leo is at $-20$ m. Leo is deeper: his height has the larger [[absolute-value-as-distance|absolute value]], and it is the smaller number.
:::

## Comparing two numbers

Chapter 1 gave the rule: of two [[negative-number|negative numbers]], the one further from 0 is the smaller. With absolute values we can write this rule in a short form. @fig:opp-compare shows it for $-8$ and $-3$.

::: figure fig:opp-compare {fig=s10-opp-compare width=1}
The numbers $-8$ and $-3$. The brace from $-3$ to 0 has the length $\lvert -3 \rvert = 3$, and the brace from $-8$ to 0 has the length $\lvert -8 \rvert = 8$. The larger absolute value goes with the point further left, so $-8 < -3$.
:::

::: proposition prop:opp-compare (Comparing by absolute value)
1. Of two positive numbers, the one with the larger absolute value is the larger.
2. Of two negative numbers, the one with the larger absolute value is the smaller.
:::

::: proof
1. A positive number is its own absolute value, so for positive numbers a larger absolute value is a larger number.
2. Two negative numbers lie to the left of 0. The absolute value of each is its distance from 0. The one with the larger absolute value lies further from 0 on the left side, so it is further left. On the number line, further left means smaller.
:::

When the two numbers have different signs, you do not need absolute values at all: the negative number is the smaller. When one of them is 0, the negative number is less than 0 and the positive number is greater.

::: example ex:opp-compare (Comparing with absolute values)
Compare $-4.7$ and $-4.07$.

Step 1. Look at the signs. Both numbers are negative, so use rule 2.

Step 2. Find the absolute values. $\lvert -4.7 \rvert = 4.7$ and $\lvert -4.07 \rvert = 4.07$.

Step 3. Compare the absolute values. $4.7 = 4.70$ and $4.70 > 4.07$.

Step 4. Turn the order around for negative numbers. The number with the larger absolute value is the smaller: $-4.7 < -4.07$.
:::

::: example ex:opp-compare-non (A non-example)
Leo says: "The larger absolute value always gives the larger number, so $-9 > 2$." Rule 1 is only for positive numbers. A negative number is always less than a positive number, so $-9 < 2$, even though $\lvert -9 \rvert = 9$ is larger than $\lvert 2 \rvert = 2$.
:::

## Two answers, or none

Which numbers have the absolute value 3? They are the numbers 3 units from 0. There are two of them, one on each side, as @fig:opp-two-answers shows: $3$ and $-3$.

::: figure fig:opp-two-answers {fig=s10-opp-two-answers width=1}
The numbers with absolute value 3: the two points $3$ and $-3$, each 3 units from 0.
:::

So a question like "$\lvert x \rvert = 3$, what is $x$?" has two answers, $x = 3$ and $x = -3$. The question $\lvert x \rvert = 0$ has one answer, $x = 0$. The question $\lvert x \rvert = -2$ has no answer, because no distance is negative.

## Within a distance from 0

Often we want all the numbers that are close to 0, not only the ones at an exact distance. @fig:opp-within shows the numbers whose absolute value is 3 or less. They fill the line from $-3$ to $3$, both ends included. We write $\lvert x \rvert \le 3$ for this condition.

::: figure fig:opp-within {fig=s10-opp-within width=1}
The numbers $x$ with $\lvert x \rvert \le 3$: all the points from $-3$ to $3$, with both ends. These are the numbers at most 3 units from 0.
:::

Absolute values describe errors well. In a game, a jar holds 50 beans, and four friends guess how many. Mai says 46, Leo says 53, Kim says 49 and Ben says 52. The error of a guess is the guess minus 50: Mai $-4$, Leo $+3$, Kim $-1$ and Ben $+2$. @fig:opp-guesses shows the errors on a line. The sign tells you if the guess was too low or too high. The absolute value tells you how far off it was. The best guess has the error with the smallest absolute value. That is Kim's guess, with $\lvert -1 \rvert = 1$.

::: figure fig:opp-guesses {fig=s10-opp-guesses width=1}
The errors of four guesses of the 50 beans in a jar: Mai $-4$, Kim $-1$, Ben $2$ and Leo $3$. Kim's error is closest to 0, so her guess is the best.
:::

::: pitfall pit:opp-one-answer (Look on both sides)
When you look for the numbers with a given absolute value, it is easy to find only the positive one. The question "which numbers are 3 units from 0?" has an answer on each side of 0. Draw the line, and look left and right.
:::

::: check chk:opp-comparing-with-absolute-value
1. Write $<$ or $>$: $-15$ and $-51$; $-0.6$ and $-0.06$; $-\tfrac{2}{3}$ and $-\tfrac{3}{4}$.
2. Find all the numbers $x$ with $\lvert x \rvert = 8$. Find all the numbers $x$ with $\lvert x \rvert = -8$.
3. Which integers $x$ have $\lvert x \rvert \le 2$?
4. A bag of flour should hold 1000 g. Bags with an error of more than 15 g are rejected. A bag holds 982 g. Is it rejected?
:::
