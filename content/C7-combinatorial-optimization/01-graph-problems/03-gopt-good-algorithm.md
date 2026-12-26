---
title: What a good algorithm is
---

## Polynomial against exponential

Suppose that a computer makes $10^9$ steps in a second. For 20 towns there are about $6 \cdot 10^{16}$ tours, and one step for each of them takes almost two years. An algorithm with $n^3$ steps does 20 towns in 8000 steps, and 1000 towns in one second. @fig:gopt-growth compares the tours with three polynomials.

::: figure fig:gopt-growth {fig=c7-gopt-growth width=0.85}
The number of the tours $(n-1)!/2$ for $n$ towns (solid line with dots) and the polynomials $n^2$ (dotted), $n^3$ (dashed) and $n^5$ (thin solid line), on a logarithmic scale. The tours pass $n^2$ at $n = 6$, $n^3$ at $n = 7$ and $n^5$ at $n = 10$.
:::

A larger power moves the crossing point to the right, and it changes nothing else. So D12 calls an algorithm fast if it runs in polynomial time in the size of the input (@def:npc-class-p). An algorithm with $n^{50}$ steps is polynomial and useless in practice, so the word is a coarse filter. But it does not depend on the computer.

## Steps with long numbers

There are two ways to count the steps of an algorithm with costs. You can count operations on bits. Or you can count arithmetic steps, where one addition of two numbers is one step, whatever their length is. The second count is closer to a program. When is it honest?

Start with the number 2 and square it, again and again.
$$
2, \quad 4, \quad 16, \quad 256, \quad 65536, \quad 4294967296, \quad \dots
$$
After $k$ steps the number is $2^{2^k}$, and it has $2^k + 1$ binary digits. After 8 steps it has 257 digits. After 40 steps it has more than $10^{12}$ digits, more than the memory of a usual computer holds. So a bound for the arithmetic steps is not enough. We also need a bound for the length of the numbers.

::: definition def:gopt-strongly-polynomial (Strongly polynomial algorithm) {lean="none: Mathlib has no model of arithmetic steps with a bound for the size of the numbers"}
Let the input of an algorithm have $N$ items, where each vertex, each edge, each element and each rational number is one item. An arithmetic step is an addition, a subtraction, a multiplication, a division or a comparison of two rational numbers. The algorithm is **strongly polynomial** if there are polynomials $p$ and $q$ such that

1. the number of the arithmetic steps and of all other steps is at most $p(N)$;
2. for each rational input of size $L$, each number in the run has a size of at most $q(L)$.
:::

The bound in the first condition is the same for a cost of 5 and a cost of five million. The other steps are the steps on addresses, lists and vertices, as in the word RAM of D12 (@def:amz-word-ram).

A strongly polynomial algorithm runs in polynomial time. To see this, note that $N \le L$. Each of the at most $p(L)$ steps works on numbers with at most $q(L)$ bits. The school methods, with a reduction of each result by Euclid's algorithm, take a polynomial number of steps on bits.

Rounding is *not* an arithmetic step here. With the function $\lfloor x \rfloor$ a program can take a long number apart into its bits, and a few steps on long numbers can then do the work of many steps. An algorithm that rounds can still be polynomial, but @def:gopt-strongly-polynomial does not cover it.

- The algorithms of Dijkstra, Kruskal and Floyd and Warshall (@thm:gra-floyd-warshall) are strongly polynomial. They add and compare. If no cycle has a negative cost, each number in a run is a sum of at most $2n$ costs, so it is short.
- Euclid's algorithm for the greatest common divisor is polynomial. It is not strongly polynomial: the input has 2 numbers, and the number of the steps grows with their length.

## Elimination keeps its numbers short

Elimination solves a system of $n$ linear equations with about $n^3$ arithmetic steps (@prop:elimination-count). Each pivot multiplies and subtracts. Do the numbers grow as in repeated squaring?

