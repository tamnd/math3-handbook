---
title: The laws of exponents
---

How much is $2^3 \cdot 2^4$? We could compute $8 \cdot 16 = 128$. But we can also count factors. The power $2^3$ has 3 factors 2, and $2^4$ has 4 factors 2. Together they make a product of $3 + 4 = 7$ factors 2 (@fig:exp-product). So $2^3 \cdot 2^4 = 2^7 = 128$, and we did not need to multiply 8 by 16.

::: figure fig:exp-product {fig=s15-exp-product width=0.9}
The product $2^3 \cdot 2^4$ written out. The 3 factors of $2^3$ and the 4 factors of $2^4$ stand in one row of $3 + 4 = 7$ factors, so the product is $2^7$.
:::

Rules like this one are the **laws of exponents**. There are five of them. In this section the exponents $m$ and $n$ are whole numbers with $m, n \ge 1$, and $a$ and $b$ are any numbers. Each proof counts factors, and uses the commutative and associative laws of multiplication: in a product of several factors, we may change the order of the factors and the place of the brackets.

## Products and powers of powers

::: proposition prop:exp-product (Product of powers with the same base)
For all whole numbers $m, n \ge 1$,
$$ a^m \cdot a^n = a^{m+n}. $$
:::

::: proof
By @def:exp-power, $a^m$ is a product of $m$ factors $a$ and $a^n$ is a product of $n$ factors $a$. So $a^m \cdot a^n$ is a product of $m$ factors $a$ followed by $n$ factors $a$. By the associative law, we may drop the brackets around the two groups, and we get one product of $m + n$ factors $a$. By @def:exp-power again, this is $a^{m+n}$.
:::

::: proposition prop:exp-power (Power of a power)
For all whole numbers $m, n \ge 1$,
$$ \left(a^m\right)^n = a^{mn}. $$
:::

::: proof
The power $\left(a^m\right)^n$ is a product of $n$ factors, and each of them is $a^m$, a product of $m$ factors $a$. Write the $n$ groups as $n$ rows, each with $m$ factors $a$ (@fig:exp-power-grid). The rows hold $n \cdot m$ factors $a$ in all, and by the associative law the whole product is $a^{mn}$.
:::

::: figure fig:exp-power-grid {fig=s15-exp-power-grid width=0.9}
(a) The power $\left(a^4\right)^3$: three rows, and each row is one factor $a^4$. The grid holds $3 \cdot 4 = 12$ factors $a$. (b) The power $(ab)^3$: the factors $a$ and $b$ stand in pairs, and we collect the $a$ in one row and the $b$ in another, so $(ab)^3 = a^3 b^3$.
:::

::: proposition prop:exp-product-base (Power of a product)
For each whole number $n \ge 1$,
$$ (ab)^n = a^n b^n. $$
:::

::: proof
The power $(ab)^n$ is a product of $n$ factors $ab$. It has $n$ factors $a$ and $n$ factors $b$. By the commutative and associative laws, we put all the factors $a$ first and all the factors $b$ after them (@fig:exp-power-grid, panel (b)). The product of the $n$ factors $a$ is $a^n$, and the product of the $n$ factors $b$ is $b^n$. So $(ab)^n = a^n b^n$.
:::

::: example ex:exp-laws-use
(a) $x^5 \cdot x^3 = x^8$, by @prop:exp-product.

(b) $\left(y^3\right)^4 = y^{12}$, by @prop:exp-power.

(c) $(2x)^3 = 2^3 x^3 = 8x^3$, by @prop:exp-product-base.

(d) $\left(3a^2 b\right)^2 = 3^2 \left(a^2\right)^2 b^2 = 9a^4 b^2$. Here we use @prop:exp-product-base for the three factors $3$, $a^2$ and $b$, and then @prop:exp-power.

(e) $2^{10} \cdot 5^{10} = (2 \cdot 5)^{10} = 10^{10}$. The law of @prop:exp-product-base also works from right to left.
:::

::: pitfall pit:exp-multiply-bases (Is $2^3 \cdot 2^4$ equal to $4^7$?)
No. In $a^m \cdot a^n = a^{m+n}$ the base stays the same: $2^3 \cdot 2^4 = 2^7 = 128$, while $4^7 = 16\,384$. Also the exponents are added, not multiplied: $2^3 \cdot 2^4$ is not $2^{12}$. The exponents are multiplied only in a power of a power, as in $\left(2^3\right)^4 = 2^{12}$.
:::

## Quotients

To divide powers with the same base, we cancel common factors.

::: proposition prop:exp-quotient (Quotient of powers with the same base)
Let $a \ne 0$ and let $m > n \ge 1$ be whole numbers. Then
$$ \frac{a^m}{a^n} = a^{m-n}. $$
:::

::: proof
Since $m > n$, the number $m - n$ is a whole number with $m - n \ge 1$. By @prop:exp-product, $a^{m-n} \cdot a^n = a^{(m-n)+n} = a^m$. Since $a \ne 0$, also $a^n \ne 0$, because a product of numbers different from 0 is different from 0. So we may divide both sides of $a^{m-n} \cdot a^n = a^m$ by $a^n$, and we get $a^{m-n} = \frac{a^m}{a^n}$.
:::

