---
title: Comparing rational numbers
---

On Tuesday the level of the lake is $-\tfrac{2}{3}$ metres. On Monday it was $-\tfrac{3}{4}$ metres. On which day was the water lower? Both numbers are between $-1$ and 0, so we look closer. Write both with the denominator 12: $-\tfrac{3}{4} = -\tfrac{9}{12}$ and $-\tfrac{2}{3} = -\tfrac{8}{12}$. On a line in twelfths, $-\tfrac{9}{12}$ is one step further left than $-\tfrac{8}{12}$, as @fig:rq-compare shows. So $-\tfrac{3}{4} < -\tfrac{2}{3}$, and the water was lower on Monday.

::: figure fig:rq-compare {fig=s10-rq-compare width=0.9}
The line from $-1$ to 0 in twelfths. The number $-\tfrac{3}{4} = -\tfrac{9}{12}$ is on the left of $-\tfrac{2}{3} = -\tfrac{8}{12}$, so it is the smaller number.
:::

The order of rational numbers is the order on the number line, as for the integers in Chapter 1: the number on the left is the smaller. Two rules make this order easy to use.

::: proposition prop:rq-same-denominator (The same positive denominator)
For integers $a$ and $c$ and a whole number $d$ larger than 0, $\tfrac{a}{d} < \tfrac{c}{d}$ exactly when $a < c$.
:::

::: proof
The number $\tfrac{a}{d}$ is $a$ steps of $\tfrac{1}{d}$ from 0: to the right when $a$ is positive, and to the left when $a$ is negative. In the same way, $\tfrac{c}{d}$ is $c$ steps of $\tfrac{1}{d}$. So on the line in steps of $\tfrac{1}{d}$, the two numbers are where the integers $a$ and $c$ are on the line in steps of 1. The order of the points does not change when we change the size of the steps. So $\tfrac{a}{d}$ is on the left of $\tfrac{c}{d}$ exactly when $a$ is on the left of $c$.
:::

::: proposition prop:rq-mirror-order (Opposites reverse the order)
For all rational numbers $p$ and $q$: if $p < q$, then $-q < -p$.
:::

::: proof
The opposite is the mirror image in 0, and a mirror image turns left into right. If $p$ is on the left of $q$, then the image of $p$ is on the right of the image of $q$. So $-p$ is on the right of $-q$, which means $-q < -p$.
:::

So to compare two negative numbers, compare their absolute values and reverse the answer. This is the rule of Chapter 2: of two negative numbers, the one with the larger [[absolute-value-as-distance|absolute value]] is the smaller.

::: example ex:rq-compare (Comparing rational numbers)
1. $-\tfrac{3}{4} < -\tfrac{2}{3}$, because $\tfrac{3}{4} > \tfrac{2}{3}$.
2. $-\tfrac{5}{8} > -\tfrac{7}{8}$, because $-5 > -7$.
3. $-0.3 > -0.35$, because $0.3 < 0.35$.
4. $-\tfrac{1}{100} < \tfrac{1}{1000}$: every negative number is smaller than every positive number.
5. In order: $-5 < -1.5 < -\tfrac{1}{2} < 0 < 2$. These are the numbers of Chapter 1, now as rational numbers.
:::

::: example ex:rq-compare-non (A non-example)
Leo says that $-\tfrac{3}{4} > -\tfrac{2}{3}$, because $\tfrac{3}{4} > \tfrac{2}{3}$. He compares the absolute values and forgets to reverse the answer. The number $-\tfrac{3}{4}$ is further from 0 on the left side, so it is the smaller one.
:::

## A method for ordering a list

::: example ex:rq-method-order (Ordering rational numbers)
Four levels of the lake are $-0.7$, $-\tfrac{2}{3}$, $-\tfrac{3}{4}$ and $-\tfrac{5}{8}$ metres. Put them in order from the lowest.

Step 1. Write each number as a decimal: $-\tfrac{2}{3} = -0.666\ldots$, $-\tfrac{3}{4} = -0.75$ and $-\tfrac{5}{8} = -0.625$.

Step 2. All four numbers are negative. Order the absolute values: $0.625 < 0.666\ldots < 0.7 < 0.75$.

Step 3. Reverse the order for the negative numbers: $-0.75 < -0.7 < -0.666\ldots < -0.625$.

Step 4. So the order from the lowest is $-\tfrac{3}{4}$, $-0.7$, $-\tfrac{2}{3}$, $-\tfrac{5}{8}$.
:::

A common denominator works too. With the denominator 120, the four numbers are $-\tfrac{84}{120}$, $-\tfrac{80}{120}$, $-\tfrac{90}{120}$ and $-\tfrac{75}{120}$. By @prop:rq-same-denominator the order follows from $-90 < -84 < -80 < -75$. The number 120 is the [[lcm-of-numbers|least common multiple]] of 10, 3, 4 and 8.

::: pitfall pit:rq-digits (Larger digits, smaller number)
For positive decimals, $0.75 > 0.7$. For negative decimals the order reverses: $-0.75 < -0.7$. Do not order negative numbers by their digits. Ask which number is further to the left on the line.
:::

::: check chk:rq-comparing-rationals
1. Which is smaller: $-\tfrac{4}{5}$ or $-\tfrac{5}{6}$?
2. Put in order from the smallest: $-1.2$, $-\tfrac{5}{4}$, $-1\tfrac{1}{10}$, $-0.9$.
3. Find a rational number between $-\tfrac{1}{2}$ and $-\tfrac{1}{3}$.
4. The temperature at dawn is $-2.5$ degrees and at night $-3.2$ degrees. When is it colder?
:::
