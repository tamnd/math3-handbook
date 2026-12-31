---
title: Eight tournaments
---

Three players meet each other once, and each game has a winner. A list of the three winners is a tournament on the players $1, 2, 3$. There are three games, each with two possible winners, so there are $2^3 = 8$ tournaments. Give player $i$ the letter $x_i$. To each tournament we give the product of the letters of the three winners. If player $1$ beats both others and player $2$ beats player $3$, the product is $x_1 \cdot x_1 \cdot x_2 = x_1^2 x_2$.

The sum over the eight tournaments is easy to find. The game between $i$ and $j$ contributes $x_i$ or $x_j$, and the three games are independent. So the sum is the product

$$ \begin{aligned} (x_1 + x_2)(x_1 + x_3)(x_2 + x_3) &= x_1^2 x_2 + x_1^2 x_3 + x_1 x_2^2 + x_2^2 x_3 \\ &\quad + x_1 x_3^2 + x_2 x_3^2 + 2 x_1 x_2 x_3 . \end{aligned} $$ {#eq:schf-opening-sum}

Six of the tournaments have a player who wins twice, and they give the six terms with a square. The other two are the cycles: $1$ beats $2$, $2$ beats $3$ and $3$ beats $1$, or the reverse. Each cycle gives $x_1 x_2 x_3$.

Now count something else. A semistandard tableau of shape $(2, 1)$ has a first row $a \le b$ and a second row $c$ with $a < c$ (@def:ptab-skew-tableau). Take the entries from $1, 2, 3$. If $a = 1$, then $b$ is $1$, $2$ or $3$, and $c$ is $2$ or $3$: six tableaux. If $a = 2$, then $c = 3$ and $b$ is $2$ or $3$: two tableaux. So there are eight tableaux again. To a tableau we give the product of $x_i$ over its entries $i$. The eight products are

$$ x_1^2 x_2, \; x_1^2 x_3, \; x_1 x_2^2, \; x_1 x_2 x_3, \; x_1 x_2 x_3, \; x_1 x_3^2, \; x_2^2 x_3, \; x_2 x_3^2 , $$

for the rows $11 \mid 2$, $11 \mid 3$, $12 \mid 2$, $12 \mid 3$ and $13 \mid 2$, $13 \mid 3$, $22 \mid 3$, $23 \mid 3$. Their sum is the polynomial @eq:schf-opening-sum. @fig:schf-tournaments puts each tournament beside a tableau with the same product.

Is this a coincidence? Take $n$ players. A tournament is again a choice of a winner for each of the $\binom{n}{2}$ games, so there are $2^{n(n-1)/2}$ tournaments. The sum of their products is

$$ \prod_{1 \le i < j \le n} (x_i + x_j) . $$ {#eq:schf-opening-product}

The tableaux that match are those of the staircase shape $(n - 1, n - 2, \dots, 1)$ with entries at most $n$. For $n = 3$ this is the shape $(2, 1)$. @sec:schf-bialternant proves that the sum over these tableaux is the product @eq:schf-opening-product for every $n$. At $x_1 = \dots = x_n = 1$ it gives $2^{n(n-1)/2}$ tableaux. The proof does not match tournaments with tableaux one by one. It writes both sides as a quotient of two determinants.

The product @eq:schf-opening-product is a cousin of a product that you know from D2. There Gessel's proof of @thm:invol-vandermonde-tournaments writes $\prod_{i < j} (x_j - x_i)$ as a signed sum over tournaments. In this chapter that product is the denominator. With $x_i^2$ in place of $x_i$ it becomes the numerator, and the quotient is @eq:schf-opening-product.

## The plan of the chapter

The sum over the tableaux of a shape $\lambda$ is the Schur function $s_\lambda$. This chapter gives three formulas for it and proves that they agree.

- @sec:schf-tableaux defines $s_\lambda$ and the skew functions $s_{\lambda/\mu}$ as sums over tableaux.
- @sec:schf-alternants and @sec:schf-bialternant prove that $s_\lambda(x_1, \dots, x_n)$ is a quotient of two alternating determinants.
- @sec:schf-cauchy proves that the $s_\lambda$ are the orthonormal basis that Chapter 3 asked for.
- @sec:schf-pieri gives the rules of Pieri for $s_\mu h_k$ and $s_\mu e_k$, and the adjoint of the product with $s_\mu$.
- @sec:schf-jacobi-trudi writes $s_{\lambda/\mu}$ as a determinant in the $h_k$, with nonintersecting paths.
- @sec:schf-hook-content and @sec:schf-plane-partitions put $x_i = q^{i-1}$. Then the tableaux give products of hooks and contents, and plane partitions in a box.

The package `examples/D6/schur` computes $s_\lambda(x_1, \dots, x_n)$ in each of the three ways, and its tests compare them.

::: check chk:schf-opening
1. List the eight tournaments on three players with their products, and pair each with a tableau of @fig:schf-tournaments.
2. How many tournaments on four players are there? Which tableaux should match them?
3. Which coefficient does $x_1^2 x_2^2 x_3 x_4$ have in $\prod_{i < j \le 4} (x_i + x_j)$? Count the tournaments.
:::
