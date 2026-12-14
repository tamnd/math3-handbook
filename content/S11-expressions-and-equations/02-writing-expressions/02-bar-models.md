---
title: Bar models
---

Ana has some marbles. Ben has three times as many as Ana, and Cara has 5 more than Ana. How many marbles do the three friends have together? Call Ana's number $n$. Then you can draw each number as a bar, as in @fig:wri-bar-parts.

::: figure fig:wri-bar-parts {fig=s11-wri-bar-parts width=0.7}
Ana has $n$ marbles, Ben has $3n$ and Cara has $n + 5$. Ben's bar is three copies of Ana's bar. Cara's bar is Ana's bar and a part of length 5. Together the bars hold five copies of $n$ and the part 5.
:::

Count the parts in the picture. There are five bars of length $n$ and one part of length 5. So the friends have $5n + 5$ marbles together. If Ana has 6 marbles, they have $5 \cdot 6 + 5 = 35$. Check this with the stories: $6 + 18 + 11 = 35$.

## Bars for numbers

::: definition def:wri-bar-model (Bar model) {lean="none: a school picture for numbers; Lean states the expressions that the picture gives"}
A **bar model** is a picture in which each number of a story is a bar, a long rectangle. A bar of a larger number is longer, and equal numbers get equal bars. A sum is a row of bars end to end. A bar model is also called a **tape diagram**.
:::

A bar model does not need exact lengths. It needs the right parts: copies of the same bar must look the same, and a bar for a larger number must be longer.

::: example ex:wri-bar-steps (How to draw a bar model)
Leo has $n$ cards. Mia has 7 cards fewer than Leo. Write the number of cards that they have together.

Step 1. Draw a bar for the number that you call $n$. Here this is Leo's bar.

Step 2. Draw each other number from the first bar. Mia's bar is Leo's bar with a part of 7 taken off, as in @fig:wri-bar-compare. Mia has $n - 7$ cards.

Step 3. Put the bars together and read the expression. Together they have $n + (n - 7)$ cards, which is $2n - 7$.

Step 4. Test with a number. If Leo has 15 cards, Mia has $15 - 7 = 8$, and together they have $23$. The expression gives $2 \cdot 15 - 7 = 23$.
:::

::: figure fig:wri-bar-compare {fig=s11-wri-bar-compare width=0.6}
Leo has $n$ cards. Mia's bar is Leo's bar with a part of 7 taken off, so Mia has $n - 7$ cards. The dashed part shows what Mia does not have.
:::

## A problem from Egypt

People wrote problems about unknown numbers in words long before they used letters. Problem 24 of the Rhind papyrus, an Egyptian scroll, reads: "A quantity added to a quarter of that quantity become 15. What is the quantity?" [@oconnor2000c]. A bar model turns these words into a picture, as in @fig:wri-rhind.

::: figure fig:wri-rhind {fig=s11-wri-rhind width=0.6}
Problem 24 of the Rhind papyrus as a bar model. The quantity $x$ is four equal parts, and a quarter of $x$ is one more part of the same size. The five parts make $15$.
:::

::: example ex:wri-rhind (Problem 24 with a bar)
Step 1. The expression. Call the quantity $x$. The words say $x + \frac{x}{4}$, and this is 15.

Step 2. The bar. Cut the bar of $x$ into four equal parts. A quarter of $x$ is one more part. Then the whole row has five equal parts.

Step 3. One part. Five parts make 15, so one part is $15 \div 5 = 3$.

Step 4. The quantity. The quantity $x$ is four parts, which is $4 \cdot 3 = 12$. Test: $12 + \frac{12}{4} = 12 + 3 = 15$.
:::

## A story that does not fit a bar

The temperature at noon is $t$ degrees. At night it is 10 degrees lower. The expression is $t - 10$. If $t = 4$, the night temperature is $4 - 10 = -6$ degrees. A bar cannot show this, because a bar for $-6$ would need a negative length. Bar models work for amounts such as marbles, cards and lengths. For numbers below zero, use a number line as in @fig:wri-less-than.

::: pitfall pit:wri-bar-copies (A bar for three times a number)
Some learners draw $3n$ as one long bar of any length. Then the picture cannot help you count. Draw $3n$ as three copies of the bar of $n$, side by side, as in Ben's bar of @fig:wri-bar-parts. In the same way, a bar for $n - 7$ must be shorter than the bar of $n$, and a bar for $n + 5$ must be longer.
:::

::: check chk:wri-bars
1. Sara has $s$ euros. Tim has twice as much as Sara, and Uma has 4 euros less than Sara. Draw the bars, and write the money of the three friends together.
2. In @fig:wri-bar-compare, Leo has 20 cards. How many cards does Mia have?
3. Use a bar model: a number and a third of it make 20. Find the number.
:::
