---
title: The general form
---

If 13 objects go into 4 boxes, some box gets at least two, but we can say more. If each box held at most 3 objects, the boxes would hold at most 12. So some box holds at least 4. The general form of the principle makes this count precise. It needs a way to round a fraction up.

::: definition def:pig-ceiling (Ceiling)
The **ceiling** $\lceil x \rceil$ of a real number $x$ is the smallest integer $c$ with $c \ge x$.
:::

::: lean def:pig-ceiling
:::

So $\lceil 13/4 \rceil = 4$, $\lceil 3 \rceil = 3$ and $\lceil -1.5 \rceil = -1$. The ceiling is the partner of the floor $\lfloor x \rfloor$, the largest integer at most $x$, which F1 Chapter 5 used. Two facts follow at once from the definition: $\lceil x \rceil - 1 < x \le \lceil x \rceil$, and for an integer $c$ the inequality $c \ge x$ holds exactly when $c \ge \lceil x \rceil$.

::: theorem thm:pigeonhole-general (The general pigeonhole principle)
Let $f \colon A \to B$ be a function between finite sets, with $\lvert A \rvert = m$ and $\lvert B \rvert = n \ge 1$. Then some $b \in B$ has at least $\lceil m/n \rceil$ elements $a$ with $f(a) = b$. In words: if $m$ objects go into $n$ boxes, some box receives at least $\lceil m/n \rceil$ objects.
:::

::: proof
As in the proof of @thm:pigeonhole, the fibers $A_b$ satisfy $m = \sum_{b \in B} \lvert A_b \rvert$. Suppose that each fiber had $\lvert A_b \rvert \le \lceil m/n \rceil - 1$. Since $\lceil m/n \rceil - 1 < m/n$, each $\lvert A_b \rvert < m/n$, and the sum of the $n$ fibers would be less than $n \cdot m/n = m$. This contradicts $m = \sum_b \lvert A_b \rvert$. So some fiber has $\lvert A_b \rvert \ge \lceil m/n \rceil$.
:::

::: lean thm:pigeonhole-general
:::

The statement this proves is the **general pigeonhole principle**. For $m = n + 1$ it gives $\lceil (n+1)/n \rceil = 2$, which is @thm:pigeonhole. The bound is sharp: write $m = qn + r$ with $0 \le r < n$, and put $q + 1$ objects into $r$ of the boxes and $q$ objects into the other $n - r$. Then no box holds more than $\lceil m/n \rceil$ objects, since $\lceil m/n \rceil$ is $q + 1$ when $r > 0$ and $q$ when $r = 0$.

The proof used one idea, the average. The $n$ numbers $\lvert A_b \rvert$ have the average $m/n$, and some number is at least the average. This holds for real numbers too.

::: proposition prop:pig-average (Some number is at least the average)
Let $x_1, \dots, x_n$ be real numbers with average $\mu = (x_1 + \dots + x_n)/n$. Then $x_i \ge \mu$ for some $i$, and $x_j \le \mu$ for some $j$.
:::

::: proof
If $x_i < \mu$ for all $i$, then $x_1 + \dots + x_n < n\mu = x_1 + \dots + x_n$, which is false. The second claim follows in the same way.
:::

::: lean prop:pig-average
:::

The general principle is @prop:pig-average for integers: some fiber has at least $m/n$ elements, and since its size is an integer, at least $\lceil m/n \rceil$.

::: example ex:pig-months (Birthdays by month)
Among 100 people, some month holds the birthdays of at least $\lceil 100/12 \rceil = 9$ of them. Since $100 = 8 \cdot 12 + 4$, the bound is sharp: put 9 birthdays in each of 4 months and 8 in each of the other 8 months.
:::

::: example ex:pig-circle (Numbers around a circle)
Write the numbers $1, 2, \dots, 10$ around a circle, in any order. Then some three neighbours on the circle have a sum of at least 17. There are 10 triples of neighbours, one starting at each place, and each number lies in exactly 3 of them. So the 10 sums of the triples add up to $3(1 + 2 + \dots + 10) = 165$, and their average is $16.5$. By @prop:pig-average some triple has a sum of at least $16.5$, and since the sum is an integer, at least 17.
:::

In @ex:pig-circle the objects are not placed into boxes at all. The proof counts a total in two ways, as in the double counting of Chapter 1, and then takes the average. Many uses of the principle have this shape.

::: check chk:pig-general
1. Compute $\lceil 7/3 \rceil$, $\lceil 12/4 \rceil$, $\lceil 0.01 \rceil$ and $\lceil -2.7 \rceil$.
2. A school has 400 students. Show that at least 2 of them have their birthday on the same day, and that some day of the week is the birthday weekday of at least 58 of them this year.
3. How many cards must you draw from a deck of 52, with 4 suits of 13 cards, to be sure of 5 cards of one suit?
:::
