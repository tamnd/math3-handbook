---
title: Solutions
---

## Check yourself

::: answer chk:cmb-order
1. No. A group of 4 students is the same group in any order.
2. Yes. Ana as captain and Bo as vice captain differs from Bo as captain and Ana as vice captain.
3. No. The student answers the same set of 3 questions.
4. Yes. The visits happen one after the other, so two orders are two different plans.
:::

::: answer chk:cmb-formula
1. $\{A, B, C\}$, $\{A, B, D\}$, $\{A, C, D\}$, $\{B, C, D\}$. There are 4, one for each letter that is left out.
2. $\binom{8}{3} = \frac{8 \cdot 7 \cdot 6}{6} = 56$ and $\binom{12}{2} = \frac{12 \cdot 11}{2} = 66$.
3. $\binom{20}{4} = \frac{20 \cdot 19 \cdot 18 \cdot 17}{24} = 4845$.
4. YNNYYN matches $\{1, 4, 5\}$, and $\{2, 3\}$ matches NYYNNN.
:::

::: answer chk:cmb-symmetry
1. $\binom{50}{48} = \binom{50}{2} = 1225$ and $\binom{15}{12} = \binom{15}{3} = 455$.
2. To choose the 7 toppings is to choose the 3 toppings that you leave out. So there are $\binom{10}{7} = \binom{10}{3} = 120$ ways.
3. $1 + 5 + 10 + 10 + 5 + 1 = 32 = 2^5$.
4. For $n = 7$, the numbers $k$ and $7 - k$ have different parity, and $\binom{7}{k} = \binom{7}{7 - k}$. So the subsets with an odd number of elements are as many as those with an even number. Together they are $2^7 = 128$, so there are 64 of each.
:::

::: answer chk:cmb-mixed
1. $\binom{8}{3} \binom{7}{2} = 56 \cdot 21 = 1176$.
2. $\binom{10}{2} = 45$ segments and $\binom{10}{3} = 120$ triangles.
3. There are $\binom{12}{2} = 66$ segments between two vertices, and 12 of them are sides. So there are 54 diagonals.
4. $2 \binom{6}{2} = 2 \cdot 15 = 30$ and $6 \binom{5}{1} = 6 \cdot 5 = 30$.
:::

::: answer chk:cmb-stars
1. $\binom{5 + 2}{2} = \binom{7}{2} = 21$.
2. $\binom{4}{2} = 6$.
3. $\binom{8 + 3}{3} = \binom{11}{3} = 165$.
4. Share 10 loaves among 3 kinds: $\binom{12}{2} = 66$.
:::

## Exercises

::: solution exr:cmb-compute
$\binom{7}{3} = 35$, $\binom{9}{0} = 1$, $\binom{11}{9} = \binom{11}{2} = 55$ and $\binom{20}{1} = 20$.
:::

::: solution exr:cmb-books
(a) The order does not matter: $\binom{9}{3} = 84$. (b) The order on the shelf matters: $9 \cdot 8 \cdot 7 = 504$. Note that $504 = 84 \cdot 3!$.
:::

::: solution exr:cmb-choir
$\binom{12}{5} = 792$.
:::

::: solution exr:cmb-handshakes
A handshake is a set of 2 people, so there are $\binom{20}{2} = 190$.
:::

::: solution exr:cmb-bits
A string is fixed by the 3 places of the digits 1, so there are $\binom{8}{3} = 56$.
:::

::: solution exr:cmb-toppings
$\binom{8}{3} = 56$ pizzas have exactly 3 toppings. With at most 3 toppings there are $\binom{8}{0} + \binom{8}{1} + \binom{8}{2} + \binom{8}{3} = 1 + 8 + 28 + 56 = 93$.
:::

::: solution exr:cmb-committee
$\binom{8}{3} \binom{6}{2} = 56 \cdot 15 = 840$. With at least 4 women, the committee has 4 women and 1 man or 5 women: $\binom{8}{4} \binom{6}{1} + \binom{8}{5} = 70 \cdot 6 + 56 = 476$.
:::

