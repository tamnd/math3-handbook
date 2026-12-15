---
title: Number machines
---

A number machine has a rule written on it. You put a number in, the machine uses its rule, and a number comes out. The number that goes in is the input, and the number that comes out is the output. @fig:iro-one shows two machines.

::: figure fig:iro-one {fig=s8-iro-one width=1}
Two number machines. (a) The rule is "multiply by 4": 5 goes in and 20 comes out. (b) The rule is "add 7": 5 goes in and 12 comes out.
:::

::: example ex:iro-one-step (One step)
The machine "$\times 4$" turns 5 into 20, 9 into 36 and 0 into 0. The machine "$+ 7$" turns 5 into 12, 9 into 16 and 0 into 7.
:::

A machine can have two steps. The output of the first step goes straight into the second step. In @fig:iro-two (a), the first step multiplies by 2 and the second step adds 1. With input 3, the first step gives 6 and the second step gives 7.

::: figure fig:iro-two {fig=s8-iro-two width=1}
Two machines with the same two steps in a different order. (a) Multiply by 2, then add 1: 3 gives 7. (b) Add 1, then multiply by 2: 3 gives 8.
:::

::: example ex:iro-rule-letter (A machine and a rule with a letter)
The machine "$\times 2$, then $+ 1$" does the same as the rule $2n + 1$ of Chapter 3. With input $n$, the first step gives $2n$, and the second step gives $2n + 1$.
:::

::: pitfall pit:iro-order (The order of the steps)
In @fig:iro-two the two machines have the same steps, but in a different order, and they give different outputs: 7 and 8. Always do the steps in the order of the machine, from left to right.
:::

::: example ex:iro-every-input (One output for each input)
A machine always gives the same output for the same input. If you put 3 in the machine of @fig:iro-two (a) today, and again tomorrow, you get 7 both times.
:::

::: check chk:iro-machines
1. The rule is "$\times 6$". What comes out for 4, 7 and 10?
2. The rule is "$- 3$, then $\times 5$". What comes out for 10?
3. The rule is "$\times 5$, then $- 3$". What comes out for 10? Is it the same as in question 2?
:::
