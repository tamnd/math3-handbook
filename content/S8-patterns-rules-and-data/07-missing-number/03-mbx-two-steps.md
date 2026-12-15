---
title: Undo two steps
---

Kim writes $3 \times \square + 4 = 19$. To make the left side, you start with the box, multiply it by 3, and then add 4. In Chapter 4 you ran a machine like this backwards (@sec:iro-backwards). Here is another way to see it. Each step wraps the box in a layer, as in @fig:mbx-wrap. The step "$\times 3$" was wrapped first, so it is inside. The step "$+ 4$" was wrapped last, so it is outside. To unwrap the box, take off the outside layer first.

::: figure fig:mbx-wrap {fig=s8-mbx-wrap width=1}
Left: the box is wrapped in "$\times 3$", then in "$+ 4$", and the whole parcel is 19. Right: unwrap from the outside. Undo "$+ 4$": $19 - 4 = 15$. Undo "$\times 3$": $15 \div 3 = 5$.
:::

Undo "$+ 4$": $19 - 4 = 15$, so $3 \times \square = 15$. Undo "$\times 3$": $15 \div 3 = 5$. The box is 5. Check: $3 \times 5 + 4 = 15 + 4 = 19$. Each step keeps the balance level (@prop:mbx-level): first take 4 from both sides, then divide both sides by 3.

::: proposition prop:mbx-one-answer (Only one number fits)
In the equation $a \times \square + b = c$, with $a$ not 0, only one number fits the box.
:::

::: proof (Why it works)
Put a bigger number in the box. Then $a \times \square$ is bigger, and so is $a \times \square + b$. So two different numbers in the box give two different results, and only one of them can be $c$. When you have found a number that fits, there is no other one to look for.
:::

::: example ex:mbx-add-back (Take away last)
$\square \times 4 - 6 = 30$. The last step was "$- 6$", so undo it first: $30 + 6 = 36$. Then undo "$\times 4$": $36 \div 4 = 9$. Check: $9 \times 4 - 6 = 36 - 6 = 30$.
:::

::: example ex:mbx-halve (Divide first)
$\square \div 2 + 7 = 15$. Undo "$+ 7$": $15 - 7 = 8$. Undo "$\div 2$": $8 \times 2 = 16$. Check: $16 \div 2 + 7 = 8 + 7 = 15$.
:::

::: example ex:mbx-tiles (With a letter)
A pattern of tiles has the rule $4n + 2$. Which step has 50 tiles? Solve $4n + 2 = 50$. Undo "$+ 2$": $50 - 2 = 48$. Undo "$\times 4$": $48 \div 4 = 12$. Step 12 has 50 tiles. Check: $4 \times 12 + 2 = 50$.
:::

::: pitfall pit:mbx-same-step (Undo with the same step)
For $\square - 8 = 12$, Ben takes 8 away again and gets 4. Check: $4 - 8$ is not 12, so 4 is wrong. Undo "take away 8" with the opposite step, "add 8": $12 + 8 = 20$. Check: $20 - 8 = 12$.
:::

::: check chk:mbx-two-steps
1. Find the box. (a) $5 \times \square + 3 = 38$ (b) $\square \times 6 - 4 = 32$ (c) $\square \div 3 + 2 = 9$
2. Which step of the pattern $5n + 1$ has 76 tiles?
3. Ben says that both 5 and 6 fit the box in $3 \times \square + 4 = 19$. Can he be right? Explain.
:::
