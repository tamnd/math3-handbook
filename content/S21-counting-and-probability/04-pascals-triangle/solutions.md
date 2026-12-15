---
title: Solutions
---

## Check yourself

::: answer chk:pas-rows
1. $\binom{6}{0} = 1$, $\binom{6}{1} = 6$, $\binom{6}{2} = \frac{6 \cdot 5}{2} = 15$, $\binom{6}{3} = \frac{6 \cdot 5 \cdot 4}{6} = 20$, and by symmetry row 6 is $1, 6, 15, 20, 15, 6, 1$.
2. The second number of row $n$ is $\binom{n}{1} = n$, so it is row 12. Its first three numbers are $1, 12, \binom{12}{2} = 66$.
3. $2^9 = 512$.
4. In places 2 and 5, because $\binom{7}{2} = \binom{7}{5} = 21$.
:::

::: answer chk:pas-rule
1. $\binom{12}{5} = 330 + 462 = 792$.
2. Row 11 is $1, 11, 55, 165, 330, 462, 462, 330, 165, 55, 11, 1$.
3. With Bo: $\binom{14}{5} = 2002$ teams. Without Bo: $\binom{14}{6} = 3003$ teams. The sum is $2002 + 3003 = 5005$.
:::

::: answer chk:pas-paths
1. $\binom{6}{3} = 20$.
2. It has 4 steps R and 3 steps U, so it ends at $(4, 3)$.
3. $\binom{7}{5} = \binom{7}{2} = 21$. On the grid, the row $y = 1$ is $1, 2, 3, 4, 5, 6$, and the row $y = 2$ is $1, 3, 6, 10, 15, 21$.
4. From $(0, 0)$ to $(1, 3)$ there are $\binom{4}{1} = 4$ paths. From $(1, 3)$ to $(4, 4)$ there are 3 steps R and 1 step U, so $\binom{4}{1} = 4$ paths. In all, $4 \cdot 4 = 16$ paths.
:::

::: answer chk:pas-patterns
1. The numbers are $\binom{3}{3}, \binom{4}{3}, \dots, \binom{7}{3}$, so the sum is $\binom{8}{4} = 70$.
2. $\binom{1}{1} + \dots + \binom{30}{1} = \binom{31}{2} = \frac{31 \cdot 30}{2} = 465$.
3. The sum from $\binom{2}{2}$ to $\binom{9}{2}$ is $\binom{10}{3} = 120$. The missing part is $\binom{2}{2} + \binom{3}{2} + \binom{4}{2} = \binom{5}{3} = 10$. So the answer is $120 - 10 = 110$.
4. $\binom{2}{0} + \binom{3}{1} + \binom{4}{2} + \binom{5}{3} = 1 + 3 + 6 + 10 = 20 = \binom{6}{3}$.
:::

## Exercises

::: solution exr:pas-rows-eight
Row 8 is $1, 8, 28, 56, 70, 56, 28, 8, 1$. Row 9 is $1, 9, 36, 84, 126, 126, 84, 36, 9, 1$.
:::

::: solution exr:pas-read
$\binom{7}{3} = 35$, $\binom{8}{2} = 28$, $\binom{9}{8} = 9$ and $\binom{6}{6} = 1$.
:::

::: solution exr:pas-rule-use
By Pascal's rule, $\binom{16}{7} = \binom{15}{6} + \binom{15}{7} = 5005 + 6435 = 11\,440$. By symmetry, $\binom{16}{9} = \binom{16}{7} = 11\,440$.
:::

::: solution exr:pas-small-grids
$\binom{7}{6} = 7$ paths to $(6, 1)$: the one step U can be in any of 7 places. $\binom{7}{3} = 35$ paths to $(3, 4)$.
:::

::: solution exr:pas-sum-rows
$2^{10} = 1024$ and $2^{12} = 4096$.
:::

::: solution exr:pas-hockey-check
$1 + 5 + 15 + 35 = 56$, and 56 is in place 5 of row 8. The four numbers are $\binom{4}{4}, \binom{5}{4}, \binom{6}{4}, \binom{7}{4}$. This is @thm:pas-hockey with $k = 4$ and $n = 7$.
:::

