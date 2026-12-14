---
title: Statements with less than
---

Put two boxes $x$ and three units on the left pan of a balance, and eleven units on the right pan. For the [[equation]] $2x + 3 = 11$ the pans are level, and that happens only for $x = 4$. For other numbers the balance tips, as in @fig:ine-balance. For $x = 3$ the left side weighs $9$, which is less than $11$, so the left pan rises. For $x = 5$ it weighs $13$, which is more than $11$, so the left pan sinks.

::: figure fig:ine-balance {fig=s11-ine-balance width=0.85}
The balance of $2x + 3$ against $11$. In (a) $x = 3$ and the left pan is lighter. In (b) $x = 5$ and the left pan is heavier. A balance that tips shows an inequality.
:::

## The four signs

On the number line, a smaller number lies to the left of a larger one. We write $a < b$ for "$a$ is less than $b$", and $a > b$ for "$a$ is greater than $b$". The open side of the sign faces the larger number. Two more signs allow the two numbers to be equal.

| Sign | Read as | True examples |
| --- | --- | --- |
| $a < b$ | $a$ is less than $b$ | $3 < 7$, $-5 < -2$ |
| $a > b$ | $a$ is greater than $b$ | $7 > 3$, $0 > -1$ |
| $a \le b$ | $a$ is less than or equal to $b$ | $3 \le 7$, $4 \le 4$ |
| $a \ge b$ | $a$ is greater than or equal to $b$ | $7 \ge 3$, $4 \ge 4$ |

The sentence $a < b$ says the same as $b > a$. You can read an inequality from either end.

::: definition def:ine-inequality (Inequality)
An **inequality** is a sentence in which two expressions are joined by one of the signs $<$, $>$, $\le$ or $\ge$. A number is a solution of an inequality when the sentence is true for that number. The [[solution-set]] of an inequality is the set of all its solutions.
:::

::: lean def:ine-inequality
:::

So "$2x + 3 < 11$" is an inequality in $x$. It is true for $x = 3$ and false for $x = 5$. The height rule of @fig:ine-opening is the inequality $h \ge 120$.

## Solution sets are rays

An equation such as $x = 2$ has one solution. The inequality $x < 2$ has many: $1$, $0$, $-7$, $1.9$ and $1.999$ are all solutions. No list can hold them all, so we draw them. @fig:ine-four-signs shows the four inequalities with the number $2$.

::: figure fig:ine-four-signs {fig=s11-ine-four-signs width=0.6}
The solution sets of $x < 2$, $x > 2$, $x \le 2$ and $x \ge 2$. Each set is a ray that starts at $2$. An open dot means that $2$ is not a solution. A closed dot means that $2$ is a solution.
:::

::: example ex:ine-read-set (Read a solution set)
Which of the numbers $-3$, $0$, $2$, $2.5$ and $10$ are solutions of $x \ge 2$?

Step 1. Test each number: $-3 \ge 2$ is false, $0 \ge 2$ is false, $2 \ge 2$ is true, $2.5 \ge 2$ is true, $10 \ge 2$ is true.

Step 2. The solutions are $2$, $2.5$ and $10$. They lie on the ray of $x \ge 2$ in @fig:ine-four-signs, and $2$ sits under the closed dot.
:::

## Test numbers in a table

A table of values shows for which numbers an inequality is true. @fig:ine-test-numbers tests the whole numbers $0$ to $6$ in $2x + 1 < 9$.

::: figure fig:ine-test-numbers {fig=s11-ine-test-numbers width=0.75}
The inequality $2x + 1 < 9$ is true for $0, 1, 2, 3$ and false for $4, 5, 6$. The change happens at $4$, where $2x + 1 = 9$.
:::

The table tests only seven numbers. Between them lie other solutions, as $3.5$: $2 \cdot 3.5 + 1 = 8 < 9$. Below $0$ lie more, as $-10$. In Section @sec:solving-inequalities you find all the solutions at once: they are the numbers $x < 4$.

These are not inequalities. The sentence $2x + 1 = 9$ is an equation. The row $2x + 1$ is an [[expression]]: it has no sign of comparison, so it is not true or false. The sentence $5 < 3$ is an inequality, but it has no letter and it is false.

::: pitfall pit:ine-open-closed (Open or closed dot)
The solution set of $x < 2$ does not hold $2$, because $2 < 2$ is false. Draw an open dot at $2$. The solution set of $x \le 2$ does hold $2$, because $2 \le 2$ is true. Draw a closed dot. To decide, put the end number into the inequality and check.
:::

::: pitfall pit:ine-read-backward (Read from the letter)
The sentence $5 > x$ says that $x$ is less than $5$. Its ray goes to the left of $5$, though the sign $>$ looks as if it points to the right. When the letter is on the right, turn the sentence round first: $5 > x$ is the same as $x < 5$.
:::

::: check chk:ine-statements
1. Is each sentence true or false: $-4 < -6$, $3 \ge 3$, $0 > -0.1$?
2. Draw the solution set of $x > -1$ and of $x \le 4$.
3. Write $7 \le y$ with the letter on the left.
4. Is $x = 4$ a solution of $3x - 2 \ge 10$?
:::
