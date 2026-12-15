---
title: For every
---

Leo makes a string of beads for a gift. He threads 3 dark beads, then 2 light beads, then 3 dark beads and 2 light beads again, and so on. @fig:rat-beads shows the string after four rounds.

::: figure fig:rat-beads {fig=s9-rat-beads width=1}
A string of beads in the pattern 3 dark, 2 light. Each brace marks one round of the pattern. After four rounds there are 12 dark beads and 8 light beads.
:::

There are 12 dark beads and 8 light beads. But the numbers 12 and 8 hide the pattern. The pattern says more: in each round there are 3 dark beads for every 2 light beads. If Leo makes ten rounds, the string has 30 dark beads and 20 light beads, and the pattern is the same. The words "for every" describe a comparison that does not change when the string gets longer.

## What a ratio is

::: definition def:rat-ratio (Ratio) {lean="none: school language for a pair of quantities that come in groups; the hidden layer states the facts about the numbers"}
Two quantities are in the **ratio** $a : b$ when for every $a$ units of the first quantity there are $b$ units of the second. Here $a$ and $b$ are numbers larger than 0. We read $a : b$ as "$a$ to $b$". The numbers $a$ and $b$ are the terms of the ratio.
:::

So the beads are in the ratio $3 : 2$, read "3 to 2". The flour and the eggs of @fig:rat-opening are in the ratio $3 : 2$ too: 3 cups of flour for every 2 eggs. The two ratios have the same numbers, but they are about different things. A ratio always belongs to two named quantities in a fixed order: dark beads to light beads, or cups of flour to eggs.

Why the word "unit" in the definition? Because a ratio compares amounts that you measure or count. The flour is in cups and the eggs are counted one by one. For the beads, the unit of each quantity is one bead.

::: example ex:rat-read-ratios (Ratios in daily life)
- A class has 2 teachers for every 25 learners. The ratio of teachers to learners is $2 : 25$.
- A tea is made with 1 spoon of tea leaves for every 2 cups of water. The ratio of spoons of tea to cups of water is $1 : 2$.
- A bike has a front gear of 48 teeth and a back gear of 16 teeth. The ratio of the front teeth to the back teeth is $48 : 16$.
- A map has 1 cm on the paper for every 500 m on the ground. The ratio is 1 cm to 500 m. In @sec:order-and-units you see how to write this with one unit.
:::

## Groups that repeat

The main idea of a ratio is a group that repeats. One batch of the recipe is the group of 3 cups and 2 eggs. One round of beads is the group of 3 dark and 2 light beads. When the group repeats, both quantities grow, and they grow by the same factor.

::: proposition prop:rat-groups (Repeated groups)
Two quantities are in the ratio $a : b$. If there are $n$ whole groups, then there are $n \times a$ units of the first quantity and $n \times b$ units of the second. So both quantities are $n$ times the terms of the ratio.
:::

::: proof
Each group has $a$ units of the first quantity. With $n$ groups there are $n$ groups of $a$ units, and $n$ groups of $a$ is $n \times a$. In the same way there are $n$ groups of $b$ units of the second quantity, which is $n \times b$. Both totals come from the same number $n$ of groups, so both quantities are $n$ times the terms.
:::

This is why the words "for every" are about multiplication. With 3 batches, both the flour and the eggs are multiplied by 3. The amounts do not go up by the same number: the flour goes up by 6 cups and the eggs by 4. They go up by the same factor.

A bar model shows the groups well. In @fig:rat-bars each quantity is a bar of equal boxes, with 3 boxes for the flour and 2 boxes for the eggs. All the boxes have the same size. In panel (a) each box is 1, for one batch. In panel (b) each box is 3, for three batches.

::: figure fig:rat-bars {fig=s9-rat-bars width=1}
The ratio $3 : 2$ as bars of equal boxes. (a) For one batch each box is 1, so the bars are 3 cups and 2 eggs. (b) For three batches each box is 3, so the bars are 9 cups and 6 eggs. The number of boxes stays the same.
:::

::: example ex:rat-scale-batches (Mai's pancakes)
Mai's recipe uses 3 cups of flour for every 2 eggs. She has 10 eggs. How much flour does she need?

Step 1. Find the number of groups. One group has 2 eggs, and $10 \div 2 = 5$, so 10 eggs make 5 groups.

Step 2. Multiply the other term by the number of groups. Each group has 3 cups, and $5 \times 3 = 15$.

Step 3. Answer and check. Mai needs 15 cups of flour. Check: 5 batches have $5 \times 3 = 15$ cups and $5 \times 2 = 10$ eggs.
:::

## Ratio or difference?

You can compare two numbers in two ways. A tree is 12 m tall and a pole is 4 m tall. You can say that the tree is 8 m taller than the pole. This is a comparison by difference, with subtraction: $12 - 4 = 8$. Or you can say that the tree is 3 times as tall as the pole. This is a comparison by ratio, with division: $12 \div 4 = 3$. The ratio of the heights is $12 : 4$, which is the same comparison as $3 : 1$. @fig:rat-compare shows both comparisons.

::: figure fig:rat-compare {fig=s9-rat-compare width=1}
Two ways to compare a tree of 12 m with a pole of 4 m. (a) By difference: the dashed box is the 8 m that the tree has more. (b) By ratio: three poles fit along the tree.
:::

Both comparisons are true. The story tells you which one it needs. A question with "how much more" or "how much longer" asks for a difference. A question with "for every", "times as much" or "what fraction of" asks for a ratio. A recipe always needs a ratio, because it must work for any size of batch.

::: example ex:rat-not-a-ratio (A difference that is not a ratio)
Mai is 12 years old and her brother is 4 years old. Mai says: "I am three times as old as you." This is true today. In 4 years Mai is 16 and her brother is 8, and the ratio of their ages is $16 : 8$, which is the same as $2 : 1$. The ratio of their ages changes from year to year. The difference does not change: Mai is always 8 years older. So for ages, the difference is the comparison that stays the same. Ages are a non-example of a ratio that stays the same: they do not come in groups that repeat.
:::

::: pitfall pit:rat-add-same (Adding where the story needs multiplying)
Leo wants a longer bead string with the same pattern. He has a string with 3 dark and 2 light beads, and he adds 4 beads of each colour. Now he has 7 dark and 6 light beads. That is not the pattern "3 for every 2". In the pattern, the dark beads are one and a half times the light beads: $2 \times 1.5 = 3$. But $6 \times 1.5 = 9$, and Leo has 7 dark beads, not 9. To keep a ratio, multiply both terms by the same number. To test a change, ask: is the new amount a whole number of groups?
:::

::: check chk:rat-for-every
1. A fruit bowl has 4 apples for every 3 pears. Write the ratio of apples to pears.
2. A recipe for rice uses 2 cups of water for every cup of rice. How much water do you need for 4 cups of rice?
3. A bead string has 3 dark beads for every 2 light beads. It has 18 dark beads. How many light beads does it have?
4. Mai says: "My bag is 2 kg heavier than Leo's bag." Is this a comparison by ratio or by difference?
:::
