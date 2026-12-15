---
title: Two conditions at once
---

A school buys 40 tickets for a play. A ticket for a student costs 4, and a ticket for an adult costs 7. The school pays 196 in all. How many tickets of each kind did it buy? There are two unknowns and two facts. In this section we write the facts as two equations, and we find the pair of numbers that makes both of them true.

## Systems and their solutions

One fact about two unknowns is a [[linear-equation-in-two-variables|linear equation in two variables]], and it has many solutions. For Mai's coins, the fact "10 coins" is $x + y = 10$. The pairs $(0, 10)$, $(1, 9)$, $(2, 8)$ and so on are all solutions. A second fact picks one pair among them.

::: definition def:tcs-system (System of equations) {lean="none: the school name for a finite list of equations in the same unknowns that must hold at the same time, and for a tuple of values that satisfies every equation of the list"}
A **system of equations** is a list of equations in the same unknowns, which must all hold at the same time. A **solution of a system** is a choice of values of the unknowns that makes every equation of the system true.
:::

In this chapter a system has two linear equations in the unknowns $x$ and $y$. A solution is then a pair $(x, y)$, and we can draw it as a point. We write the two equations side by side, as in
$$x + y = 10, \qquad 2x + 5y = 32.$$
To solve a system is to find all of its solutions.

::: example ex:tcs-check (A solution)
The pair $(6, 4)$ is a solution of the system $x + y = 10$, $2x + 5y = 32$. Put $x = 6$ and $y = 4$ into each equation. The first gives $6 + 4 = 10$, which is true. The second gives $2 \times 6 + 5 \times 4 = 12 + 20 = 32$, which is true too.
:::

::: example ex:tcs-not-solution (Two non-examples)
The pair $(5, 5)$ is not a solution of the same system. It passes the first test, since $5 + 5 = 10$. But $2 \times 5 + 5 \times 5 = 35$, not 32. The pair $(1, 6)$ is not a solution either. It passes the second test, since $2 + 30 = 32$, but $1 + 6 = 7$, not 10. A solution must pass both tests.
:::

## Solving with a table

When one equation is $x + y = s$, a table finds the solution. For Mai's coins, list the pairs with $x + y = 10$, and compute the worth $2x + 5y$ of each one.

| $x$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $y$ | 10 | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| $2x + 5y$ | 50 | 47 | 44 | 41 | 38 | 35 | 32 | 29 | 26 | 23 | 20 |

The worth 32 appears once, for $(6, 4)$. The last row has a pattern: each step to the right takes away 3. A step changes one coin of 5 into a coin of 2, so the worth falls by $5 - 2 = 3$. @fig:tcs-steps shows the same steps on the line $x + y = 10$.

::: figure fig:tcs-steps {fig=s14-tcs-steps width=0.6}
The pairs of whole numbers with $x + y = 10$, as dots on the line. Next to each dot is its worth $2x + 5y$. From one dot to the next the worth falls by 3, so the worth 32 appears at one dot only, $(6, 4)$.
:::

The pattern holds for every system of this kind. This gives a short way to solve it.

::: proposition prop:tcs-steps (Systems with x + y = s)
Let $a$, $b$, $c$ and $s$ be numbers with $a \neq b$. The system
$$x + y = s, \qquad ax + by = c$$
has exactly one solution. It is
$$x = \frac{c - bs}{a - b}, \qquad y = s - x.$$
:::

::: proof
A pair $(x, y)$ is a solution of the first equation exactly when $y = s - x$. For such a pair,
$$ax + by = ax + b(s - x) = (a - b)x + bs.$$
So the pair is a solution of the system exactly when $y = s - x$ and $(a - b)x + bs = c$. The second condition is a linear equation in one unknown. Since $a - b \neq 0$, it has exactly one solution, $x = \frac{c - bs}{a - b}$, as in S11. Then $y = s - x$ gives one value of $y$. So the system has exactly one solution.
:::

The proof also explains the table. When $x$ grows by 1, the value $(a - b)x + bs$ changes by $a - b$, the same amount at each step. The value $bs$ is the start of the table, at $x = 0$. Chapter 7 turns the idea of this proof into a method for every system.

::: example ex:tcs-tickets (The tickets for the play)
The school buys 40 tickets, at 4 for a student and 7 for an adult, and pays 196. Find the number of tickets of each kind.

Step 1. Name the unknowns. Let $x$ be the number of tickets for students and $y$ the number of tickets for adults.

Step 2. Write one equation for each fact: $x + y = 40$ and $4x + 7y = 196$.

Step 3. Think with the table. If all 40 tickets were for students, they would cost $4 \times 40 = 160$. Each ticket for an adult in place of a ticket for a student adds $7 - 4 = 3$. The school paid $196 - 160 = 36$ more, so there are $36 \div 3 = 12$ tickets for adults.

Step 4. Use @prop:tcs-steps to confirm: $x = \frac{196 - 7 \times 40}{4 - 7} = \frac{-84}{-3} = 28$, and $y = 40 - 28 = 12$.

Step 5. Check in both equations: $28 + 12 = 40$ and $4 \times 28 + 7 \times 12 = 112 + 84 = 196$. The school bought 28 tickets for students and 12 tickets for adults.
:::

When $a = b$, the proposition does not apply. Then $ax + by = a(x + y) = as$ for every pair with $x + y = s$. If $c = as$, every pair of the first line solves the system. If $c \neq as$, no pair does. Section 3 studies these two cases.

::: pitfall pit:tcs-one-test (One test is not enough)
Lan says that $(1, 6)$ solves Mai's system, because $2 \times 1 + 5 \times 6 = 32$. She checked only the second equation. The first fails: $1 + 6 = 7$, not 10. Always put the pair into every equation of the system. A pair that passes one test is a solution of that equation, not of the system.
:::

::: check chk:tcs-systems
1. Which of the pairs $(3, 4)$, $(4, 3)$, $(5, 2)$ and $(8, -1)$ is a solution of the system $x + y = 7$, $x - y = 1$?
2. Two numbers have the sum 20 and the difference 6. Write a system for them, and find the numbers.
3. Hoa has 12 coins of 1 and of 2, worth 19 in all. Write a system, and use @prop:tcs-steps to find the number of coins of each kind.
4. Explain why the system $x + y = 5$, $3x + 3y = 15$ has more than one solution.
:::
