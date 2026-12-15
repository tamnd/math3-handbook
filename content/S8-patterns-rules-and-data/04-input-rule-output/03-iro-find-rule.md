---
title: Find the rule
---

Now go back to Ben's box machine. Lan has three pairs: 3 gives 7, 10 gives 21, and 4 gives 9. She guesses a rule and tests it on every pair.

::: example ex:iro-guess (Guess and test)
Lan's first guess is "$+ 4$", because $3 + 4 = 7$. Test it on the next pair: $10 + 4 = 14$, but the output is 21. So "$+ 4$" is wrong. Her next guess is "$\times 2$, then $+ 1$". Test: $3 \times 2 + 1 = 7$, $10 \times 2 + 1 = 21$, and $4 \times 2 + 1 = 9$. It fits all three pairs.
:::

One pair can fit many rules. For 3 and 7, the rules "$+ 4$", "$\times 2$, then $+ 1$" and "$\times 3$, then $- 2$" all fit. So always test a rule on every pair of the table.

There is a faster way when the inputs go 1, 2, 3, 4 and so on. Look at how much the output goes up each time. @fig:iro-find shows a table whose outputs go up by 4.

::: figure fig:iro-find {fig=s8-iro-find width=1}
When the input goes up by 1, the output goes up by 4. So the machine multiplies by 4. Then $1 \times 4 = 4$, and the output 5 is 1 more: the rule is "$\times 4$, then $+ 1$".
:::

::: proposition prop:iro-goes-up (The output goes up by the times number)
Take the machine "$\times d$, then $+ c$". When the input goes up by 1, the output goes up by $d$.
:::

::: proof (Why it works)
When the input goes up by 1, the first step gives one more $d$: for example $5 \times d$ in place of $4 \times d$. The second step adds the same $c$ to both. So the output is $d$ more.
:::

So when the outputs go up by 4 each time, multiply by 4 first. Then compare: $1 \times 4 = 4$, and the output for 1 is 5, so add 1. The rule is "$\times 4$, then $+ 1$", or $4n + 1$.

::: example ex:iro-find-two (Find a rule)
A table has inputs 1, 2, 3, 4 and outputs 8, 11, 14, 17. The outputs go up by 3, so multiply by 3. Then $1 \times 3 = 3$, and the output is 8, so add 5. The rule is "$\times 3$, then $+ 5$". Test with input 4: $12 + 5 = 17$. It fits.
:::

::: example ex:iro-find-gaps (Inputs with gaps)
A table has inputs 2, 4, 6 and outputs 7, 13, 19. The inputs go up by 2, and the outputs go up by 6. So one more input gives 3 more output: multiply by 3. Then $2 \times 3 = 6$, and the output is 7, so add 1. The rule is "$\times 3$, then $+ 1$".
:::

::: pitfall pit:iro-one-pair (A rule that fits one pair)
For the table of @fig:iro-find, Ben says: "1 gives 5, so the rule is $+ 4$." Test it on input 2: $2 + 4 = 6$, but the output is 9. A rule must fit every pair.
:::

::: check chk:iro-find-rule
1. Find the rule: inputs 1, 2, 3, 4 and outputs 6, 11, 16, 21.
2. Find the rule: inputs 1, 2, 3, 4 and outputs 1, 3, 5, 7.
3. Find two different rules that turn 2 into 10. Then find a second pair that fits only one of them.
:::
