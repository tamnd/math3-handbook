---
title: Subtract in columns
---

The fair had 724 cups of juice. It sold 358 of them. How many cups are left? We find $724 - 358$. Write 358 under 724, with the ones under the ones. Then subtract one place at a time, from the right, as in @fig:col-sub-steps.

::: figure fig:col-sub-steps {fig=s2-col-sub-steps width=0.85}
$724 - 358$, one place at a time. (a) Ones: break a ten, then $14 - 8 = 6$. (b) Tens: break a hundred, then $11 - 5 = 6$. (c) Hundreds: $6 - 3 = 3$.
:::

Ones: there are 4 ones, and you must take 8. That is not enough, so break a ten. Cross out the 2 tens and write 1. Cross out the 4 ones and write 14. Now $14 - 8 = 6$.

Tens: there is 1 ten left, and you must take 5. That is not enough, so break a hundred. Cross out the 7 and write 6. The 1 ten becomes 11 tens. In @fig:col-sub-steps (b) the small 11 sits over the tens. Now $11 - 5 = 6$.

Hundreds: $6 - 3 = 3$. So $724 - 358 = 366$, and 366 cups are left.

This way to subtract is called **column subtraction**. You did each step of it in Chapter 5. Now you can do all the steps in one go.

::: proposition prop:col-sub-steps (Column subtraction)
Write the bigger number on top, with the ones under the ones. Start with the ones, and go left one place at a time. In each place, look at the top digit. If it is too small, break one of the next place to the left: cross out that digit and write one less, and write the top digit with 10 more. Then take the bottom digit from the top digit, and write the answer.
:::

::: proof (Why it works)
Each place is taken from its own place, so you take away all the parts of the bottom number (@prop:brk-place-by-place). A break swaps one of a place for ten of the next place to the right, so the top number does not change (@prop:brk-break-next-place). After a break the top digit is at least 10, and the bottom digit is at most 9, so the step always works.
:::

## Check with a sum

You can check a difference with a sum. If $724 - 358 = 366$, then $366 + 358$ must give 724 again. Ones: $6 + 8 = 14$. Write 4, and carry 1. Tens: $1 + 6 + 5 = 12$. Write 2, and carry 1. Hundreds: $1 + 3 + 3 = 7$. The sum is 724, so the answer 366 is right. In Chapter 7 you learn more ways to check.

::: example ex:col-one-break (One break)
What is $852 - 317$? Ones: 2 is less than 7, so break a ten: 5 tens become 4, and 2 ones become 12. $12 - 7 = 5$. Tens: $4 - 1 = 3$. Hundreds: $8 - 3 = 5$. So $852 - 317 = 535$. Check: $535 + 317 = 852$.
:::

::: pitfall pit:col-forget-cross (Cross out after each break)
Kim finds $852 - 317$. She breaks a ten and writes 12 over the 2. But she does not cross out the 5 tens. In the tens she takes $5 - 1 = 4$, and she gets 545. The check shows the error: $545 + 317 = 862$, not 852. A break takes one ten from the tens, so the tens digit must go down by one.
:::

::: check chk:col-sub-steps
1. Find $645 - 271$.
2. Find $913 - 486$.
3. Check your answer to question 2 with a sum.
:::
