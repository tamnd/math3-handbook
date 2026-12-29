---
title: The numbers of Plimpton 322
---

Plimpton 322 has four columns, and Robson explains them from right to left [@robson2001, p. 173]. Column IV is headed "its name" and holds the row numbers 1 to 15. The headings of columns III and II mean the square-side of the diagonal and the square-side of the width (pp. 173-174). So these columns hold the diagonal $d$ and the short side $b$ of fifteen right triangles. Column I is broken at its left edge. Each of its rows holds $(d/l)^2$ if it began with a lost 1, or $(b/l)^2$ if not, where $l$ is the long side. On either reading the column falls from row to row (p. 174). We use the first reading, as in @fig:meso-plimpton-columns.

Chapter 1 made each row from a number $x$ (@sec:srcm-recompute). The next theorem shows that every right triangle with rational sides comes from such a number, and it says when the whole sides have no common factor.

::: theorem thm:meso-parametrization (Right triangles from one number) {lean="none: elementary algebra and Euclid's lemma"}
1. Let $b$ and $d$ be positive rational numbers. Then $d^2 - b^2 = 1$ if and only if there is a rational $x > 1$ with
$$ d = \frac{1}{2}\left(x + \frac{1}{x}\right), \qquad b = \frac{1}{2}\left(x - \frac{1}{x}\right), $$ {#eq:meso-from-x}
and then $x = d + b$.
2. Let $p > q \ge 1$ be integers with no common factor, one even and one odd. Then $(p^2 - q^2, \, 2pq, \, p^2 + q^2)$ is a Pythagorean triple (@def:pyth-triple), and no prime divides all three of its numbers.
:::

::: proof
1. Let $x > 1$ be rational, and define $d$ and $b$ by @eq:meso-from-x. Both are rational, and $b > 0$ because $x > 1 > 1/x$. By the difference of squares, $d^2 - b^2 = (d + b)(d - b) = x \cdot (1/x) = 1$. Conversely, let $d^2 - b^2 = 1$ with rational $d, b > 0$, and put $x = d + b$. Then $x > 0$ and $(d - b)x = 1$, so $d - b = 1/x$. Add and subtract the equations $d + b = x$ and $d - b = 1/x$, and you get @eq:meso-from-x. Since $b > 0$, we have $x > 1/x$, so $x > 1$.
2. Expand: $(p^2 - q^2)^2 + (2pq)^2 = p^4 + 2p^2q^2 + q^4 = (p^2 + q^2)^2$. The three numbers are positive because $p > q \ge 1$. Let a prime $r$ divide $p^2 - q^2$ and $p^2 + q^2$. Then $r$ divides their sum $2p^2$ and their difference $2q^2$. The number $p^2 + q^2$ is odd, because one of $p, q$ is even and the other is odd. So $r \ne 2$, and @thm:euclid-lemma gives first $r \mid p^2$ and then $r \mid p$. In the same way $r \mid q$, which is false because $p$ and $q$ have no common factor. So no prime divides all three numbers.
:::

Part 1 gives the triangle with long side 1. If $x = p/q$, then @eq:meso-from-x gives $d = (p^2 + q^2)/(2pq)$ and $b = (p^2 - q^2)/(2pq)$, so the sides are in the ratio $p^2 - q^2 : 2pq : p^2 + q^2$, and part 2 gives the least whole numbers in this ratio.

::: example ex:meso-row-one (Row 1 from its number)
Take $x = 2;24 = 12/5$, so $1/x = 0;25$. Then $d/l = (2;24 + 0;25)/2 = 1;24,30 = 169/120$ and $b/l = (2;24 - 0;25)/2 = 0;59,30 = 119/120$. Multiply by $2,00 = 120$, and you get $b = 1,59$ and $d = 2,49$, the numbers of columns II and III. Column I is $(1;24,30)^2 = 28561/14400 = 1;59,0,15$, and the tablet shows 59 00 15 after the damaged first place. Part 2 with $p = 12$ and $q = 5$ gives the triple $(119, 120, 169)$ at once.
:::

@ex:srcm-row-eleven does the same for row 11. The table gives the number $x$ of each row with Robson's values [@robson2001, p. 186], its $p$ and $q$, and the sides from the rule.

| Row | $x$ | $p$ | $q$ | $b$ | $d$ | $l$ |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | $2;24$ | 12 | 5 | 1 59 | 2 49 | 2 00 |
| 2 | $2;22,13,20$ | 64 | 27 | 56 07 | 1 20 25 | 57 36 |
| 3 | $2;20,37,30$ | 75 | 32 | 1 16 41 | 1 50 49 | 1 20 00 |
| 4 | $2;18,53,20$ | 125 | 54 | 3 31 49 | 5 09 01 | 3 45 00 |
| 5 | $2;15$ | 9 | 4 | 1 05 | 1 37 | 1 12 |
| 6 | $2;13,20$ | 20 | 9 | 5 19 | 8 01 | 6 00 |
| 7 | $2;9,36$ | 54 | 25 | 38 11 | 59 01 | 45 00 |
| 8 | $2;8$ | 32 | 15 | 13 19 | 20 49 | 16 00 |
| 9 | $2;5$ | 25 | 12 | 8 01 | 12 49 | 10 00 |
| 10 | $2;1,30$ | 81 | 40 | 1 22 41 | 2 16 01 | 1 48 00 |
| 11 | $2$ | 2 | 1 | 45 | 1 15 | 1 00 |
| 12 | $1;55,12$ | 48 | 25 | 27 59 | 48 49 | 40 00 |
| 13 | $1;52,30$ | 15 | 8 | 2 41 | 4 49 | 4 00 |
| 14 | $1;51,6,40$ | 50 | 27 | 29 31 | 53 49 | 45 00 |
| 15 | $1;48$ | 9 | 5 | 28 | 53 | 45 |

Row 11 is 15 times the triple $(3, 4, 5)$, and in row 15 both $p$ and $q$ are odd (@exr:meso-row-fifteen). The other rows are the triples of part 2. In every row $p$ and $q$ are regular, so $x$ and $1/x$ have finite expansions (@thm:meso-regular). Robson's Table 1 adds the column $l$; it prints 1 20 in row 5 and 1 54 in row 10, where the rule gives 1 12 and 1 48 00 (p. 173). Her Table 6 prints 0;33 20 for $(x - 1/x)/2$ in row 15, where the right value is 0;37 20 (p. 186). The tablet has seven errors against these values, and Chapter 1 lists them (@sec:srcm-recompute).

## The order of the rows

Column I falls from row to row, and so does $x$. The reason is that $x + 1/x$ grows for $x > 1$: if $1 < x < y$, then
$$ \left(y + \frac{1}{y}\right) - \left(x + \frac{1}{x}\right) = (y - x)\left(1 - \frac{1}{xy}\right) > 0. $$
So $(d/l)^2 = (x + 1/x)^2/4$ is larger for a larger $x$, and to sort column I is to sort $x$.

The angle $\theta$ opposite $b$ has $\tan\theta = b/l$. @fig:meso-plimpton-triangles draws the fifteen triangles with $l = 1$. The angles fall from 44.76° in row 1 to 31.89° in row 15, and all are under 45° (@exr:meso-under-45). The steps between rows run from 0.47° to 1.89°, so the angles are not equally spaced.

::: figure fig:meso-plimpton-triangles {fig=f12-meso-plimpton-triangles width=0.6}
The fifteen triangles of Plimpton 322 with long side $l = 1$ and a common vertex. The diagonal of row $n$ ends at height $b/l$. Rows 1, 11 and 15 are marked with their angles; the dashed line is at 45°.
:::

::: check chk:meso-plimpton-numbers

1. Build row 13 from $x = 1;52,30$: find $p$, $q$ and the triple.
2. Show that $p$ and $q$ are regular in row 4, and find the number of places of $1/54$ and of $1/125$ by @eq:meso-places.
3. Why does the order of column I not depend on the reading of its lost first place?
:::
