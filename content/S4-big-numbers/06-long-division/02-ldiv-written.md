---
title: Long division on paper
---

Blocks show why the sharing works, but they take space and time. Now we write the same steps on paper. Each line on the paper is one step with the blocks.

## The names of the numbers

In $936 \div 6 = 156$, the number that we divide, 936, is the **dividend**. The number that we divide by, 6, is the **divisor**. The answer, 156, is the **quotient**. When something is left at the end, it is the remainder, as in S3.

We write the work as in @fig:s4-ldiv-layout. The divisor stands on the left of a bracket. The dividend stands under a bar, and the quotient goes on top of the bar, one digit over each place. This way to divide on paper is called **long division**.

::: figure fig:s4-ldiv-layout {fig=s4-ldiv-layout width=0.75}
The long division of 936 by 6. The divisor 6 is on the left, the dividend 936 is under the bar, and the quotient 156 is on top. The rows under 936 are the steps of the sharing.
:::

## Four steps, again and again

Here is $936 \div 6$ on paper. Compare each step with the blocks in @fig:s4-ldiv-share.

1. *Divide.* 9 hundreds shared by 6 is 1 hundred each. Write 1 over the 9.
2. *Multiply.* $1 \times 6 = 6$. Write 6 under the 9. These are the hundreds that we gave out.
3. *Subtract.* $9 - 6 = 3$. These are the 3 hundreds that are left.
4. *Bring down.* Write the next digit, 3, next to the 3. Now we have 33 tens, as with the blocks.

Then the four steps come again. Divide: 33 tens shared by 6 is 5 tens each, so write 5 over the 3 of 936. Multiply: $5 \times 6 = 30$. Subtract: $33 - 30 = 3$. Bring down the 6: we have 36 ones. Divide once more: $36 \div 6 = 6$, so write 6 over the 6. Multiply: $6 \times 6 = 36$. Subtract: $36 - 36 = 0$. No digit is left to bring down, so we stop. The quotient is 156, and the remainder is 0.

@fig:s4-ldiv-cycle shows the four steps as a ring.

::: figure fig:s4-ldiv-cycle {fig=s4-ldiv-cycle width=1}
The four steps of a long division: divide, multiply, subtract, and bring down the next digit. Then divide again. When no digit is left, stop.
:::

::: proposition prop:ldiv-steps (The four steps)
Divide, multiply, subtract and bring down the next digit, and do these four steps again until no digit is left. The digits on top make the quotient. The number left at the end is the remainder, and it is smaller than the divisor.
:::

::: proof (Why it works)
Each round of the four steps is one row of @fig:s4-ldiv-share. To divide is to share one place. To multiply is to count the blocks that we gave out. To subtract is to find the blocks that are left. To bring down the next digit is to change what is left for ten of the next place and to add the blocks of that place. So the paper does what the blocks do, and the answer is the same.
:::

## Two more divisions

::: example ex:ldiv-168-paper (No digit over the first place)
Find $168 \div 7$ on paper. Look at @fig:s4-ldiv-steps (a). The 1 hundred is too few for 7, so we write no digit over the 1. We start with 16 tens instead. Divide: $16 \div 7 = 2 \text{ r } 2$, because $7 \times 2 = 14$ and $7 \times 3 = 21$ is too big. Write 2 over the 6. Multiply: 14. Subtract: $16 - 14 = 2$. Bring down the 8: 28. Divide: $28 \div 7 = 4$. Multiply: 28. Subtract: 0. So $168 \div 7 = 24$.
:::

::: figure fig:s4-ldiv-steps {fig=s4-ldiv-steps width=0.85}
Two long divisions. (a) $168 \div 7 = 24$: no digit goes over the 1. (b) $757 \div 4 = 189 \text{ r } 1$: the 1 at the bottom is the remainder.
:::

::: example ex:ldiv-757-paper (A remainder at the end)
Find $757 \div 4$ on paper, as in @fig:s4-ldiv-steps (b). Divide: $7 \div 4 = 1 \text{ r } 3$; multiply: 4; subtract: 3; bring down the 5: 35. Divide: $35 \div 4 = 8 \text{ r } 3$; multiply: 32; subtract: 3; bring down the 7: 37. Divide: $37 \div 4 = 9 \text{ r } 1$; multiply: 36; subtract: 1. No digit is left, so 1 is the remainder: $757 \div 4 = 189 \text{ r } 1$.
:::

::: pitfall pit:ldiv-rest-too-big (The rest must be smaller than the divisor)
Lan finds $757 \div 4$. For the 35 tens she writes 7, because $4 \times 7 = 28$. Then $35 - 28 = 7$. But 7 tens are enough to give one more ten to each of the 4 trays. When the number after a subtraction is as big as the divisor or bigger, the digit on top is too small. Here the digit must be 8.
:::

::: check chk:ldiv-written
1. Find $846 \div 6$ by long division. Name the dividend, the divisor and the quotient.
2. Find $952 \div 7$.
3. Find $695 \div 4$. What is the remainder?
:::
