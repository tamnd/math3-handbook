---
title: "Odd numbers and even numbers"
---

In S8 you added odd numbers with dots: $1 + 3 = 4$, $1 + 3 + 5 = 9$, $1 + 3 + 5 + 7 = 16$. The sums looked like square numbers. Now we can prove that they always are, because the odd numbers make an arithmetic sequence with the step 2.

## The sum of the odd numbers

The odd numbers are $1, 3, 5, 7, \dots$, and the $n$-th odd number is $1 + (n - 1) \cdot 2 = 2n - 1$.

::: proposition prop:gau-odd (The sum of the first $n$ odd numbers)
For every whole number $n \ge 1$,
$$ 1 + 3 + 5 + \dots + (2n - 1) = n^2. $$
:::

::: proof
The sum is an arithmetic series with $n$ terms, the first term 1 and the last term $2n - 1$. By @thm:gau-sum it is $\frac{n\left(1 + (2n - 1)\right)}{2} = \frac{n \cdot 2n}{2} = n^2$.
:::

@fig:gau-gnomons (a) shows the reason in a picture. Start with one square. Each odd number after it is an L-shape that wraps round the square from before. The L-shape round a square of side $k$ has $k$ squares on top, $k$ squares at the side and 1 square in the corner: $2k + 1$ squares. So each L-shape turns a square into the next square.

::: figure fig:gau-gnomons {fig=s20-gau-gnomons width=1}
(a) The L-shapes of 1, 3, 5, 7 and 9 squares fill a square of side 5, so $1 + 3 + 5 + 7 + 9 = 25$. (b) The L-shapes of 2, 4, 6 and 8 squares fill a rectangle of 4 by 5, so $2 + 4 + 6 + 8 = 20$.
:::

## The sum of the even numbers

The even numbers $2, 4, 6, \dots, 2n$ are twice the numbers $1, 2, 3, \dots, n$. So their sum is twice a triangle number.

::: proposition prop:gau-even (The sum of the first $n$ even numbers)
For every whole number $n \ge 1$,
$$ 2 + 4 + 6 + \dots + 2n = n(n + 1). $$
:::

::: proof
Take out the factor 2: $2 + 4 + \dots + 2n = 2(1 + 2 + \dots + n) = 2 \cdot \frac{n(n + 1)}{2} = n(n + 1)$, by @prop:gau-first-n.
:::

In @fig:gau-gnomons (b) the L-shapes of the even numbers build rectangles instead of squares. The rectangle of $k$ by $k + 1$ squares grows into the rectangle of $k + 1$ by $k + 2$ squares when we add $2(k + 1)$ squares.

The two sums fit together. The first $2n$ whole numbers are the first $n$ odd numbers and the first $n$ even numbers, so $n^2 + n(n + 1) = T_{2n}$. Check: $n^2 + n^2 + n = 2n^2 + n = \frac{2n(2n + 1)}{2}$.

## Odd numbers in blocks

The sum of a block of odd numbers in the middle is a difference of two squares. For example, $21 + 23 + \dots + 39$ is the sum of the first 20 odd numbers less the sum of the first 10, since 21 is the 11th odd number and 39 is the 20th. So it is $20^2 - 10^2 = 300$.

Here is a surprise. Put the first odd numbers in blocks that grow by one number each time:
$$ \frac{1}{3} = \frac{1 + 3}{5 + 7} = \frac{1 + 3 + 5}{7 + 9 + 11} = \frac{1 + 3 + 5 + 7}{9 + 11 + 13 + 15}. $$
Each fraction is $\frac13$: for example, $\frac{4}{12}$ and $\frac{9}{27}$.

::: proposition prop:gau-third (A third, again and again)
For every whole number $n \ge 1$, the sum of the first $n$ odd numbers is one third of the sum of the next $n$ odd numbers.
:::

::: proof
The first $n$ odd numbers add up to $n^2$, by @prop:gau-odd. The first $2n$ odd numbers add up to $(2n)^2 = 4n^2$. So the next $n$ odd numbers add up to $4n^2 - n^2 = 3n^2$, which is 3 times $n^2$.
:::

::: example ex:gau-falling (A falling stone)
A stone falls from rest, and we neglect the air. In the first second it falls about 4.9 m. In each later second it falls 9.8 m more than in the second before. So the distances of the seconds are 4.9 m, 14.7 m, 24.5 m, 34.3 m, and so on: 4.9 m times the odd numbers 1, 3, 5, 7.

After $n$ seconds the stone has fallen $4.9 \cdot \left(1 + 3 + \dots + (2n - 1)\right) = 4.9n^2$ metres, by @prop:gau-odd. After 3 seconds this is $4.9 \cdot 9 = 44.1$ m. @fig:gau-falling shows the first 4 seconds. By @prop:gau-third, the stone falls 3 times as far in seconds 3 and 4 as in seconds 1 and 2.
:::

::: figure fig:gau-falling {fig=s20-gau-falling width=0.85}
A stone falls from rest. The dots show it at the times 0, 1, 2, 3 and 4 seconds. On the right are the distances of each second, 4.9 m times 1, 3, 5 and 7. On the left are the distances from the start, 4.9 m times 1, 4, 9 and 16.
:::

::: check chk:gau-odd
1. Find the sum of the first 30 odd numbers and the sum of the first 30 even numbers.
2. Find $51 + 53 + \dots + 99$ as a difference of two squares.
3. How far has the stone of @ex:gau-falling fallen after 5 seconds? How far does it fall in the fifth second?
4. Draw the L-shape that turns a square of side 6 into a square of side 7. How many squares has it?
:::
