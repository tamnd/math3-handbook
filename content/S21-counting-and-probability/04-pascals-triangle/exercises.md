---
title: Exercises
---

::: exercise exr:pas-rows-eight {level=1}
Write rows 8 and 9 of Pascal's triangle from row 7 in @fig:pas-opening. Use additions only.
:::

::: exercise exr:pas-read {level=1}
Read in the triangle: $\binom{7}{3}$, $\binom{8}{2}$, $\binom{9}{8}$ and $\binom{6}{6}$.
:::

::: exercise exr:pas-rule-use {level=1}
$\binom{15}{6} = 5005$ and $\binom{15}{7} = 6435$. Find $\binom{16}{7}$ and $\binom{16}{9}$.
:::

::: exercise exr:pas-small-grids {level=1}
How many lattice paths go from $(0, 0)$ to $(6, 1)$? How many go from $(0, 0)$ to $(3, 4)$?
:::

::: exercise exr:pas-sum-rows {level=1}
Find the sum of row 10 and the sum of row 12 of the triangle.
:::

::: exercise exr:pas-hockey-check {level=1}
Check with the numbers of the triangle that $1 + 5 + 15 + 35 = \binom{8}{5}$. Which binomial coefficients are the four numbers on the left?
:::

::: exercise exr:pas-through-point {level=2}
How many lattice paths go from $(0, 0)$ to $(6, 4)$? How many of them go through $(3, 2)$?
:::

::: exercise exr:pas-avoid {level=2}
How many lattice paths from $(0, 0)$ to $(4, 4)$ do not go through the point $(2, 2)$?
:::

::: exercise exr:pas-find-n {level=2}
Find $n$ if $\binom{n}{2} = 45$. Find $n$ if $\binom{n}{2} = 78$.
:::

::: exercise exr:pas-twice {level=2}
Apply Pascal's rule twice to prove that
$$ \binom{n}{k} = \binom{n - 2}{k - 2} + 2 \binom{n - 2}{k - 1} + \binom{n - 2}{k} $$
for $2 \le k \le n - 2$. Check it for $n = 6$ and $k = 3$.
:::

::: exercise exr:pas-fifty {level=2}
Use the hockey stick identity to compute $1 + 2 + 3 + \dots + 50$ and $\binom{3}{3} + \binom{4}{3} + \dots + \binom{10}{3}$.
:::

::: exercise exr:pas-space {level=2}
In space, a path goes from $(0, 0, 0)$ to $(2, 2, 2)$. Each step adds 1 to one of the three coordinates. How many paths are there?
:::

::: exercise exr:pas-oranges {level=3}
A shop stacks oranges in a pyramid with a triangle as its base, as in @ex:pas-pyramid. The pyramid has 10 layers. How many oranges does it have?
:::

::: exercise exr:pas-increase {level=3}
Prove that
$$ \frac{\binom{n}{k}}{\binom{n}{k - 1}} = \frac{n - k + 1}{k} $$
for $1 \le k \le n$. Deduce that the numbers of row $n$ increase up to the middle of the row and then decrease.
:::

::: exercise exr:pas-squares {level=3}
(a) Check that $m^2 = 2 \binom{m}{2} + \binom{m}{1}$ for each whole number $m \ge 2$.

(b) Use the hockey stick identity to prove that
$$ 1^2 + 2^2 + \dots + n^2 = 2 \binom{n + 1}{3} + \binom{n + 1}{2} = \frac{n (n + 1) (2n + 1)}{6}. $$

(c) Compute $1^2 + 2^2 + \dots + 10^2$.
:::

::: exercise exr:pas-fibonacci {level=3}
For $n \ge 0$, let $f(n)$ be the sum of the numbers $\binom{n - j}{j}$ for $j = 0, 1, 2, \dots$ while $j \le n - j$. For example $f(4) = \binom{4}{0} + \binom{3}{1} + \binom{2}{2} = 5$. These numbers lie on a shallow line in the triangle.

(a) Compute $f(0), f(1), \dots, f(6)$.

(b) Use Pascal's rule to prove that $f(n) = f(n - 1) + f(n - 2)$ for $n \ge 2$. So the numbers $f(n)$ are the [[fibonacci-sequence|Fibonacci numbers]].
:::

::: exercise exr:pas-squares-sum {level=4}
Prove that
$$ \binom{n}{0}^2 + \binom{n}{1}^2 + \dots + \binom{n}{n}^2 = \binom{2n}{n}. $$
Count the lattice paths from $(0, 0)$ to $(n, n)$, and sort them by the point where they cross the line $x + y = n$.
:::

## Talk about it

1. To find $\binom{20}{10}$, you can add rows up to row 20, or you can use the formula of @thm:cmb-formula. Which way is faster by hand? Which way is easier for a computer program?
2. Pascal's rule has a proof by counting and a proof by algebra. Which proof tells you more? Which one is easier to check?
3. Project. Write rows 0 to 15 of the triangle on squared paper, or use a spreadsheet. Colour each odd number. Describe the pattern that you see, and predict the pattern of rows 16 to 31.
