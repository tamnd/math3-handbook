---
title: Decimals that end
---

In Chapter 6 you found that $\frac{3}{4} = 3 \div 4 = 0.75$. The long division came to a remainder of 0, and the decimal stopped after two digits. Which fractions behave like this?

## Make the denominator 10, 100 or 1000

A fraction with a denominator of 10, 100 or 1000 is easy to write as a decimal: $\frac{7}{10} = 0.7$, $\frac{35}{100} = 0.35$ and $\frac{375}{1000} = 0.375$. A decimal such as 0.75 or 0.375, with a last digit after the point, is a **terminating decimal**. It ends.

To write $\frac{7}{20}$ as a decimal, find an equivalent fraction with the denominator 100. Ask: what times 20 makes 100? The answer is 5. Look at @fig:rep-power-of-ten.

::: figure fig:rep-power-of-ten {fig=s6-rep-power-of-ten width=1}
Two fractions with a new denominator. Left: $\frac{7}{20}$ times $\frac{5}{5}$ is $\frac{35}{100} = 0.35$. Right: $\frac{3}{8}$ times $\frac{125}{125}$ is $\frac{375}{1000} = 0.375$. Under each fraction, the denominator is written as a product of small factors.
:::

For $\frac{3}{8}$, no whole number times 8 makes 10 or 100. But $8 \times 125 = 1000$, so $\frac{3}{8} = \frac{375}{1000} = 0.375$.

::: example ex:rep-twenty-fifths (Twenty-fifths)
Write $\frac{9}{25}$ as a decimal. Since $25 \times 4 = 100$, multiply the numerator and the denominator by 4: $\frac{9}{25} = \frac{36}{100} = 0.36$. Check with a long division: $9 \div 25 = 0.36$.
:::

## Look at the factors

Why does 8 go into 1000, while 3 does not go into 10, 100 or 1000? Look at the factors of the powers of ten:
$$10 = 2 \times 5, \qquad 100 = 2 \times 2 \times 5 \times 5, \qquad 1000 = 2 \times 2 \times 2 \times 5 \times 5 \times 5.$$
Each one is a product of 2s and 5s, with as many 2s as 5s. In @fig:rep-power-of-ten, $20 = 2 \times 2 \times 5$ and $8 = 2 \times 2 \times 2$. They too are made of 2s and 5s only.

::: proposition prop:rep-ends (Fractions that end)
If the denominator of a fraction is a product of 2s and 5s only, then the decimal of the fraction ends.
:::

::: proof (Why it works)
Count the 2s and the 5s in the denominator. If there are fewer 5s than 2s, multiply the numerator and the denominator by 5 until the counts are equal. If there are fewer 2s, multiply both by 2. Now each 2 pairs with a 5, and $2 \times 5 = 10$. So the new denominator is 10, 100, 1000 or a larger power of ten. A fraction with such a denominator is a decimal that ends.
:::

For $\frac{3}{8}$, the denominator has three 2s and no 5s. We multiply by $5 \times 5 \times 5 = 125$, as in @fig:rep-power-of-ten.

## A test for the denominator

The proposition gives a test. Write the fraction in simplest form. Then:

1. Divide the denominator by 2 again and again, for as long as the result is a whole number.
2. Then divide by 5 again and again, in the same way.
3. If you get to 1, the decimal ends. If you stop at a number bigger than 1, the decimal does not end.

The last part of step 3 is also true, but its reason uses prime numbers, which you meet in S10. In the next section you see the reason for the denominator 3.

@fig:rep-test shows the test for the denominators 40 and 12.

::: figure fig:rep-test {fig=s6-rep-test width=0.5}
The test for 40 and for 12. Each arrow is one division. The test on 40 gets to 1. The test on 12 stops at 3.
:::

::: example ex:rep-test (The test for two fractions)
For $\frac{1}{40}$: $40 \div 2 = 20$, $20 \div 2 = 10$, $10 \div 2 = 5$, then $5 \div 5 = 1$. We get to 1, so the decimal ends: $\frac{1}{40} = \frac{25}{1000} = 0.025$.

For $\frac{1}{12}$: $12 \div 2 = 6$, $6 \div 2 = 3$. We cannot divide 3 by 2 or by 5, and $3 > 1$. So the decimal of $\frac{1}{12}$ does not end.
:::

The table shows the test for the denominators from 2 to 12.

| Denominator | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Last number of the test | 1 | 3 | 1 | 1 | 3 | 7 | 1 | 9 | 1 | 11 | 3 |
| Does the decimal end? | yes | no | yes | yes | no | no | yes | no | yes | no | no |

::: pitfall pit:rep-simplest-first (Use the simplest form first)
Kim looks at $\frac{3}{12}$. The test on 12 stops at 3, so she says that the decimal does not end. But $\frac{3}{12} = \frac{1}{4} = 0.25$, and it ends. The factor 3 of the denominator cancels with the numerator. Always write the fraction in simplest form before you use the test.
:::

::: check chk:rep-ends
1. Write $\frac{9}{20}$ and $\frac{3}{25}$ as decimals.
2. Use the test. Does the decimal of $\frac{1}{50}$ end? Does the decimal of $\frac{1}{30}$ end?
3. Does the decimal of $\frac{6}{15}$ end? Write the fraction in simplest form first.
:::
