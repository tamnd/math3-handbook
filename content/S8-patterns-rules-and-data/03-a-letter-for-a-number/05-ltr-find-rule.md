---
title: Find the rule of a list
---

Sometimes you have only the list of a pattern, and no picture. Can you find the general rule? Look at the list 7, 10, 13, 16. It jumps by 3, so the rule has $3n$ in it: the list grows by 3 at each step, like the 3 times table.

Now compare the list with the 3 times table:

| step $n$ | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| $3n$ | 3 | 6 | 9 | 12 |
| list | 7 | 10 | 13 | 16 |

Each number of the list is 4 more than $3n$. So the general rule is $3n + 4$.

@fig:ltr-back shows another way to find the 4. Go back one jump from the first number: $7 - 3 = 4$. This is the number at step 0, which is the part that stays.

::: figure fig:ltr-back {fig=s8-ltr-back width=1}
The list 7, 10, 13, 16 on a number line, with jumps of 3. One jump back from 7 gives 4: the number at step 0.
:::

::: proposition prop:ltr-rule (The rule of a list with equal jumps)
A list starts at $a$ and goes up by $d$ at each step. Then the number at step $n$ is $dn + (a - d)$.
:::

::: proof (Why it works)
Go back one jump from the first number: step 0 has $a - d$. To reach step $n$ from step 0, you make $n$ jumps of $d$, which is $dn$. So step $n$ has $dn + (a - d)$.
:::

::: example ex:ltr-crosses-list (From the list of the crosses)
The crosses give 5, 9, 13, 17. The jump is 4, and one jump back from 5 is 1. The rule is $4n + 1$, the same rule that the picture gave in @sec:ltr-words.
:::

::: example ex:ltr-jump-two (A jump of 2)
The list 11, 13, 15, 17 jumps by 2. One jump back from 11 is 9. The rule is $2n + 9$. Check with $n = 3$: $6 + 9 = 15$. It is right.
:::

::: pitfall pit:ltr-start (The first number is not the part that stays)
For the list 5, 9, 13, Ben writes $4n + 5$. Check with $n = 1$: $4 + 5 = 9$, but step 1 is 5. The part that stays is the number at step 0, one jump back from the first number: $5 - 4 = 1$. The rule is $4n + 1$.
:::

Always check a rule with $n = 1$ and $n = 2$. If it gives the first two numbers of the list, and the jumps agree, it gives the whole list.

::: check chk:ltr-find-rule
1. Find the general rule of 9, 14, 19, 24. Use it to find step 100.
2. Find the general rule of 3, 5, 7, 9.
3. A list has the rule $6n + 2$. Is 50 in the list? Is 60?
:::
