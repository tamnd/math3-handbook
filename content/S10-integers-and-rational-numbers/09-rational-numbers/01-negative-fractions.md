---
title: Negative fractions
---

On Monday the level of the lake is $-\tfrac{3}{4}$ metres. Where is this number on the number line? Start with $\tfrac{3}{4}$. It is 3 quarters to the right of 0, between 0 and 1. Its [[opposite-number|opposite]] $-\tfrac{3}{4}$ is the mirror image in 0. So it is 3 quarters to the left of 0, between $-1$ and 0, as @fig:rq-opening shows. The same idea places every negative fraction.

::: definition def:rq-negative-fraction (Negative fraction) {lean="none: school language for the opposite of a positive fraction; in Mathlib it is the negation of a positive element of Rat"}
A negative fraction is the opposite of a positive fraction. For whole numbers $a$ and $b$ with $a$ and $b$ larger than 0, the number $-\tfrac{a}{b}$ is the point at the distance $\tfrac{a}{b}$ from 0, on the left of 0.
:::

So $\lvert -\tfrac{a}{b} \rvert = \tfrac{a}{b}$, and $-\tfrac{a}{b} + \tfrac{a}{b} = 0$, as for every number and its opposite.

::: example ex:rq-negative-fractions (Negative fractions on the line)
1. $-\tfrac{1}{2}$ is halfway between $-1$ and 0.
2. $-\tfrac{5}{2} = -2\tfrac{1}{2}$ is halfway between $-3$ and $-2$. As a decimal it is $-2.5$.
3. $-\tfrac{6}{8} = -\tfrac{3}{4}$, because $\tfrac{6}{8} = \tfrac{3}{4}$ and equal numbers have equal opposites.
4. $-\tfrac{8}{4} = -2$. Some negative fractions are integers.
:::

::: example ex:rq-negative-fractions-non (A non-example)
Leo places $-\tfrac{3}{4}$ between $-3$ and $-4$, because he sees the digits 3 and 4. But $\tfrac{3}{4}$ is less than 1. So its mirror image $-\tfrac{3}{4}$ is less than 1 unit from 0. It lies between $-1$ and 0, not between $-4$ and $-3$.
:::

## Three ways to write a negative fraction

The fraction bar means division. In Chapter 6 we saw that $\tfrac{-12}{3} = (-12) \div 3 = -4$ and $\tfrac{12}{-3} = 12 \div (-3) = -4$. The same holds for every fraction. @fig:rq-share shows $-\tfrac{3}{4}$ in two ways. On the top line it is three steps of $-\tfrac{1}{4}$. On the bottom line it is one of 4 equal parts of $-3$, so it is $(-3) \div 4$.

::: figure fig:rq-share {fig=s10-rq-share width=0.9}
Top: three steps of $-\tfrac{1}{4}$ end at $-\tfrac{3}{4}$. Bottom: 4 equal steps of $-\tfrac{3}{4}$ end at $-3$, so $(-3) \div 4 = -\tfrac{3}{4}$.
:::

::: proposition prop:rq-three-ways (Three ways to write a negative fraction)
For whole numbers $a$ and $b$ with $b$ not 0,
$$-\frac{a}{b} = \frac{-a}{b} = \frac{a}{-b}, \qquad \frac{-a}{-b} = \frac{a}{b}.$$
:::

::: proof
The fraction $\tfrac{-a}{b}$ means $(-a) \div b$. In Chapter 6, the quotient $(-a) \div b$ is the one number $c$ with $c \times b = -a$. Try $c = -\tfrac{a}{b}$. A negative number times a positive number is negative, so $(-\tfrac{a}{b}) \times b = -(\tfrac{a}{b} \times b) = -a$. So $c = -\tfrac{a}{b}$ fits, and there is only one quotient. So $\tfrac{-a}{b} = -\tfrac{a}{b}$. In the same way, $(-\tfrac{a}{b}) \times (-b) = \tfrac{a}{b} \times b = a$, because two negative factors give a positive product. So $\tfrac{a}{-b} = -\tfrac{a}{b}$. Last, $\tfrac{a}{b} \times (-b) = -a$, so $\tfrac{-a}{-b} = \tfrac{a}{b}$.
:::

So a minus sign can move from the front of a fraction to the numerator or to the denominator. Two minus signs in one fraction cancel. In this book we put the minus sign in front or in the numerator, and we keep the denominator positive.

::: example ex:rq-three-ways (Moving the minus sign)
1. $\tfrac{-5}{8} = \tfrac{5}{-8} = -\tfrac{5}{8}$.
2. $\tfrac{-6}{-10} = \tfrac{6}{10} = \tfrac{3}{5}$.
3. $\tfrac{7}{-21} = -\tfrac{7}{21} = -\tfrac{1}{3}$. To simplify, divide by $\gcd(7, 21) = 7$, as in Chapter 8.
4. $-\tfrac{-2}{3} = \tfrac{2}{3}$, because the opposite of $-\tfrac{2}{3}$ is $\tfrac{2}{3}$.
:::

## A method for placing a negative fraction

::: example ex:rq-method-place (Placing a negative fraction)
Place $-\tfrac{7}{3}$ on the number line.

Step 1. Forget the sign for a moment, and write $\tfrac{7}{3}$ as a mixed number: $7 = 2 \times 3 + 1$, so $\tfrac{7}{3} = 2\tfrac{1}{3}$.

Step 2. Place $\tfrac{7}{3}$: it is between 2 and 3, one third of the way from 2 to 3.

Step 3. Take the mirror image in 0. So $-\tfrac{7}{3}$ is between $-3$ and $-2$, one third of the way from $-2$ to $-3$.

Step 4. Check: $-\tfrac{7}{3} = -2\tfrac{1}{3}$, and $-3 < -2\tfrac{1}{3} < -2$.
:::

::: pitfall pit:rq-mixed (A negative mixed number)
The mixed number $-2\tfrac{1}{3}$ is the opposite of $2\tfrac{1}{3}$. So $-2\tfrac{1}{3} = -(2 + \tfrac{1}{3}) = -2 - \tfrac{1}{3}$. It is not $-2 + \tfrac{1}{3}$, which is $-1\tfrac{2}{3}$. The minus sign belongs to the whole mixed number, to the whole part and to the fraction part.
:::

::: check chk:rq-negative-fractions
1. Between which two integers is $-\tfrac{11}{4}$? Write it as a mixed number.
2. Write $\tfrac{9}{-12}$ with the minus sign in front, in simplest form.
3. Is $\tfrac{-4}{-5}$ positive or negative?
4. Which number is $-1\tfrac{1}{2}$: $-\tfrac{1}{2}$ or $-\tfrac{3}{2}$?
:::
