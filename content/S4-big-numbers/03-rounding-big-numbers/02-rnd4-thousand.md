---
title: The nearest thousand
---

The board of the stadium showed $24\,873$. The newspaper wrote $25\,000$. It rounded to the nearest thousand.

## On the number line

$24\,873$ is between two thousands: $24\,000$ and $25\,000$. @fig:s4-rnd4-thousand shows this part of the number line, with a tick at each hundred.

::: figure fig:s4-rnd4-thousand {fig=s4-rnd4-thousand width=1}
The number line from $24\,000$ to $25\,000$. The middle, $24\,500$, is dashed. $24\,873$ is 873 from $24\,000$ and 127 from $25\,000$.
:::

$24\,873$ is 873 from $24\,000$ and only 127 from $25\,000$. So $25\,000$ is the nearer thousand. The middle is $24\,500$, and $24\,873$ is past it. So $24\,873$ rounds to $25\,000$ to the nearest thousand.

## Look at the next digit

You do not need to draw a number line every time. The digits tell you if a number is before or past the middle. To round to the nearest thousand, look at the hundreds digit. In $24\,873$ it is 8. The number is $24\,000 + 873$, and 873 is more than 500. So the number is past the middle.

::: proposition prop:rnd4-next-digit (Look at the next digit)
To round a number to a place, look at the digit on the right of that place. If it is 0, 1, 2, 3 or 4, round down: keep the digit in the rounding place. If it is 5, 6, 7, 8 or 9, round up: add one to the digit in the rounding place. In both cases, all the digits on the right of the rounding place become 0.
:::

::: proof (Why it works)
Take the nearest thousand. The digits on the right of the thousands place make the part of the number past the thousand below. In $24\,873$ this part is 873. The middle is at 500 past the thousand below. If the hundreds digit is 4 or less, the part is at most 499, so it is before the middle, and the thousand below is nearer. If the hundreds digit is 5 or more, the part is 500 or more, so the number is in the middle or past it, and it rounds up. For any other place, the reasoning is the same with that place in place of the thousands.
:::

@fig:s4-rnd4-steps shows the steps for $24\,873$. *Find the place*: the thousands digit is 4. *Look to the right*: the next digit is 8, which is 5 or more. *Round up*: the 4 becomes 5, and the digits on its right become 0. The answer is $25\,000$.

::: figure fig:s4-rnd4-steps {fig=s4-rnd4-steps width=1}
Three steps to round $24\,873$ to the nearest thousand. Find the thousands digit, 4. Look at the digit on its right, 8. Round up: $25\,000$.
:::

::: example ex:rnd4-thousands (Round to the nearest thousand)
Round 6499, 6500 and $38\,207$ to the nearest thousand.

*Answer.* In 6499 the hundreds digit is 4, so round down: 6000. In 6500 the hundreds digit is 5, so round up: 7000. The two numbers are next to each other, but 6500 is the middle, and the middle rounds up. In $38\,207$ the hundreds digit is 2, so round down: $38\,000$.
:::

::: pitfall pit:rnd4-keep-zeros (Keep the zeros)
Lan rounds $24\,873$ to the nearest thousand and writes 25. But 25 is twenty-five, not twenty-five thousand. The digits on the right of the rounding place become 0, and they stay in the number: $25\,000$.
:::

::: check chk:rnd4-thousand
1. Round 3608, 3499 and $12\,750$ to the nearest thousand.
2. To round to the nearest thousand, which digit do you look at?
3. Ben says that 8501 rounds to 8000 to the nearest thousand. Is he right?
:::
