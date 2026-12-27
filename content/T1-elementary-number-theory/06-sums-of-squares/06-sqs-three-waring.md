---
title: Three squares and Waring's problem
---

Between two and four squares lies the hardest case. Here the obstruction is easy to prove, and the converse is hard.

::: proposition prop:sqs-three-squares-obstruction (Numbers that are not sums of three squares)
If $n = 4^a (8b + 7)$ with integers $a, b \geq 0$, then $n$ is not a sum of three squares.
:::

::: proof
We use induction on $a$. A square is $0$, $1$ or $4$ modulo 8, so a sum of three squares is one of $0, 1, 2, 3, 4, 5, 6$ modulo 8, and never 7. This settles $a = 0$. Let $a \geq 1$ and suppose $n = x^2 + y^2 + z^2$. Then $4 \mid n$. A square is $0$ or $1$ modulo 4, so all three squares are $0$ modulo 4, and $x, y, z$ are even. Then $n/4 = (x/2)^2 + (y/2)^2 + (z/2)^2$ with $n/4 = 4^{a-1}(8b + 7)$, which contradicts the induction hypothesis.
:::

::: lean prop:sqs-three-squares-obstruction
:::

The converse is the **three-square theorem**. Legendre stated it in 1798 with an incomplete proof [@legendre1798], and Gauss gave a complete proof in 1801 with his theory of quadratic forms [@gauss1801]. We state it without proof.

::: proposition prop:sqs-three-squares (Legendre and Gauss)
A positive integer is a sum of three squares if and only if it does not have the form $4^a (8b + 7)$.
:::

@fig:sqs-four-squares shows how many squares each $n \leq 100$ needs.

::: figure fig:sqs-four-squares {fig=t1-sqs-four-squares width=0.95}
The least number of squares with sum $n$, for $1 \leq n \leq 100$. Ten numbers need one, 33 need two, 42 need three and 15 need four. The 15 that need four (orange) are exactly the $n = 4^a(8b + 7)$: $7, 15, 23, 28, 31, \dots, 95$.
:::

## Waring's problem

In 1770 Edward Waring stated, without proof, that every positive integer is a sum of 4 squares, of 9 cubes and of 19 fourth powers, and so on [@hardy2008]. For $k \geq 2$ let $g(k)$ be the least $s$ such that every positive integer is a sum of $s$ nonnegative $k$-th powers. The question whether $g(k)$ is finite for every $k$ is **Waring's problem**. Hilbert answered it in 1909: $g(k)$ is finite for each $k$ [@hilbert1909]. His proof shows that some $s$ exists but gives a poor bound.

The number 7 shows that $g(2) \geq 4$, so Lagrange's theorem gives $g(2) = 4$. Waring's other guesses are right too: $g(3) = 9$ and $g(4) = 19$. The value for cubes was settled by 1912, and the value for fourth powers only in 1986 [@hardy2008]. The number 23 shows $g(3) \geq 9$: the only cubes below it are 1 and 8, and $23 = 2 \cdot 8 + 7 \cdot 1$ uses at least nine of them. @fig:sqs-waring shows the count for $n < 250$.

::: figure fig:sqs-waring {fig=t1-sqs-waring width=0.95}
The least number of positive cubes with sum $n$, for $1 \leq n \leq 249$. Only 23 and $239 = 2 \cdot 64 + 4 \cdot 27 + 3 \cdot 1$ need nine (orange).
:::

In fact 23 and 239 are the only numbers that need nine cubes [@hardy2008]. So $g(3) = 9$ comes from two small exceptions, while large numbers need fewer cubes. The least $s$ that suffices for all large $n$ is called $G(k)$. Lagrange's theorem and @prop:sqs-three-squares-obstruction give $G(2) = 4$, since $4^a \cdot 7$ is large. For cubes, it is only known that $4 \leq G(3) \leq 7$.
