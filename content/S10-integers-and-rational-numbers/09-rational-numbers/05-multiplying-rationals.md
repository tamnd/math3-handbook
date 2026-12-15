---
title: Multiplying and dividing rational numbers
---

In a dry summer the level of the lake falls by $\tfrac{3}{4}$ metres each week. So its change is $-\tfrac{3}{4}$ metres each week. In 2 weeks the level changes by $2 \times (-\tfrac{3}{4}) = -\tfrac{3}{2}$ metres. What was the level 2 weeks ago, compared with today? Time in the past is negative, so we need $(-2) \times (-\tfrac{3}{4})$. Two weeks ago the water was $\tfrac{3}{2}$ metres higher. So $(-2) \times (-\tfrac{3}{4}) = \tfrac{3}{2}$, as the rules of signs of Chapter 5 say.

::: proposition prop:rq-multiply (Multiplying rational numbers)
For integers $a$ and $c$ and whole numbers $b$ and $d$ that are not 0,
$$\frac{a}{b} \times \frac{c}{d} = \frac{a \times c}{b \times d}.$$
So the rules of signs hold: the product of two numbers with the same sign is positive, and the product of two numbers with different signs is negative.
:::

::: proof
For whole numbers $a$ and $c$, this is the rule for fractions of the earlier books. In Chapter 5 the rules of signs came from the laws of arithmetic: the commutative, associative and distributive laws, and $q + (-q) = 0$. These laws hold for all rational numbers, so the rules of signs hold too. So $(-\tfrac{a}{b}) \times \tfrac{c}{d} = -(\tfrac{a}{b} \times \tfrac{c}{d})$ and $(-\tfrac{a}{b}) \times (-\tfrac{c}{d}) = \tfrac{a}{b} \times \tfrac{c}{d}$. With $-\tfrac{a}{b} = \tfrac{-a}{b}$, this is the formula with a negative numerator.
:::

::: example ex:rq-multiply (Products)
1. $(-\tfrac{2}{3}) \times (-\tfrac{9}{4}) = \tfrac{18}{12} = \tfrac{3}{2}$. The signs are the same, so the product is positive.
2. $\tfrac{5}{6} \times (-\tfrac{3}{10}) = -\tfrac{15}{60} = -\tfrac{1}{4}$.
3. $(-1.2) \times 0.5 = -0.6$, because $1.2 \times 0.5 = 0.6$.
4. $(-\tfrac{1}{2}) \times (-\tfrac{1}{2}) \times (-\tfrac{1}{2}) = -\tfrac{1}{8}$: three negative factors give a negative product.
:::

## Reciprocals

Two numbers are reciprocals when their product is 1, as $\tfrac{2}{3}$ and $\tfrac{3}{2}$. What is the reciprocal of $-2$? We need a number that gives 1 when we multiply it by $-2$. The product must be positive, so the number must be negative. It is $-\tfrac{1}{2}$, because $(-2) \times (-\tfrac{1}{2}) = 1$.

::: definition def:rq-reciprocal (Reciprocal) {lean="none: the school word for the inverse of a rational number that is not 0; Mathlib has Rat.inv and mul_inv_cancel"}
The reciprocal of a rational number $p$ that is not 0 is the number $r$ with $p \times r = 1$.
:::

::: proposition prop:rq-reciprocal-sign (The reciprocal of a negative number)
For whole numbers $a$ and $b$ that are not 0, the reciprocal of $-\tfrac{a}{b}$ is $-\tfrac{b}{a}$. A number and its reciprocal always have the same sign.
:::

::: proof
By @prop:rq-multiply, $(-\tfrac{a}{b}) \times (-\tfrac{b}{a}) = \tfrac{a \times b}{b \times a} = 1$. So $-\tfrac{b}{a}$ is a reciprocal of $-\tfrac{a}{b}$. If $p \times r = 1$, the product is positive, so $p$ and $r$ have the same sign. The number 0 has no reciprocal, because $0 \times r = 0$ for every $r$.
:::

@fig:rq-reciprocal joins some numbers to their reciprocals on the number line. The arches never cross 0. The numbers 1 and $-1$ are their own reciprocals.

::: figure fig:rq-reciprocal {fig=s10-rq-reciprocal width=0.9}
Each arch joins a number to its reciprocal: 2 and $\tfrac{1}{2}$, 3 and $\tfrac{1}{3}$, $-2$ and $-\tfrac{1}{2}$, $-3$ and $-\tfrac{1}{3}$. The hollow dots 1 and $-1$ are their own reciprocals.
:::

::: example ex:rq-reciprocal-non (A non-example)
Leo says that the reciprocal of $-\tfrac{2}{3}$ is $\tfrac{3}{2}$. He checks: $(-\tfrac{2}{3}) \times \tfrac{3}{2} = -1$, not 1. To turn the fraction over does not change the sign. The reciprocal is $-\tfrac{3}{2}$.
:::

## Dividing

::: proposition prop:rq-divide (Dividing is multiplying by the reciprocal)
For rational numbers $p$ and $q$ with $q$ not 0, $p \div q = p \times r$, where $r$ is the reciprocal of $q$.
:::

::: proof
In Chapter 6, $p \div q$ is the one number $c$ with $c \times q = p$. Try $c = p \times r$. By the associative law, $(p \times r) \times q = p \times (r \times q) = p \times 1 = p$. So $p \times r$ fits, and there is only one quotient.
:::

So the rules of signs for division in Chapter 6 also hold for all rational numbers. For example, $(-\tfrac{3}{4}) \div (-\tfrac{1}{2}) = (-\tfrac{3}{4}) \times (-2) = \tfrac{3}{2}$.

## A method for any quotient

::: example ex:rq-method-divide (Dividing two rational numbers)
Find $(-\tfrac{5}{6}) \div \tfrac{10}{9}$.

Step 1. Fix the sign. The signs are different, so the quotient is negative.

Step 2. Turn the division into multiplication by the reciprocal of $\tfrac{10}{9}$, which is $\tfrac{9}{10}$.

Step 3. Multiply the absolute values: $\tfrac{5}{6} \times \tfrac{9}{10} = \tfrac{45}{60} = \tfrac{3}{4}$.

Step 4. So $(-\tfrac{5}{6}) \div \tfrac{10}{9} = -\tfrac{3}{4}$. Check: $(-\tfrac{3}{4}) \times \tfrac{10}{9} = -\tfrac{30}{36} = -\tfrac{5}{6}$.
:::

::: pitfall pit:rq-reciprocal-opposite (The reciprocal is not the opposite)
The opposite of $-2$ is 2, because $(-2) + 2 = 0$. The reciprocal of $-2$ is $-\tfrac{1}{2}$, because $(-2) \times (-\tfrac{1}{2}) = 1$. The opposite changes the sign and keeps the size. The reciprocal keeps the sign and turns the fraction over.
:::

::: check chk:rq-multiplying-rationals
1. Find $(-\tfrac{4}{9}) \times \tfrac{3}{8}$ and $(-\tfrac{4}{9}) \times (-\tfrac{3}{8})$.
2. Find the reciprocals of $-5$, $-\tfrac{3}{7}$ and $-0.25$.
3. Find $\tfrac{2}{3} \div (-\tfrac{4}{9})$.
4. A diver goes down 1.5 metres in each of 4 equal steps. Write the total change as a product and find it.
:::
