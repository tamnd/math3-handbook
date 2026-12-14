---
title: Cost and exactness
---

A pencil solves three equations in a few minutes. A weather model, a bridge analysis or the training of a statistical model solves systems with thousands or millions of unknowns, and two questions arise that a pencil never meets. How long will it take? And how wrong will the answer be, when every number is rounded to the 16 or so digits that a computer keeps? This section answers the first question for elimination and shows the first examples of the second.

## Counting operations

We measure the work of an algorithm by the number of arithmetic operations it does: additions, subtractions, multiplications and divisions of numbers. On a computer these are operations on floating-point numbers, and one of them is called a **flop**. Counting flops ignores the time spent moving numbers in memory, which matters a great deal on real machines, but it predicts how the time grows with the size of the problem.

::: proposition prop:elimination-count (The cost of elimination)
Forward elimination on an $n \times n$ system, right side included, uses $(n - 1)n(4n + 7)/6$ arithmetic operations when no pivot is zero, and back substitution uses $n^2$.
:::

::: proof
Count the work for one pivot. When the pivot has $j$ rows below it, it sits in a column with $j$ further columns to its right in the matrix, and one more for the right side. For each of the $j$ rows below, elimination computes the multiplier (one division). Then it subtracts the multiplier times the pivot row from the $j$ entries to the right of the pivot (one product and one difference each, $2j$ operations) and from the right side (2 operations). The entry below the pivot becomes 0 by design and costs nothing. So each row costs $2j + 3$, and the pivot costs $j(2j + 3)$. The pivots have $j = n - 1, n - 2, \dots, 1, 0$ rows below them, and

$$ \sum_{j=1}^{n-1} j(2j + 3) = 2 \cdot \frac{(n - 1)n(2n - 1)}{6} + 3 \cdot \frac{(n - 1)n}{2} = \frac{(n - 1)n\,(4n + 7)}{6}, $$

by the formulas for the sums of the first $n - 1$ squares and the first $n - 1$ numbers. In back substitution, step 2 of @alg:back-substitution for row $i$ uses $n - i$ products and $n - i$ differences, and step 3 one division, $2(n - i) + 1$ in all. The sum over $i = 1, \dots, n$ is $2(0 + 1 + \dots + (n - 1)) + n = (n - 1)n + n = n^2$.
:::

Lean defines the two counts by the sums of the proof and checks the two formulas:

::: lean prop:elimination-count
:::

For the running example, $n = 3$, elimination uses $2 \cdot 3 \cdot 19/6 = 19$ operations and back substitution 9; you can count them in @ex:elimination-three. For large $n$ the count of elimination is close to its leading term $\frac{4}{6}n^3 = \frac{2}{3}n^3$, and back substitution, $n^2$, is small beside it. The cost of solving grows like the cube of the size: twice as many unknowns cost about eight times as much. A system with 1000 unknowns needs about 670 million operations, and one with a million unknowns about $7 \times 10^{17}$. Large systems in practice have matrices that are mostly zeros, and methods that skip the zeros are the subject of C3 Numerical Linear Algebra.

@fig:elimination-cost puts the count beside a measurement. The right panel shows the time that the Go function `Solve` of the examples takes for random $n \times n$ systems, measured on one core of a server that other jobs were also using. Between $n = 400$ and $n = 800$ the time grows from 0.12 to 1.07 seconds, a factor of about 9. At $n = 800$ the count is $3.4 \times 10^8$ operations, so the machine did about $3 \times 10^8$ of them each second. Library routines that arrange the work around the memory of the machine do the same count many times faster; they do not change the cube.

::: figure fig:elimination-cost {fig=a1-elimination-cost width=0.8}
The cost of solving $n$ equations by elimination and back substitution, on log scales. (a) The exact count of operations, $(n - 1)n(4n + 7)/6 + n^2$, at the dots, and $\frac{2}{3}n^3$ as the line. (b) The measured time of the Go function `Solve` on a shared server, against a line of slope 3: doubling $n$ multiplies the time by about 8.
:::

## Exact arithmetic

Every system in this chapter had integer coefficients, and we computed with fractions without any error. A computer can do the same. The Go function `RREFRat` is @alg:gauss-jordan with the numbers of the package `math/big`, exact fractions whose numerators and denominators grow as needed. Since no entry is rounded, it compares entries with zero exactly and any nonzero entry can be the pivot; apart from that, its code in `rref_rat.go` is the code of `RREF` line for line.

Exact arithmetic has a price. A fraction is two integers, and in elimination their digits can grow with every step, so each operation gets slower as the computation goes on. For the Hilbert matrix, a test case below, exact elimination on a $13 \times 13$ system passes through fractions whose numerators or denominators have 16 digits, while the entries of the matrix are fractions such as $1/25$. Exact elimination is the right tool for the small systems of algebra and for checking answers, and it is how the tests of this chapter check the floating-point code. For large systems with measured data, whose entries are not exact to begin with, floating point is the tool.

## Round-off

A `float64` number keeps about 16 significant decimal digits. The result of each operation is rounded to the nearest such number, and the difference is a **round-off error**. One rounding is harmless: an error in the sixteenth digit. The danger is that elimination can make the errors grow.

Here is the smallest example. Solve

$$ \begin{aligned} 10^{-20}\,x_1 + x_2 &= 1 \\ x_1 + x_2 &= 2 \end{aligned} $$

