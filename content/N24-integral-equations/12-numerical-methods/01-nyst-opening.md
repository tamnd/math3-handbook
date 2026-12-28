---
title: Sixteen numbers and a table
---

Take the equation
$$ u(x) - \frac12 \int_0^1 e^{xy} \, u(y) \, dy = g(x) , \qquad g(x) = e^x - \frac{e^{x+1} - 1}{2 (x + 1)} , \qquad 0 \le x \le 1 . $$ {#eq:nyst-opening}
The right side is made so that $u(x) = e^x$ is the solution, because $\int_0^1 e^{xy} e^y \, dy = \frac{e^{x+1} - 1}{x + 1}$. So we can measure the error of a program. The program knows only the kernel and $g$.

## Four unknowns

The rule of Gauss with four nodes on $[0, 1]$ has the nodes and weights

| $j$ | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| $x_j$ | .0694318 | .3300095 | .6699905 | .9305682 |
| $w_j$ | .1739274 | .3260726 | .3260726 | .1739274 |

It replaces an integral by a sum, $\int_0^1 f \, dy \approx \sum_j w_j f(x_j)$. We put this into @eq:nyst-opening and look at the equation only for $x = x_1, \dots, x_4$. This gives four linear equations for the four numbers $z_j \approx u(x_j)$:
$$ z_i - \frac12 \sum_{j=1}^4 w_j e^{x_i x_j} z_j = g(x_i) , \qquad i = 1, \dots, 4 . $$ {#eq:nyst-opening-system}
The matrix has sixteen entries:
$$ \begin{pmatrix} .912616 & -.166815 & -.170800 & -.092768 \\ -.088979 & .818205 & -.203380 & -.118225 \\ -.091105 & -.203380 & .744593 & -.162222 \\ -.092768 & -.221643 & -.304127 & .793263 \end{pmatrix} . $$

::: example ex:nyst-opening (The solution of the four equations)
Elimination gives the numbers $z_j$ of the second row.

| $x_j$ | .0694318 | .3300095 | .6699905 | .9305682 |
| --- | --- | --- | --- | --- |
| $z_j$ | 1.0718989 | 1.3909812 | 1.9542187 | 2.5359493 |
| $e^{x_j}$ | 1.0718990 | 1.3909813 | 1.9542188 | 2.5359496 |

The largest difference is $2.7 \cdot 10^{-7}$. We used sixteen numbers of the kernel and four numbers of $g$.
:::

What is the solution at a point that is not a node? We do not need a curve through the four points. The equation itself gives a formula: we put the four numbers into the sum and solve for $u(x)$,
$$ u_4(x) = g(x) + \frac12 \sum_{j=1}^4 w_j e^{x x_j} z_j , \qquad 0 \le x \le 1 . $$ {#eq:nyst-opening-between}
At the nodes this is $z_i$, by @eq:nyst-opening-system. Between the nodes it is as exact as at the nodes. The largest error on 201 equally spaced points of $[0, 1]$ is $3.4 \cdot 10^{-7}$.

## The table

The same program works for each rule. The next table has the largest error at the 201 points.

| steps | trapezoid rule | Simpson's rule | nodes | rule of Gauss |
| --- | --- | --- | --- | --- |
| 2 | $3.6 \cdot 10^{-1}$ | $1.6 \cdot 10^{-2}$ | 1 | $4.7 \cdot 10^{-1}$ |
| 4 | $8.1 \cdot 10^{-2}$ | $1.1 \cdot 10^{-3}$ | 2 | $1.1 \cdot 10^{-2}$ |
| 8 | $2.0 \cdot 10^{-2}$ | $6.9 \cdot 10^{-5}$ | 3 | $8.1 \cdot 10^{-5}$ |
| 16 | $5.0 \cdot 10^{-3}$ | $4.4 \cdot 10^{-6}$ | 4 | $3.4 \cdot 10^{-7}$ |
| 32 | $1.2 \cdot 10^{-3}$ | $2.7 \cdot 10^{-7}$ | 5 | $8.8 \cdot 10^{-10}$ |
| 64 | $3.1 \cdot 10^{-4}$ | $1.7 \cdot 10^{-8}$ | 6 | $1.6 \cdot 10^{-12}$ |

Two times as many steps make the error of the trapezoid rule four times smaller, and that of Simpson's rule sixteen times. These are the factors that the rules have for a single integral. So the error of the solution seems to follow the error of the rule. For the rules of Gauss one more node gives two or three more digits. @fig:nyst-errors shows the whole table.

The table raises four questions.

1. We replaced an operator on an infinite-dimensional space by a matrix. Why is this allowed? (@sec:nyst-method and @sec:nyst-convergence)
2. How large is the error, for a given kernel and a given rule? (@sec:nyst-rates and @sec:nyst-periodic)
3. What do we do if the kernel or the solution is not smooth? (@sec:nyst-logarithm and @sec:nyst-close)
4. The matrix for $n$ nodes has $n^2$ entries, and elimination needs about $\frac13 n^3$ multiplications. What do we do if $n$ is $10^5$? (@sec:nyst-multipole and @sec:nyst-projection)

::: check chk:nyst-opening
1. Write down the system for the rule of Gauss with one node, $x_1 = \frac12$ and $w_1 = 1$, and solve it. Compare with $e^{1/2}$.
2. Why is the matrix not symmetric, though the kernel is? Which diagonal matrix makes it symmetric?
3. The error of the trapezoid rule with 64 steps is $3.1 \cdot 10^{-4}$. About how many steps would give $3.4 \cdot 10^{-7}$?
:::
