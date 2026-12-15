---
title: Adding and subtracting rational numbers
---

After a week of rain, the level of the lake is $\tfrac{2}{3}$ metres above the mark. Then it falls by $\tfrac{3}{4}$ metres. What is the new level? The fall is a change of $-\tfrac{3}{4}$, so the new level is $\tfrac{2}{3} + (-\tfrac{3}{4}) = \tfrac{2}{3} - \tfrac{3}{4}$. @fig:rq-add shows the two moves on a line in twelfths. The first move goes 8 twelfths to the right, and the second goes 9 twelfths to the left. So the level ends one twelfth below the mark: $\tfrac{2}{3} - \tfrac{3}{4} = -\tfrac{1}{12}$.

::: figure fig:rq-add {fig=s10-rq-add width=0.9}
The sum $\tfrac{2}{3} + (-\tfrac{3}{4})$ as two moves: $+\tfrac{8}{12}$ from 0, then $-\tfrac{9}{12}$. The moves end at $-\tfrac{1}{12}$.
:::

The moves are the moves of Chapter 3, with steps of one twelfth in place of steps of 1. So the rules for integers should work again. They do.

::: proposition prop:rq-add-rules (The rules for adding and subtracting)
The rules of Chapters 3 and 4 hold for all rational numbers:

1. To add two numbers with the same sign, add their absolute values, and keep the sign.
2. To add two numbers with different signs, subtract the smaller absolute value from the larger, and take the sign of the number with the larger absolute value.
3. To subtract a number, add its opposite: $p - q = p + (-q)$.
:::

::: proof
In Chapters 3 and 4 the rules came from the laws of addition, from $q + (-q) = 0$, and from the meaning of subtraction as the missing number. Chapter 3 showed that the laws of addition hold for fractions and decimals too, with moves on the line. The proofs used nothing else. They did not use that the numbers were whole. So the same proofs work, word for word, for all rational numbers.
:::

For fractions there is one more tool. With a common positive denominator $d$, the numerators are integers, and
$$\frac{a}{d} + \frac{c}{d} = \frac{a + c}{d}.$$
This holds because $\tfrac{a}{d}$ is $a$ steps of $\tfrac{1}{d}$, and $\tfrac{c}{d}$ is $c$ steps of $\tfrac{1}{d}$. Together they make $a + c$ steps of $\tfrac{1}{d}$. So a sum of fractions becomes a sum of integers in the numerator.

::: example ex:rq-add (Sums and differences)
1. $\tfrac{2}{3} - \tfrac{3}{4} = \tfrac{8}{12} - \tfrac{9}{12} = \tfrac{-1}{12} = -\tfrac{1}{12}$.
2. $\tfrac{3}{4} - \tfrac{5}{6} = \tfrac{9}{12} - \tfrac{10}{12} = -\tfrac{1}{12}$.
3. $-\tfrac{2}{5} + (-\tfrac{1}{10}) = \tfrac{-4}{10} + \tfrac{-1}{10} = \tfrac{-5}{10} = -\tfrac{1}{2}$.
4. $(-7) - (-3) = (-7) + 3 = -4$.
5. $-1.5 + 0.25 = -1.25$: the signs are different, and $1.5 - 0.25 = 1.25$.
:::

::: example ex:rq-add-non (A non-example)
Leo writes $(-\tfrac{1}{2}) + (-\tfrac{1}{3}) = -\tfrac{2}{5}$. He adds the numerators and adds the denominators. But two negative numbers give a sum further from 0 than each of them, and $-\tfrac{2}{5}$ is between $-\tfrac{1}{2}$ and $-\tfrac{1}{3}$. With the common denominator 6, the sum is $\tfrac{-3}{6} + \tfrac{-2}{6} = \tfrac{-5}{6}$.
:::

## A method for any sum or difference

::: example ex:rq-method-add (Subtracting a negative fraction)
Find $-\tfrac{5}{6} - (-\tfrac{3}{8})$.

Step 1. Change the subtraction into addition of the opposite: $-\tfrac{5}{6} - (-\tfrac{3}{8}) = -\tfrac{5}{6} + \tfrac{3}{8}$.

Step 2. Find a common denominator. $\operatorname{lcm}(6, 8) = 24$, so $-\tfrac{5}{6} = \tfrac{-20}{24}$ and $\tfrac{3}{8} = \tfrac{9}{24}$.

Step 3. Add the numerators as integers: $(-20) + 9 = -11$.

Step 4. So the answer is $\tfrac{-11}{24} = -\tfrac{11}{24}$. Check the size: $-\tfrac{5}{6}$ is about $-0.83$, and $\tfrac{3}{8} = 0.375$. The sum is about $-0.46$, and $-\tfrac{11}{24}$ is about $-0.46$.
:::

::: pitfall pit:rq-numerator-sign (Put the sign in the numerator first)
In $-\tfrac{3}{4} + \tfrac{1}{6}$, write $-\tfrac{3}{4} = \tfrac{-9}{12}$ before you add. Then $\tfrac{-9}{12} + \tfrac{2}{12} = \tfrac{-7}{12}$. A common error is $\tfrac{9}{12} + \tfrac{2}{12} = \tfrac{11}{12}$ with a minus sign put in front at the end, which gives $-\tfrac{11}{12}$. The two numbers have different signs, so their absolute values must be subtracted, not added.
:::

::: check chk:rq-adding-rationals
1. Find $\tfrac{1}{4} - \tfrac{2}{3}$ and $-\tfrac{1}{4} - \tfrac{2}{3}$.
2. Find $-2\tfrac{1}{2} + 1\tfrac{3}{4}$.
3. The temperature is $-1.8$ degrees and it rises by 2.5 degrees. What is the new temperature?
4. Without a calculation, is $-\tfrac{5}{7} + \tfrac{2}{3}$ positive or negative? Why?
:::
