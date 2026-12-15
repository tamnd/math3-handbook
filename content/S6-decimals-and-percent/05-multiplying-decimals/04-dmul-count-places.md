---
title: Count the digits after the point
---

Drawing small squares takes time. A rule gives the product of any two decimals in a short time, and the area model shows why the rule works.

## Multiply, then count

Look at these products. In each line, the digits are the digits of $23 \times 14 = 322$. Only the place of the point changes.

| Multiplication | Digits after the point in the factors | Product | Digits after the point in the product |
|---|---|---|---|
| $23 \times 14$ | $0 + 0$ | 322 | 0 |
| $2.3 \times 14$ | $1 + 0$ | 32.2 | 1 |
| $2.3 \times 1.4$ | $1 + 1$ | 3.22 | 2 |
| $0.23 \times 1.4$ | $2 + 1$ | 0.322 | 3 |

Each digit after the point in a factor makes the product 10 times smaller, so the product gets one more digit after the point.

::: proposition prop:dmul-count-places (Count the digits after the point)
To multiply two decimals, multiply them as whole numbers, with no points. Then count the digits after the point in the two factors together. The product has that number of digits after the point.
:::

::: proof (Why it works)
2.3 is 23 tenths, and 1.4 is 14 tenths. A tenth times a tenth is a hundredth, as the small squares in @fig:dmul-area-tenths show. So $2.3 \times 1.4$ is $23 \times 14 = 322$ hundredths, which is 3.22. In the same way, hundredths times tenths make thousandths. Each digit after the point in a factor gives one more digit after the point in the product.
:::

You can check this product with an area model. In @fig:dmul-split, a rectangle of 2.3 by 1.4 is cut into four parts: 2 by 1, 0.3 by 1, 2 by 0.4, and 0.3 by 0.4.

::: figure fig:dmul-split {fig=s6-dmul-split width=0.7}
A rectangle of 2.3 by 1.4. Its width is cut into 2 and 0.3, and its height into 1 and 0.4. The four parts are 2, 0.3, 0.8 and 0.12.
:::

The four parts are $2 + 0.3 + 0.8 + 0.12 = 3.22$. This is the product that the rule gives.

## Zeros in the product

Sometimes the whole-number product has too few digits. Then write zeros on the left of it before you put the point.

@fig:dmul-zeros shows $0.2 \times 0.4$ on the hundred square. The rectangle has $2 \times 4 = 8$ small squares, which is 8 hundredths, 0.08.

::: figure fig:dmul-zeros {fig=s6-dmul-zeros width=0.4}
A hundred square. The first 2 columns are tinted and the bottom 4 rows are hatched. The 8 small squares in both are shaded: $0.2 \times 0.4 = 0.08$.
:::

::: example ex:dmul-zeros (Fill with zeros)
Find $0.2 \times 0.4$ with the rule. As whole numbers, $2 \times 4 = 8$. The product needs $1 + 1 = 2$ digits after the point, but 8 has only one digit. Write 8 as 08, and put the point: 0.08. In the same way, $0.05 \times 0.3$: $5 \times 3 = 15$, and the product needs $2 + 1 = 3$ digits after the point, so it is 0.015.
:::

::: example ex:dmul-end-zero (Count before you drop a zero)
Find $2.5 \times 0.4$. As whole numbers, $25 \times 4 = 100$. The product needs 2 digits after the point, so it is 1.00. Now drop the zeros at the end: $2.5 \times 0.4 = 1$. If you drop the zeros of 100 first, you get a wrong answer.
:::

::: pitfall pit:dmul-addition-rule (The rule for addition is not the rule for multiplication)
In addition, the sum has as many digits after the point as the longer number: $0.2 + 0.4 = 0.6$. In multiplication, you add the counts: $0.2 \times 0.4 = 0.08$. Some readers write $0.2 \times 0.4 = 0.8$. But 0.8 is 2 times 0.4, and 0.2 is much less than 2.
:::

::: check chk:dmul-count-places
1. You know that $36 \times 7 = 252$. Find $3.6 \times 0.7$ and $0.36 \times 0.7$.
2. Find $0.3 \times 0.3$ and $0.04 \times 0.2$.
3. Find $1.5 \times 0.6$. Write the product without zeros at the end.
:::
