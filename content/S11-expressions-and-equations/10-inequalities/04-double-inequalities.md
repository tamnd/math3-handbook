---
title: Double inequalities
---

A post office takes parcels in groups by mass. A parcel of more than $2$ kilograms and at most $5$ kilograms costs $9$ euros. For a mass of $m$ kilograms, this rule has two conditions: $m > 2$ and $m \le 5$. We write both of them in one sentence: $2 < m \le 5$. A parcel of $2$ kilograms is not in this group, and a parcel of $5$ kilograms is in it.

::: definition def:ine-double (Double inequality)
A **double inequality** is a sentence of the form $a < x < b$, in which $x$ is between two numbers. It means that $a < x$ and $x < b$ are both true. Each of the two signs can also be $\le$. A number is a solution when it makes both parts true.
:::

::: lean def:ine-double
:::

The solution set of a double inequality is the set of numbers that are in two rays at the same time. @fig:ine-double shows $-2 < x \le 3$. The first ray holds the numbers greater than $-2$. The second ray holds the numbers up to $3$. The numbers in both rays make a segment.

::: figure fig:ine-double {fig=s11-ine-double width=0.7}
The ray $x > -2$, the ray $x \le 3$, and the segment $-2 < x \le 3$ of the numbers that are in both rays. The dot at $-2$ is open and the dot at $3$ is closed.
:::

::: example ex:ine-integers (Whole numbers in a segment)
Find the whole numbers $x$ with $-2 < x \le 3$.

Step 1. The number $-2$ is not a solution, because $-2 < -2$ is false.

Step 2. The number $3$ is a solution, because $3 \le 3$ is true.

Step 3. The whole numbers are $-1$, $0$, $1$, $2$ and $3$. There are five of them.
:::

Some sentences look like double inequalities but are not useful. The sentence $5 < x < 2$ asks for a number greater than $5$ and less than $2$. No number does this, so its solution set is empty. The sentence $3 > x < 7$ is not a double inequality, because $x$ is not between the two numbers. Write a double inequality with both signs in the same direction, and with the smaller number on the left.

## Solve a double inequality

To solve a double inequality, do each move to all three parts. The rules of @prop:ine-moves hold for each of the two parts, so they hold for the whole sentence.

::: example ex:ine-double-solve-1 (Solve $1 \le 2x + 3 < 9$)
Step 1. Take away $3$ from all three parts: $-2 \le 2x < 6$.

Step 2. Divide all three parts by $2$: $-1 \le x < 3$.

Step 3. Draw the segment from $-1$ to $3$. The dot at $-1$ is closed and the dot at $3$ is open. @fig:ine-double-solve shows the three lines.

Step 4. Check. For $x = 0$: $2 \cdot 0 + 3 = 3$, and $1 \le 3 < 9$ is true. For $x = 3$: $2 \cdot 3 + 3 = 9$, and $9 < 9$ is false.
:::

::: figure fig:ine-double-solve {fig=s11-ine-double-solve width=0.75}
The three lines of the solution of $1 \le 2x + 3 < 9$. Each move keeps the solution set. The last line shows it: the segment $-1 \le x < 3$.
:::

::: example ex:ine-double-solve-2 (Solve $-5 < 1 - 2x \le 3$)
Step 1. Take away $1$ from all three parts: $-6 < -2x \le 2$.

Step 2. Divide all three parts by $-2$ and turn both signs: $3 > x \ge -1$.

Step 3. Write it with the smaller number on the left: $-1 \le x < 3$.

Step 4. Check $x = 0$: $1 - 2 \cdot 0 = 1$, and $-5 < 1 \le 3$ is true.
:::

::: pitfall pit:ine-two-parts (A move on only two parts)
In $1 \le 2x + 3 < 9$, a learner takes away $3$ only from the middle and the right: $1 \le 2x < 6$. This is not the same sentence. Each move must change all three parts. A good test: the end numbers of the answer must make the middle expression equal to the end numbers of the question. For $x = -1$, $2x + 3 = 1$, and for $x = 3$, $2x + 3 = 9$.
:::

::: check chk:ine-double
1. Draw the solution set of $0 \le x < 4$.
2. Solve $-3 < x - 2 \le 1$.
3. Solve $-1 \le 3x + 2 \le 11$ and list the whole numbers in the solution set.
4. Does $4 < x < 1$ have a solution?
:::
