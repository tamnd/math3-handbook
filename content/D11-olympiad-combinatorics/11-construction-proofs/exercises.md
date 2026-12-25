---
title: Exercises
---

::: exercise exr:cons-kings-seven {level=1}
Find the largest number of kings on a $7 \times 7$ board such that no two attack each other. Give a placement, and cut the board into pieces that each hold at most one king.
:::

::: exercise exr:cons-rooks-small {level=1}
(a) Find a peaceful placement of 6 rooks on a $6 \times 6$ board with no empty $3 \times 3$ square. (b) Show that no peaceful placement of 5 rooks leaves an empty $3 \times 3$ square. Check that both parts agree with @prop:cons-rooks.
:::

::: exercise exr:cons-gray-four {level=1}
Write down the code $G_4$ of @def:cons-gray. For each step from place $t$ to place $t + 1$, find which bit changes, counting the places of the bits from 0 on the right. Compare the answer with the number of zeros at the right end of the binary form of $t + 1$.
:::

::: exercise exr:cons-de-bruijn-small {level=1}
Check that $0011$ is a de Bruijn sequence of order 2 and that $0000100110101111$ is a de Bruijn sequence of order 4. For the second, list the 16 windows in order.
:::

::: exercise exr:cons-egyptian-run {level=1}
Run the greedy rule of @prop:cons-egyptian on $\frac{3}{7}$, $\frac{5}{6}$ and $\frac{2}{9}$. Check each answer by adding the unit fractions.
:::

::: exercise exr:cons-coins-seven {level=1}
The coins have the values 1, 7 and 10. Find the smallest amount for which the greedy rule does not use the fewest coins, and show that the rule is best for all smaller amounts.
:::

::: exercise exr:cons-gray-formula {level=2}
Prove that the word in place $t$ of $G_d$, counting from 0, is the binary form of $t \oplus \lfloor t/2 \rfloor$. Here $\oplus$ combines two numbers bit by bit, with $0 \oplus 0 = 1 \oplus 1 = 0$ and $0 \oplus 1 = 1 \oplus 0 = 1$. (Use induction on $d$, and the reflection in the second half of $G_{d+1}$.)
:::

::: exercise exr:cons-de-bruijn-letters {level=2}
Let $q \ge 2$ and $k \ge 1$. Show that there is a cyclic sequence of length $q^k$ with letters from $\{0, 1, \dots, q - 1\}$ in which each word of length $k$ appears exactly once as a window. Write down one for $q = 3$ and $k = 2$.
:::

::: exercise exr:cons-de-bruijn-three {level=2}
Show that exactly two de Bruijn sequences of order 3 start with $000$. (Find the fourth and the last letter first.)
:::

::: exercise exr:cons-egyptian-split {level=2}
(a) Check that $\frac{1}{n} = \frac{1}{n + 1} + \frac{1}{n(n + 1)}$ for $n \ge 1$. (b) Show that for each $k \ge 3$, the number 1 is a sum of $k$ unit fractions with different denominators. (c) Why is this false for $k = 2$?
:::

::: exercise exr:cons-boxes-finite {level=2}
In the game of @prop:cons-boxes, start from any state. Show that every sequence of moves is finite. (Use @def:mono-lex and @thm:mono-lex-wellfounded.)
:::

::: exercise exr:cons-knights {level=2}
Find the largest number of knights on an $8 \times 8$ board such that no two attack each other. (For the bound, cut the board into eight pieces of $2 \times 4$ cells, and pair the cells of each piece.)
:::

::: exercise exr:cons-stones-small {level=2}
Play the game of @prop:cons-stones on the sites $(x, y)$ with $1 \le x, y \le 4m$, for an integer $m \ge 1$. Find the greatest number of red stones that Amy can be sure to place.
:::

