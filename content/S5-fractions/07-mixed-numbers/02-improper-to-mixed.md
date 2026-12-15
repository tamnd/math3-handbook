---
title: From one name to the other
---

How do we write $\frac{11}{3}$ as a mixed number? We could draw 11 thirds and count. But there is a faster way, with division.

## From an improper fraction to a mixed number

Three thirds make one whole. So we put the 11 thirds in groups of 3. Each group is one whole. Look at @fig:mixed-division.

::: figure fig:mixed-division {fig=s5-mixed-division width=0.95}
Eleven thirds in strips of 3 thirds. Three strips are full: 3 wholes. The last strip has 2 thirds. So $\frac{11}{3} = 3\frac{2}{3}$.
:::

How many groups of 3 are in 11? This is the division $11 \div 3$. In S3, Chapter 7, you learned to divide with a remainder: $11 \div 3 = 3$ remainder 2, because $3 \times 3 + 2 = 11$. So there are 3 full groups, 3 wholes, and 2 thirds are left over:

$$\frac{11}{3} = 3\frac{2}{3}$$

The quotient gives the wholes. The remainder gives the parts that are left. The denominator stays the same.

::: proposition prop:mixed-division (Divide to find the mixed number)
Let $\frac{a}{b}$ be a fraction. Divide $a$ by $b$ with a remainder: $a = q \times b + r$, where the remainder $r$ is less than $b$. Then
$$\frac{a}{b} = q + \frac{r}{b}$$
When $r$ is not 0, this is the mixed number $q\frac{r}{b}$. When $r$ is 0, the fraction is the whole number $q$.
:::

::: proof (Why it works)
The fraction $\frac{a}{b}$ is $a$ parts, and each part is $\frac{1}{b}$ of a whole. Put the parts in groups of $b$, as in @fig:mixed-division. A group of $b$ parts is $\frac{b}{b}$, one whole. Since $a = q \times b + r$, the $a$ parts make $q$ full groups and $r$ parts more. The $q$ groups are $q$ wholes, and the $r$ parts are $\frac{r}{b}$. So $\frac{a}{b} = q + \frac{r}{b}$.
:::

::: example ex:mixed-seventeen-fifths (Seventeen fifths)
Write $\frac{17}{5}$ as a mixed number. Divide: $17 \div 5 = 3$ remainder 2, because $3 \times 5 + 2 = 17$. So $\frac{17}{5} = 3\frac{2}{5}$.
:::

::: example ex:mixed-no-remainder (No remainder)
Write $\frac{12}{4}$ in another way. Divide: $12 \div 4 = 3$ remainder 0. There are no parts left over, so $\frac{12}{4} = 3$, a whole number. Twelve quarters make 3 wholes.
:::

## From a mixed number to an improper fraction

Now go back. How many fifths are in $2\frac{3}{5}$? Look at @fig:mixed-to-improper. Each whole is 5 fifths, so 2 wholes are $2 \times 5 = 10$ fifths. With the 3 fifths more, there are $10 + 3 = 13$ fifths:

$$2\frac{3}{5} = \frac{2 \times 5 + 3}{5} = \frac{13}{5}$$

::: figure fig:mixed-to-improper {fig=s5-mixed-to-improper width=0.95}
Two full strips in fifths and 3 fifths of a third strip. The shaded fifths are counted from 1 to 13.
:::

To write a mixed number as an improper fraction, multiply the whole number by the denominator, and add the numerator. The denominator stays the same. This is the proposition read backwards: $q\frac{r}{b} = \frac{q \times b + r}{b}$.

::: example ex:mixed-four-and-a-sixth (Four and one sixth)
Write $4\frac{1}{6}$ as an improper fraction. Four wholes are $4 \times 6 = 24$ sixths. With 1 sixth more, that is 25 sixths: $4\frac{1}{6} = \frac{25}{6}$. Check with division: $25 \div 6 = 4$ remainder 1.
:::

::: pitfall pit:mixed-multiply-right (Multiply by the denominator)
To write $2\frac{3}{5}$ as an improper fraction, multiply the whole number 2 by the denominator 5, not by the numerator 3. Each whole is 5 fifths. The answer $\frac{2 \times 3 + 5}{5} = \frac{11}{5}$ is wrong: $\frac{11}{5}$ is $2\frac{1}{5}$, not $2\frac{3}{5}$.
:::

::: check chk:improper-to-mixed
1. Write $\frac{9}{4}$ and $\frac{23}{5}$ as mixed numbers.
2. Write $3\frac{1}{2}$ and $1\frac{5}{8}$ as improper fractions.
3. Is $\frac{20}{5}$ a mixed number or a whole number?
:::
