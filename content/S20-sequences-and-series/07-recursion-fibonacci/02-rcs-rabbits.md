---
title: "Fibonacci's rabbits"
---

Leonardo of Pisa, also called Fibonacci, wrote his book of calculation, the Liber Abaci, in 1202. It brought the numerals 0 to 9 and their methods of calculation to the readers of Europe [@oconnor1998fi]. Among its many problems is one about rabbits. It starts with the words "A certain man had one pair of rabbits together in a certain enclosed place" [@sigler2002, pages 404 and 405]. The question is the one of our opening: how many pairs are there after one year?

## Count the pairs

We count as in @fig:rcs-opening. In month 1 there is one young pair. Let $A_n$ be the number of adult pairs and $Y_n$ the number of young pairs in month $n$, and let $T_n = A_n + Y_n$ be the number of all pairs. Two facts give the step from one month to the next.

1. Each adult pair has one young pair, so $Y_{n+1} = A_n$.
2. Each pair of month $n$ is adult in month $n + 1$, so $A_{n+1} = A_n + Y_n = T_n$.

| month $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| adult pairs $A_n$ | 0 | 1 | 1 | 2 | 3 | 5 | 8 | 13 |
| young pairs $Y_n$ | 1 | 0 | 1 | 1 | 2 | 3 | 5 | 8 |
| all pairs $T_n$ | 1 | 1 | 2 | 3 | 5 | 8 | 13 | 21 |

Now look two months ahead. By the two facts,
$$ T_{n+2} = A_{n+2} + Y_{n+2} = T_{n+1} + A_{n+1} = T_{n+1} + T_n. $$
In words: the pairs of month $n + 2$ are the pairs of month $n + 1$, which all stay, and the newborn pairs, one for each pair of month $n$. So each number in the last row is the sum of the two numbers before it.

## The Fibonacci numbers

::: definition def:rcs-fibonacci (Fibonacci sequence)
The **Fibonacci sequence** $(F_n)$ is given by the recursive rule
$$ F_1 = 1, \qquad F_2 = 1, \qquad F_{n+2} = F_{n+1} + F_n \quad \text{for } n \ge 1. $$
Its terms are the Fibonacci numbers.
:::

Each Fibonacci number is the sum of the two before it. The first twenty are

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| $F_n$ | 1 | 1 | 2 | 3 | 5 | 8 | 13 | 21 | 34 | 55 |
| $n$ | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
| $F_n$ | 89 | 144 | 233 | 377 | 610 | 987 | 1597 | 2584 | 4181 | 6765 |

The rabbits give $T_n = F_n$, so in month 12 there are 144 pairs. Leonardo counted in another way. His first pair could have young at once, so his counts run 2, 3, 5, 8, and so on. After twelve months he has 377 pairs, which is $F_{14}$. He wrote his numbers in the margin of the page and explained that "we added the first number to the second" [@sigler2002, pages 404 and 405]. @fig:rcs-margin shows his list.

::: figure fig:rcs-margin {fig=s20-rcs-margin width=0.85}
Leonardo's count of the pairs at the start and at the end of each of the twelve months. Each number is the sum of the two numbers before it. An arc runs from a number, over its neighbour, to the sum of the two: $2 + 3 = 5$, $3 + 5 = 8$, and so on up to $144 + 233 = 377$.
:::

The rule looks two steps back, so it needs two first terms. With two first terms, it fixes the whole sequence.

::: proposition prop:rcs-two-start (Two starts and the Fibonacci rule)
Let $(a_n)$ and $(b_n)$ both follow the rule $x_{n+2} = x_{n+1} + x_n$ for every $n \ge 1$. If $a_1 = b_1$ and $a_2 = b_2$, then $a_n = b_n$ for every $n \ge 1$.
:::

::: proof
Look at the pairs of neighbour terms $(a_n, a_{n+1})$. The rule computes the next pair $(a_{n+1}, a_{n+2}) = (a_{n+1}, a_{n+1} + a_n)$ from the pair before, and it does the same for the pairs $(b_n, b_{n+1})$. The first pairs are equal. So by @prop:rcs-same-start, applied to the sequences of pairs, $(a_n, a_{n+1}) = (b_n, b_{n+1})$ for every $n$. In particular $a_n = b_n$.
:::

::: pitfall pit:rcs-one-start (One start is not enough)
The rule $x_{n+2} = x_{n+1} + x_n$ with only $x_1 = 1$ does not fix the sequence. With $x_2 = 1$ we get the Fibonacci numbers, but with $x_2 = 3$ we get 1, 3, 4, 7, 11, 18, 29, and so on. These are the Lucas numbers $L_n$. A rule that looks $k$ steps back needs $k$ first terms.
:::

The rule also runs backwards. From $F_2 = F_1 + F_0$ we get $F_0 = F_2 - F_1 = 0$, and from $F_1 = F_0 + F_{-1}$ we get $F_{-1} = 1$. It is often useful to start the sequence at $F_0 = 0$.

::: check chk:rcs-rabbits
1. Use the table to compute $F_{21}$ and $F_{22}$.
2. A sequence has $a_1 = 2$, $a_2 = 5$ and $a_{n+2} = a_{n+1} + a_n$. Write its first six terms.
3. How many young pairs of rabbits are there in month 10?
4. Use the rule backwards to compute $F_{-2}$ and $F_{-3}$.
:::
