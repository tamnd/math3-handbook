---
title: Add, then share
---

Levelling is slow when the towers are tall. There is a faster way. When Ben moves a cube, the total number of cubes does not change. So put all the cubes together, and share them out equally. For the apples: $7 + 3 + 6 + 4 = 20$, and $20 \div 4 = 5$.

::: proposition prop:fsh-mean (Add, then share)
To find the mean of a list of numbers, add them, and divide the sum by how many numbers there are:
$$\text{mean} = \text{sum} \div \text{how many numbers}.$$
So the sum is the mean times how many numbers there are.
:::

::: proof (Why it works)
When you level towers, each move takes a cube from one tower and puts it on another. The total number of cubes stays the same. At the end, all the towers have the same height, and together they hold the whole total. So each one holds the total divided by the number of towers. That height is the mean.
:::

::: example ex:fsh-spelling (Spelling tests)
Ben's scores in five spelling tests are 8, 6, 9, 7 and 10. The sum is $8 + 6 + 9 + 7 + 10 = 40$. There are 5 scores, so the mean is $40 \div 5 = 8$.
:::

::: example ex:fsh-decimal (A mean that is not a whole number)
Five families have 1, 2, 2, 0 and 3 children. The sum is 8, and there are 5 families, so the mean is $8 \div 5 = 1.6$ children. No family has 1.6 children, but the mean is still a fair share: 8 children shared among 5 families.
:::

Look at the goals of Ben's team in five games, in @fig:fsh-goals. In game 2 the team scored no goals, so its tower has no cubes.

::: figure fig:fsh-goals {fig=s8-fsh-goals width=0.66}
The goals in five games: 2, 0, 3, 1 and 4. The mean is 2, shown by the dashed line. Game 2 has no tower, but it still counts.
:::

::: pitfall pit:fsh-zero (Leave out a zero)
Kim adds the goals: $2 + 0 + 3 + 1 + 4 = 10$. Then she counts only the 4 towers she can see and gets $10 \div 4 = 2.5$. But there were 5 games. A game with 0 goals is still a game. The mean is $10 \div 5 = 2$ goals.
:::

::: check chk:fsh-add-share
1. Find the mean of 12, 15, 9 and 16.
2. Kim reads for 20, 35, 0, 25 and 30 minutes on five days. What is the mean time for each day?
3. Find the mean of 3, 4 and 4. Is it a whole number?
:::
