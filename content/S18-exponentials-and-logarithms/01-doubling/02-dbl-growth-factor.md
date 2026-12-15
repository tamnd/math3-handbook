---
title: "Growing by a factor"
---

The rice on the board doubles from square to square. Many quantities grow in the same way, but with another factor. A culture of bacteria triples each hour. A town grows by 3 % each year. In each case, one step multiplies the quantity by the same number.

## Growth factor and initial value

::: definition def:dbl-growth (Growth by a fixed factor)
A quantity changes in steps, and its values are $Q_0, Q_1, Q_2, \dots$. It grows by the fixed factor $b > 1$ when each value is $b$ times the value before it: $Q_{n+1} = b \cdot Q_n$ for each $n$. The number $b$ is the **growth factor**, and the first value $a = Q_0$ is the **initial value**.
:::

The steps can be hours, years, squares of a board or folds of a sheet. For the rice, the steps are the squares, the initial value is 1 and the growth factor is 2.

::: proposition prop:dbl-formula (The rule of growth by a factor)
If a quantity has the initial value $a$ and grows by the factor $b$, then after $n$ steps its value is
$$ Q_n = a \cdot b^n. $$
:::

::: proof
The rule $Q_{n+1} = b \cdot Q_n$ gives $Q_1 = a \cdot b$, then $Q_2 = b \cdot Q_1 = a \cdot b^2$, then $Q_3 = a \cdot b^3$. Each step adds one more factor $b$ and nothing else. After $n$ steps there are $n$ factors $b$, so $Q_n = a \cdot b^n$.
:::

A quantity of this form shows **exponential growth**: the number of steps $n$ is in the [[exponent]]. The word "exponential" says where the variable sits, and not how fast the quantity grows at the start.

::: example ex:dbl-bacteria
A culture has 100 bacteria at noon, and each bacterium divides into two every hour. How many bacteria are there at 6 in the afternoon?

The initial value is $a = 100$ and the growth factor is $b = 2$, with a step of one hour. After 6 steps there are $100 \cdot 2^6 = 6400$ bacteria. @fig:dbl-bacteria shows the counts.
:::

::: figure fig:dbl-bacteria {fig=s18-dbl-bacteria width=0.8}
The bacteria of @ex:dbl-bacteria, counted each hour from noon. The heights are $100 \cdot 2^n$ for $n = 0, 1, \dots, 6$. Each arrow multiplies by 2.
:::

## Equal ratios

How do we recognize growth by a factor in a table? We divide each value by the value before it.

::: proposition prop:dbl-ratio-test (The ratio test)
Let $Q_0, Q_1, Q_2, \dots$ be positive values. They have the form $Q_n = a \cdot b^n$ exactly when the ratio $\frac{Q_{n+1}}{Q_n}$ is the same number $b$ for every $n$. Then $a = Q_0$.
:::

::: proof
If $Q_n = a \cdot b^n$, then $\frac{Q_{n+1}}{Q_n} = \frac{a \cdot b^{n+1}}{a \cdot b^n} = b$ for every $n$, by the quotient law of [[laws-of-exponents|exponents]]. Conversely, if each ratio is $b$, then $Q_{n+1} = b \cdot Q_n$ for every $n$, and @prop:dbl-formula gives $Q_n = Q_0 \cdot b^n$.
:::

A linear rule has equal differences: from step to step it adds the same number. Growth by a factor has equal ratios: from step to step it multiplies by the same number. @fig:dbl-ratios shows the two tests on one row of numbers.

::: figure fig:dbl-ratios {fig=s18-dbl-ratios width=0.9}
The row 3, 6, 12, 24, 48. The ratios above it are all 2, so the row grows by the factor 2. The differences below it are 3, 6, 12 and 24, which are not equal, so the row is not linear.
:::

::: example ex:dbl-which-table
Which rows grow by a fixed factor? Give the rule.

(a) 5, 15, 45, 135 (b) 2, 6, 10, 14 (c) 80, 88, 96.8, 106.48

(a) The ratios are $\frac{15}{5} = \frac{45}{15} = \frac{135}{45} = 3$. So $Q_n = 5 \cdot 3^n$. (b) The ratios are 3, then $\frac{10}{6}$, which differ. The differences are all 4, so this row is linear: $Q_n = 2 + 4n$. (c) The ratios are $\frac{88}{80} = 1.1$, $\frac{96.8}{88} = 1.1$ and $\frac{106.48}{96.8} = 1.1$. So $Q_n = 80 \cdot 1.1^n$.
:::

## Percents as factors

A growth of $p$ % in one step adds $\frac{p}{100}$ of the quantity to itself. The new value is $Q \cdot \left(1 + \frac{p}{100}\right)$. This number is the [[multiplier]] of S9, and it is the growth factor. A growth of 3 % has the factor $1.03$, and a growth of 50 % has the factor $1.5$.

::: example ex:dbl-town
A town has 20 000 people, and the number grows by 3 % each year. Write the number after $n$ years, and compute it for $n = 10$.

The factor is $b = 1.03$, so the number after $n$ years is $20\,000 \cdot 1.03^n$. After 10 years it is $20\,000 \cdot 1.03^{10} \approx 20\,000 \cdot 1.3439 \approx 26\,900$.
:::

::: pitfall pit:dbl-add-percents (Percents do not add up)
"The town grows by 10 % a year, so in three years it grows by 30 %." This is false. The factor for three years is $1.1^3 = 1.331$, so the growth is 33.1 %. Each year adds 10 % of a larger number than the year before (@fig:dbl-percents). The growths of several steps multiply; they do not add.
:::

::: figure fig:dbl-percents {fig=s18-dbl-percents width=0.75}
A quantity of 100 that grows by 10 % a year. The bars show 100, 110, 121 and 133.1. The dashed line at 130 is the wrong answer of @pit:dbl-add-percents. Each year adds more than the year before: 10, then 11, then 12.1.
:::

::: check chk:dbl-growth-factor
1. A quantity has the initial value 7 and the growth factor 2. Write its value after $n$ steps, and compute it for $n = 5$.
2. Does the row 4, 6, 9, 13.5 grow by a fixed factor? If so, give the rule.
3. Give the growth factor of a growth of 8 % a year, and of a growth of 100 % a year.
4. A price grows by 5 % a year for two years. By what percent did it grow in all?
:::