::: exercise exr:cons-japanese-four {level=2}
(a) Draw the example of @prop:cons-japanese for $n = 4$. List its 8 ninja paths and count the red circles on each. (b) For any Japanese triangle with 4 rows, use @lem:cons-ninja-sum to find lower bounds for $S_2$, $S_3$ and $S_4$, and deduce that some path has 3 red circles.
:::

::: exercise exr:cons-coins-best {level=2}
The coins have the values 1, 2, 5 and 10. Prove that the greedy rule uses the fewest coins for each amount. (Take a payment with the fewest coins. Show that it has at most one coin of 1, at most two of 2, not both two coins of 2 and a coin of 1, and at most one of 5.)
:::

::: exercise exr:cons-egyptian-code {level=2 compute=true}
Use the function `Egyptian` of examples/D11/debruijn. For each fraction $p/q$ in lowest terms with $1 \le p < q \le 50$, find the number of terms of the greedy expansion. What is the largest number of terms, which fractions reach it, and which of them has the largest last denominator?
:::

::: exercise exr:cons-fleas {level=3}
This is Problem 3 of the olympiad held in Taejon [@imo2000]:

$k$ is a positive real. $N$ is an integer greater than 1. $N$ points are placed on a line, not all coincident. A move is carried out as follows. Pick any two points $A$ and $B$ which are not coincident. Suppose that $A$ lies to the right of $B$. Replace $B$ by another point $B'$ to the right of $A$ such that $AB' = kBA$. For what values of $k$ can we move the points arbitrarily far to the right by repeated moves?
:::

::: exercise exr:cons-caro-wei {level=3}
Let $G$ be a graph, and let $d(v)$ be the degree of the vertex $v$. Show that $G$ has an independent set with at least $\sum_v \frac{1}{d(v) + 1}$ vertices. Show that this bound gives the bound of @ex:cons-independent, and find a graph where it is larger.
:::

::: exercise exr:cons-line-graph {level=3}
A cycle in $D_{k+1}$ that follows the arrows and visits each vertex once is a Hamiltonian cycle of $D_{k+1}$. Show that the de Bruijn sequences of order $k$ that start with $k$ zeros match the Hamiltonian cycles of $D_{k+1}$ one to one, where a cycle has no first vertex. How many Hamiltonian cycles does $D_4$ have?
:::

::: exercise exr:cons-prefer-one {level=3}
Let $k \ge 2$. Write down $k$ zeros. Then add letters one at a time: add 1 if the last $k$ letters are then a word that has not appeared before, else add 0 if that gives a new word, and else stop. Prove that every word of length $k$ appears exactly once, so that the line has length $2^k + k - 1$. M. H. Martin gave this rule in 1934 [@martin1934].
:::

::: exercise exr:cons-de-bruijn-count {level=4 source=debruijn1946}
Show that the number of de Bruijn sequences of order $k$ that start with $k$ zeros is $2^{2^{k-1} - k}$. Check the formula for $k = 2, 3, 4$ with the program examples/D11/debruijn.
:::

::: exercise exr:cons-cape-town {level=4 source=imo2014}
This is Problem 5 of the olympiad held in Cape Town [@imo2014]:

<!-- mhb:allow W003 the problem statement is quoted from the IMO -->
For each positive integer $n$, the Bank of Cape Town issues coins of denomination $\frac{1}{n}$. Given a finite collection of such coins (of not necessarily different denominations) with total value at most $99 + \frac{1}{2}$, prove that it is possible to split this collection into 100 or fewer groups, such that each group has total value at most 1.
:::

## Talk about it

- Several proofs in this chapter are algorithms. Discuss with a friend which of them you could run on a computer, which would take too long, and why a slow algorithm still proves that the object exists.
- Teach the de Bruijn sequence of order 3 to a friend with eight cards on a table, each showing 0 or 1. Ask your friend to read the eight windows round the circle, and then to build a sequence of order 4 from the graph $D_4$.
- A small project: write a program that plays the stone game of @prop:cons-stones, with Ben's strategy against an Amy who chooses at random, and check that she never places more than 100 stones.
