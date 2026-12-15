---
title: Choosing a method, and stories
---

We now have three methods for a system of two linear equations: a graph, substitution and elimination. A graph shows the meaning, but it can give only an estimate. Substitution is short when one equation already gives one unknown, such as $y = 3x - 4$. Elimination is short when the coefficients of one unknown are equal or opposite, or become so after a small multiplication. All the exact methods give the same answer, since each step keeps the solutions.

## A system with swapped coefficients

Some systems have a pattern that elimination uses well. In the system $2x + 3y = 7$, $3x + 2y = 8$, the coefficients 2 and 3 change places. Add the equations: $5x + 5y = 15$, so $x + y = 3$. Subtract the first from the second: $x - y = 1$. Then $x = 2$ and $y = 1$.

::: proposition prop:elm-swap (Swapped coefficients)
Let $a$, $b$, $c$ and $d$ be numbers with $a + b \neq 0$ and $a - b \neq 0$. Write $s = \frac{c + d}{a + b}$ and $t = \frac{c - d}{a - b}$. The system $ax + by = c$, $bx + ay = d$ has exactly one solution:
$$x = \frac{s + t}{2}, \qquad y = \frac{s - t}{2}.$$
:::

::: proof
Let $(x, y)$ be a solution. Add the equations: $(a + b)x + (a + b)y = c + d$, so $x + y = s$. Subtract the second from the first: $(a - b)x - (a - b)y = c - d$, so $x - y = t$. Add and subtract these two equations: $2x = s + t$ and $2y = s - t$. So a solution can only be the pair of the proposition.

Now check this pair. It has $x + y = s$ and $x - y = t$. Then
$$ax + by = \frac{(a + b)(x + y) + (a - b)(x - y)}{2} = \frac{(c + d) + (c - d)}{2} = c.$$
In the same way, $bx + ay = \frac{(a + b)s - (a - b)t}{2} = \frac{(c + d) - (c - d)}{2} = d$. So the pair is a solution.
:::

## Stories

::: example ex:elm-shop (Notebooks and pens)
Lan pays 26 for three notebooks and two pens. Bao pays 32 for two notebooks and five pens. Find the price of a notebook and of a pen.

Step 1. Let a notebook cost $n$ and a pen cost $p$. Then $3n + 2p = 26$ and $2n + 5p = 32$. No coefficient is 1, so we use elimination. Multiply the first equation by 2 and the second by 3: $6n + 4p = 52$ and $6n + 15p = 96$.

Step 2. Subtract the first from the second: $11p = 44$.

Step 3. So $p = 4$.

Step 4. Then $3n + 8 = 26$, so $n = 6$.

Check: $18 + 8 = 26$ and $12 + 20 = 32$. A notebook costs 6 and a pen costs 4.
:::

A boat on a river moves faster downstream than upstream, because the water carries it. @fig:elm-boat shows the two speeds.

::: figure fig:elm-boat {fig=s14-elm-boat width=0.7}
A boat with the speed $b$ km/h in still water, on a river whose current has the speed $c$ km/h. Downstream its speed is $b + c$, and upstream it is $b - c$.
:::

::: example ex:elm-boat (The boat)
A boat goes 24 km downstream in 2 hours, and it comes back 24 km upstream in 3 hours. Find its speed in still water and the speed of the current.

Step 1. Let the boat have the speed $b$ km/h in still water, and the current $c$ km/h. Downstream the speed is $24 \div 2 = 12$ km/h, and upstream it is $24 \div 3 = 8$ km/h. So $b + c = 12$ and $b - c = 8$.

Step 2. Add: $2b = 20$.

Step 3. So $b = 10$.

Step 4. Then $10 + c = 12$, so $c = 2$.

Check: $10 + 2 = 12$ and $10 - 2 = 8$. The boat goes 10 km/h in still water, and the current goes 2 km/h.
:::

::: example ex:elm-same-fact (A non-example: one fact told twice)
Two pens and four pencils cost 10. One pen and two pencils cost 5. Elimination gives $0 = 0$: the second fact is the first fact divided by 2. The story has many answers, such as a pen at 3 and a pencil at 1, or a pen at 1 and a pencil at 2. A story needs two different facts for exactly one answer.
:::

::: pitfall pit:elm-speed (Distance is not speed)
In @ex:elm-boat, Tuan writes $b + c = 24$ and $b - c = 24$. But 24 is a distance, not a speed. He gets $c = 0$, so the river would not move, which contradicts the story. First turn each distance and time into a speed: $24 \div 2 = 12$ and $24 \div 3 = 8$. Check that each equation has the same unit on both sides.
:::

::: check chk:elm-choosing
1. Choose a method, and solve the system $y = 2x - 1$, $3x + 2y = 12$.
2. Use @prop:elm-swap to solve the system $5x + 4y = 22$, $4x + 5y = 23$.
3. A plane flies 600 km with the wind in 2 hours, and 600 km against the wind in 3 hours. Find its speed in still air and the speed of the wind.
4. Two apples and three pears cost 19. Three apples and two pears cost 21. Find the price of each fruit.
:::
