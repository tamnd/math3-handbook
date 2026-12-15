---
title: Multiplying by 10, 100 and 1000
---

At the start of the chapter, Lan asked how high a stack of 10 sheets is, when one sheet is 0.1 mm. Now we answer her question for any decimal.

## Ten copies of a part

What is $10 \times 0.04$? Look at @fig:dpl-ten-copies. In (a), each of the 10 columns has 4 cells shaded. One column is a tenth, and 4 cells of it are 0.04, so the square shows 10 copies of 0.04. In (b), the same 40 cells fill 4 whole columns. 4 columns are 4 tenths.

::: figure fig:dpl-ten-copies {fig=s6-dpl-ten-copies width=0.8}
Why $10 \times 0.04 = 0.4$. (a) Ten copies of 4 hundredths, 4 cells in each column. (b) The same 40 cells fill 4 columns, which are 4 tenths.
:::

So $10 \times 0.04 = 0.4$. The 4 was in the hundredths place, and now it is in the tenths place. It moved one place to the left. This is what @prop:dpl-ten-of-each says: 10 hundredths make 1 tenth, so 10 times 4 hundredths make 4 tenths.

## The digits move, the point stays

Now look at @fig:dpl-times-chart. Each row is 10 times the row above. Each digit moves one place to the left, and the point does not move.

::: figure fig:dpl-times-chart {fig=s6-dpl-times-chart width=1}
A place value chart with the rows 0.347, 3.47, 34.7 and 347. Each row is 10 times the row above. Arrows join each digit to the same digit one place to the left.
:::

::: proposition prop:dpl-times-power (Multiplying by 10, 100 and 1000)
To multiply a decimal by 10, move each digit one place to the left. To multiply by 100, move each digit two places to the left. To multiply by 1000, move each digit three places to the left. The point stays where it is.
:::

::: proof (Why it works)
By @prop:dpl-place-worth, each place is worth 10 times the place on its right. When we multiply by 10, each part of the number becomes 10 times as large. So 3 tenths become 3 ones, 4 hundredths become 4 tenths, and so on: each digit goes to the place on its left. To multiply by 100 is to multiply by 10 and then by 10 again, so each digit moves two places. To multiply by 1000 is to multiply by 10 three times, so each digit moves three places.
:::

In words that many people use, "the point moves to the right". The answer is the same, but it is the digits that change their places. The point always sits after the ones.

::: example ex:dpl-paper-stack (Lan's stacks of paper)
One sheet is 0.1 mm thick.

- 10 sheets: $10 \times 0.1 = 1$. The 1 moves from the tenths to the ones. The stack is 1 mm high.
- 100 sheets: $100 \times 0.1 = 10$. The 1 moves two places, to the tens. The stack is 10 mm high.
- 1000 sheets: $1000 \times 0.1 = 100$. The 1 moves three places, to the hundreds. The stack is 100 mm high.

This is what @fig:dpl-opening shows.
:::

::: example ex:dpl-fill-zeros (Empty places get a zero)
Find $1000 \times 0.52$. The 5 is in the tenths and the 2 is in the hundredths. Move each digit three places to the left: the 5 goes to the hundreds and the 2 goes to the tens. The ones place is empty, so we write a 0 there: $1000 \times 0.52 = 520$.
:::

::: example ex:dpl-times-hundred (A decimal times 100)
Find $100 \times 0.026$. The 2 moves from the hundredths to the ones, and the 6 moves from the thousandths to the tenths. So $100 \times 0.026 = 2.6$. Check with fractions: $100 \times \frac{26}{1000} = \frac{2600}{1000} = \frac{26}{10} = 2.6$.
:::

::: pitfall pit:dpl-add-zero (Add a zero)
For whole numbers, you know a quick way: $25 \times 10 = 250$, so "add a zero". This does not work for decimals. Kim writes $2.5 \times 10 = 2.50$. But 2.50 is the same number as 2.5. The right answer is 25: the 2 moves to the tens and the 5 moves to the ones. Move the digits, not the zeros.
:::

::: check chk:dpl-times
1. Find $10 \times 6.3$, $100 \times 6.3$ and $1000 \times 6.3$.
2. Find $100 \times 0.007$.
3. A coin is 1.85 mm thick. How high is a stack of 100 of these coins?
:::
