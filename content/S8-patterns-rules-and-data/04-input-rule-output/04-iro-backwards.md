---
title: Run the machine backwards
---

Kim puts a secret number into the machine "$\times 3$, then $+ 1$", and 31 comes out. What did she put in? To find out, run the machine backwards. Each step must be undone, and the last step is undone first, as in @fig:iro-back.

::: figure fig:iro-back {fig=s8-iro-back width=1}
Top: the machine forwards, $10 \to 30 \to 31$. Bottom: the machine backwards, from right to left. Undo "$+ 1$" by taking away 1, then undo "$\times 3$" by dividing by 3: $31 \to 30 \to 10$.
:::

The last step was "$+ 1$", so first take away 1: $31 - 1 = 30$. The step before it was "$\times 3$", so then divide by 3: $30 \div 3 = 10$. Kim put in 10. Check: $10 \times 3 + 1 = 31$.

::: proposition prop:iro-undo (Undo a machine)
To undo the machine "$\times d$, then $+ c$", take away $c$, then divide by $d$. In general, undo each step, and undo the last step first.
:::

::: proof (Why it works)
Think of putting on socks and then shoes. To take them off, you take off the shoes first, then the socks. In the machine, the "$+ c$" was done last, so it is on top: take away $c$, and you have the number that came out of the first step. That number is $d$ times the input, so divide it by $d$.
:::

::: example ex:iro-back-two (Find the input)
The machine is "$\times 4$, then $+ 2$", and the output is 42. Take away 2: 40. Divide by 4: 10. The input was 10. Check: $10 \times 4 + 2 = 42$.
:::

::: example ex:iro-back-step (Which step?)
Ben's matchsticks follow the rule $3n + 1$. Which row of squares needs 61 sticks? Run the machine backwards: $61 - 1 = 60$ and $60 \div 3 = 20$. The row of 20 squares needs 61 sticks.
:::

::: pitfall pit:iro-wrong-order (Undo in the wrong order)
For the output 31 of "$\times 3$, then $+ 1$", Ben divides first: $31 \div 3$ is 10 remainder 1, and he gets stuck. The "$+ 1$" was the last step, so undo it first.
:::

::: check chk:iro-backwards
1. The machine is "$\times 5$, then $+ 3$". The output is 48. What was the input?
2. The machine is "$+ 6$, then $\times 2$". The output is 30. What was the input?
3. Can the output 20 come out of the machine "$\times 3$, then $+ 1$" with a whole number as input? Explain.
:::
