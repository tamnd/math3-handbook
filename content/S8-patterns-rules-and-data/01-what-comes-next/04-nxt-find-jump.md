---
title: Find the jump and the missing numbers
---

Ben finds a list on a torn page: 12, 19, 26, 33. What is the rule? Look at the gaps between neighbours, as in @fig:nxt-gaps. From 12 to 19 is 7. From 19 to 26 is 7, and from 26 to 33 is 7 too. All the gaps are equal, so the list jumps by 7. The step rule is "start at 12 and add 7 each time".

::: figure fig:nxt-gaps {fig=s8-nxt-gaps width=1}
Two lists with the gaps between neighbours written under them. (a) The gaps of 12, 19, 26, 33 are all 7. (b) The gaps of 1, 3, 6, 10, 15 are 2, 3, 4 and 5, so they grow.
:::

::: proposition prop:nxt-gaps (Equal gaps)
A list follows a step rule when all the gaps between neighbours are equal. The jump is the size of the gap.
:::

::: proof (Why it works)
A step rule adds the same number to get each new number. So each gap is that number. And when all the gaps are the same number, each new number is the number before it plus that gap.
:::

To check a list, look at every gap, not only the first one. The list in @fig:nxt-gaps (b) starts with a gap of 2, but the next gap is 3. Its gaps grow, so it has no step rule. It still has a rule: add 2, then 3, then 4, then 5. You meet these numbers again in Chapter 2.

Sometimes a number in the middle of a list is missing. Then use the jump to fill the gap.

::: example ex:nxt-missing-one (One missing number)
Fill the gap: 6, 10, $\square$, 18, 22. The gaps that you see are 4, so the jump is 4. The missing number is $10 + 4 = 14$. Check: $14 + 4 = 18$.
:::

::: example ex:nxt-missing-two (Two jumps in one gap)
Fill the gaps: 15, $\square$, 29, $\square$, 43. From 15 to 29 there are two jumps. $29 - 15 = 14$, and $14 \div 2 = 7$. So the jump is 7. The missing numbers are $15 + 7 = 22$ and $29 + 7 = 36$. Check: $36 + 7 = 43$.
:::

::: pitfall pit:nxt-one-gap (Two jumps are not one)
Kim fills 15, $\square$, 29 with $15 + 14 = 29$. She says the jump is 14. But from 15 to 29 there are two jumps, one to the box and one from the box. Count the jumps before you divide the gap.
:::

::: check chk:nxt-find-jump
1. Find the jump and the next two numbers: 9, 17, 25, 33.
2. Fill the gaps: 40, 34, $\square$, 22, $\square$.
3. Fill the gaps: 8, $\square$, $\square$, 32. (Hint: how many jumps are there from 8 to 32?)
:::
