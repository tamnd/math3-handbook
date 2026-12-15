---
title: "Patterns in the Fibonacci numbers"
---

Write the Fibonacci numbers in a row and look for patterns. Many patterns appear. Some of them follow in a few lines from the rule $F_{n+2} = F_{n+1} + F_n$ and a telescoping sum. Others need the method of Chapter 8.

## The sum of the first terms

Add the first Fibonacci numbers:
$$ 1, \quad 1 + 1 = 2, \quad 1 + 1 + 2 = 4, \quad 4 + 3 = 7, \quad 7 + 5 = 12, \quad 12 + 8 = 20. $$
The sums 1, 2, 4, 7, 12, 20 are each one less than a Fibonacci number: 2, 3, 5, 8, 13, 21.

::: proposition prop:rcs-sum (The sum of the Fibonacci numbers)
For every $n \ge 1$,
$$ \sum_{k=1}^{n} F_k = F_{n+2} - 1. $$
:::

::: proof
Write the rule as $F_k = F_{k+2} - F_{k+1}$. With $b_k = F_{k+1}$, each term is $F_k = b_{k+1} - b_k$. By @thm:sig-telescope,
$$ \sum_{k=1}^{n} F_k = b_{n+1} - b_1 = F_{n+2} - F_2 = F_{n+2} - 1. $$
:::

For $n = 10$ the sum is $F_{12} - 1 = 143$. You can test it: $1 + 1 + 2 + 3 + 5 + 8 + 13 + 21 + 34 + 55 = 143$.

## The sum of the squares

Put squares with sides 1, 1, 2, 3, 5, 8 next to each other, as in @fig:rcs-squares. Start with two squares of side 1. Each new square goes along the long side of the rectangle that you have, and the result is again a rectangle. The sides of the rectangles are $1 \times 2$, $2 \times 3$, $3 \times 5$, $5 \times 8$ and $8 \times 13$.

::: figure fig:rcs-squares {fig=s20-rcs-squares width=0.55}
Squares with sides 1, 1, 2, 3, 5 and 8 fill a rectangle of $8 \times 13$. So $1^2 + 1^2 + 2^2 + 3^2 + 5^2 + 8^2 = 8 \cdot 13 = 104$.
:::

The area of the rectangle is the sum of the areas of the squares. So the picture says that $F_1^2 + F_2^2 + \dots + F_n^2 = F_n F_{n+1}$. A telescoping sum proves it for every $n$.

::: proposition prop:rcs-squares (The sum of the squares)
For every $n \ge 1$,
$$ \sum_{k=1}^{n} F_k^2 = F_n F_{n+1}. $$
:::

::: proof
Use $F_0 = 0$. For every $k \ge 1$ the rule gives $F_{k+1} - F_{k-1} = F_k$, so
$$ F_k F_{k+1} - F_{k-1} F_k = F_k \left(F_{k+1} - F_{k-1}\right) = F_k^2. $$
With $b_k = F_{k-1} F_k$, each term is $F_k^2 = b_{k+1} - b_k$. By @thm:sig-telescope, the sum is $b_{n+1} - b_1 = F_n F_{n+1} - F_0 F_1 = F_n F_{n+1}$.
:::

## Even and odd

Mark the even Fibonacci numbers: 2, 8, 34, 144, 610 and 2584. They are $F_3, F_6, F_9, F_{12}, F_{15}$ and $F_{18}$. @fig:rcs-parity shows the pattern.

::: figure fig:rcs-parity {fig=s20-rcs-parity width=0.8}
The Fibonacci numbers $F_1$ to $F_{18}$ in rows of six. A full dot marks an even number and an open dot marks an odd number. The pattern odd, odd, even repeats, so the even numbers fill the third and the sixth column.
:::

::: proposition prop:rcs-parity (Every third Fibonacci number is even)
$F_n$ is even if 3 divides $n$, and $F_n$ is odd if 3 does not divide $n$.
:::

::: proof
Whether $F_{n+2}$ is even or odd depends only on $F_{n+1}$ and $F_n$: odd plus odd is even, odd plus even is odd, and even plus odd is odd. Let $p_n$ be the pair of words, "odd" or "even", for $F_n$ and $F_{n+1}$. Then one fixed rule computes $p_{n+1}$ from $p_n$. The pairs start with $p_1 = (\text{odd}, \text{odd})$, then $p_2 = (\text{odd}, \text{even})$ and $p_3 = (\text{even}, \text{odd})$, and $p_4 = (\text{odd}, \text{odd})$ again. The sequences $(p_n)$ and $(p_{n+3})$ follow the same rule and have the same start, so they are equal by @prop:rcs-same-start. So the pattern odd, odd, even repeats with period 3.
:::

## Cassini's identity

Multiply the two neighbours of a Fibonacci number and compare with its square:
$$ F_2 F_4 = 1 \cdot 3 = F_3^2 - 1, \qquad F_3 F_5 = 2 \cdot 5 = F_4^2 + 1, \qquad F_4 F_6 = 3 \cdot 8 = F_5^2 - 1. $$
The difference is always 1, and its sign changes at each step.

::: theorem thm:rcs-cassini (Cassini's identity)
For every $n \ge 1$,
$$ F_{n+1} F_{n-1} - F_n^2 = (-1)^n. $$
:::

The table checks the identity for $n = 1$ to $8$. A table does not prove the identity for every $n$. Chapter 8 gives the proof, by induction [@graham1994, Section 6.6].

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| $F_{n+1} F_{n-1}$ | 0 | 2 | 3 | 10 | 24 | 65 | 168 | 442 |
| $F_n^2$ | 1 | 1 | 4 | 9 | 25 | 64 | 169 | 441 |
| difference | $-1$ | 1 | $-1$ | 1 | $-1$ | 1 | $-1$ | 1 |

::: example ex:rcs-puzzle (Where does the square go?)
Cut a square of $8 \times 8$ into two triangles and two trapezoids, as in @fig:rcs-puzzle. Put the four pieces together in a new way, and they seem to fill a rectangle of $5 \times 13$. But $8 \cdot 8 = 64$ and $5 \cdot 13 = 65$. Cassini's identity with $n = 6$ says $F_7 F_5 - F_6^2 = 13 \cdot 5 - 64 = 1$. The pieces do not fit exactly. Along the diagonal of the rectangle there is a thin gap with an area of 1.
:::

::: figure fig:rcs-puzzle {fig=s20-rcs-puzzle width=0.8}
Left: a square of $8 \times 8$ cut into four pieces. Right: the same pieces in a rectangle of $5 \times 13$. The slopes $\frac{3}{8}$ and $\frac{2}{5}$ are not equal, so the long edges do not lie on one line. The thin gap between them has an area of 1.
:::

::: check chk:rcs-patterns
1. Use @prop:rcs-sum to find $F_1 + F_2 + \dots + F_{15}$.
2. Use @prop:rcs-squares to find $1^2 + 1^2 + 2^2 + 3^2 + 5^2 + 8^2 + 13^2$.
3. Is $F_{100}$ even or odd?
4. Check Cassini's identity for $n = 10$.
:::
