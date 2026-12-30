---
title: Solutions
---

## Check yourself

::: answer chk:gau-story
1. It says only that the class had to add an arithmetic series. It does not give the numbers or the method.
2. $\frac{60 \cdot 61}{2} = 1830$.
3. As a difference: $\frac{200 \cdot 201}{2} - \frac{100 \cdot 101}{2} = 20\,100 - 5050 = 15\,050$. With two rows: there are 100 numbers and each column adds up to $101 + 200 = 301$, so the sum is $\frac{100 \cdot 301}{2} = 15\,050$.
4. The numbers 7 and $21 - 7 = 14$.
:::

::: answer chk:gau-triangular
1. $T_{12} = 78$ and $T_{13} = 91$, and $78 + 91 = 169 = 13^2$.
2. Two staircases of $T_n$ squares fill a rectangle of $n$ columns and $n + 1$ rows, so one staircase is half of $n(n + 1)$.
3. $8 \cdot 300 + 1 = 2401 = 49^2$, so $300 = T_{24}$. $8 \cdot 400 + 1 = 3201$ lies between $56^2 = 3136$ and $57^2 = 3249$, so 400 is not a triangle number.
4. $289 = 17^2$ and $\frac{17 - 1}{2} = 8$, so $36 = T_8$.
:::

::: answer chk:gau-arith-series
1. The step is 4 and $\frac{98 - 2}{4} = 24$, so there are 25 terms. The sum is $\frac{25 \cdot 100}{2} = 1250$.
2. $S_{20} = \frac{20(14 + 19 \cdot 4)}{2} = 10 \cdot 90 = 900$.
3. $a_1 = S_1 = 7$ and $d = 2 \cdot 2 = 4$, so $a_{10} = 7 + 9 \cdot 4 = 43$.
4. $\frac{497 - 12}{5} + 1 = 97 + 1 = 98$ terms.
:::

::: answer chk:gau-odd
1. $30^2 = 900$ and $30 \cdot 31 = 930$.
2. 51 is the 26th odd number and 99 is the 50th, so the sum is $50^2 - 25^2 = 2500 - 625 = 1875$.
3. $4.9 \cdot 25 = 122.5$ m in all, and $4.9 \cdot 9 = 44.1$ m in the fifth second.
4. It has 6 squares on top, 6 at the side and 1 in the corner: 13 squares, the 7th odd number.
:::

::: answer chk:gau-backwards
1. $T_{31} = 496$ and $T_{32} = 528$, so 32 terms.
2. $S_n = \frac{n(10 + 2(n - 1))}{2} = n(n + 4) = 192$ gives $(n - 12)(n + 16) = 0$, so $n = 12$.
3. $n(n - 1) = 90$, so 10 people.
4. $n(n - 3) = 60$ gives $n^2 - 3n - 60 = 0$, with the discriminant $249$. It is not a square, so no polygon has 30 diagonals.
:::

## Exercises

::: solution exr:gau-whole
(a) $\frac{80 \cdot 81}{2} = 3240$. (b) $\frac{250 \cdot 251}{2} = 31\,375$. (c) 40 terms with the column sum $41 + 80 = 121$: $\frac{40 \cdot 121}{2} = 2420$.
:::

::: solution exr:gau-series
(a) $\frac{99 - 4}{5} + 1 = 20$ terms, sum $\frac{20 \cdot 103}{2} = 1030$. (b) $\frac{100 - 1}{3} + 1 = 34$ terms, sum $\frac{34 \cdot 101}{2} = 1717$. (c) $\frac{40 + 12}{4} + 1 = 14$ terms, sum $\frac{14 \cdot 28}{2} = 196$.
:::

::: solution exr:gau-step
$S_{25} = \frac{25(12 + 24 \cdot 5)}{2} = \frac{25 \cdot 132}{2} = 1650$. $S_{15} = \frac{15(-6 + 14 \cdot (-2))}{2} = \frac{15 \cdot (-34)}{2} = -255$.
:::

::: solution exr:gau-which-triangle
$8m + 1$ is 841, 1225, 1601 and 2601. The squares are $29^2$, $35^2$ and $51^2$, so $105 = T_{14}$, $153 = T_{17}$ and $325 = T_{25}$. 1601 lies between $40^2$ and $41^2$, so 200 is not a triangle number.
:::

