---
title: Why does the trick work?
---

Kim shows Ben a trick. "Think of a number. Add 5. Double it. Take away 4. Halve it. Take away the number you first thought of." Then she says, "Your answer is 3." She is right, and she is right with any number.

Try it with 7: $7 + 5 = 12$, then 24, then 20, then 10, and $10 - 7 = 3$. Try it with 50: you also get 3. But a few tries do not show that it works for every number. A letter can show it.

Put the secret number in a box, and call it $n$ (@sec:ltr-number). Follow the box and the ones in @fig:pzr-trick.

::: figure fig:pzr-trick {fig=s8-pzr-trick width=0.95}
The steps of the trick. A box holds the secret number $n$, and a dot is a one. Kim's number 7 goes through the same steps.
:::

- After "Add 5", you have the box and 5 ones: $n + 5$.
- "Double it" doubles everything: 2 boxes and 10 ones, $2 \times n + 10$.
- "Take away 4" leaves 2 boxes and 6 ones.
- "Halve it" gives 1 box and 3 ones: $n + 3$.
- "Take away your number" takes away the box. Only the 3 ones stay.

The box can hold any number, so the answer is 3 for every number.

::: example ex:pzr-own (A trick that gives your number back)
Think of a number. Multiply it by 3. Add 6. Divide by 3. Take away 2. With a letter: $n$, then $3 \times n$, then $3 \times n + 6$, then $n + 2$, and then $n$. You get back the number you thought of.
:::

::: pitfall pit:pzr-few-tries (A few tries do not prove a rule)
Ben tries a trick with 1, 2 and 3, and it works each time. He says, "It always works." But a trick can work for small numbers and fail for others. Write the steps with a letter: then you can see that it works for every number.
:::

::: check chk:pzr-tricks
1. Do Kim's trick with 12. What do you get?
2. Think of a number. Add 3. Double it. Take away 6. Halve it. What do you get? Explain with a letter.
3. Change one step of Kim's trick so that the answer is always 4.
:::
