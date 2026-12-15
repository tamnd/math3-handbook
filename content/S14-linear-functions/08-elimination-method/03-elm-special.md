---
title: A formula, and the special cases
---

Elimination can end with an equation such as $0 = 5$ or $0 = 0$, as substitution did in Chapter 7. It can also lead to a formula for the solution of every system $ax + by = c$, $dx + ey = f$. In this section we find the formula and the condition for it, and we read the special cases.

## The formula

We eliminate $y$ from the system $ax + by = c$, $dx + ey = f$. Multiply the first equation by $e$ and the second by $b$, and subtract: the terms in $y$ are $bey$ and $bey$, so they cancel. In the same way we eliminate $x$. This gives the next theorem.

::: theorem thm:elm-formula (The solution of a system)
Let $a$, $b$, $c$, $d$, $e$ and $f$ be numbers with $ae - bd \neq 0$. The system $ax + by = c$, $dx + ey = f$ has exactly one solution:
$$x = \frac{ce - bf}{ae - bd}, \qquad y = \frac{af - cd}{ae - bd}.$$
:::

::: proof
First let $(x, y)$ be a solution. Multiply the first equation by $e$ and the second by $b$, and subtract:
$$(ae - bd)x = ce - bf.$$
Multiply the first equation by $d$ and the second by $a$, and subtract the first result from the second: $(ae - bd)y = af - cd$. Since $ae - bd \neq 0$, we may divide. So a solution can only be the pair of the theorem.

Now we check that this pair is a solution. Write $D = ae - bd$. Then $a(ce - bf) + b(af - cd) = ace - abf + abf - bcd = c(ae - bd) = cD$. Divide by $D$: $ax + by = c$. In the same way, $d(ce - bf) + e(af - cd) = cde - bdf + aef - cde = fD$, so $dx + ey = f$. So the pair is a solution, and it is the only one.
:::

For example, take $x + 2y = 7$, $3x - y = 7$. Here $a = 1$, $b = 2$, $c = 7$, $d = 3$, $e = -1$ and $f = 7$. Then $ae - bd = -1 - 6 = -7$, and
$$x = \frac{7 \times (-1) - 2 \times 7}{-7} = \frac{-21}{-7} = 3, \qquad y = \frac{1 \times 7 - 7 \times 3}{-7} = \frac{-14}{-7} = 2.$$
This is the solution $(3, 2)$ of Section 2. The formula is useful in proofs. For one system, the steps of elimination are often shorter and safer.

## When the formula fails

If $ae - bd = 0$, the theorem says nothing. The next proposition covers the usual case, where one left side is a multiple of the other.

::: proposition prop:elm-zero (Proportional left sides)
Let $k$ be a number, and consider the system $ax + by = c$, $kax + kby = f$.

1. If $f \neq kc$, the system has no solution.
2. If $f = kc$, the system has the same solutions as the equation $ax + by = c$.
:::

::: proof
By @thm:elm-add with the multiple $-k$, the system has the same solutions as $ax + by = c$, $0 = f - kc$. If $f \neq kc$, the second equation is false, so no pair is a solution. If $f = kc$, the second equation is $0 = 0$, which every pair satisfies. Then the solutions are the solutions of $ax + by = c$.
:::

In this proposition, $ae - bd = a \times kb - b \times ka = 0$. If $a$ or $b$ is not 0, the equation $ax + by = c$ is a line, so Case 2 gives infinitely many solutions. @fig:elm-cases shows the two cases.

::: figure fig:elm-cases {fig=s14-elm-cases width=0.85}
Left: $x + 2y = 5$ and $2x + 4y = 7$ are parallel lines, and elimination gives $0 = -3$. Right: $3x - y = 2$ and $6x - 2y = 4$ are the same line, and elimination gives $0 = 0$.
:::

::: example ex:elm-none (No solution)
Solve the system $x + 2y = 5$, $2x + 4y = 7$.

Step 1. Multiply the first equation by 2: $2x + 4y = 10$.

Step 2. Subtract it from the second equation: $0 = 7 - 10 = -3$.

This is false, so the system has no solution. The left side of the second equation is twice the left side of the first, but $7 \neq 2 \times 5$. This is Case 1 of @prop:elm-zero with $k = 2$.
:::

::: example ex:elm-many (Infinitely many solutions)
Solve the system $3x - y = 2$, $6x - 2y = 4$.

Multiply the first equation by 2 and subtract it from the second: $0 = 0$. So the solutions are the solutions of $3x - y = 2$, that is, the pairs $(x, 3x - 2)$. For example, $(0, -2)$, $(1, 1)$ and $(2, 4)$ are solutions.
:::

::: example ex:elm-right-sides (A non-example: equal right sides)
Tuan looks at the system $x + y = 2$, $3x + 4y = 6$. He sees that $6 = 3 \times 2$, and says that the system has infinitely many solutions. But the left side $3x + 4y$ is not 3 times $x + y$. Here $ae - bd = 4 - 3 = 1 \neq 0$, so there is exactly one solution. Subtract 3 times the first equation from the second: $y = 0$, and then $x = 2$. The solution is $(2, 0)$.
:::

::: pitfall pit:elm-all-pairs (Not every pair)
Bao solves $3x - y = 2$, $6x - 2y = 4$ and gets $0 = 0$. He writes "every pair $(x, y)$ is a solution". But $(0, 0)$ is not a solution: $3 \times 0 - 0 = 0$, not 2. The equation $0 = 0$ means that the second equation adds nothing. The pairs must still satisfy the first equation, so the solutions are the pairs $(x, 3x - 2)$.
:::

::: check chk:elm-special
1. Solve the system $2x - 3y = 4$, $4x - 6y = 9$.
2. Solve the system $x + 3y = 6$, $3x + 9y = 18$.
3. Use @thm:elm-formula to solve the system $2x + y = 7$, $3x - y = 8$, and check your answer.
4. For which number $k$ does the system $2x + ky = 3$, $4x + 6y = 5$ have no solution?
:::
