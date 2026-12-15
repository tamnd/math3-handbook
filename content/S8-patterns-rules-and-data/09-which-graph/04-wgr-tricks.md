---
title: Graphs that fool the eye
---

A graph can tell the truth with its numbers and still fool the eye. Kim, Ben and Mai want to be the class leader. Kim gets 48 votes, Ben gets 50 and Mai gets 52. Mai draws the two bar graphs in @fig:wgr-cut.

::: figure fig:wgr-cut {fig=s8-wgr-cut width=1}
The same votes, 48, 50 and 52, in two bar graphs. (a) The scale starts at 0. (b) The scale starts at 46, so Mai's bar looks 3 times as tall as Kim's.
:::

In graph (b), Kim's bar is 2 steps tall and Mai's bar is 6 steps tall. Mai's bar looks 3 times as tall as Kim's bar, as if she won by far. But 52 votes are only 4 more than 48. Graph (a) tells the true story: the three results are close.

::: proposition prop:wgr-zero (Bars compare from zero)
In a bar graph whose scale starts at 0 and has equal steps, a bar that is twice as long shows twice the amount.
:::

::: proof (Why it works)
With equal steps from 0, each unit of the amount adds the same length to the bar. So the length of a bar is the amount times the length of one unit. Twice the amount gives twice the length. When the scale starts at 46, the first 46 units are cut off every bar, and the lengths no longer follow the amounts.
:::

A line graph is different. You read a line graph for its ups and downs, so its scale may start near the readings, as you saw in @sec:lgraph-scale. The zigzag at the foot of the scale tells the reader that a part is cut out. In a bar graph, the reader compares the lengths, so start the scale at 0.

The second trick uses pictures. Ben's class collects 10 kg of paper, and Mai's class collects 20 kg. In @fig:wgr-picture (a), Mai's box is twice as tall as Ben's box, and also twice as wide.

::: figure fig:wgr-picture {fig=s8-wgr-picture width=1}
Ben's class collects 10 kg of paper, and Mai's class collects 20 kg. (a) Mai's box is twice as tall and twice as wide, so it looks 4 times as big. (b) A fair picture graph: one box for each 10 kg.
:::

The area of a rectangle is its length times its width (@sec:arect-length-times-width). Twice as tall and twice as wide make the area $2 \times 2 = 4$ times as big. So the eye sees 4 times as much paper, not twice as much. Graph (b) is fair: each box is 10 kg, and Mai has 2 boxes.

::: pitfall pit:wgr-steps (A scale with steps that are not equal)
Look at the numbers on a scale before you look at the bars. On some graphs the numbers go 0, 5, 10, 50, 100 with the same space between them. Then the bars do not follow the amounts. You meet this trick in the game of @sec:wgr-story.
:::

::: check chk:wgr-tricks
1. A bar graph of the sales of two shops starts its scale at 90. Shop A sold 95 toys and shop B sold 100. How many times as tall does the bar of B look? How many more toys did B sell?
2. A poster shows a coin for 1 child and a coin 3 times as wide and 3 times as tall for 3 children. How many times as big does the big coin look?
3. Why may a line graph of temperatures start its scale at 30?
:::
