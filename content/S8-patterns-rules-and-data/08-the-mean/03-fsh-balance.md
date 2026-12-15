---
title: Above and below the mean
---

Look again at the towers of 7, 3, 6 and 4, with the mean 5 in @fig:fsh-gaps. Kim's tower is 2 over the mean, and Mai's is 1 over. Together that is 3 cubes over the mean. Ben's tower is 2 under the mean, and Sam's is 1 under. Together that is 3 cubes under. The amount over the mean is the same as the amount under it.

::: figure fig:fsh-gaps {fig=s8-fsh-gaps width=0.66}
The towers 7, 3, 6 and 4 and their mean 5. Over the line: $2 + 1 = 3$ cubes. Under the line, dashed: $2 + 1 = 3$ empty places.
:::

::: proposition prop:fsh-balance (Over equals under)
For any list of numbers, the amounts by which the numbers are over the mean add up to the same as the amounts by which the numbers are under the mean.
:::

::: proof (Why it works)
When you level the towers, the cubes over the line are the cubes that move, and the empty places under the line are where they go. Every cube that moves fills one empty place, and at the end there are no cubes over the line and no empty places under it. So there are as many cubes over the line as there are empty places under it.
:::

This is why the mean is a balance point. Put a weight at 3, 4, 6 and 7 on a ruler, as in @fig:fsh-seesaw. The ruler balances on a wedge at 5, the mean. The weights at 6 and 7 are 1 and 2 to the right of 5, and the weights at 4 and 3 are 1 and 2 to the left.

::: figure fig:fsh-seesaw {fig=s8-fsh-seesaw width=1}
Weights stand at 3, 4, 6 and 7 on a ruler. The ruler balances on a wedge at their mean, 5.
:::

The rule also tells you that the mean is never more than the largest number, and never less than the smallest. If every number were under the mean, there would be nothing over it to balance them.

::: example ex:fsh-estimate (Guess the mean first)
The numbers 48, 52, 47 and 53 are all close to 50. Check 50 with the rule: 48 is 2 under, 52 is 2 over, 47 is 3 under and 53 is 3 over. Over and under are both 5, so the mean is 50. Check: $48 + 52 + 47 + 53 = 200$ and $200 \div 4 = 50$.
:::

::: pitfall pit:fsh-middle (The mean is not the middle of the smallest and largest)
For 1, 2, 3 and 10, Ben says that the mean is halfway between 1 and 10, so it is 5.5. But the sum is 16, and $16 \div 4 = 4$. All the numbers count, not only the smallest and the largest.
:::

::: check chk:fsh-balance
1. The mean of 4, 9, 5 and 6 is 6. Check the rule "over equals under".
2. Weights stand at 2, 5 and 8 on a ruler. Where does the ruler balance?
3. Can the mean of 3, 5 and 6 be 7? Explain without adding.
:::
