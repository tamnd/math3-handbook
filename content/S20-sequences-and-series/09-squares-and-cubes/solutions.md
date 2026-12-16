---
title: Solutions
---

## Check yourself

::: answer chk:sqc-squares-guess
1. $P_{11} = 385 + 121 = 506$, and $\frac{11 \cdot 12 \cdot 23}{6} = 506$.
2. $\frac{P_{12}}{T_{12}} = \frac{650}{78} = \frac{25}{3}$. Yes, and $25 = 2 \cdot 12 + 1$.
3. $\frac{50 \cdot 51 \cdot 101}{6} = 42\,925$.
4. Yes: $P_{15} = \frac{15 \cdot 16 \cdot 31}{6} = 1240$.
:::

::: answer chk:sqc-squares-proof
1. $P_{30} = \frac{30 \cdot 31 \cdot 61}{6} = 9455$.
2. $P_{30} - P_{20} = 9455 - 2870 = 6585$.
3. $B(5, 2) = 5 - (5 - 2) = 2$.
4. $3 \cdot 91 = 273$ and $13 \cdot 21 = 273$.
:::

::: answer chk:sqc-telescoping
1. $6^3 - 5^3 = 91$ and $75 + 15 + 1 = 91$.
2. By folding, $11^3 - 1 = 1330$. By the rules, $3 \cdot 385 + 3 \cdot 55 + 10 = 1330$.
3. $\frac{1000}{3} < 385 < \frac{1331}{3}$, that is $333\frac13 < 385 < 443\frac23$.
4. By @prop:sqc-bounds, the sum is less than $\frac{101^3}{3} < 343\,434$. So $350\,000$ is larger.
:::

::: answer chk:sqc-cubes
1. $T_{20}^2 = 210^2 = 44\,100$.
2. $43, 45, 47, 49, 51, 53, 55$. Their sum is $7 \cdot 49 = 343 = 7^3$.
3. $C_{10} - C_5 = 3025 - 225 = 2800$.
4. $C_n = T_n^2$ is a square for every $n$. $P_n$ is not: $P_2 = 5$.
:::

::: answer chk:sqc-mixed
1. $\frac{10 \cdot 11 \cdot 12}{3} = 440$.
2. $\mathrm{Te}_{10} = 220$ and $\mathrm{Te}_9 = 165$. The difference is $55 = T_{10}$.
3. $385 - 2 \cdot 55 = 275$.
4. $P_9 = 285 = 165 + 120 = \mathrm{Te}_9 + \mathrm{Te}_8$.
:::

## Exercises

::: solution exr:sqc-compute
(a) $\frac{15 \cdot 16 \cdot 31}{6} = 1240$. (b) $T_{15}^2 = 120^2 = 14\,400$. (c) $P_{30} - P_{20} = 9455 - 2870 = 6585$.
:::

::: solution exr:sqc-oranges
(a) $P_{12} = 650$. (b) The bottom five layers are the layers 8 to 12, so they hold $P_{12} - P_7 = 650 - 140 = 510$ oranges.
:::

::: solution exr:sqc-rules
(a) $P_{20} - T_{20} = 2870 - 210 = 2660$. (b) $(2k + 1)^2 = 4k^2 + 4k + 1$, so the sum is $4 \cdot 385 + 4 \cdot 55 + 10 = 1770$. (c) $C_6 - 6T_6 = 441 - 126 = 315$.
:::

::: solution exr:sqc-find-n
(a) $P_{11} = \frac{11 \cdot 12 \cdot 23}{6} = 506$, so 11 layers. (b) $T_n^2 = 2025 = 45^2$, so $T_n = 45$ and $n = 9$.
:::

::: solution exr:sqc-row-six
(a) Row 6 starts at $36 - 6 + 1 = 31$: $31 + 33 + 35 + 37 + 39 + 41 = 216 = 6^3$. (b) Row 9 ends at $81 + 9 - 1 = 89$, and row 10 holds 91 to 109. So 99 is in row 10.
:::

::: solution exr:sqc-tetra-count
(a) $T_8 = 36$. (b) $\mathrm{Te}_8 = \frac{8 \cdot 9 \cdot 10}{6} = 120$. (c) $\mathrm{Te}_{10} = \frac{10 \cdot 11 \cdot 12}{6} = 220$, so 10 layers.
:::

