---
title: One third does not end
---

Look again at Ben's long division in @fig:rep-opening. In the first step, 1 one is 10 tenths, and 10 tenths shared by 3 are 3 tenths each, with 1 tenth left over. The 1 tenth is 10 hundredths. Shared by 3, they give 3 hundredths each, with 1 hundredth left over. Each step starts with 10 and ends with a remainder of 1.

## Share a hundred square

A picture shows the same thing. Cut one whole into 100 hundredths, and share them by 3. Look at @fig:rep-hundred-third.

::: figure fig:rep-hundred-third {fig=s6-rep-hundred-third width=0.4}
A hundred square shared by 3. Each share gets 33 hundredths: one share is shaded, one is hatched and one is white. One hundredth, in grey, is left over.
:::

Each share is 0.33 and a part of the grey hundredth. If we cut the grey hundredth into 10 thousandths, each share gets 3 more, and 1 thousandth is left over. The share is then 0.333 and a part of a thousandth. A small piece is always left over, so the sharing never ends.

::: proposition prop:rep-third (One third does not end)
No decimal that ends is equal to $\frac{1}{3}$.
:::

::: proof (Why it works)
A decimal that ends is a fraction with a denominator of 10, 100, 1000, and so on. Say that $\frac{1}{3} = \frac{N}{1000}$ for a whole number $N$. Then $3 \times N = 1000$. But $1000 = 999 + 1$, and $999 = 3 \times 333$. So 1000 divided by 3 leaves a remainder of 1, and no whole number $N$ gives $3 \times N = 1000$. The same reason works for 10, 100 and every larger power of ten: each one is a number with only the digit 9, plus 1.
:::

## Zoom in on the number line

Where is $\frac{1}{3}$ on the number line? It is between 0.3 and 0.4. Zoom in on that part, and cut it into hundredths. Look at @fig:rep-third-zoom.

::: figure fig:rep-third-zoom {fig=s6-rep-third-zoom width=1}
Three number lines. Each line is a zoom of one tenth of the line above it. On each line, $\frac{1}{3}$ is one third of the way between two ticks, and never on a tick.
:::

On the second line, $\frac{1}{3}$ is between 0.33 and 0.34. On the third line, it is between 0.333 and 0.334. Each zoom gives one more digit 3, and $\frac{1}{3}$ is never on a tick. So we write
$$\frac{1}{3} = 0.333\ldots$$
The three dots mean "the digits go on in the same way for ever".

## The bar

A decimal whose digits go on for ever, with a block of digits that repeats again and again, is a **repeating decimal**. To write it in a short form, we put a bar over the block that repeats:
$$\frac{1}{3} = 0.\overline{3}, \qquad 0.454545\ldots = 0.\overline{45}, \qquad 0.1666\ldots = 0.1\overline{6}.$$
In $0.\overline{45}$ the block is 45. In $0.1\overline{6}$ the digit 1 comes once, and then the 6 repeats.

::: example ex:rep-two-thirds (Two thirds)
Find $\frac{2}{3}$ with a long division. Write 2 as 2.000. 20 tenths divided by 3 is 6 tenths, remainder 2 tenths. 20 hundredths divided by 3 is 6 hundredths, remainder 2 hundredths. The remainder is always 2, so the digit is always 6. So $\frac{2}{3} = 0.666\ldots = 0.\overline{6}$.
:::

::: pitfall pit:rep-not-three-tenths (0.3 is not one third)
Some learners write $\frac{1}{3} = 0.3$. But $0.3 = \frac{3}{10}$, and $3 \times 0.3 = 0.9$, not 1. On the first line of @fig:rep-third-zoom, 0.3 is a tick to the left of $\frac{1}{3}$. Also 0.33 and 0.333 are a little less than $\frac{1}{3}$. Only $0.\overline{3}$, with all its digits, is equal to $\frac{1}{3}$.
:::

::: check chk:rep-third
1. Find $\frac{1}{9}$ with a long division. Write it with a bar.
2. Put in order from the smallest: $0.34$, $\frac{1}{3}$, $0.3$, $0.333$.
3. Write $0.\overline{8}$ and $0.\overline{27}$ with six digits after the point.
:::