The proof does not count factors, but @fig:exp-quotient shows the same thing as a count: we cancel the $n$ factors $a$ of the denominator against $n$ factors of the numerator, and $m - n$ factors stay.

::: figure fig:exp-quotient {fig=s15-exp-quotient width=0.8}
The quotient $\frac{2^5}{2^3}$. Each of the 3 factors 2 in the denominator cancels one factor 2 in the numerator, and $5 - 3 = 2$ factors stay: $\frac{2^5}{2^3} = 2^2$.
:::

::: proposition prop:exp-quotient-base (Power of a quotient)
Let $b \ne 0$ and let $n \ge 1$ be a whole number. Then
$$ \left(\frac{a}{b}\right)^n = \frac{a^n}{b^n}. $$
:::

::: proof
The power $\left(\frac{a}{b}\right)^n$ is a product of $n$ fractions $\frac{a}{b}$. To multiply fractions, we multiply the numerators and multiply the denominators. The numerators give $n$ factors $a$, which is $a^n$, and the denominators give $n$ factors $b$, which is $b^n$. So the product is $\frac{a^n}{b^n}$.
:::

::: example ex:exp-quotients
(a) $\frac{7^9}{7^7} = 7^2 = 49$.

(b) $\frac{x^{10}}{x^4} = x^6$ for $x \ne 0$.

(c) $\left(\frac{2}{5}\right)^3 = \frac{2^3}{5^3} = \frac{8}{125}$.

(d) $\frac{12 a^5 b^3}{4 a^2 b} = \frac{12}{4} \cdot \frac{a^5}{a^2} \cdot \frac{b^3}{b} = 3 a^3 b^2$ for $a, b \ne 0$.
:::

## The five laws together

We collect the five laws. For whole numbers $m, n \ge 1$:

| Law | Name | Condition |
| --- | --- | --- |
| $a^m a^n = a^{m+n}$ | product of powers | none |
| $\left(a^m\right)^n = a^{mn}$ | power of a power | none |
| $(ab)^n = a^n b^n$ | power of a product | none |
| $\frac{a^m}{a^n} = a^{m-n}$ | quotient of powers | $a \ne 0$, $m > n$ |
| $\left(\frac{a}{b}\right)^n = \frac{a^n}{b^n}$ | power of a quotient | $b \ne 0$ |

Each step of a computation with powers uses one of these laws. When you simplify, write the law that you use, at least for the first few exercises. In the next proof we write the reasons in a second column.

::: example ex:exp-two-column
Simplify $\frac{\left(2x^3\right)^2 \cdot x}{4x^5}$ for $x \ne 0$.

| Step | Reason |
| --- | --- |
| $\left(2x^3\right)^2 = 2^2 \left(x^3\right)^2$ | power of a product |
| $= 4x^6$ | power of a power, $3 \cdot 2 = 6$ |
| $4x^6 \cdot x = 4x^7$ | product of powers, $x = x^1$ |
| $\frac{4x^7}{4x^5} = \frac{4}{4} \cdot \frac{x^7}{x^5} = x^2$ | quotient of powers, $7 - 5 = 2$ |

So the expression is equal to $x^2$ for every $x \ne 0$.
:::

## Two false laws

No law of exponents is about sums. Here are two false rules that look like laws.

::: pitfall pit:exp-sum-power (Is $(a + b)^2$ equal to $a^2 + b^2$?)
No. The law $(ab)^2 = a^2 b^2$ is about a product. For a sum it is false: with $a = 3$ and $b = 4$ we get $(3 + 4)^2 = 49$, but $3^2 + 4^2 = 25$. Chapter 4 shows that $(a + b)^2 = a^2 + 2ab + b^2$. One example with numbers is enough to show that a rule is false. Such an example is a counterexample.
:::

::: pitfall pit:exp-sum-same-base (Is $2^3 + 2^4$ equal to $2^7$?)
No. The law $a^m a^n = a^{m+n}$ is about a product. Here $2^3 + 2^4 = 8 + 16 = 24$, and $2^7 = 128$. What is true is $2^3 + 2^4 = 2^3 + 2^3 \cdot 2 = 2^3(1 + 2) = 3 \cdot 2^3$, by the distributive law.
:::

::: example ex:exp-sum-power-of-two
Show that $2^n + 2^n = 2^{n+1}$ for each whole number $n \ge 1$. By the distributive law, $2^n + 2^n = 2 \cdot 2^n$. By @prop:exp-product with $2 = 2^1$, this is $2^{n+1}$. So $2^{10} + 2^{10} = 2^{11}$. Here a sum of powers is a power, but only because the two powers are equal.
:::

::: check chk:exp-laws
1. Write as one power: $a^4 \cdot a^6$, $\left(b^5\right)^3$, $\frac{c^{12}}{c^{4}}$ (with $c \ne 0$) and $3^5 \cdot 3$.
2. Simplify $(-2a^3)^3$ and $\left(\frac{x^2}{3}\right)^2$.
3. Which law tells that $5^7 \cdot 2^7 = 10^7$?
4. Is $3^2 + 3^2 + 3^2 = 3^3$ true? Is $3^2 + 3^2 = 3^4$ true?
:::