::: solution exr:sqc-even-squares
$\sum_{k=1}^{n} (2k)^2 = 4P_n = \frac{2n(n + 1)(2n + 1)}{3}$. For $n = 3$: $4 + 16 + 36 = 56 = \frac{2 \cdot 3 \cdot 4 \cdot 7}{3}$.
:::

::: solution exr:sqc-odd-induction
Base case: $1 = \frac{1 \cdot 1 \cdot 3}{3}$. Induction step: by the induction hypothesis the sum up to $(2n + 1)^2$ is
$$ \frac{n(2n - 1)(2n + 1)}{3} + (2n + 1)^2 = \frac{(2n + 1)(2n^2 + 5n + 3)}{3} = \frac{(n + 1)(2n + 1)(2n + 3)}{3}, $$
which is the formula for $n + 1$.
:::

::: solution exr:sqc-rect-pile
(a) $\sum_{k=1}^{n} k(k + 1) = \frac{n(n + 1)(n + 2)}{3}$ by @prop:sqc-neighbours. (b) $n = 5$: $\frac{5 \cdot 6 \cdot 7}{3} = 70$.
:::

::: solution exr:sqc-chessboard
A square of side $k$ has its lower left corner at $n - k + 1$ places in each direction, so there are $(n - k + 1)^2$ such squares. For $k = 1, \dots, n$ these are $n^2, (n - 1)^2, \dots, 1^2$, so the total is $P_n$. A chessboard has $P_8 = 204$ squares.
:::

::: solution exr:sqc-odd-cubes
The even cubes are $(2k)^3 = 8k^3$. So the sum is $C_{2n} - 8C_n = n^2(2n + 1)^2 - 2n^2(n + 1)^2 = n^2\left(4n^2 + 4n + 1 - 2n^2 - 4n - 2\right) = n^2(2n^2 - 1)$.
:::

::: solution exr:sqc-reverse-product
The term is $k(n + 1 - k) = (n + 1)k - k^2$. The sum is $(n + 1)T_n - P_n = \frac{n(n + 1)}{6}\left(3(n + 1) - (2n + 1)\right) = \frac{n(n + 1)(n + 2)}{6}$. For $n = 4$: $4 + 6 + 6 + 4 = 20$.
:::

::: solution exr:sqc-cubes-fold
Folding gives $(n + 1)^4 - 1 = 4C_n + 6P_n + 4T_n + n$. So $4C_n = (n + 1)^4 - (n + 1) - n(n + 1)(2n + 1) - 2n(n + 1)$. Take out $n + 1$: the bracket is $n^3 + 3n^2 + 3n - 2n^2 - n - 2n = n^3 + n^2$. So $C_n = \frac{n^2(n + 1)^2}{4} = T_n^2$.
:::

::: solution exr:sqc-cube-bounds
The sum is $\frac{n^2(n + 1)^2}{4}$. Since $n^2 < (n + 1)^2$, it lies between $\frac{n^2 \cdot n^2}{4}$ and $\frac{(n + 1)^2(n + 1)^2}{4}$.
:::

::: solution exr:sqc-three-neighbours
$k(k + 1)(k + 2) = k^3 + 3k^2 + 2k$, so the sum is $C_n + 3P_n + 2T_n = \frac{n(n + 1)}{4}\left(n(n + 1) + 2(2n + 1) + 4\right)$. The bracket is $n^2 + 5n + 6 = (n + 2)(n + 3)$.
:::

::: hint exr:sqc-fourth
Folding gives $(n + 1)^5 - 1 = 5\sum k^4 + 10C_n + 10P_n + 5T_n + n$. Solve for $\sum k^4$ and check your result for $n = 1, 2, 3$: the sums are 1, 17, 98.
:::

::: hint exr:sqc-rectangles
A rectangle is fixed by two of the $n + 1$ lines down and two of the $n + 1$ lines across. Count the pairs of lines down: with the left line at $i$, there are $n - i$ choices for the right line. So there are $T_n$ pairs, and $T_n^2$ rectangles.
:::

::: hint exr:sqc-spread
Expand: $(k - m)^2 = k^2 - 2mk + m^2$. The sum is $P_n - (n + 1)T_n + n\,m^2$. Take out the factor $\frac{n(n + 1)}{12}$.
:::
