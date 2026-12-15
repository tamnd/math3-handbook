---
title: Add in columns
---

Now Lan and Ben find $468 + 357$, the tickets of the fair. They write 357 under 468, with the ones under the ones. Then they add one place at a time, from the right, as in @fig:col-add-steps.

::: figure fig:col-add-steps {fig=s2-col-add-steps width=0.85}
$468 + 357$, one place at a time. The tinted column is the place that you work on. (a) Ones: $8 + 7 = 15$. (b) Tens: $1 + 6 + 5 = 12$. (c) Hundreds: $1 + 4 + 3 = 8$.
:::

Ones: $8 + 7 = 15$. That is 1 ten and 5 ones. Write 5 in the ones place, and write a small 1 over the tens. Tens: $1 + 6 + 5 = 12$. That is 1 hundred and 2 tens. Write 2 in the tens place, and write a small 1 over the hundreds. Hundreds: $1 + 4 + 3 = 8$. So $468 + 357 = 825$, and the fair sold 825 tickets.

This way to add is called **column addition**. You did each step of it in Chapter 4. Now you can do all the steps in one go.

::: proposition prop:col-add-steps (Column addition)
Write the numbers with the ones under the ones. Start with the ones, and go left one place at a time. In each place, add the digits and the carried 1, if there is one. If the sum is 9 or less, write it. If it is 10 or more, write its ones digit and carry 1 to the next place. At the end, write the last carry as a new digit.
:::

::: proof (Why it works)
Each place is added on its own, so the sum is the sum of the parts of both numbers (@prop:carry-place-by-place). A carry swaps ten of one place for one of the next place, and the swap does not change the sum (@prop:carry-next-place). After the last place, every digit is 9 or less, so the digits are the answer.
:::

::: example ex:col-three-carries (Up to a thousand)
What is $574 + 426$? Ones: $4 + 6 = 10$. Write 0, and carry 1. Tens: $1 + 7 + 2 = 10$. Write 0, and carry 1. Hundreds: $1 + 5 + 4 = 10$. Write 0, and carry 1 to the thousands. So $574 + 426 = 1000$.
:::

::: example ex:col-no-carry-tens (A carry and then none)
What is $239 + 145$? Ones: $9 + 5 = 14$. Write 4, and carry 1. Tens: $1 + 3 + 4 = 8$. No carry. Hundreds: $2 + 1 = 3$. So $239 + 145 = 384$.
:::

::: pitfall pit:col-start-left (Start with the ones)
Ben starts at the left for $468 + 357$. He writes $4 + 3 = 7$ in the hundreds and $6 + 5 = 11$ in the tens. Now he has no room for the carried hundred, because the 7 is already written. If you start with the ones, each carry goes to a place that you have not done yet. That is why column addition goes from right to left.
:::

::: check chk:col-add-steps
1. Find $356 + 279$.
2. Find $608 + 195$.
3. A shop sells 287 apples on Monday and 348 on Tuesday. How many apples does it sell on the two days?
:::