The exact solution is close to $(1, 1)$: $x_1 = 1/(1 - 10^{-20})$ and $x_2 = (1 - 2 \cdot 10^{-20})/(1 - 10^{-20})$. Elimination with the tiny pivot $10^{-20}$ uses the multiplier $10^{20}$ and produces the second row $(0,\; 1 - 10^{20} \mid 2 - 10^{20})$. In `float64` both $1 - 10^{20}$ and $2 - 10^{20}$ round to $-10^{20}$, so back substitution gives $x_2 = 1$, and then $10^{-20}x_1 = 1 - x_2 = 0$, so $x_1 = 0$. The answer $(0, 1)$ is wrong in its first entry, every digit of it. The 1 and the 2 of the second equation were lost when they were added to a number $10^{20}$ times larger.

Now swap the rows first, so that the pivot is 1. The multiplier is $10^{-20}$, the second row becomes $(0,\; 1 - 10^{-20} \mid 1 - 2 \cdot 10^{-20})$, which rounds to $(0, 1 \mid 1)$, and back substitution gives $x_2 = 1$ and $x_1 = 2 - 1 = 1$, correct to all 16 digits. The rule behind the swap is **partial pivoting**: in each column, take as pivot the entry of largest absolute value at or below the current row, and swap its row up. Then every multiplier has absolute value at most 1, and no row is added to another in a huge multiple. This is the choice that the region `pivot` of `RREF` makes, and `Solve` makes it when its argument `pivoting` is true. The test of the package runs this example both ways and gets $(0, 1)$ and $(1, 1)$. Partial pivoting is not a guarantee, but it is stable for the matrices met in practice, and the standard library routines use it [@trefethenbau1997, Lectures 20 to 22].

Pivoting cannot rescue a problem that is sensitive in itself. Two lines that are nearly parallel meet at a point that moves a long way when a line moves a little. The lines $x + y = 2$ and $x + 1.2y = 2.2$ meet at $(1, 1)$. Change the second right side to $2.25$, an error of 2 percent, and they meet at $(0.75, 1.25)$, an error of 25 percent. @fig:roundoff shows why. If each right side is only known to within $0.1$, the points that satisfy both equations to that accuracy fill a long thin region, from about $(-0.1, 2)$ to $(2.1, 0)$. Every point of it is as good an answer as $(1, 1)$, and no method, exact or not, can tell them apart.

::: figure fig:roundoff {fig=a1-roundoff width=0.8}
Points that satisfy two equations up to an error of $0.1$ in each right side. (a) For lines that cross at a wide angle the region is small and the solution $(1, 1)$ is well determined. (b) For the nearly parallel lines $x + y = 2$ and $x + 1.2y = 2.2$ the region stretches from about $(-0.1, 2)$ to $(2.1, 0)$.
:::

In larger systems the same thing happens without a picture to warn us. Hilbert studied the matrix $H$ with entries $h_{ij} = 1/(i + j - 1)$ in 1894, in a paper on Legendre polynomials [@hilbert1894], and it has served as a test of numerical methods ever since [@higham2002, Chapter 28]. Its columns are close to being combinations of each other, in the way the two lines in panel (b) of @fig:roundoff are close to being parallel. @fig:hilbert-digits solves $H\mathbf{x} = \mathbf{b}$, with $\mathbf{b}$ chosen so that the exact solution is $(1, 1, \dots, 1)$, by elimination with partial pivoting in `float64`, and counts the correct digits of the answer. For $n = 2$ about 15 digits are right; each step up in $n$ loses more than a digit; at $n = 10$ three are left, and at $n = 13$ none. Exact arithmetic gets every digit at every size. Chapter 13 measures how sensitive a system is by a number called the condition number, and C3 takes it further.

::: figure fig:hilbert-digits {fig=a1-hilbert-digits width=0.55}
Correct decimal digits in the solution of $H\mathbf{x} = \mathbf{b}$ for the $n \times n$ Hilbert matrix, computed in `float64` with partial pivoting. The exact solution is $(1, \dots, 1)$. Exact arithmetic gets all digits; floating point loses about one digit for each step in $n$ and none are left at $n = 13$.
:::

::: pitfall pit:tolerance
In floating point, an entry that should be zero is often a tiny number such as $10^{-17}$. Treating it as a pivot gives multipliers near $10^{17}$ and nonsense. This is why `RREF` takes a tolerance and counts small entries as zero, and why a rank computed in floating point depends on that tolerance.
:::

::: pitfall pit:exact-is-not-true
Exact arithmetic gives the exact solution of the system you typed in. If the coefficients came from measurements, that solution can be far from the one you wanted, as panel (b) of @fig:roundoff shows. No method recovers digits that the data never had.
:::

::: check chk:cost
1. How many operations does forward elimination use for $n = 2$? Count them on $ax + by = e$, $cx + dy = f$.
2. Solving a system of 500 equations takes 0.1 seconds. About how long does a system of 2000 equations take with the same method?
3. Which entry does partial pivoting choose as the first pivot of $\left[\begin{smallmatrix} 1 & 2 \\ -3 & 1 \end{smallmatrix}\right]$?
4. The lines $x + y = 2$ and $x + 1.01y = 2.01$ meet at $(1, 1)$. Where do they meet if the second right side is $2.02$?
:::
