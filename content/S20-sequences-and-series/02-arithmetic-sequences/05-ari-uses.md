---
title: "Arithmetic sequences around us"
---

An arithmetic sequence appears whenever a quantity changes by the same amount in each step. In this section we model four such situations. Each time we find $a_1$ and $d$, and then use the results of the earlier sections.

## Stacks of cups

Paper cups sit inside each other. A single cup is 12 cm tall. Each cup that we add to the stack raises it by only 1.5 cm, the part of the new cup that stands out of the cup below it (@fig:ari-cups).

::: figure fig:ari-cups {fig=s20-ari-cups width=0.7}
Stacks of 1, 2, 3 and 6 paper cups. One cup is 12 cm tall, and each extra cup adds 1.5 cm. The heights are 12, 13.5, 15 and 19.5 cm.
:::

::: example ex:ari-cups (Cups under a shelf)
How tall is a stack of $n$ cups? How many cups fit under a shelf 45 cm above the table?

The heights form an arithmetic sequence with $h_1 = 12$ and $d = 1.5$, so $h_n = 12 + 1.5(n - 1)$ cm. The stack fits when $12 + 1.5(n - 1) \le 45$, so $n - 1 \le 22$ and $n \le 23$. A stack of 23 cups is $12 + 33 = 45$ cm tall and fits, but 24 cups do not.
:::

The same model works for chairs that stack, plates in a pile, and the rows of a theatre. In each case one thing has a fixed size, and each new thing adds a fixed part to it.

## Simple interest

In S9 you computed [[simple-interest|simple interest]]. A principal $P$ at the rate $r$ % a year earns the same interest $P \cdot \frac{r}{100}$ each year. After $t$ years the amount is
$$ A_t = P + P \cdot \frac{r}{100} \cdot t. $$
By @thm:ari-linear, the amounts $A_1, A_2, A_3, \dots$ form an arithmetic sequence with common difference $d = P \cdot \frac{r}{100}$, the interest of one year. For 2000 at 4 % the amounts are $2080, 2160, 2240, \dots$, with $d = 80$.

With compound interest, the amounts of S18 are $2000 \cdot 1.04^t$. Each year multiplies the amount by $1.04$ instead of adding 80. @fig:ari-interest shows the two kinds. The simple amounts lie on a line, and the compound amounts bend upwards. Chapter 4 studies sequences with the same factor in each step.

::: figure fig:ari-interest {fig=s20-ari-interest width=0.72}
2000 at 4 % a year for 15 years. With simple interest the amounts rise by 80 each year and lie on a line; after 15 years they reach 3200. With compound interest they bend upwards and reach about 3601.89.
:::

## Days of the week

A week has 7 days. So in any month, the days with the same weekday form an arithmetic sequence with $d = 7$.

::: example ex:ari-calendar (Which day is the 30th?)
In a month of 31 days, the 4th is a Friday. Which days of the month are Fridays? On which weekday is the 30th?

The Fridays are $4, 11, 18, 25$, a column of @fig:ari-calendar and an arithmetic sequence with $a_1 = 4$ and $d = 7$. The next term, 32, is not in the month. The 30th is $30 - 4 = 26$ days after the 4th, and $26 = 3 \cdot 7 + 5$. After 3 full weeks it is a Friday again, and 5 more days give a Wednesday.
:::

::: figure fig:ari-calendar {fig=s20-ari-calendar width=0.55}
A month that starts on a Tuesday. The Fridays 4, 11, 18 and 25 are a column of the calendar, an arithmetic sequence with $d = 7$. The 30th is a Wednesday.
:::

## Numbers with the same remainder

The calendar uses remainders on division by 7. In general, the whole numbers that leave the remainder $r$ on division by $m$ are $r, r + m, r + 2m, \dots$: an arithmetic sequence with $d = m$. With @prop:ari-count we count them.

::: example ex:ari-remainders (Remainder 3)
How many of the numbers $1, 2, \dots, 1000$ leave the remainder 3 on division by 7?

They are $3, 10, 17, \dots$. The largest one up to 1000 is $997 = 7 \cdot 142 + 3$. So the list is $3, 10, \dots, 997$, with $\frac{997 - 3}{7} + 1 = 142 + 1 = 143$ terms.
:::

Some arithmetic sequences of whole numbers start with many primes. The sequence $5, 11, 17, 23, 29$ has 5 primes in a row with $d = 6$, and $7, 37, 67, 97, 127, 157$ has 6 primes with $d = 30$. But such a run always stops: @exr:ari-primes asks you to prove that an arithmetic sequence of whole numbers with $d \ge 1$ cannot hold only primes. The notes tell what is known about primes in these sequences.

::: check chk:ari-uses
1. Plastic chairs are 80 cm tall, and each chair added to a stack adds 6 cm. How tall is a stack of 10 chairs?
2. 5000 is lent at 3 % a year simple interest. Write the amounts after 1, 2 and 3 years, and the common difference.
3. In a month, the 2nd is a Monday. Is the 23rd a Monday? On which weekday is the 29th?
4. How many numbers from 1 to 500 leave the remainder 1 on division by 6?
:::
