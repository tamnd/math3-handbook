---
title: Equality and projective planes
---

For blocks of size 2 by 2 the count of pairs can be done without loss. The result is a bound that is met infinitely often, and the matrices that meet it are geometries.

Let $q \ge 0$ be a whole number. A [projective plane]{.idx} of order $q$ consists of $q^2 + q + 1$ points and $q^2 + q + 1$ lines. Each line is a set of $q + 1$ points, and every two different points are on exactly one line. The [[incidence-matrix|incidence matrix]] has a row for each point and a column for each line, with a one where the point is on the line. The Fano plane has the order 2. The orders 0 and 1 are trivial forms, which most books leave out: one point on one line, and a triangle with its three sides. For a prime $p$ the plane over $\mathbb{F}_p$ from @sec:tur-bipartite has the order $p$.

::: theorem thm:zara-reiman (Reiman)
For every $n \ge 1$
$$ z(n, n; 2, 2) \le \frac{n}{2} \left( 1 + \sqrt{4n - 3} \right) . $$ {#eq:zara-reiman}
A matrix with $n$ rows and $n$ columns and without a rectangle has this number of ones if and only if it is the incidence matrix of a projective plane.
:::

::: proof
*The bound.* Let the matrix have no rectangle, and let $c_1, \dots, c_n$ be the numbers of ones in its columns, with the sum $e$. Each pair of rows occurs in at most one column, so $\sum_j \binom{c_j}{2} \le \binom{n}{2}$, that is,
$$ \sum_{j=1}^{n} c_j^2 - e \le n(n - 1) . $$
By the Cauchy-Schwarz inequality $\sum_j c_j^2 \ge e^2/n$. So $e^2 - ne - n^2 (n - 1) \le 0$. Hence $e$ is at most the larger root of the polynomial $x^2 - nx - n^2(n - 1)$, which is
$$ \frac{1}{2} \left( n + \sqrt{n^2 + 4 n^2 (n - 1)} \right) = \frac{n}{2} \left( 1 + \sqrt{4n - 3} \right) . $$

*Equality gives a plane.* Suppose that $e$ is equal to this root. Then both inequalities above are equalities. Equality in the Cauchy-Schwarz inequality says that all $c_j$ are equal, so $c_j = e/n = \frac{1}{2}(1 + \sqrt{4n - 3})$. Call this whole number $q + 1$. It is at least 1, so $q \ge 0$. From $(2q + 1)^2 = 4n - 3$ we get $n = q^2 + q + 1$. Equality in the first inequality says that each pair of rows occurs in exactly one column. So the rows and the columns are the points and the lines of a projective plane of order $q$.

*A plane gives equality.* Let the matrix be the incidence matrix of a plane of order $q$, with $n = q^2 + q + 1$. If there were a rectangle, then two points would be on two lines. The number of ones is $n(q + 1)$. Since $\sqrt{4n - 3} = 2q + 1$, this is the right side of @eq:zara-reiman.
:::

The definition of a plane speaks of points and pairs of points. The dual statements follow: each point is on $q + 1$ lines, and two different lines meet in exactly one point (@exr:zara-order-three).

::: example ex:zara-reiman-values (The bound for small n)
For $n = 1, \dots, 7$ the right side of @eq:zara-reiman, rounded down, is $1, 3, 6, 9, 12, 16, 21$. These are the true values of @ex:zara-small. The first difference comes for $n = 8$: the bound is $4(1 + \sqrt{29}) \approx 25.54$, so 25, and the search of @sec:zara-computing finds $z(8, 8; 2, 2) = 24$. @fig:zara-reiman shows the values up to $n = 21$. The bound is met exactly for $n = 1, 3, 7, 13, 21$, which belong to the orders 0, 1, 2, 3, 4.
:::

::: figure fig:zara-reiman {fig=d7-zara-reiman width=1}
The values of $z(n, n; 2, 2)$ for $1 \le n \le 21$ as dots, and the bound $\frac{n}{2}(1 + \sqrt{4n - 3})$ as a curve. The rings mark $n = 1, 3, 7, 13, 21$, where the value is on the curve. The values are 1, 3, 6, 9, 12, 16, 21, 24, 29, 34, 39, 45, 52, 56, 61, 67, 74, 81, 88, 96, 105 [@oeisa072567].
:::

For which $q$ is there a plane? If $q$ is a power of a prime, then the points and lines of the projective plane over the field with $q$ elements give one. We need this only for a prime $q = p$. No plane of another order $q \ge 2$ is known, and it is open whether one exists. By a theorem of Bruck and Ryser there is no plane of order 6 [@bruck1949]. So the bound for $n = 43$, which is $43 \cdot 7 = 301$, is not met.

## Graphs with no 4-cycle

By @prop:zara-graphs the theorem gives $\operatorname{ex}(n, C_4) \le \frac{n}{4} (1 + \sqrt{4n - 3})$. For $n = q^2 + q + 1$ the right side is $\frac{1}{2} (q + 1)(q^2 + q + 1)$. For a prime $q$ the polarity graph has $\frac{1}{2} q (q + 1)^2$ edges (@thm:tur-polarity). The difference is only $\frac{1}{2}(q + 1)$, which is one half for each vertex with a loop that we had to remove. Z. Füredi proved that the polarity graph is best: for each prime power $q > 13$
$$ \operatorname{ex}(q^2 + q + 1, C_4) = \frac{1}{2} q (q + 1)^2 $$
[@furedi1996a]. We state this without proof. For other $n$ the exact value is known only in few cases.

::: check chk:zara-reiman
1. Compute the bound of @thm:zara-reiman for $n = 31$. Is it met?
2. Which two inequalities are equalities for a projective plane, and what do they say?
3. Compare $\frac{1}{2} q (q+1)^2$ for $q = 2$ with $\operatorname{ex}(7, C_4)$.
:::
