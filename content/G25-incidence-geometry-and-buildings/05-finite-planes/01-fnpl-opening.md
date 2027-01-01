---
title: One hundred and eleven points
---

Suppose that a plane of order $10$ exists. By @thm:rpp-counts it has $10^2 + 10 + 1 = 111$ points and $111$ lines. Each line has $11$ points, and each point is on $11$ lines. Its incidence matrix has $111$ rows and $111$ columns, so it has $12321$ entries. Exactly $111 \cdot 11 = 1221$ of them are $1$, and any two different rows have a $1$ in exactly one common column.

Can you fill such a table? For a prime power $q$ the plane $\mathbf{P}^2(\mathbb{F}_q)$ gives a plane of order $q$. The first orders that are not prime powers are $6$, $10$ and $12$. The table shows the state of the small orders on 2026-12-31. Each fact in its last row is proved or reported later in this chapter.

| Order $n$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ | $10$ | $11$ | $12$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Points $n^2 + n + 1$ | $7$ | $13$ | $21$ | $31$ | $43$ | $57$ | $73$ | $91$ | $111$ | $133$ | $157$ |
| Prime power | yes | yes | yes | yes | no | yes | yes | yes | no | yes | no |
| A plane exists | yes | yes | yes | yes | no | yes | yes | yes | no | yes | open |

For order $6$ one page of algebra is enough, and @sec:fnpl-bruck-ryser gives this page. The idea is to compare two quadratic forms over the rational numbers. A plane of order $6$ would make $6$ a sum of two squares of rational numbers, and this is false. The same page says nothing about order $10$, since $10 = 3^2 + 1^2$.

For order $10$ no short argument is known. The answer is a long computer search, which ended in 1989 and found no plane [@lam1989]. In 2020 and 2021 new searches gave certificates that another program can check step by step [@bright2020; @bright2020b; @bright2020c; @bright2021]. @sec:fnpl-ten tells what these searches did, which parts are theorems, and what you must trust.

::: example ex:fnpl-seven (The matrix of the plane of order 2)
Take the numbers $0, 1, \dots, 6$ as points, and for each $i$ let the line $L_i$ be $\{i, i + 1, i + 3\}$, with the numbers taken modulo $7$. So $L_0 = \{0, 1, 3\}$ and $L_4 = \{4, 5, 0\}$. With the rows $L_0, \dots, L_6$ and the columns $0, \dots, 6$ the incidence matrix is
$$ A = \begin{pmatrix} 1 & 1 & 0 & 1 & 0 & 0 & 0 \\ 0 & 1 & 1 & 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 1 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 & 1 & 0 & 1 \\ 1 & 0 & 0 & 0 & 1 & 1 & 0 \\ 0 & 1 & 0 & 0 & 0 & 1 & 1 \\ 1 & 0 & 1 & 0 & 0 & 0 & 1 \end{pmatrix} . $$
Take two rows, for example $L_0$ and $L_2$. They have a $1$ together only in column $3$. You can check all $21$ pairs of rows in this way, and also all pairs of columns. So the $7$ points and $7$ lines are a plane of order $2$, the Fano plane of @prop:rpp-fano. @sec:fnpl-singer explains why the differences of $0$, $1$ and $3$ make this work.
:::

The chapter studies the matrix of a plane with algebra in three ways. @sec:fnpl-matrix and @sec:fnpl-bruck-ryser use its eigenvalues and its quadratic form over the rationals. @sec:fnpl-singer uses the ring of polynomials modulo $x^v - 1$ for planes with a cyclic group. @sec:fnpl-code uses the row space over a field with $p$ elements, and this code is the tool of the search for order $10$. Between them, @sec:fnpl-ovals and @sec:fnpl-segre study ovals, the sets of $n + 1$ points of a plane of order $n$ with no three on a line. @sec:fnpl-small builds the planes of orders $2$, $3$ and $4$ and shows that each of them is unique.

::: check chk:fnpl-opening
1. How many entries $1$ has the incidence matrix of a plane of order $12$?
2. Two different rows of the incidence matrix of a plane of order $n$ are given. In how many columns do both have a $1$? In how many columns does exactly one of them have a $1$?
3. In @ex:fnpl-seven, which line joins the points $2$ and $6$? Which point is on both $L_1$ and $L_5$?
:::
