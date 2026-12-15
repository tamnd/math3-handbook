---
title: Undo it to check
---

Kim finds $604 - 278$ in columns, and she gets 326. Is that right? She could do the same subtraction again. But if she made a mistake, she may make the same mistake again. A better check goes the other way.

Think of the parts and the whole (@sec:parts-and-whole). In $604 - 278 = 326$, the whole is 604. One part is 278, and the other part is 326. So the two parts must make the whole: $326 + 278$ must be 604. Kim adds in columns. Ones: $6 + 8 = 14$. Write 4, and carry 1. Tens: $1 + 2 + 7 = 10$. Write 0, and carry 1. Hundreds: $1 + 3 + 2 = 6$. The sum is 604, so her answer is right. @fig:est-undo (a) shows this check.

::: figure fig:est-undo {fig=s2-est-undo width=0.9}
Undo the step to check it. (a) Take away 278, then add 278: you are back at 604. (b) Add 357, then take away 357: you are back at 468.
:::

Taking away 278 and then adding 278 brings you back to the start. Adding undoes taking away. In the same way, taking away undoes adding, as in (b). Adding and taking away are opposite steps.

::: proposition prop:est-undo (Undo to check)
If $a - b = c$, then $c + b = a$. If $a + b = c$, then $c - b = a$. So you can check a difference with a sum, and a sum with a difference.
:::

::: proof (Why it works)
In $a - b = c$, the whole is $a$, and its parts are $b$ and $c$. The two parts together make the whole, so $c + b = a$. In $a + b = c$, the whole is $c$, and its parts are $a$ and $b$. Take one part away from the whole, and the other part is left, so $c - b = a$.
:::

::: example ex:est-check-sum (Check a sum)
The fair sold $468 + 357 = 825$ tickets (@sec:add-in-columns). Check: $825 - 357$. Ones: break a ten, $15 - 7 = 8$. Tens: break a hundred, $11 - 5 = 6$. Hundreds: $7 - 3 = 4$. You get 468, the first number. So 825 is right.
:::

::: example ex:est-find-mistake (A check finds a mistake)
Ben says that $52 - 17 = 45$. Check: $45 + 17 = 62$. That is not 52, so 45 is wrong. Ben looks again and finds his mistake: he took 2 from 7 in the ones. The right answer is 35, and $35 + 17 = 52$.
:::

::: pitfall pit:est-check-wrong-number (Add back the right number)
Kim checks $604 - 278 = 326$. She adds $326 + 604$ and gets 930. That is not 604, so she thinks that her answer is wrong. But she added the wrong number. To undo "take away 278", add 278 back, not the whole. The check is $326 + 278$.
:::

::: check chk:est-undo
1. Check $731 - 285 = 446$ with a sum. Is it right?
2. Check $389 + 247 = 626$ with a difference. Is it right? If not, find the right answer.
3. Which sum checks $900 - 362 = 538$?
:::
