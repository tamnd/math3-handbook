---
title: Powers of ten and scientific notation
---

The distance from the Earth to the Sun is about 150 000 000 000 m. A red blood cell is about 0.000 007 m wide. Numbers like these are hard to read, and it is easy to miss a zero. With powers of ten we write them as $1.5 \times 10^{11}$ m and $7 \times 10^{-6}$ m. The exponent tells the size at once.

## Powers of ten

By @def:exp-power, $10^n$ for $n \ge 1$ is 1 followed by $n$ zeros. By @def:exp-zero and @def:exp-negative, $10^0 = 1$ and $10^{-n} = \frac{1}{10^n}$, which is a decimal with $n$ places: $10^{-1} = 0.1$, $10^{-2} = 0.01$ and $10^{-3} = 0.001$. So the digit 1 of $10^{-n}$ is in the $n$-th place after the decimal point.

To multiply a decimal by $10^n$, move the decimal point $n$ places to the right. To multiply by $10^{-n}$, which is the same as to divide by $10^n$, move it $n$ places to the left. For example, $3.7 \times 10^4 = 37\,000$ and $3.7 \times 10^{-4} = 0.000\,37$.

@fig:exp-scale shows lengths from the size of a molecule to the distance to the Sun on one line. Each step on the line multiplies the length by 100.

::: figure fig:exp-scale {fig=s15-exp-scale width=1}
Lengths in metres on a scale where each step multiplies by $10^2 = 100$. A water molecule is about $3 \times 10^{-10}$ m wide. A red blood cell is about $7 \times 10^{-6}$ m. A grain of sand is about $10^{-3}$ m, a person $1.7$ m, a long bridge $10^{3}$ m, the Earth $1.3 \times 10^{7}$ m, and the distance to the Sun is $1.5 \times 10^{11}$ m.
:::

## Scientific notation

::: definition def:exp-scientific (Scientific notation)
A positive number is written in **scientific notation** when it has the form
$$ a \times 10^n, $$
where $1 \le a < 10$ and $n$ is an integer.
:::

Each positive number has exactly one such form. To find it, move the decimal point until exactly one digit other than 0 stands before it. This gives $a$. The number of places that the point moved gives $n$: to the left gives a positive $n$, and to the right gives a negative $n$. @fig:exp-sci-line shows where $a \times 10^n$ lies: between $10^n$ and $10^{n+1}$.

::: figure fig:exp-sci-line {fig=s15-exp-sci-line width=0.95}
The numbers from $10^4$ to $10^5$ on a number line. The number $3.2 \times 10^4 = 32\,000$ lies between $10^4$ and $10^5$, at $3.2$ of the ten equal steps of $10^4$. Each number $a \times 10^4$ with $1 \le a < 10$ lies in this part of the line.
:::

::: example ex:exp-write-sci
(a) $150\,000\,000\,000 = 1.5 \times 10^{11}$: the point moves 11 places to the left.

(b) $0.000\,007 = 7 \times 10^{-6}$: the point moves 6 places to the right.

(c) $40.3 = 4.03 \times 10^1$ and $8 = 8 \times 10^0$.

(d) $0.052 = 5.2 \times 10^{-2}$.
:::

::: example ex:exp-not-sci
The expression $15 \times 10^{10}$ has the same value as $1.5 \times 10^{11}$, but it is not in scientific notation, because $15 \ge 10$. Also $0.7 \times 10^{-5}$ is not, because $0.7 < 1$. In scientific notation it is $7 \times 10^{-6}$.
:::

::: proposition prop:exp-sci-unique (Scientific notation is unique)
Each positive number $x$ has exactly one form $x = a \times 10^n$ with $1 \le a < 10$ and $n$ an integer.
:::

::: proof
We prove that there is at most one such form. Suppose $x = a \times 10^n = b \times 10^m$, with $1 \le a, b < 10$, and suppose $n < m$. Then $m - n \ge 1$, and $a = b \times 10^{m-n} \ge 1 \times 10 = 10$, by @thm:exp-laws-integers. This is false, since $a < 10$. In the same way, $m < n$ is false. So $m = n$, and then $a = b$. That there is at least one form we saw above: we move the decimal point of $x$ until one digit other than 0 stands before it.
:::

## Computing with scientific notation

To multiply or divide numbers in scientific notation, we treat the numbers $a$ and the powers of ten apart, by the commutative law and the [[laws-of-exponents|laws of exponents]]. At the end we put the result back in scientific notation.

::: example ex:exp-sci-product
Light travels at about $3 \times 10^8$ m/s. How long does light need to come from the Sun to the Earth, $1.5 \times 10^{11}$ m away?
$$ \frac{1.5 \times 10^{11}}{3 \times 10^8} = \frac{1.5}{3} \times 10^{11 - 8} = 0.5 \times 10^3 = 500. $$
So the light needs about 500 s, which is a little more than 8 minutes. In scientific notation, $500 = 5 \times 10^2$.
:::

::: example ex:exp-sci-cells
The blood of an adult holds about $2.5 \times 10^{13}$ red blood cells. Put side by side, each about $7 \times 10^{-6}$ m wide, how long a row do they make?
$$ \left(2.5 \times 10^{13}\right) \times \left(7 \times 10^{-6}\right) = (2.5 \times 7) \times 10^{13 - 6} = 17.5 \times 10^7 = 1.75 \times 10^8 \text{ m}. $$
That is $175\,000$ km, more than four times the distance around the Earth.
:::

::: example ex:exp-sci-sum
To add numbers in scientific notation, first write them with the same power of ten:
$$ 3.2 \times 10^5 + 4 \times 10^4 = 3.2 \times 10^5 + 0.4 \times 10^5 = 3.6 \times 10^5. $$
The laws of exponents do not help with sums. The distributive law does.
:::

::: pitfall pit:exp-sci-add-exponents (Adding numbers in scientific notation)
$2 \times 10^3 + 3 \times 10^3$ is $5 \times 10^3$, not $5 \times 10^6$. The exponents are added only in a product: $\left(2 \times 10^3\right) \times \left(3 \times 10^3\right) = 6 \times 10^6$.
:::

A calculator shows large numbers and small numbers near 0 in scientific notation too, often as 1.5E11. The E means "times ten to the power". Do not read 1.5E11 as $1.5^{11}$, which is about 86.5.

## Rounding

Measured numbers are not exact. When we write the distance to the Sun as $1.5 \times 10^{11}$ m, we say that the distance is closer to $150\,000\,000\,000$ m than to $140\,000\,000\,000$ m or $160\,000\,000\,000$ m. The digits of $a$ are the digits that we trust. In a product of measured numbers, keep as many digits as the least exact factor has, and round at the end. In @ex:exp-sci-cells both factors have two digits or one, so the answer $1.75 \times 10^8$ m is better given as about $2 \times 10^8$ m.

::: check chk:exp-scientific
1. Write in scientific notation: $93\,000\,000$, $0.000\,48$ and $602$.
2. Write as a decimal: $4.1 \times 10^{-3}$ and $7.25 \times 10^{5}$.
3. Compute and write in scientific notation: $\left(4 \times 10^{6}\right) \times \left(5 \times 10^{-9}\right)$ and $\frac{9 \times 10^{4}}{3 \times 10^{7}}$.
4. Which is larger, $3 \times 10^{-4}$ or $9 \times 10^{-5}$?
:::
