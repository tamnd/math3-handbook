---
title: The logarithm of a product
---

In the opening we multiplied 512 by 4096 by adding their exponents. In the language of logarithms, $\log_2 512 = 9$ and $\log_2 4096 = 12$, and the logarithm of the product is $21 = 9 + 12$. So the logarithm of a product was the sum of the logarithms. In this section we prove that this is always true.

## Two worlds

Think of two worlds side by side. In the world of the numbers we multiply. In the world of the exponents we add. The function $y \mapsto b^y$ takes us from the exponents to the numbers, and the logarithm $x \mapsto \log_b x$ takes us back. The law $b^m \cdot b^n = b^{m+n}$ says that an addition in the world of the exponents becomes a multiplication in the world of the numbers. @fig:logl-bridge shows the two worlds for the base 2.

::: figure fig:logl-bridge {fig=s18-logl-bridge width=0.9}
Two worlds for the base 2. Below, the exponents 3 and 5 and their sum 8. Above, the numbers $2^3 = 8$ and $2^5 = 32$ and their product $256 = 2^8$. The upward arrows are the powers of 2, and the downward arrows are the logarithms to the base 2. Adding below matches multiplying above.
:::

The logarithm goes the other way, so it must turn products into sums. Here is the exact statement.

::: theorem thm:logl-product (The law of the product)
Let $b > 0$ with $b \ne 1$, and let $x > 0$ and $y > 0$. Then
$$ \log_b (xy) = \log_b x + \log_b y. $$
:::

::: proof
Put $m = \log_b x$ and $n = \log_b y$. By the definition of the logarithm, $b^m = x$ and $b^n = y$. By the law of the product for real exponents (@thm:rexp-laws),
$$ xy = b^m \cdot b^n = b^{m + n}. $$
So $m + n$ is the exponent that gives $xy$ from the base $b$. By the definition of the logarithm, $\log_b (xy) = m + n = \log_b x + \log_b y$.
:::

The proof uses only two facts: the definition of the logarithm, and one law of exponents. This is the pattern of every proof in this chapter. Each law of logarithms is a law of exponents seen from the other world.

::: example ex:logl-product-check (A check with numbers)
Check the law of the product for $\log_3 (9 \cdot 27)$.

On the left, $9 \cdot 27 = 243 = 3^5$, so $\log_3 243 = 5$. On the right, $\log_3 9 = 2$ and $\log_3 27 = 3$, and $2 + 3 = 5$. Both sides are 5.
:::

## The law with three or more factors

The law of the product works for more than two factors. For three positive factors,
$$ \log_b (xyz) = \log_b (xy) + \log_b z = \log_b x + \log_b y + \log_b z. $$
We used the law twice, first for the factors $xy$ and $z$, and then for $x$ and $y$. In the same way, the logarithm of a product of $k$ positive factors is the sum of their $k$ logarithms.

::: example ex:logl-split (Splitting a number)
Given $\log 2 \approx 0.3010$ and $\log 3 \approx 0.4771$, find $\log 6$, $\log 18$ and $\log 600$ without a calculator.

We split each number into factors with known logarithms. Since $6 = 2 \cdot 3$, $\log 6 \approx 0.3010 + 0.4771 = 0.7781$. Since $18 = 2 \cdot 3 \cdot 3$, $\log 18 \approx 0.3010 + 2 \cdot 0.4771 = 1.2552$. Since $600 = 6 \cdot 100$ and $\log 100 = 2$, $\log 600 \approx 2.7781$.
:::

The last example shows a property of the common logarithm. Multiplying a number by 10 adds 1 to its logarithm, because $\log 10 = 1$. So the numbers 6, 60, 600 and 6000 have the logarithms $0.7781$, $1.7781$, $2.7781$ and $3.7781$. Only the whole part changes. @sec:logl-tables uses this property for tables of logarithms.

## A ruler that multiplies

@fig:logl-ruler shows a ruler where each number $x$ stands at the distance $\log x$ from the left end, with 10 cm for a logarithm of 1. The number 1 stands at 0, because $\log 1 = 0$. The number 2 stands at 3.01 cm, and the number 3 at 4.77 cm. By the law of the product, the distance of 6 is the sum of these two distances. So on this ruler we multiply two numbers by putting two lengths end to end.

::: figure fig:logl-ruler {fig=s18-logl-ruler width=1}
A ruler with a logarithmic scale from 1 to 10. Each number $x$ stands at the distance $10 \log x$ cm from the mark 1. The length from 1 to 2 and the length from 1 to 3 together give the length from 1 to 6, since $\log 2 + \log 3 = \log 6$.
:::

The marks on this ruler are not equally spaced. The space from 1 to 2 is wider than the space from 9 to 10. But equal ratios have equal spaces: the space from 1 to 2, from 2 to 4 and from 4 to 8 is the same, 3.01 cm, because each step multiplies by 2. Chapter 11 uses scales of this kind for sound and for earthquakes.

## The logarithm of 1 and of a reciprocal

Two special cases come from the law of the product. Since $b^0 = 1$, we have $\log_b 1 = 0$. Now take $y = \frac{1}{x}$ in the law of the product:
$$ \log_b x + \log_b \frac{1}{x} = \log_b \left(x \cdot \frac{1}{x}\right) = \log_b 1 = 0. $$

::: proposition prop:logl-reciprocal (The logarithm of a reciprocal)
Let $b > 0$ with $b \ne 1$, and let $x > 0$. Then $\log_b \dfrac{1}{x} = -\log_b x$.
:::

::: proof
The calculation above gives $\log_b x + \log_b \frac{1}{x} = 0$. Subtract $\log_b x$ from both sides.
:::

So $\log_2 \frac{1}{8} = -3$ and $\log 0.01 = -2$. A number between 0 and 1 has a negative logarithm when the base is larger than 1, because its reciprocal is larger than 1 and has a positive logarithm.

::: check chk:logl-product
1. Check the law of the product for $\log_2 (16 \cdot 32)$.
2. Given $\log 2 \approx 0.3010$ and $\log 3 \approx 0.4771$, find $\log 12$ and $\log 0.5$.
3. Write $\log_5 4 + \log_5 6.25$ as a whole number.
4. On the ruler of @fig:logl-ruler, how far from the mark 1 is the mark 4? Why is it twice as far as the mark 2?
:::
