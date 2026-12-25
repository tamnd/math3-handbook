---
title: Growth rates
---

A rational generating function gives the exact counts, but often you want to know how fast they grow. The answer is the root of the denominator nearest to 0, and for a transfer matrix it is the largest eigenvalue. This section states the theorem of Perron and Frobenius that makes this precise, and computes the growth rates of the counts of this chapter.

## The dominant root

Let $a_n$ have a rational generating function $P(x)/Q(x)$ with $Q(0) = 1$, and write $Q(x) = \prod_i (1 - \lambda_i x)^{e_i}$ with different numbers $\lambda_i$. By the partial fractions of D1 (@rem:gf-partial-fractions), $a_n$ is a sum of terms $p_i(n) \lambda_i^n$ for $n$ large, where $p_i$ is a polynomial of degree less than $e_i$. If one $\lambda_i$, say $\rho$, has a larger absolute value than all the others and $e_i = 1$, then its term wins:
$$ a_n = C \rho^n + O(r^n) \quad \text{for each } r \text{ with } \lvert \lambda_j \rvert < r < \rho \text{ for } j \ne i , $$ {#eq:tfm-dominant}
where $C$ is a constant, which is not 0 unless $P$ has the factor $1 - \rho x$. For the walks in a graph the $\lambda_i$ are the eigenvalues of $A$, by @prop:tfm-cramer-entries, since $x^m p_A(1/x) = \prod (1 - \lambda x)$ over the eigenvalues $\lambda$ with multiplicity. For a matrix with nonnegative entries, the theorem of Perron and Frobenius says when such a $\rho$ exists.

::: theorem thm:tfm-growth (Perron and Frobenius) {lean="none: Perron-Frobenius is not in Mathlib, and A2 is not importable from D2"}
Let $A$ be a square matrix with nonnegative entries, and suppose that some power $A^N$ has all its entries positive. Then $A$ has a positive eigenvalue $\rho$ of algebraic multiplicity 1, each other eigenvalue $\lambda$ has $\lvert \lambda \rvert < \rho$, and there are vectors $\mathbf{v}$ and $\mathbf{u}$ with positive entries such that $A \mathbf{v} = \rho \mathbf{v}$ and $\mathbf{u}^{\mathsf T} A = \rho \mathbf{u}^{\mathsf T}$. For all $i$ and $j$,
$$ (A^n)_{ij} = \frac{v_i u_j}{\mathbf{u}^{\mathsf T} \mathbf{v}} \, \rho^n + O(r^n) $$
for some $r < \rho$.
:::

We state the theorem without proof. For a stochastic matrix it is @thm:perron-positive, with $\rho = 1$ and $\mathbf{u}$ the vector of ones, and volume A2 proves it in general. The hypothesis says that the graph of $A$ is strongly connected, each state reaching each state, and that the lengths of its closed walks have no common factor greater than 1. When the hypothesis holds, the number of walks of length $n$ between any two states grows like $\rho^n$, and the limit of $(\log a_n)/n$ is $\log \rho$. In the study of constrained codes this limit is called the [entropy]{.idx} of the constraint, and with logarithms to the base 2 it is the number of bits that each letter can carry.

## The growth rates of this chapter

For the words with no two adjacent ones the matrix has the rows $(1, 1)$ and $(1, 0)$, its square is positive, and $\rho$ is the root of $\lambda^2 - \lambda - 1$, the [[golden-ratio|golden ratio]] $\varphi \approx 1.618$. So the constraint carries $\log_2 \varphi \approx 0.694$ bits per letter. The words with no three adjacent ones have the largest root of $\lambda^3 - \lambda^2 - \lambda - 1$, about 1.839, and the words with odd runs have $\varphi$ again, as their count $2F_n$ shows.

The words that avoid a pattern of length 4 have the denominator $x^4 + (1 - 2x) c_w(x)$, and the growth rate is the inverse of its smallest root. The patterns with more overlap are avoided by more words:

| pattern $w$ | $c_w(x)$ | growth rate | mean waiting time |
|---|---|---|---|
| 0011 | $1$ | 1.839 | 16 |
| 0110 | $1 + x^3$ | 1.867 | 18 |
| 0101 | $1 + x^2$ | 1.883 | 20 |
| 0000 | $1 + x + x^2 + x^3$ | 1.928 | 30 |

The domino tilings of the $3 \times n$ strip show why the theorem needs the closed walks to have no common factor. The graph of @fig:tfm-domino-states is strongly connected, but each closed walk has even length, since each step changes the number of rows in the state from even to odd or back. So no power of the matrix is positive. Its eigenvalues come in pairs $\pm \lambda$, the counts $t_n$ are 0 for odd $n$, and for even $n$ they grow like $(2 + \sqrt 3)^{n/2}$, about $1.932^n$. @fig:tfm-growth plots the logarithms of three of these counts.

::: figure fig:tfm-growth {fig=d2-tfm-growth width=0.85}
The numbers $\log_2 a_n$ against $n$ for the words with no two adjacent ones, the words with no three adjacent ones, and the domino tilings of the $3 \times n$ strip at even $n$, each coloured. The points lie close to lines whose slopes are $\log_2 \rho$, about 0.694, 0.879 and 0.950.
:::

For the square boards the logarithm of @eq:tfm-kasteleyn is a Riemann sum. Kasteleyn, and Temperley and Fisher, found that the number of tilings of the $n \times n$ board grows like $e^{G n^2/\pi}$, where $G = 1 - \tfrac{1}{9} + \tfrac{1}{25} - \tfrac{1}{49} + \dots \approx 0.916$ is Catalan's constant. So each square of a large board contributes a factor of about $e^{G/\pi} \approx 1.3385$ to the count. A transfer matrix of width $m$ gives a growth rate per column, and its $m$-th root tends to this number as $m$ grows.

::: check chk:tfm-growth
1. Find the growth rate of the number of words in 0, 1 and 2 with no two adjacent letters equal.
2. Is some power of the matrix of the words with odd runs positive? Explain the answer from the graph of the four states.
3. Use the table to decide which of 0011 and 0101 is avoided by more words of length 20.
:::