::: example ex:gopt-elimination (Three pivots)
Let
$$
A = \begin{pmatrix} 2 & 1 & 1 & 3 \\ 1 & 3 & 2 & 1 \\ 1 & 1 & 4 & 2 \\ 3 & 2 & 1 & 5 \end{pmatrix}.
$$
The first pivot is 2, and the rows below become
$$
\begin{pmatrix} 0 & \tfrac{5}{2} & \tfrac{3}{2} & -\tfrac12 \\[2pt] 0 & \tfrac12 & \tfrac72 & \tfrac12 \\[2pt] 0 & \tfrac12 & -\tfrac12 & \tfrac12 \end{pmatrix}, \qquad\text{then}\qquad \begin{pmatrix} 0 & 0 & \tfrac{16}{5} & \tfrac35 \\[2pt] 0 & 0 & -\tfrac45 & \tfrac35 \end{pmatrix}, \qquad\text{then}\qquad \begin{pmatrix} 0 & 0 & 0 & \tfrac34 \end{pmatrix}.
$$
The second stage could have denominators of $2 \cdot 2 \cdot 5 = 20$, and it has only 5. The denominators come from determinants. The determinants of the upper left squares of $A$ with 1, 2, 3 and 4 rows are 2, 5, 16 and 12. The pivots are the quotients $\frac{2}{1}$, $\frac{5}{2}$, $\frac{16}{5}$ and $\frac{12}{16} = \frac34$. The entry $-\frac45$ belongs to the same rule: the rows 1, 2, 4 and the columns 1, 2, 3 have the determinant $-4$.
:::

