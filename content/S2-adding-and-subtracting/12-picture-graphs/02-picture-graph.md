---
title: The picture graph
---

The teacher makes one more drawing from the tally chart. She draws one row for each fruit. In each row she draws one fruit for each child, all the same size, in columns one under the other. This is a **picture graph**. It has a title on top, so that everyone knows what it shows. @fig:pic-picture is the picture graph of Kim's class.

::: figure fig:pic-picture {fig=s2-graph-picture width=0.85}
The picture graph "Our favourite fruit". Each picture stands for one child.
:::

Now you do not need to count to see which fruit wins. The row of apples is the longest, so apple is the answer of the most children. The row of oranges is the shortest.

::: proposition prop:pic-longest-row (The longest row has the most)
In a picture graph, all the pictures have the same size and stand in the same columns. Then the longest row has the most, and the shortest row has the fewest.
:::

::: proof (Why it works)
The pictures in the same column match one to one, as in @sec:match-one-to-one. Take two rows. Each picture of the shorter row has a partner in the longer row, right above or below it. The longer row has pictures left over with no partner. So it has more.
:::

::: example ex:pic-how-many-more (How many more apples than oranges?)
Look at the rows of apple and orange in @fig:pic-picture. The first 3 apples have an orange below them. The next 4 apples have no partner. So 4 more children want an apple than an orange. You can also find it by counting up: from 3 to 7 is 4, so $7 - 3 = 4$.
:::

::: pitfall pit:pic-uneven (A long row is not always more)
Tom draws a graph of apples and bananas in @fig:pic-uneven. He draws the apples wide apart and the bananas close together. The row of apples looks longer, but it has 5 apples, and the row of bananas has 6. The pictures must have the same size and stand in the same columns. Only then does the longest row have the most.
:::

::: figure fig:pic-uneven {fig=s2-graph-uneven width=0.85}
Tom's graph: 5 apples spread wide and 6 bananas packed close. Which row has more?
:::

::: check chk:pic-picture
1. In @fig:pic-picture, how many children want grapes?
2. Which fruit do the fewest children want?
3. How many more children want grapes than bananas?
:::
