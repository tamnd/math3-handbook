---
title: Algebraic invariants
---

When the state is a collection of real numbers and a move combines some of them by a formula, the invariant may be an exact quantity rather than a remainder. A sum, a sum of squares or a product can survive a move that looks complicated. The way to find it is to look at the formula of the move and ask which expression in the old numbers equals the same expression in the new ones.

## A product in disguise

The numbers $1, \frac12, \frac13, \dots, \frac{1}{100}$ stand on a board. A move erases two numbers $a$ and $b$ and writes $a + b + ab$. After 99 moves one number is left. What can it be?

Try a small case first: the numbers $1$ and $\frac12$ give $1 + \frac12 + \frac12 = 2$. With $1, \frac12, \frac13$ we can first combine 1 and $\frac12$ into 2, and then 2 and $\frac13$ into $2 + \frac13 + \frac23 = 3$. Another order gives $\frac12 + \frac13 + \frac16 = 1$ first, and then $1 + 1 + 1 = 3$. Both orders give 3.

The formula $a + b + ab$ is almost a product: adding 1 to it gives
$$ 1 + a + b + ab = (1 + a)(1 + b) . $$
So if we attach to each number $x$ on the board the factor $1 + x$, a move replaces the two factors $(1 + a)(1 + b)$ by the one factor $1 + (a + b + ab)$, which is the same product.

::: proposition prop:ivt-product-board (The product of the shifted numbers)
Let a move on a board of numbers erase $a$ and $b$ and write $a + b + ab$. Then the product of $1 + x$ over the numbers $x$ on the board is an invariant. On the board $1, \frac12, \dots, \frac1n$ the last number is $n$, whatever the order of the moves.
:::

::: proof
The first claim is the identity above: the other factors of the product do not change. At the start the product is
$$ \Bigl(1 + \frac11\Bigr)\Bigl(1 + \frac12\Bigr) \cdots \Bigl(1 + \frac1n\Bigr) = \frac21 \cdot \frac32 \cdots \frac{n+1}{n} = n + 1 . $$
At the end the board holds one number $x$, and the product is $1 + x$. So $1 + x = n + 1$, and $x = n$.
:::

::: lean prop:ivt-product-board
:::

Here the invariant does more than forbid targets: at the end the state is one number, and the invariant fixes that number. When the final states have so little freedom, an invariant gives the answer outright.

## A sum of squares

Three numbers $3, 4, 12$ stand on a board. A move picks two of them, $a$ and $b$, and replaces them by
$$ \tfrac35 a - \tfrac45 b \qquad \text{and} \qquad \tfrac45 a + \tfrac35 b . $$
Can the board ever show $4, 6, 12$?

The move is a rotation of the point $(a, b)$ in the plane, about the origin. A rotation keeps the distance to the origin, so it keeps $a^2 + b^2$. In symbols,
$$ \bigl(\tfrac35 a - \tfrac45 b\bigr)^2 + \bigl(\tfrac45 a + \tfrac35 b\bigr)^2 = \tfrac{9 + 16}{25} a^2 + \tfrac{16 + 9}{25} b^2 = a^2 + b^2 , $$
since the terms with $ab$ cancel. The sum of the squares of all three numbers is an invariant. It is $9 + 16 + 144 = 169$ at the start and $16 + 36 + 144 = 196$ at the target, so the target cannot be reached.

## Symmetric expressions

In both examples the board holds a collection of numbers, and the order in which they stand does not matter. So an invariant must be a symmetric expression in the numbers: a sum $\sum g(x)$ or a product $\prod g(x)$ of the same function $g$ of each number, or a combination of such. This narrows the search. Given the move $a, b \mapsto c$, look for a function $g$ with
$$ g(a) + g(b) = g(c) \qquad \text{or} \qquad g(a) \, g(b) = g(c) . $$

For $c = a + b + ab$ the product form works with $g(x) = 1 + x$. For $c = \frac{ab}{a + b}$ the sum form works with $g(x) = \frac1x$, since $\frac{a + b}{ab} = \frac1a + \frac1b$. For $c = \lvert a - b \rvert$ of Section 1 no exact $g$ exists, but $g(x) = x$ works modulo 2. When the move takes two numbers to two numbers, as the rotation does, we ask for $g(a) + g(b) = g(a') + g(b')$ instead.

::: check chk:ivt-algebraic
1. On the board $1, 2, 3, 4$, a move erases $a$ and $b$ and writes $a + b + ab$. What is the last number?
2. On the board $\frac12, \frac13, \frac16$, a move erases $a$ and $b$ and writes $\frac{ab}{a + b}$. What is the last number?
3. Show by an example that the product of the three numbers is not an invariant of the rotation move.
:::