A *subdeterminant* of a matrix is the determinant of a square part of it: you choose $k$ rows and $k$ columns, in any order. For $k = 0$ it is 1. Subdeterminants of a matrix with short entries are short. If all entries are integers of absolute value at most $B$, with $B \ge 1$, then the formula of @thm:det-formula has $k!$ products of $k$ entries, so
$$
\lvert \det \rvert \le k!\, B^k \le (kB)^k ,
$$ {#eq:gopt-det-size}
and the size is at most $k \log_2(kB) + 3$ bits.

::: theorem thm:gopt-gauss (Elimination is strongly polynomial) {lean="none: Mathlib has no elimination with a bound for the size of the entries"}
Let $A$ be a rational $m \times n$ matrix and $r = \min(m, n)$. Elimination with row exchanges brings $A$ to echelon form with at most $2mnr + mn$ arithmetic steps. After each pivot, each entry of the matrix is a quotient of two subdeterminants of $A$. So elimination is strongly polynomial.
:::

::: proof
*Part 1: the steps.* The algorithm goes through the columns. In each column it compares the entries below the earlier pivot rows with 0, which takes at most $m$ comparisons, and $mn$ in all columns. If it finds a nonzero entry, it brings its row up and makes it the pivot. Then each of the fewer than $m$ rows below gets one division for the multiplier, and at most $n - 1$ multiplications and $n - 1$ subtractions. This is less than $2mn$ steps for one pivot. There are at most $r$ pivots.

*Part 2: the entries.* Look at the matrix after $k$ pivots. Let $i_1, \dots, i_k$ be the numbers that the pivot rows had in $A$, in the order of the pivots, and let $j_1 < \dots < j_k$ be the pivot columns. Let $p_1, \dots, p_k$ be the pivots. Take a row that is not a pivot row, with the number $i$ in $A$, and a column $j$. Let $x$ be the entry in this row and column now.

Consider the square part of the present matrix with the rows $i_1, \dots, i_k, i$ and the columns $j_1, \dots, j_k, j$, in this order. The algorithm changed the row $i_l$ only by adding multiples of the rows $i_1, \dots, i_{l-1}$, and the row $i$ only by adding multiples of $i_1, \dots, i_k$. So the operations stay inside these rows. They do not change the determinant of this part (@thm:det-elimination), and it is still the determinant of the same part of $A$. Below each pivot the entries are 0, so the part is upper triangular with the diagonal $p_1, \dots, p_k, x$. By @prop:triangular-det its determinant is $p_1 \cdots p_k\, x$. The same argument without the row $i$ and the column $j$ gives a part with the determinant $p_1 \cdots p_k \ne 0$. Hence
$$
x = \frac{\det A[i_1, \dots, i_k, i;\ j_1, \dots, j_k, j]}{\det A[i_1, \dots, i_k;\ j_1, \dots, j_k]} ,
$$ {#eq:gopt-entry}
where the brackets list the rows and the columns. The entries of a pivot row do not change after its pivot, so they have this form with a smaller $k$.

*Part 3: the size.* First let $A$ have integer entries of absolute value at most $B$, with $B \ge 1$. Numerator and denominator in @eq:gopt-entry have at most $r$ rows, so by @eq:gopt-det-size each has at most $r \log_2(rB) + 3$ bits. The quotient in lowest terms is not longer. A multiplier is a quotient of two entries of one column, which have the same denominator in @eq:gopt-entry. So it is a quotient of two subdeterminants as well. A product that the algorithm subtracts is the difference of an entry before and after the step, so its size has a bound of the same kind. Since $r$, $\log_2 B$ and $\log_2 r$ are at most the size $L$ of the input, all these bounds are polynomials in $L$.

For rational entries, let $D$ be the product of all denominators. It has at most $L$ bits, and $DA$ is an integer matrix whose entries have at most $2L$ bits. Elimination of $DA$ has the same multipliers, and its entries are $D$ times the entries for $A$. So the entries for $A$ have a polynomial size too.
:::

A program must also keep the numbers in lowest terms. Without this, numerator and denominator can grow as in repeated squaring, although the number that they represent is short. @fig:gopt-squaring shows both runs for a matrix with 8 rows. The program makes its entries, which are digits, with a small generator. In lowest terms the longest entry has 37 bits. Without reduction it has 27809 bits. In @exr:gopt-fractions you find the reason. The reduction of a fraction needs Euclid's algorithm. This is polynomial work on the bits, and the arithmetic steps do not count it. In @exr:gopt-bareiss you see an elimination with integers only, which needs no common divisors.

::: figure fig:gopt-squaring {fig=c7-gopt-squaring width=0.85}
The number of bits of the longest number after $k$ steps, on a logarithmic scale. Dashed with squares: repeated squaring of 2, with 257 bits after 8 steps. Dotted with triangles: elimination of an $8 \times 8$ matrix without reducing fractions, with 27809 bits after 7 pivots. Solid with dots: the same elimination in lowest terms, with at most 37 bits. For fractions, numerator and denominator count together.
:::

Elimination gives more than the echelon form. Apply it to the matrix $[A \mid b]$ to solve $Ax = b$, and set the unknowns without a pivot to 0. The other unknowns then come one after the other from the last row up. By Cramer's rule they are quotients of subdeterminants of $[A \mid b]$ with one common denominator $d$. The entries of one row have a common denominator $d'$ as well. So all partial sums of the products have the denominator $d d'$, and their numerators are short too. The rank, a solution, the determinant and the inverse of a rational matrix therefore all have strongly polynomial algorithms.

Is there a strongly polynomial algorithm for every problem with a polynomial one? For linear programs no strongly polynomial algorithm is known in a refereed paper. The notes of Chapter 2 give the state of December 2026.

::: check chk:gopt-good-algorithm
1. An algorithm finds the largest of $n$ numbers with $n - 1$ comparisons. Is it strongly polynomial?
2. A program reads a list $x_1, \dots, x_n$ and starts with $y = 2$. In round $i$ it gives $y$ the new value $y \cdot y + x_i$. Which condition of the definition fails?
3. In @ex:gopt-elimination, write the entry $\frac72$ of the first stage as a quotient of two subdeterminants of $A$.
:::