::: solution exr:pas-through-point
There are $\binom{10}{6} = 210$ paths. From $(0, 0)$ to $(3, 2)$ there are $\binom{5}{3} = 10$ paths. From $(3, 2)$ to $(6, 4)$ there are 3 steps R and 2 steps U, so $\binom{5}{3} = 10$ paths. So $10 \cdot 10 = 100$ paths go through $(3, 2)$.
:::

::: solution exr:pas-avoid
There are $\binom{8}{4} = 70$ paths in all. Through $(2, 2)$ there are $\binom{4}{2} \cdot \binom{4}{2} = 36$ paths. So $70 - 36 = 34$ paths do not go through $(2, 2)$.
:::

::: solution exr:pas-find-n
$\frac{n (n - 1)}{2} = 45$ gives $n (n - 1) = 90 = 10 \cdot 9$, so $n = 10$. Also $n (n - 1) = 156 = 13 \cdot 12$, so $n = 13$. In the triangle, 45 and 78 are in place 2 of rows 10 and 13.
:::

::: solution exr:pas-twice
By Pascal's rule, $\binom{n}{k} = \binom{n - 1}{k - 1} + \binom{n - 1}{k}$. Apply the rule again to each term. This is allowed, because $1 \le k - 1 \le n - 2$ and $1 \le k \le n - 2$:
$$ \binom{n}{k} = \binom{n - 2}{k - 2} + \binom{n - 2}{k - 1} + \binom{n - 2}{k - 1} + \binom{n - 2}{k}. $$
For $n = 6$ and $k = 3$: $\binom{4}{1} + 2 \binom{4}{2} + \binom{4}{3} = 4 + 12 + 4 = 20 = \binom{6}{3}$.
:::

::: solution exr:pas-fifty
$1 + \dots + 50 = \binom{51}{2} = \frac{51 \cdot 50}{2} = 1275$. With $k = 3$ and $n = 10$, the second sum is $\binom{11}{4} = 330$.
:::

::: solution exr:pas-space
A path is a string of 6 letters, with two letters X, two letters Y and two letters Z for the steps in the three directions. By @thm:pmn-repeats there are $\frac{6!}{2! \, 2! \, 2!} = \frac{720}{8} = 90$ paths. Also, choose the places of the letters X in $\binom{6}{2} = 15$ ways and then the places of the letters Y in $\binom{4}{2} = 6$ ways: $15 \cdot 6 = 90$.
:::

::: hint exr:pas-oranges
Write the number of oranges in each layer as a binomial coefficient.
:::

::: solution exr:pas-oranges
Layer $m$ has $\binom{m + 1}{2}$ oranges, for $m = 1, \dots, 10$. By the hockey stick identity with $k = 2$ and $n = 11$,
$$ \binom{2}{2} + \binom{3}{2} + \dots + \binom{11}{2} = \binom{12}{3} = \frac{12 \cdot 11 \cdot 10}{6} = 220. $$
:::

::: hint exr:pas-increase
Divide the two fractions of @thm:cmb-formula. Then compare $n - k + 1$ with $k$.
:::

::: solution exr:pas-increase
By @thm:cmb-formula,
$$ \frac{\binom{n}{k}}{\binom{n}{k - 1}} = \frac{n!}{k! \, (n - k)!} \cdot \frac{(k - 1)! \, (n - k + 1)!}{n!} = \frac{(n - k + 1)!}{(n - k)!} \cdot \frac{(k - 1)!}{k!} = \frac{n - k + 1}{k}. $$
The quotient is greater than 1 when $n - k + 1 > k$, that is, when $k < \frac{n + 1}{2}$. Then $\binom{n}{k} > \binom{n}{k - 1}$, and the row increases. When $k > \frac{n + 1}{2}$ the quotient is less than 1, and the row decreases. When $n$ is odd and $k = \frac{n + 1}{2}$, the two middle numbers are equal.
:::

::: hint exr:pas-squares
In (b), add the equations of (a) for $m = 2, \dots, n$, and treat $1^2 = 1$ separately.
:::

