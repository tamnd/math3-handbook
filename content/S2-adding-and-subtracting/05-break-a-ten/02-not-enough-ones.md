---
title: When there are not enough ones
---

Now find $52 - 17$, as Lan did with her sticks. Build 52 with 5 rods and 2 small cubes, as in @fig:break-ten-steps (a). You must take away 1 rod and 7 small cubes. One rod is easy. But there are only 2 small cubes, and you need 7.

::: figure fig:break-ten-steps {fig=s2-break-ten-steps width=1}
$52 - 17$ with blocks. (a) 52 as 5 rods and 2 small cubes. (b) One rod is now ten small cubes (white): 4 rods and 12 small cubes. (c) Take away 1 rod and 7 small cubes.
:::

So swap one rod for ten small cubes. In @fig:break-ten-steps (b) the ten new cubes are white. Now there are 4 rods and 12 small cubes. That is still 52, because a rod is ten small cubes (@prop:break-a-hundred). We say that we break a ten.

Now there are enough ones. Take away 7 small cubes and 1 rod, as in @fig:break-ten-steps (c). Left are 3 rods and 5 small cubes. So $52 - 17 = 35$.

When you break a ten of the top number into ten ones so that you can subtract, you **borrow** a ten. This word is old, and many grown-ups use it. But be careful: nothing is given back later. Borrowing means breaking a ten. The ten stays in the number as ten ones, so the number does not change.

::: proposition prop:brk-break-ten-to-subtract (Break a ten to subtract)
If the top number has fewer ones than the number that you take away, break one ten of the top number into ten ones. The top number stays the same. It has one ten less and ten ones more, and now it has enough ones.
:::

::: proof (Why it works)
A ten is ten ones, so the swap does not change the top number (@prop:break-a-hundred). And after the swap there are always enough ones. The top number now has at least 10 ones. The number that you take away has at most 9 ones, because a digit is never more than 9.
:::

## Write the break

You do not have to draw the blocks each time. @fig:break-written (a) shows 52 after the break, in a place value chart: 4 tens and 12 ones. In @fig:break-written (b) we write the same break in columns. Cross out the 5 tens and write 4 above them. Cross out the 2 ones and write 12 above them. Then subtract: ones $12 - 7 = 5$, tens $4 - 1 = 3$.

::: figure fig:break-written {fig=s2-break-written width=0.9}
52 after the break. (a) In a place value chart: 4 tens and 12 ones. (b) In columns: the 5 is crossed out to 4, the 2 is crossed out to 12, and the answer is 35.
:::

The small numbers above show the top number after the break. Always look at the ones first. If there are enough ones, you need no break. If there are not enough ones, break a ten.

::: example ex:brk-ninety-one (Ninety-one take away forty-six)
What is $91 - 46$? There is 1 one, and you need 6 ones. So break a ten: 91 is 8 tens and 11 ones. Ones: $11 - 6 = 5$. Tens: $8 - 4 = 4$. So $91 - 46 = 45$. Check: $45 + 46 = 91$.
:::

::: example ex:brk-seventy (A zero in the ones)
What is $70 - 28$? There are 0 ones, and you need 8. Break a ten: 70 is 6 tens and 10 ones. Ones: $10 - 8 = 2$. Tens: $6 - 2 = 4$. So $70 - 28 = 42$.
:::

::: pitfall pit:brk-smaller-from-larger (Do not take the smaller digit from the bigger one)
Ben writes $52 - 17 = 45$, as in @fig:break-pitfall (a). In the ones column he sees 2 and 7. He cannot take 7 from 2, so he takes 2 from 7 and writes 5. But 52 has 2 ones, and you must take 7 ones away from them, not 2 ones from 7. Check Ben's answer with an addition, as in @fig:break-pitfall (b): $45 + 17 = 62$, not 52. So 45 is wrong. Always take the bottom digit from the top digit. If the top digit is too small, break a ten.
:::

::: figure fig:break-pitfall {fig=s2-break-pitfall width=0.8}
(a) Ben's wrong answer: in the ones he took 2 from 7. (b) The check: $45 + 17 = 62$, and 62 is not 52.
:::

::: check chk:brk-not-enough
1. Find $43 - 18$.
2. Find $80 - 34$.
3. Do you need to break a ten for $65 - 32$? For $65 - 38$? Find both answers.
:::
