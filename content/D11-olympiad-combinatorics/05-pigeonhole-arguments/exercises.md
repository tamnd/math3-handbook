---
title: Exercises
---

::: exercise exr:php-name-boxes {level=1}
For each statement, name the objects and the boxes, and give the proof. (a) Among any $n + 1$ integers, two differ by a multiple of $n$. (b) Among any five lattice points, two have a midpoint that is a lattice point. (c) Among any 51 numbers from $1, 2, \dots, 100$, two have no common divisor greater than 1.
:::

::: exercise exr:php-egz-sharp {level=1}
(a) Check that no three of the numbers $0, 0, 1, 1$ have a sum divisible by 3. (b) Add a fifth integer $x$ to them. For each remainder of $x$ modulo 3, find three of the five numbers with a sum divisible by 3.
:::

::: exercise exr:php-triangle-area {level=1}
Fifty-one points lie in a square of side 1, and no three of them lie on one line. Show that three of them are the corners of a triangle of area at most $\frac{1}{50}$. (A triangle inside a square has at most half the area of the square. Prove this too, with a horizontal line through the middle corner of the triangle.)
:::

::: exercise exr:php-nine-numbers {level=1}
(a) Count the objects and the boxes in the proof of @prop:php-equal-sums for nine two-digit numbers, and explain why the proof fails. (b) For $k$ numbers chosen from $1, 2, \dots, 100$, as in @ex:pig-equal-sums, find the least $k$ for which the same count works.
:::

::: exercise exr:php-schur-three {level=1}
A society has members from three countries, numbered $1, 2, \dots, 16$. (a) Run the proof of @prop:php-society to show that some member's number is the sum of the numbers of two members from his own country, or twice the number of one. (b) Use the colouring of D1 Chapter 14, with the classes $\{1, 4, 10, 13\}$, $\{2, 3, 11, 12\}$ and $\{5, 6, 7, 8, 9\}$, to show that 13 members are not enough.
:::

::: exercise exr:php-cycle-small {level=1}
(a) For the integers $1, 1, -1, 1, -1$ around a circle, compute the partial sums from each of the five starts, and find the start of @lem:php-cycle. (b) For integers with sum 0 around a circle, show that some start has all partial sums at least 0, and that $1, -1, 1, -1$ has two such starts.
:::

::: exercise exr:php-cycle-count {level=2}
Use @lem:php-cycle to count the sequences of $n + 1$ terms $+1$ and $n$ terms $-1$ whose partial sums are all positive. Show that there are $\frac{1}{2n+1} \binom{2n+1}{n}$ of them, and list them for $n = 2$. (Show first that the $2n + 1$ rotations of such a sequence are all different.)
:::

::: exercise exr:php-distinct-sums {level=2}
Let $n$ positive integers have $2^n$ subsets with $2^n$ different sums, counting the empty set with sum 0. Show that the largest of the numbers is at least $(2^n - 1)/n$. Deduce @prop:php-equal-sums again, and check the bound against the eight numbers of Section 1.
:::

::: exercise exr:php-egz-six {level=2}
Prove the case $n = 6$ of @thm:php-egz from the cases $n = 2$ and $n = 3$: among any 11 integers, six have a sum divisible by 6.
:::

::: exercise exr:php-chess {level=2}
A chess player prepares for a tournament for 11 weeks. She plays at least one game each day, and at most 12 games in each week. Show that in some run of consecutive days she plays exactly 21 games. (Let $a_i$ be the number of games in the first $i$ days, and look at the numbers $a_i$ and $a_i + 21$.)
:::

::: exercise exr:php-chain-space {level=2}
Points in space have different $x$-coordinates, different $y$-coordinates and different $z$-coordinates. Show that among any $n^4 + 1$ such points there are $n + 1$ which, sorted by $x$, have $y$-coordinates that rise or fall and $z$-coordinates that rise or fall.
:::