::: solution exr:pas-squares
(a) $2 \binom{m}{2} + \binom{m}{1} = m (m - 1) + m = m^2$.

(b) Add the equations of (a) for $m = 2, \dots, n$ and add $1^2 = 1$:
$$ 1^2 + 2^2 + \dots + n^2 = 1 + 2 \Bigl(\binom{2}{2} + \dots + \binom{n}{2}\Bigr) + \Bigl(\binom{2}{1} + \dots + \binom{n}{1}\Bigr). $$
By the hockey stick identity the first sum is $\binom{n + 1}{3}$. Also $1 + \binom{2}{1} + \dots + \binom{n}{1} = \binom{n + 1}{2}$. So the sum is $2 \binom{n + 1}{3} + \binom{n + 1}{2}$. With the formula,
$$ 2 \cdot \frac{(n + 1) n (n - 1)}{6} + \frac{(n + 1) n}{2} = \frac{n (n + 1)}{6} \bigl(2 (n - 1) + 3\bigr) = \frac{n (n + 1) (2n + 1)}{6}. $$

(c) $2 \binom{11}{3} + \binom{11}{2} = 2 \cdot 165 + 55 = 385$.
:::

::: hint exr:pas-fibonacci
In (b), let $\binom{m}{i} = 0$ when $i < 0$ or $i > m$. Check that Pascal's rule is then true for all whole numbers $i$ and all $m \ge 1$. Apply the rule to each term of $f(n)$.
:::

::: solution exr:pas-fibonacci
(a) $f(0) = 1$, $f(1) = 1$, $f(2) = 1 + 1 = 2$, $f(3) = 1 + 2 = 3$, $f(4) = 5$, $f(5) = 1 + 4 + 3 = 8$, $f(6) = 1 + 5 + 6 + 1 = 13$.

(b) Let $\binom{m}{i} = 0$ when $i < 0$ or $i > m$. Then Pascal's rule $\binom{m}{i} = \binom{m - 1}{i - 1} + \binom{m - 1}{i}$ is true for all whole numbers $i$ and $m \ge 1$: for $i = 0$ it says $1 = 0 + 1$, for $i = m$ it says $1 = 1 + 0$, and for $i < 0$ or $i > m$ it says $0 = 0 + 0$. With this, $f(n)$ is the sum of $\binom{n - j}{j}$ for $j = 0, 1, \dots, n - 1$, because each added term has $j > n - j$ and is 0. Apply the rule to each term:
$$ f(n) = \sum_{j = 0}^{n - 1} \binom{n - 1 - j}{j} + \sum_{j = 0}^{n - 1} \binom{n - 1 - j}{j - 1}. $$
The first sum is $f(n - 1)$. In the second sum the term $j = 0$ is 0. Put $i = j - 1$: the second sum is the sum of $\binom{n - 2 - i}{i}$ for $i = 0, \dots, n - 2$, and this is $f(n - 2)$. So $f(n) = f(n - 1) + f(n - 2)$.
:::

::: hint exr:pas-squares-sum
After $n$ steps a path is at a point $(k, n - k)$. Count the paths through this point with the multiplication principle.
:::

::: solution exr:pas-squares-sum
By @thm:pas-paths there are $\binom{2n}{n}$ lattice paths from $(0, 0)$ to $(n, n)$. Each path has $2n$ steps. After its first $n$ steps it is on the line $x + y = n$, at exactly one point $(k, n - k)$ with $0 \le k \le n$. So we sort the paths by $k$.

From $(0, 0)$ to $(k, n - k)$ there are $\binom{n}{k}$ paths. From $(k, n - k)$ to $(n, n)$ a path has $n - k$ steps R and $k$ steps U, so there are $\binom{n}{n - k} = \binom{n}{k}$ paths. By the multiplication principle, $\binom{n}{k}^2$ paths go through $(k, n - k)$. By the addition principle, the sum of these numbers for $k = 0, \dots, n$ is $\binom{2n}{n}$. For example, for $n = 3$: $1 + 9 + 9 + 1 = 20 = \binom{6}{3}$.
:::
