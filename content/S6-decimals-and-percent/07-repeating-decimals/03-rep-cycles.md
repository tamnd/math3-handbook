---
title: Why the digits repeat
---

For $\frac{1}{3}$, the same digit comes again and again. Other fractions repeat a longer block. Kim divides 1 by 7 and writes the remainders in a different colour. Look at @fig:rep-long-seven.

::: figure fig:rep-long-seven {fig=s6-rep-long-seven width=0.42}
The long division $1 \div 7$. The remainders are 3, 2, 6, 4, 5 and then 1. The remainder 1 is the number that Kim started with.
:::

## Follow the remainders

After six steps, the remainder is 1 again. At the start she had 1 one, which is 10 tenths. Now she has 1 millionth, which is 10 ten-millionths. She divides 10 by 7 again, so the step is the same, so the next digit is 1 again, then 4, 2, 8, 5 and 7. So
$$\frac{1}{7} = 0.142857142857\ldots = 0.\overline{142857}.$$

We can draw the remainders on a circle. Look at @fig:rep-cycle.

::: figure fig:rep-cycle {fig=s6-rep-cycle width=0.42}
The remainders of $1 \div 7$ on a circle. Each arrow is one step of the long division. The number on the arrow is the digit that the step writes in the quotient.
:::

Each step goes from one remainder to the next. Start at 1 and go round: the arrows give the digits 1, 4, 2, 8, 5, 7, and then you are back at 1.

::: proposition prop:rep-repeat (A long division ends or repeats)
Divide a whole number by a whole number $n$ with a long division, and go on past the point. Then the digits of the quotient either end or repeat. The block that repeats has at most $n - 1$ digits.
:::

::: proof (Why it works)
After we use all the digits of the number, each step writes a 0 next to the remainder and divides by $n$. So each step depends only on the remainder before it. A remainder is always less than $n$: it is one of $0, 1, 2, \ldots, n - 1$. If a remainder is 0, the division ends. If not, there are only $n - 1$ remainders that can come. So after at most $n - 1$ steps, a remainder comes for the second time. From there, the steps are the same as before, so the digits repeat. There were at most $n - 1$ steps between, so the block has at most $n - 1$ digits.
:::

For $n = 7$, the block has at most 6 digits, and $\frac{1}{7}$ uses all 6. For $n = 3$, the block has at most 2 digits, and $\frac{1}{3}$ uses only 1.

## Other sevenths

The circle also gives the other sevenths. For $\frac{2}{7}$, the long division starts with the remainder 2 at the first step. Start at 2 on the circle and go round.

::: example ex:rep-two-sevenths (Two sevenths)
For $\frac{2}{7}$, start at 2 in @fig:rep-cycle. The arrows give the digits 2, 8, 5, 7, 1, 4, and then you are back at 2. So $\frac{2}{7} = 0.\overline{285714}$. It has the same six digits as $\frac{1}{7}$, in the same order round the circle, but it starts at a different place.
:::

## When the block starts later

The block does not always start right after the point.

Look at the long division of 1 by 6 in @fig:rep-sixth.

::: figure fig:rep-sixth {fig=s6-rep-sixth width=0.42}
The long division $1 \div 6$. The first remainder is 4, and then the remainder is 4 again at each step.
:::

::: example ex:rep-sixth (One sixth)
Find $\frac{1}{6}$. 10 tenths divided by 6 is 1 tenth, remainder 4 tenths. 40 hundredths divided by 6 is 6 hundredths, remainder 4 hundredths. The remainder 4 comes again, so the 6 repeats. So $\frac{1}{6} = 0.1666\ldots = 0.1\overline{6}$. The bar is over the 6 only, because the 1 does not repeat. Note that $0.\overline{16}$ is a different number: $0.161616\ldots$
:::

::: example ex:rep-eleventh (One eleventh)
Find $\frac{1}{11}$. 10 tenths divided by 11 is 0 tenths, remainder 10 tenths. 100 hundredths divided by 11 is 9 hundredths, remainder 1 hundredth. The remainder 1 is the start again. So $\frac{1}{11} = 0.090909\ldots = 0.\overline{09}$. The block is 09, with two digits.
:::

::: pitfall pit:rep-stop-early (Do not stop too early)
Ben divides 1 by 7 and gets 0.142. "No digit comes again," he says, "so this decimal does not repeat." But he stopped after three steps. The block of $\frac{1}{7}$ has six digits. To find the block, do not look at the digits. Look at the remainders, and go on until a remainder comes for the second time.
:::

::: check chk:rep-cycles
1. Find $\frac{1}{12}$ with a long division. Which remainder comes again? Write the decimal with a bar.
2. Use @fig:rep-cycle to write $\frac{5}{7}$ as a repeating decimal.
3. When you divide by 9, what is the largest number of digits that the block can have?
:::
