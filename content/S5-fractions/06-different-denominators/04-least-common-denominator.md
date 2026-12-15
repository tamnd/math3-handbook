---
title: The least common denominator
---

The product of the denominators always works. But it can make small parts. Take $\frac{1}{4} + \frac{1}{6}$. The product is $4 \times 6 = 24$, so we can count in 24ths: $\frac{6}{24} + \frac{4}{24} = \frac{10}{24}$. That is right, but 24ths are small, and the numbers are large. Is there a larger part that fits into both quarters and sixths? In Chapter 4 you met such a smaller common denominator. Now we give it a name.

## Multiples of the denominators

A part fits into quarters when its denominator is a multiple of 4. It fits into sixths when its denominator is a multiple of 6. So we look for numbers that are multiples of both 4 and 6. In S4, Chapter 8, you listed multiples with hops on the number line. @fig:common-multiples shows hops of 4 and hops of 6.

::: figure fig:common-multiples {fig=s5-common-multiples width=0.95}
A number line from 0 to 24. The hops of 4 above the line land on 4, 8, 12, 16, 20, 24. The hops of 6 below the line land on 6, 12, 18, 24. Both land on 12 and 24.
:::

- Multiples of 4: 4, 8, **12**, 16, 20, **24**, ...
- Multiples of 6: 6, **12**, 18, **24**, ...

Both kinds of hops land on 12 and on 24. The first place where they meet is 12. So twelfths fit into quarters and into sixths, and 12 is the smallest number that does this. We call 12 the **least common denominator** of $\frac{1}{4}$ and $\frac{1}{6}$. It is the least common multiple of the two denominators.

::: definition def:common-least (Least common denominator)
The least common denominator of two fractions is the smallest number that is a multiple of both denominators.
:::

Now we add in twelfths. Four quarters make 12 twelfths, so each quarter is 3 twelfths. Each sixth is 2 twelfths. @fig:common-quarters-sixths shows this with strips.

$$\frac{1}{4} + \frac{1}{6} = \frac{3}{12} + \frac{2}{12} = \frac{5}{12}$$

::: figure fig:common-quarters-sixths {fig=s5-common-quarters-sixths width=0.95}
Three strips of the same length. Top: one quarter, which is 3 twelfths. Middle: one sixth, which is 2 twelfths. Bottom: a strip in twelfths, with 3 shaded and 2 hatched, five twelfths.
:::

The sum $\frac{10}{24}$ from the product is the same amount as $\frac{5}{12}$: cut each twelfth into 2 equal parts, and 5 twelfths become 10 24ths. Both answers are right. With the least common denominator, the numbers are smaller, and we often do not need to simplify at the end.

## How to find it

1. Take the larger denominator.
2. Is it a multiple of the smaller denominator? If yes, it is the least common denominator.
3. If not, take the next multiple of the larger denominator, and ask again.

This is a short way to make the two lists. You list only the multiples of the larger number, and you test each one.

::: example ex:common-sixths-eighths (Sixths and eighths)
Find $\frac{5}{6} + \frac{3}{8}$. The larger denominator is 8. Is 8 a multiple of 6? No. Is 16? No. Is 24? Yes, $6 \times 4 = 24$. So the least common denominator is 24. Then $\frac{5}{6} = \frac{5 \times 4}{6 \times 4} = \frac{20}{24}$ and $\frac{3}{8} = \frac{3 \times 3}{8 \times 3} = \frac{9}{24}$. The sum is $\frac{29}{24}$, which is more than 1. The product of the denominators is 48, so in 48ths the numbers would be twice as large.
:::

::: example ex:common-three-nine (When one is a multiple)
Find $\frac{2}{3} + \frac{2}{9}$. The larger denominator 9 is a multiple of 3. So 9 is the least common denominator, as in @sec:rename-one. $\frac{2}{3} = \frac{6}{9}$, and the sum is $\frac{8}{9}$.
:::

::: example ex:common-no-shared (When the product is the least)
Find $\frac{1}{3} + \frac{1}{4}$. Multiples of 4: 4, 8, 12. The first one that is a multiple of 3 is 12, which is $3 \times 4$. So here the least common denominator is the product. $\frac{1}{3} + \frac{1}{4} = \frac{4}{12} + \frac{3}{12} = \frac{7}{12}$.
:::

::: pitfall pit:common-any-common (Any common denominator is right)
Some readers think that the product of the denominators gives a wrong answer. It does not. Any common denominator gives the right amount. The least one keeps the numbers small. If you use a larger one, you can simplify the answer at the end, as in Chapter 3.
:::

::: check chk:least-common-denominator
1. List the first five multiples of 6 and of 9. What is the least common denominator of $\frac{1}{6}$ and $\frac{1}{9}$?
2. Find $\frac{1}{6} + \frac{2}{9}$.
3. Find $\frac{3}{10} + \frac{1}{4}$ with the least common denominator.
:::
