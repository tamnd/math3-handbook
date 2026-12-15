---
title: Patterns that grow
---

Look again at the crosses in @fig:grw-opening. Step 1 has 5 tiles. Step 2 has 9 tiles, and step 3 has 13 tiles. To make the next step, Lan puts one more tile at the end of each arm. A pattern in which each step is built from the step before it by adding more things is a **growing pattern**. The number of a step, 1, 2, 3 and so on, is its step number.

::: example ex:grw-next-cross (The next cross)
Step 4 has arms of 4 tiles. It has $13 + 4 = 17$ tiles, because each of the 4 arms gets one more tile.
:::

Patterns of dots grow too. @fig:grw-dots shows the corners of Kim. Each corner has a dot at the corner and two arms of dots.

::: figure fig:grw-dots {fig=s8-grw-dots width=1}
Kim's corners of dots, steps 1 to 4. Each step has one more dot on each arm.
:::

::: example ex:grw-corners (Kim's corners)
Step 1 has 3 dots, step 2 has 5 dots, step 3 has 7 dots and step 4 has 9 dots. Each step adds one dot to each of the 2 arms, so the count goes up by 2. Step 5 has 11 dots.
:::

The counts of a growing pattern make a list. Lan's crosses give 5, 9, 13, 17, and the list jumps by 4. Kim's corners give 3, 5, 7, 9, and the list jumps by 2. Each step adds one thing to each arm, so the jump is the number of arms.

::: example ex:grw-not-growing (Not a growing pattern)
Ben lays tiles: dark, light, dark, light, dark, light. This pattern repeats. It does not grow, because no step is bigger than the step before it.
:::

::: pitfall pit:grw-one-more (One more on each arm)
Ben builds step 4 of the crosses with 14 tiles. He put one more tile on only one arm. Each arm must grow, so step 4 needs 4 more tiles than step 3, not 1 more.
:::

::: check chk:grw-steps
1. Draw step 5 of Lan's crosses. How many tiles does it have?
2. How many dots does step 6 of Kim's corners have?
3. A pattern has 3 arms that grow by one dot each step, and no dot in the middle. Step 1 has 3 dots. How many dots does step 4 have?
:::
