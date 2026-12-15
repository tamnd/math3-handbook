---
title: A story in one expression
---

In S3, Chapter 11, you solved stories with two steps. You wrote one calculation for each step. Now you can write both steps in one expression. The order of operations tells the reader which step comes first.

## When you do not need brackets

Lan has a note of 50. She buys 3 notebooks at 8 each. How much change does she get? @fig:s4-ord-change-bar shows the story as a bar.

::: figure fig:s4-ord-change-bar {fig=s4-ord-change-bar width=0.85}
Lan's note of 50 as a bar. Three parts of 8 are the notebooks. The part with the question mark is her change.
:::

The first step is the cost of the notebooks, $3 \times 8$. The second step takes this cost away from 50. In one expression:
$$50 - 3 \times 8 = 50 - 24 = 26.$$
Lan gets 26 in change. We need no brackets here. The product goes first by the order of operations, and that is the first step of the story.

## When you need brackets

Kim has 15 red beads and 9 blue beads. She shares all the beads equally among 4 friends. How many beads does each friend get? @fig:s4-ord-share-bar shows the story.

::: figure fig:s4-ord-share-bar {fig=s4-ord-share-bar width=0.85}
Kim's beads as two bars of the same length. The top bar has a part of 15 and a part of 9. The bar under it has 4 equal parts, one for each friend.
:::

The first step is the sum, $15 + 9 = 24$. The second step shares the sum: $24 \div 4 = 6$. Here the first step is a sum, and a sum does not go first by itself. So we put it in brackets:
$$(15 + 9) \div 4 = 24 \div 4 = 6.$$
Each friend gets 6 beads.

::: pitfall pit:ord-forgot-brackets (A missing pair of brackets)
Ben writes Kim's story as $15 + 9 \div 4$. By the order of operations, this expression divides 9 by 4 first, and then adds 15. But Kim shares all 24 beads, not only the blue ones. Ask yourself which step comes first in the story.
:::

## How to write a story as one expression

1. Find the first step of the story, and write it.
2. Write the second step around it.
3. If the first step is $+$ or $-$, and the second step is $\times$ or $\div$, put the first step in brackets.
4. Find the value, and check it with the story.

::: example ex:ord-shop (Two kinds of things)
Ben buys 2 pens at 5 each and 3 rulers at 10 each. He pays with a note of 50. Write one expression for his change.

*Answer.* The pens cost $2 \times 5$, and the rulers cost $3 \times 10$. To take the whole cost away from 50, the cost goes in brackets:
$$50 - (2 \times 5 + 3 \times 10) = 50 - (10 + 30) = 50 - 40 = 10.$$
Ben gets 10 in change. By @prop:ord-take-two, you can also write $50 - 2 \times 5 - 3 \times 10 = 50 - 10 - 30 = 10$.
:::

## From an expression to a story

You can also go the other way. For $(6 + 4) \times 3$, a story can be: "3 shelves each hold 6 red cups and 4 blue cups. How many cups are there?" The value is 30.

::: example ex:ord-which-story (Which story?)
Which story fits $4 \times 5 + 2$, and which fits $4 \times (5 + 2)$?

- Story A: 4 children each have 5 sweets and 2 apples. How many things do they have?
- Story B: 4 children each have 5 sweets. Their teacher has 2 more sweets. How many sweets are there?

*Answer.* In story B, the 2 sweets of the teacher are added once, at the end. So story B is $4 \times 5 + 2 = 22$. In story A, each child has $5 + 2 = 7$ things, so story A is $4 \times (5 + 2) = 28$.
:::

::: check chk:ord-stories
1. A box holds 6 rows of 5 eggs. Ben breaks 4 eggs. Write one expression for the eggs that are not broken, and find its value.
2. Lan reads 12 pages on Monday and 8 pages on Tuesday. She does this for 3 weeks. Write one expression for the number of pages, and find its value.
3. Tell a story for $(20 - 2) \div 3$.
:::
