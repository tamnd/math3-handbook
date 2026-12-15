---
title: Multiplying first
---

Take the system $x + 2y = 7$, $3x - y = 7$. Adding gives $4x + y = 14$, and subtracting gives $-2x + 3y = 0$. Neither removes an unknown. But the coefficients of $y$ are 2 and $-1$. If we multiply the second equation by 2, they become 2 and $-2$, which are opposite. In this section we multiply first, and then add or subtract.

## Why multiplying is allowed

::: proposition prop:elm-multiply (Multiply, then add)
Let $a$, $b$, $c$, $d$, $e$, $f$, $h$ and $k$ be numbers with $h \neq 0$. The system $ax + by = c$, $dx + ey = f$ has the same solutions as the system
$$ax + by = c, \qquad (hd + ka)x + (he + kb)y = hf + kc.$$
:::

::: proof
Since $h \neq 0$, multiplying the second equation by $h$ does not change the solutions, by Chapter 6. So the system has the same solutions as $ax + by = c$, $hdx + hey = hf$. By @thm:elm-add, adding $k$ times the first equation to the second does not change them either. This gives the second system of the proposition.
:::

The condition $h \neq 0$ matters. If we multiply an equation by 0, we get $0 = 0$, and the information in that equation is lost.

## Examples

@fig:elm-multiply shows the system of the opening and the line that elimination gives.

::: figure fig:elm-multiply {fig=s14-elm-multiply width=0.55}
The lines $x + 2y = 7$ and $3x - y = 7$ meet at $(3, 2)$. Twice the second equation, added to the first, gives $7x = 21$. Its line $x = 3$ passes through the same point.
:::

::: example ex:elm-roadmap (Multiply one equation)
Solve the system $x + 2y = 7$, $3x - y = 7$.

Step 1. Multiply the second equation by 2: $6x - 2y = 14$. Now $y$ has the coefficients 2 and $-2$.

Step 2. Add this to the first equation: $7x = 21$.

Step 3. So $x = 3$.

Step 4. Put $x = 3$ into the first equation: $3 + 2y = 7$, so $y = 2$.

Check: $3 + 4 = 7$ and $9 - 2 = 7$. The solution is $(3, 2)$.
:::

::: example ex:elm-both (Multiply both equations)
Solve the system $2x + 3y = 12$, $5x - 4y = 7$.

Step 1. To eliminate $y$, make its coefficients 12 and $-12$. Multiply the first equation by 4 and the second by 3: $8x + 12y = 48$ and $15x - 12y = 21$.

Step 2. Add: $23x = 69$.

Step 3. So $x = 3$.

Step 4. Put $x = 3$ into the first equation: $6 + 3y = 12$, so $y = 2$.

Check: $6 + 6 = 12$ and $15 - 8 = 7$. The solution is $(3, 2)$.
:::

In Chapter 7 we solved the same system by substitution, with a fraction in Step 1. Here no fraction appears. To eliminate $x$ instead, multiply by 5 and by 2, to make the coefficients 10 and 10, and then subtract.

::: example ex:elm-zero-times (A non-example: multiplying by 0)
Tuan wants to remove $x$ from the system $x + 2y = 7$, $3x - y = 7$. He multiplies the second equation by 0 and gets $0 = 0$. This is true, but the system $x + 2y = 7$, $0 = 0$ has infinitely many solutions, such as $(7, 0)$ and $(1, 3)$. Tuan lost the second equation. @prop:elm-multiply needs $h \neq 0$. To remove $x$, multiply the first equation by 3 and subtract it from the second: $-7y = -14$, so $y = 2$.
:::

::: pitfall pit:elm-both-sides (Multiply both sides)
Lan multiplies $3x - y = 7$ by 2 and writes $6x - 2y = 7$. She multiplied the left side but not the right side. The new equation must be $6x - 2y = 14$. Multiply every term of the equation, on both sides.
:::

::: check chk:elm-multiply
1. Solve the system $x + 3y = 10$, $2x - y = 6$.
2. Solve the system $3x + 2y = 12$, $2x + 3y = 13$.
3. Solve the system $4x - 3y = 1$, $3x + 2y = 22$.
4. Mai multiplies $2x + y = 5$ by 3 and writes $6x + 3y = 5$. What is her error?
:::
