---
title: The rational numbers
---

Look again at the four rangers. Ben and Chen write the level as a quotient of two integers, and by @prop:rq-three-ways Ana's form is equal to theirs. Dina writes $-0.75$, but $-0.75 = -\tfrac{75}{100} = -\tfrac{3}{4}$, so her number is a quotient of integers too. The integer $-5$ is also a quotient: $-5 = \tfrac{-5}{1}$. So many numbers of different kinds have one thing in common. They are quotients of two integers. This gives a name to a large family of numbers.

::: definition def:rq-rational (Rational number) {lean="none: the school definition as a quotient of integers; Mathlib has the type Rat of fractions in lowest terms, and Rat.num_div_den shows that each one is such a quotient"}
A **rational number** is a number that is the quotient $\tfrac{a}{b}$ of two integers $a$ and $b$, with $b$ not 0. We write $\mathbb{Q}$ for the set of all rational numbers.
:::

The word "rational" comes from "ratio": a rational number is a ratio of two integers. The letter $\mathbb{Q}$ comes from "quotient". By @prop:rq-three-ways, we can always make the denominator positive. So each rational number is a fraction or the opposite of a fraction, and we can put it in simplest form.

::: example ex:rq-rational (Rational numbers)
1. Every integer is rational: $4 = \tfrac{4}{1}$, $0 = \tfrac{0}{1}$ and $-12 = \tfrac{-12}{1}$.
2. Every fraction and every negative fraction is rational: $\tfrac{2}{3}$, $-\tfrac{7}{3}$.
3. The decimal $-2.5$ is rational: $-2.5 = -\tfrac{25}{10} = -\tfrac{5}{2}$.
4. The mixed number $-1\tfrac{1}{4}$ is rational: $-1\tfrac{1}{4} = -\tfrac{5}{4}$.
5. One rational number has many forms: $-\tfrac{1}{2} = \tfrac{-2}{4} = \tfrac{3}{-6} = -0.5$.
:::

@fig:rq-sets shows the families of numbers that we know. The whole numbers are inside the integers, and the integers are inside the rational numbers.

::: figure fig:rq-sets {fig=s10-rq-sets width=0.75}
Every whole number is an integer, and every integer is a rational number. The rational numbers also contain the fractions and decimals between the integers, on both sides of 0.
:::

## Decimals that end

::: proposition prop:rq-decimal-ends (A decimal that ends is rational)
Every decimal with a finite number of digits, positive or negative, is a rational number.
:::

::: proof
Take a decimal with $k$ digits after the point. Multiply it by 10 for each of these digits, $k$ times in all. This moves the point $k$ places to the right, so the result is an integer $n$. So the decimal is $n$ divided by the product of $k$ tens, which is 10, 100, 1000 and so on. This is a quotient of two integers. For example, $-0.125 = \tfrac{-125}{1000} = -\tfrac{1}{8}$.
:::

## Decimals that repeat

Now go the other way, from a fraction to a decimal. Divide 1 by 3 with long division: the digits are $0.333\ldots$, and the 3 comes again and again. The dots say that the digits go on forever. In the same way, $-\tfrac{2}{11} = -0.181818\ldots$, where the block 18 repeats.

::: proposition prop:rq-repeat (The decimal of a fraction ends or repeats)
For whole numbers $a$ and $b$ with $b$ not 0, the long division of $a$ by $b$ ends, or its digits repeat in a cycle of at most $b - 1$ digits.
:::

::: proof
At each step of the long division you divide by $b$, and you get a remainder. A remainder is always one of $0, 1, \ldots, b - 1$. If a remainder is 0, the division ends. If not, each remainder is one of the $b - 1$ numbers $1, \ldots, b - 1$. So after at most $b - 1$ steps, a remainder comes for the second time. From there, the division does the same steps as before, because each step depends only on the remainder. So the digits repeat.
:::

The decimals that repeat are rational too, but the proof of this needs the ideas of later books. So the rational numbers are exactly the numbers whose decimals end or repeat.

::: example ex:rq-rational-non (A non-example)
Look at the decimal $0.101001000100001\ldots$, where the 1s are separated by one 0, then two 0s, then three 0s, and so on. The blocks of 0s grow, so the decimal never ends and it never repeats. By @prop:rq-repeat, it is not the decimal of a rational number. Also $\tfrac{3}{0}$ is not a rational number: it is not a number at all, as Chapter 6 showed.
:::

## A method for decimals that end

::: example ex:rq-method-decimal (From a decimal to a fraction)
The level of the lake on Friday is $-1.35$ metres. Write this number as a fraction in simplest form.

Step 1. Count the digits after the point. There are 2, so multiply by 100: $-1.35 = \tfrac{-135}{100}$.

Step 2. Find the greatest common divisor of 135 and 100. $135 = 3^3 \times 5$ and $100 = 2^2 \times 5^2$, so $\gcd(135, 100) = 5$.

Step 3. Divide both by 5: $\tfrac{-135}{100} = \tfrac{-27}{20}$.

Step 4. So $-1.35 = -\tfrac{27}{20} = -1\tfrac{7}{20}$. Check: $-27 \div 20 = -1.35$.
:::

::: pitfall pit:rq-dots (The dots matter)
The decimal $0.333$ ends after three digits. It is $\tfrac{333}{1000}$, which is close to $\tfrac{1}{3}$ but not equal to it. Only $0.333\ldots$, with the 3s going on forever, is $\tfrac{1}{3}$. A calculator shows $\tfrac{1}{3}$ as $0.3333333$, because it has room for few digits. The screen shows a number that is near the answer, not the answer.
:::

::: check chk:rq-the-rational-numbers
1. Write $-7$, $0.6$ and $-2\tfrac{2}{3}$ as quotients of two integers.
2. Write $-0.45$ as a fraction in simplest form.
3. Find the decimal of $-\tfrac{5}{6}$. Does it end or repeat?
4. True or false: every integer is a rational number, and every rational number is an integer.
:::