::: solution exr:gau-odd-three
(a) 100 odd numbers: $100^2 = 10\,000$. (b) $100 \cdot 101 = 10\,100$. (c) $3(1 + 2 + \dots + 33) = 3 \cdot 561 = 1683$.
:::

::: solution exr:gau-stadium
The last row has $30 + 24 \cdot 2 = 78$ seats. In all, $\frac{25(30 + 78)}{2} = 1350$ seats.
:::

::: solution exr:gau-clock
In 12 hours it strikes $T_{12} = 78$ times, so in a day $2 \cdot 78 = 156$ times.
:::

::: solution exr:gau-two-terms
From $a_5$ to $a_{12}$ there are 7 steps, so $7d = 28$ and $d = 4$. Then $a_1 = 17 - 4 \cdot 4 = 1$, $a_{20} = 77$ and $S_{20} = \frac{20 \cdot 78}{2} = 780$.
:::

::: solution exr:gau-from-sums
By @prop:gau-quadratic with $p = 5$ and $q = -2$: $a_1 = 3$, $d = 10$ and $a_n = 10n - 7$.
:::

::: solution exr:gau-constant
$a_1 = S_1 = 3$, $a_2 = S_2 - S_1 = 4$ and $a_3 = S_3 - S_2 = 6$. The gaps 1 and 2 differ, so the sequence is not arithmetic. @prop:gau-quadratic needs sums with no constant term. Here $a_n = 2n$ for $n \ge 2$, but $a_1 = 3$ and not 2: the constant 1 goes into the first term.
:::

::: solution exr:gau-pass
$S_n = \frac{n(4 + 3(n - 1))}{2} = \frac{n(3n + 1)}{2}$. From $3n^2 + n - 2000 = 0$ the positive root is $\frac{-1 + \sqrt{24\,001}}{6} \approx 25.65$. So $n = 26$: $S_{25} = 950$ and $S_{26} = 1027$.
:::

::: solution exr:gau-saving
$S_n = \frac{n(20 + 5(n - 1))}{2} = \frac{5n(n + 3)}{2}$. From $n^2 + 3n - 400 = 0$ the positive root is $\frac{-3 + \sqrt{1609}}{2} \approx 18.6$. So after 19 weeks: $S_{18} = 945$ and $S_{19} = 1045$.
:::

::: solution exr:gau-league
Each of the $\frac{n(n - 1)}{2}$ pairs of teams plays twice, so there are $n(n - 1)$ games: 380 for 20 teams. From $n^2 - n - 240 = 0$ we get $(n - 16)(n + 15) = 0$, so 16 teams.
:::

::: solution exr:gau-largest-sum
The terms are $a_n = 53 - 3n$. They are positive up to $a_{17} = 2$, and $a_{18} = -1$. So $S_{17} = \frac{17(50 + 2)}{2} = 442$ is the largest. $S_n = \frac{n(103 - 3n)}{2}$ is negative when $3n > 103$, so first for $n = 35$.
:::

::: solution exr:gau-middle
With $n = 2m + 1$ terms, $a_1$ and $a_n$ are $m$ steps below and above $a_{m + 1}$, so $a_1 + a_n = 2a_{m + 1}$. By @thm:gau-sum, $S_n = \frac{n \cdot 2a_{m + 1}}{2} = n a_{m + 1}$. For 7 terms with the middle term 13 the sum is $7 \cdot 13 = 91$, as in @fig:gau-balance.
:::

::: hint exr:gau-consecutive
With $k$ terms from $a$ on, the sum is $\frac{k(2a + k - 1)}{2}$. So $k(2a + k - 1) = 200$, and the two factors have different parity. For 64 the product is 128, which has no odd factor greater than 1.
:::

::: hint exr:gau-digits
Write the numbers 0 to 99 with two digits, from 00 to 99. Pair each number with the number that makes 99 with it, such as 27 and 72. The digits of each pair add up to 18.
:::

::: hint exr:gau-nine
Show that $9T_n + 1 = T_{3n + 1}$. For the second question compare $25T_n + 3$ with $T_{5n + 2}$.
:::