::: exercise exr:php-subsetsum-run {level=2 compute=true}
Change the test of examples/D11/subsetsum so that it draws ten different numbers from $1, 2, \dots, 100$, as in @ex:pig-equal-sums. What bound does the proof give for the number of subsets that the program looks at? Run 5000 random sets, and compare the largest number that you see with the bound.
:::

::: exercise exr:php-ellipse {level=2}
For which $c > 0$ does @thm:php-minkowski show that the ellipse $x^2 + 5y^2 < c$ holds a lattice point other than the origin? For which $c$ is this true? Compare the two answers.
:::

::: exercise exr:php-imo2001-p4 {level=3}
Let $n$ be an odd integer greater than 1, and let $k_1, k_2, \dots, k_n$ be given integers. For each of the $n!$ permutations $a = (a_1, a_2, \dots, a_n)$ of $1, 2, \dots, n$, let $S(a) = k_1 a_1 + k_2 a_2 + \dots + k_n a_n$. Prove that there are two permutations $b \ne c$ such that $n!$ divides $S(b) - S(c)$. This is Problem 4 of IMO 2001 [@imo2001].
:::

::: exercise exr:php-egz-product {level=3}
Show that if @thm:php-egz holds for $m$ and for $n$, then it holds for $mn$.
:::

::: exercise exr:php-blichfeldt-k {level=3}
Let $k \ge 1$ be an integer, and let $R$ be a bounded region of area more than $k$. Show that $R$ holds $k + 1$ different points such that the difference of any two of them is a lattice point.
:::

::: exercise exr:php-tangent {level=3}
Show that among any seven real numbers there are two, $x$ and $y$, with
$$ 0 \le \frac{x - y}{1 + xy} \le \frac{1}{\sqrt3} . $$
(Write each number as $\tan t$ with $-\frac\pi2 < t < \frac\pi2$.)
:::

::: exercise exr:php-board-n {level=3}
The numbers $1, 2, \dots, n^2$ are written on an $n \times n$ board, with $n \ge 2$. Show that two squares with a common side hold numbers that differ by at least $n$, and that $n$ cannot be replaced by $n + 1$. (Write the numbers on the board one at a time, in increasing order, and stop at the first moment when a row or a column is full.)
:::

::: exercise exr:php-dirichlet-minkowski {level=3}
Let $\alpha$ be a real number and $N \ge 1$ an integer. Apply @thm:php-minkowski to the region of all $(x, y)$ with $\lvert x \rvert < N + \frac12$ and $\lvert \alpha x - y \rvert < \frac1N$, and find integers $p$ and $q$ with $1 \le q \le N$ and $\lvert q\alpha - p \rvert < \frac1N$.
:::

::: exercise exr:php-schur-factorial {level=3}
Let $m_1 = 3$ and $m_r = r(m_{r-1} - 1) + 2$ for $r \ge 2$, the bound for $R_r(3)$ of Section 5. Show that $m_r = \lfloor e \cdot r! \rfloor + 1$. (Put $u_r = m_r - 1$, and show that $u_r = r! \sum_{k=0}^{r} \frac{1}{k!}$.)
:::

::: exercise exr:php-egz-prime {level=4 source=egz1961}
Prove @thm:php-egz for a prime $n = p$. Together with @exr:php-egz-product, this proves the theorem for every $n$.
:::

## Talk about it

- The hardest step of a pigeonhole proof is the choice of boxes. Take three proofs of this chapter, and talk with a friend about how you could have found the boxes from the statement of the problem. In which proofs were the boxes hidden?
- @prop:php-equal-sums and @exr:php-distinct-sums prove the same fact in two directions. Discuss which proof tells you more, and which one gives a program.
- Teach the proof of @prop:php-society to a friend. Draw the first stages on a small case, three colours and 17 vertices, and let your friend find the next set $S_i$ at each stage.
- A small project: write a program that colours $1, \dots, N$ with three colours by a search, with no $x$, $y$, $x + y$ of one colour, and find the largest $N$ for which it succeeds. Compare it with $S(3) = 13$ and with the bound 16 of the proof.
