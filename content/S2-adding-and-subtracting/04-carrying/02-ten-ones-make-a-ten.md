---
title: Ten ones make a ten
---

Now find $47 + 26$, as Ben did with his sticks. Build 47 and 26 with blocks, and put them together. You get 6 rods and 13 small cubes, as in @fig:carry-ten-steps (a). Is the answer 6 tens and 13 ones? That is right, but it is not a number that you can write yet. A place can hold only one digit, and a digit is never more than 9.

::: figure fig:carry-ten-steps {fig=s2-carry-ten-steps width=1}
$47 + 26$ with blocks. (a) Together: 6 rods and 13 small cubes. The dashed line goes round ten of the small cubes. (b) The ten small cubes are now one rod (white): 7 rods and 3 small cubes.
:::

So take ten of the small cubes, and swap them for one rod, as in @fig:carry-ten-steps (b). Now there are 7 rods and 3 small cubes. That is still the same amount, because a rod is ten small cubes (@prop:break-a-hundred). Now each place has 9 or less. So $47 + 26 = 73$.

When the ones add up to ten or more, you make ten of them into one ten and move it to the tens. We say that you **carry** a ten. It is the same swap that you make when you break a ten in Chapter 5, but the other way round.

::: proposition prop:carry-ten (Carry a ten)
If the ones add up to 10 or more, make ten of them into one ten. Write the ones that are left in the ones place. Add the new ten to the tens.
:::

::: proof (Why it works)
Ten ones are one ten (@prop:break-a-hundred), so the swap does not change the sum. And one swap is always enough. Each number has at most 9 ones, so the ones add up to at most $9 + 9 = 18$. After you take ten away, at most 8 ones are left. That is one digit.
:::

## Write the carry

You do not have to draw the blocks each time. @fig:carry-written (a) shows the sum after the carry, in a place value chart: 7 tens and 3 ones. The carried ten is white. In @fig:carry-written (b) we write the same steps in columns.

::: figure fig:carry-written {fig=s2-carry-written width=0.9}
$47 + 26$ after the carry. (a) In a place value chart: 7 tens and 3 ones. (b) In columns: the carried ten is the small 1 over the tens, and the answer is 73.
:::

Start with the ones: $7 + 6 = 13$. That is 1 ten and 3 ones. Write the 3 under the line, in the ones place. Write a small 1 over the tens: that is the carried ten. Then add the tens, and do not forget the small 1: $1 + 4 + 2 = 7$. So $47 + 26 = 73$.

::: example ex:carry-fifty-eight (Fifty-eight and thirty-four)
What is $58 + 34$? Ones: $8 + 4 = 12$. That is 1 ten and 2 ones. Write 2, and carry 1 to the tens. Tens: $1 + 5 + 3 = 9$. So $58 + 34 = 92$.
:::

::: example ex:carry-zero-ones (Exactly ten ones)
What is $36 + 44$? Ones: $6 + 4 = 10$. That is 1 ten and 0 ones. Write 0 in the ones place, and carry 1. Tens: $1 + 3 + 4 = 8$. So $36 + 44 = 80$. The 0 keeps the ones place, so do not leave it out.
:::

::: pitfall pit:carry-whole-thirteen (Write only the ones under the ones)
Ben writes $47 + 26 = 613$, as in @fig:carry-pitfall (a). The ones make 13, and he writes the whole 13 under the line. Then the tens make 6, and he writes 6 in front of it. But 13 does not fit in the ones place: it is 1 ten and 3 ones. Kim makes a different mistake, as in @fig:carry-pitfall (b). She writes the 3 but forgets the carried ten, and gets 63. Ask: "Is the answer sensible?" 47 and 26 are both less than 50, so the sum is less than 100. That rules out 613. And 63 is too small. The tens give $40 + 20 = 60$, and the ones give $7 + 6$, which is more than 10. So the sum is more than 70. The right answer is 73.
:::

::: figure fig:carry-pitfall {fig=s2-carry-pitfall width=0.55}
Two wrong answers to $47 + 26$. (a) Ben wrote the whole 13 under the line. (b) Kim forgot the carried ten.
:::

::: check chk:carry-ten
1. Find $29 + 45$.
2. Find $63 + 27$.
3. Do you need to carry for $52 + 36$? For $57 + 36$? Find both answers.
:::