::: solution exr:cmb-two-pairs
The two ranks of the pairs form a set, because the two pairs have the same role: $\binom{13}{2} = 78$ ways. Each pair takes 2 of the 4 cards of its rank: $6 \cdot 6 = 36$ ways. The last card is any of the $52 - 8 = 44$ cards of the other 11 ranks. So there are $78 \cdot 36 \cdot 44 = 123\,552$ hands.
:::

::: solution exr:cmb-points
Each line through two of the points contains no third point, so the lines match the pairs of points: $\binom{12}{2} = 66$. Each set of three points is the set of vertices of one triangle: $\binom{12}{3} = 220$.
:::

::: solution exr:cmb-diagonals
There are $\binom{n}{2} = \frac{n (n - 1)}{2}$ segments between two vertices, and $n$ of them are sides. So there are $\frac{n (n - 1)}{2} - n = \frac{n (n - 3)}{2}$ diagonals. From $n (n - 3) = 70 = 10 \cdot 7$ we get $n = 10$.
:::

::: solution exr:cmb-pairs
The person whose name comes first in the alphabet has 5 options for a partner. Of the 4 other people, the one whose name comes first has 3 options. The last two people form the last pair. So there are $5 \cdot 3 \cdot 1 = 15$ ways.
:::

::: solution exr:cmb-sweets
First give 2 sweets to each child. Then share the other 4 sweets freely among the 4 children: $\binom{4 + 3}{3} = \binom{7}{3} = 35$ ways.
:::

::: hint exr:cmb-gaps
Write the subset as $a < b < c$. Look at the numbers $a$, $b - 1$ and $c - 2$.
:::

::: solution exr:cmb-gaps
Let $a < b < c$ be a subset with no two numbers that follow each other, so $b \ge a + 2$ and $c \ge b + 2$. Then $a < b - 1 < c - 2$ are three different numbers from 1 to 8. Conversely, for three numbers $x < y < z$ from 1 to 8, the numbers $x$, $y + 1$, $z + 2$ form a subset of the right kind. This match is one to one, so the answer is $\binom{8}{3} = 56$.
:::

::: hint exr:cmb-boys-girls
A pair of students has two boys, two girls, or one boy and one girl.
:::

::: solution exr:cmb-boys-girls
The class has $m + n$ students, so it has $\binom{m + n}{2}$ pairs. Sort the pairs into three cases. There are $\binom{m}{2}$ pairs of two boys and $\binom{n}{2}$ pairs of two girls. A pair of one boy and one girl is fixed by the boy, $m$ ways, and the girl, $n$ ways, so there are $mn$ such pairs. The cases do not overlap, so by @thm:mpr-addition the two counts agree.
:::

::: hint exr:cmb-dice
A result is fixed by how many dice show 1, how many show 2, and so on up to 6.
:::

::: solution exr:cmb-dice
A result is a list $(x_1, \dots, x_6)$ of whole numbers $x_j \ge 0$ with sum 3, where $x_j$ dice show the number $j$. By @thm:cmb-stars with $n = 3$ and $k = 6$ there are $\binom{8}{5} = 56$ results.
:::

::: hint exr:cmb-weighted-sum
A club has $n$ members. Count the committees of any size with one member as the chair. Use @prop:cmb-chair, or choose the chair first.
:::

::: solution exr:cmb-weighted-sum
Count the pairs (committee, chair), where a committee is a subset of $k \ge 1$ of the $n$ members and the chair is one of its members. For each $k$ there are $k \binom{n}{k}$ such pairs, so the total is the sum on the left. Now choose the chair first, in $n$ ways. The other members of the committee form any subset of the $n - 1$ other people, and by @thm:mpr-subsets there are $2^{n - 1}$ subsets. So the total is also $n \cdot 2^{n - 1}$.
:::
