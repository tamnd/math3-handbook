---
title: The questions of this book
---

This chapter counted tableaux and used little more than diagrams and paths. The other eleven chapters put tableaux to work. They answer five questions, and each question can be asked now, before any of the tools exist. This section proves nothing.

**Products of polynomials.** Give each entry $i$ of a tableau the variable $x_i$, and multiply. The sum of these monomials over all semistandard tableaux of shape $\lambda$ is the Schur function of $\lambda$. By @thm:ptab-bender-knuth it does not change if the variables change places. For the shape $(2, 1)$ and the variables $x_1, x_2$ the two tableaux with the rows $1\,1$, $2$ and $1\,2$, $2$ give $x_1^2 x_2 + x_1 x_2^2$. Chapters 2 and 3 build the ring of all symmetric functions and an inner product on it. Chapter 4 finds the Schur functions in it, as sums over tableaux and as determinants. Chapter 5 cuts them into finer pieces with the help of descents.

**Words.** Write the numbers 1 to 9 in some order. How long is the longest increasing subsequence, and how is its length spread over all orders? By @cor:ptab-sum-squares there are as many orders of $1, \dots, n$ as pairs of standard tableaux of one shape with $n$ cells. Chapter 6 builds the bijection of Robinson, Schensted and Knuth. It reads the length of the subsequence from the first row of the shape. Chapter 7 multiplies tableaux by sliding their cells, as in a puzzle with one free place.

**Characters.** A8 found that $f^\lambda$ is the degree of an irreducible character of $S_n$. What are the other values of the character? Chapter 8 turns the characters of all symmetric groups into symmetric functions, and the irreducible ones become Schur functions. Chapter 9 computes a value by taking border strips away from the diagram. Chapter 10 moves to the groups $\mathrm{GL}_m(\mathbb{C})$. There the Schur function of $\lambda$ in $m$ variables is the character of an irreducible representation, if $\lambda$ has at most $m$ parts.

**Groups of prime power order.** Let $p$ be a prime. The group $\mathbb{Z}/p^2 \times \mathbb{Z}/p$ has $p + 1$ subgroups of order $p$. In general, how many subgroups of a given type does a finite abelian $p$-group have? The type is a partition, and the number is a polynomial in $p$. Chapter 11 finds these polynomials with a family of symmetric functions that has a parameter $t$.

**One rule for all of them.** Multiply two Schur functions and write the product as a sum of Schur functions. Its coefficients also count constituents when characters are induced from $S_k \times S_l$ to $S_{k+l}$, and when representations of $\mathrm{GL}_m(\mathbb{C})$ are tensored. They are the coefficients of the top degree $n(\lambda) - n(\mu) - n(\nu)$ in the polynomials that count subgroups, where $n(\lambda) = \sum_i (i - 1) \lambda_i$. Chapter 12 proves that they are numbers of certain skew tableaux. This is the rule of Littlewood and Richardson.

The chain of ballots from @sec:ptab-opening returns there too. The skew tableaux of the rule are those whose entries, read in the right order, form a ballot sequence.

::: check chk:ptab-map
1. Write the sum of the monomials for the shape $(1, 1)$ and the variables $x_1, x_2, x_3$. Is it symmetric?
2. List the orders of $1, 2, 3$ whose longest increasing subsequence has the length 2, and compare with $(f^{(2, 1)})^2$.
3. For $p = 2$, list the subgroups of order 2 of $\mathbb{Z}/4 \times \mathbb{Z}/2$.
:::
