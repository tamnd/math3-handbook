---
title: Solutions
---

## Check yourself

::: answer chk:php-boxes
1. Take $0, 1, 2, 3, 4, 5, 15$. The pair $5, 15$ lies in the box $\{5\}$, with sum 20 and difference 10. No other pair works: the pairs inside $0, \dots, 5$ have sums and differences from 1 to 9, and 15 with one of $0, \dots, 4$ gives sums from 15 to 19 and differences from 11 to 15.
2. A nonempty subset holds at least one number, and each number is at least 10. The ten numbers are different, so the largest is at most 99, the next at most 98, and so on. So the sum of all ten is at most $99 + 98 + \dots + 90 = 945$, and every subset has a sum at most that.
3. $17 = 10001$ in base 2, with the bits 0 and 4, so the mask holds the first and the fifth numbers, 12 and 45. $32 = 100000$ in base 2, with the bit 5, the sixth number 57.
:::

::: answer chk:php-averages
1. Row by row, $1, 2, 3$ above $4, 5, 6$ above $7, 8, 9$, the largest difference of neighbours is 3. The path from 1 to 9 has at most $2 + 2 = 4$ steps, so the argument gives a difference of at least $8/4 = 2$. By @exr:php-board-n the truth is 3.
2. The partial sums are $P_0, \dots, P_4 = 0, 1, -1, 0, 1$. The least of $P_0, \dots, P_3$ is $-1$, at place 2 only. From the start 2 the partial sums are $1, 2, 3, 1$, all positive.
3. Six problems give the bound $6 \cdot 2 = 12$ for the cells of a row with boy-light problems. Since $12 < 21$, each girl solved a boy-heavy problem, and then the light problems fill at most 10 cells. The number 21 also gives $21 - 10 = 11$ cells, more than half of the row, so that $231 + 231 > 441$.
:::

::: answer chk:php-area
1. Four points in one small square need more than $3 \cdot 25$ points, so 76 points.
2. Take the six open squares $(a + 0.05, a + 0.95) \times (b + 0.05, b + 0.95)$ for $(a, b)$ equal to $(0, 0)$, $(-1, -1)$, $(1, 0)$, $(-2, -1)$, $(0, 1)$ and $(-1, -2)$. The map $p \mapsto -p$ takes the square of $(a, b)$ to the square of $(-a - 1, -b - 1)$, so the union is symmetric. Its area is $6 \cdot 0.81 = 4.86$, and it holds no lattice point at all.
3. The rectangle of all $(x, y)$ with $-3 < x < 3$ and $0.1 < y < 0.9$ is convex with area $4.8$. No integer lies between $0.1$ and $0.9$, so it holds no lattice point.
:::

::: answer chk:php-remainders
1. The remainders modulo 3 are $1, 1, 1, 2, 2$. Only two remainders occur, and the remainder 1 occurs three times: $1 + 4 + 7 = 12$.
2. It needs 513 pairs. Before the 513th pair it needs 513 elements, after $2 \cdot 512 = 1024$ elements were set aside, so $1024 + 513 = 1537$ elements are enough.
3. A pair gives a product $a b = c^2$, a square of two elements. The problem asks for four elements with a fourth power as product, and a square is not a fourth power in general. So the squares themselves must be paired, by their roots.
:::

::: answer chk:php-schur
1. The first colour holds $1, 4, 7$ and the second holds $2, 3, 5, 6, 8$. In the second colour $2 + 3 = 5$. The first colour has no such triple, since two numbers with remainder 1 have a sum with remainder 2.
2. The set $S_1$ was chosen so that, if we did not stop, no edge inside it has colour 1. So the edges inside $S_1$ have the five colours 2 to 6.
3. The chain needs $16$ edges at the first vertex: $\lceil 16/3 \rceil = 6$, then $\lceil 5/2 \rceil = 3$, and three vertices whose edges avoid two colours. So 17 vertices, that is, the members $1, \dots, 16$.
:::

::: answer chk:php-patterns
1. The longest increasing subsequences have length 5, for example $3, 4, 5, 6, 8$. The longest decreasing subsequence is $9, 8, 7$, of length 3. With $9 = 4 \cdot 2 + 1$ terms, the theorem with $r = 4$ and $s = 2$ promises an increasing subsequence of length 5 or a decreasing one of length 3, and here both occur.
2. The slopes are $1$, $3$ and $5$, and they increase. Points on the graph of $y = -x^2$ have decreasing slopes, so any $n$ of them form an $n$-cap.
3. By the count, $\lvert T \rvert \ge f(k, l - 1) \ge 2$.
:::

## Exercises

::: solution exr:php-name-boxes
(a) The objects are the integers, the boxes are the $n$ remainders modulo $n$. Two integers with the same remainder differ by a multiple of $n$.

(b) The objects are the five points. The box of $(a, b)$ is the pair of parities of $a$ and $b$, and there are four boxes. Two points $(a, b)$ and $(c, d)$ in one box have $a + c$ and $b + d$ even, so the midpoint $\bigl(\frac{a+c}2, \frac{b+d}2\bigr)$ is a lattice point.

(c) The objects are the 51 numbers, and the boxes are the 50 pairs $\{1, 2\}, \{3, 4\}, \dots, \{99, 100\}$. Two numbers in one box are consecutive. A common divisor of $m$ and $m + 1$ divides their difference 1, so it is 1.
:::

::: solution exr:php-egz-sharp
(a) Three of the four numbers take at least one 0 and at least one 1, so their sum is 1 or 2.

(b) If $x$ has remainder 0, take $0, 0, x$. If it has remainder 1, take $1, 1, x$, with sum of remainder $3$. If it has remainder 2, take $0, 1, x$, with sum of remainder $3$.
:::

::: solution exr:php-triangle-area
As in @ex:php-fifty-one, three of the points lie in a small square of side $\frac15$ and area $\frac{1}{25}$. Their triangle lies in that square, so it remains to show that a triangle inside a square of side $s$ has area at most $s^2/2$. Draw the horizontal line through the corner of the triangle whose height is between the other two. It cuts the triangle into two triangles with a common horizontal side of length $w \le s$, and heights $h_1$ and $h_2$ over that side with $h_1 + h_2 \le s$. The area is $\frac12 w (h_1 + h_2) \le \frac12 s^2$. With $s = \frac15$ the area is at most $\frac{1}{50}$.
:::

::: solution exr:php-nine-numbers
(a) Nine numbers have $2^9 - 1 = 511$ nonempty subsets. Their sums lie between 10 and $91 + 92 + \dots + 99 = 855$, so there are 846 boxes, more than the objects. The pigeonhole principle says nothing.

(b) With $k$ numbers from 1 to 100, the sums lie between 1 and $100 + 99 + \dots + (101 - k) = k(201 - k)/2$. For $k = 10$ there are 955 boxes and 1023 objects, and the count works. For $k = 9$ there are 864 boxes and only 511 objects. So $k = 10$ is the least.
:::

::: solution exr:php-schur-three
(a) Make the complete graph on $0, 1, \dots, 16$, with the edge $\{i, j\}$ in the colour of the country of $\lvert i - j \rvert$. A vertex has 16 edges in 3 colours, so 6 of them share a colour; let $S_1$ be their far ends. If no edge inside $S_1$ has that colour, a vertex of $S_1$ has 5 edges in 2 colours, and 3 of them share a colour; let $S_2$ be their far ends. If no edge inside $S_2$ has either colour, its three edges have the third colour. In every case there is a triangle $i < j < k$ of one colour, and $j - i$, $k - j$ and $k - i$ are members of one country with $(j - i) + (k - j) = k - i$.

(b) In the three classes each class is sum-free, as D1 checked (@ex:ram-schur-check). Give the members of each class to one country. Then no member's number is a sum of two numbers of the same country, or twice one. So 13 members are not enough.
:::

::: solution exr:php-cycle-small
(a) The starts $0, 1, 2, 3, 4$ give the partial sums $1, 2, 1, 2, 1$; then $1, 0, \dots$; then $-1, \dots$; then $1, 0, \dots$; then $-1, \dots$. Only the start 0 works. The partial sums $P_0, \dots, P_4$ are $0, 1, 2, 1, 2$, with the least value 0 only at place 0, as the lemma says.

(b) Take the last place $s$ where $P_0, \dots, P_{n-1}$ is least. As in the proof of @lem:php-cycle, now with $P_{k+n} = P_k$, all $P_{s+m} \ge P_s$. For $1, -1, 1, -1$ the partial sums $P_0, \dots, P_3$ are $0, 1, 0, 1$, and the starts 0 and 2 both give $1, 0, 1, 0$.
:::

::: solution exr:php-cycle-count
There are $\binom{2n+1}{n}$ sequences with $n + 1$ terms $+1$ and $n$ terms $-1$, and each has sum 1. Suppose that the rotation by $d$ places, with $0 < d < 2n + 1$, gives the same sequence. Then the rotation by $g = \gcd(d, 2n + 1)$ places does too, since $g$ is an integer combination of $d$ and $2n + 1$. So the sequence is made of $(2n + 1)/g$ copies of its first $g$ terms, and its sum 1 is a multiple of $(2n + 1)/g > 1$. That is impossible. So the $2n + 1$ rotations of a sequence are different, and the sequences fall into classes of $2n + 1$. By @lem:php-cycle, exactly one sequence of each class has all partial sums positive. So there are $\binom{2n+1}{n}/(2n + 1)$ of them. For $n = 2$ the count is $10/5 = 2$, and the two sequences are $+1, +1, +1, -1, -1$ and $+1, +1, -1, +1, -1$.
:::

::: solution exr:php-distinct-sums
Let $M$ be the largest number. The $2^n$ sums are integers from 0 to $nM$, and they are different, so $2^n \le nM + 1$, and $M \ge (2^n - 1)/n$. For ten numbers this gives $M \ge 1023/10$, so $M \ge 103$. So ten two-digit numbers have two different subsets with the same sum, and removing the common part gives @prop:php-equal-sums. For eight numbers the bound is $255/8 < 32$, and the eight numbers of Section 1 have the largest number 99.
:::

::: solution exr:php-egz-six
Among any three integers two have an even sum. From the 11 integers take such a pair, set it aside, and repeat while at least three integers remain. This gives pairs from 11, 9, 7, 5 and 3 integers, so five disjoint pairs, with sums $2b_1, \dots, 2b_5$. By the case $n = 3$, three of the five numbers $b_i$ have a sum $3c$. The six integers of those three pairs have the sum $2 \cdot 3c = 6c$.
:::

::: solution exr:php-chess
The 11 weeks have 77 days, and she plays at most $11 \cdot 12 = 132$ games. Let $a_i$ be the number of games in the first $i$ days. Then $1 \le a_1 < a_2 < \dots < a_{77} \le 132$, since she plays every day. Also $22 \le a_1 + 21 < \dots < a_{77} + 21 \le 153$. These are 154 numbers from 1 to 153, so two are equal. Two numbers of the same list differ, so $a_j = a_i + 21$ for some $i$ and $j$, and then $j > i$. On the days $i + 1, \dots, j$ she plays $a_j - a_i = 21$ games.
:::

::: solution exr:php-chain-space
Sort the points by $x$, and read their $y$-coordinates. This is a sequence of $n^4 + 1 = n^2 \cdot n^2 + 1$ distinct numbers, so by @thm:erdos-szekeres with $r = s = n^2$ it has a monotone subsequence of length $n^2 + 1$. Keep those points, still sorted by $x$, and read their $z$-coordinates. By the theorem with $r = s = n$, there is a monotone subsequence of length $n + 1$. Its points have monotone $z$-coordinates, and their $y$-coordinates are monotone, since they are part of a monotone sequence.
:::

::: solution exr:php-subsetsum-run
Replace `randomTwoDigit` by a function that returns ten different numbers from 1 to 100. The sums of nonempty subsets lie between 1 and $91 + \dots + 100 = 955$, so the proof says that the program stops within $956$ subsets. In one run of 5000 random sets, the most was 192 subsets, so the bound is again far from tight. The reason is the same as in @fig:php-opening: the sums of the subsets crowd into the middle of the range, and most of them repeat.
:::

::: solution exr:php-ellipse
The ellipse has half axes $\sqrt c$ and $\sqrt{c/5}$, so its area is $\pi c/\sqrt5$. It is convex and symmetric about the origin, so the theorem applies when $\pi c/\sqrt5 > 4$, that is, $c > 4\sqrt5/\pi \approx 2.85$. In truth the point $(1, 0)$ lies in the ellipse once $c > 1$. For $c \le 1$ no lattice point other than the origin lies in it, since such a point has $x^2 + 5y^2 \ge 1$. The theorem gives a correct but rough answer here, because the ellipse is not the best shape for its lattice points.
:::

::: solution exr:php-imo2001-p4
Add $S(a)$ over all $n!$ permutations. For a fixed place $i$, each value $j$ stands at the place $i$ in $(n - 1)!$ permutations, so the sum of $a_i$ over all permutations is $(n - 1)! (1 + 2 + \dots + n) = n! \cdot \frac{n + 1}{2}$. Since $n$ is odd, $\frac{n+1}{2}$ is an integer, and
$$ \sum_a S(a) = \sum_{i=1}^n k_i \cdot n! \cdot \frac{n + 1}{2} \equiv 0 \pmod{n!} . $$
Now suppose that no two of the $n!$ numbers $S(a)$ have the same remainder modulo $n!$. Then their remainders are $0, 1, \dots, n! - 1$ in some order, and their sum has the remainder of
$$ 0 + 1 + \dots + (n! - 1) = \frac{n!}{2} (n! - 1) \equiv -\frac{n!}{2} \equiv \frac{n!}{2} \pmod{n!} , $$
since $n!$ is even. But $\frac{n!}{2}$ is not divisible by $n!$, a contradiction. So two permutations $b \ne c$ have the same remainder, and $n!$ divides $S(b) - S(c)$.
:::

::: solution exr:php-egz-product
Take $2mn - 1$ integers. While at least $2n - 1$ of them remain, take $n$ of them with a sum divisible by $n$, and set them aside. Before the $k$-th group, $2mn - 1 - (k - 1)n$ integers remain, and this is at least $2n - 1$ for $k \le 2m - 1$. So we get $2m - 1$ disjoint groups with sums $n b_1, \dots, n b_{2m-1}$. By the theorem for $m$, there are $m$ of the numbers $b_i$ whose sum is $mc$. The $mn$ integers of those $m$ groups have the sum $n \cdot mc$, divisible by $mn$.
:::

::: solution exr:php-blichfeldt-k
Cut $R$ by the unit cells and move the pieces into the cell $[0, 1) \times [0, 1)$, as in the proof of @thm:php-blichfeldt. For a point $z$ of the cell, let $c(z)$ be the number of moved pieces that hold $z$. If $c(z) \le k$ for every $z$, then the pieces have total area at most $k$ times the area of the cell, that is, at most $k$. Their total area is the area of $R$, more than $k$. So some $z$ lies in $k + 1$ moved pieces, from the cells with lower left corners $u_0, \dots, u_k$, all different. The points $z + u_0, \dots, z + u_k$ lie in $R$, they are different, and any two differ by a lattice point $u_i - u_j$.
:::

::: solution exr:php-tangent
Write the seven numbers as $\tan t_1, \dots, \tan t_7$ with $t_i$ in the open interval $\bigl(-\frac\pi2, \frac\pi2\bigr)$. Cut this interval into six intervals of length $\frac\pi6$. Two of the seven angles lie in one of them, say $0 \le t_i - t_j \le \frac\pi6$. Put $x = \tan t_i$ and $y = \tan t_j$. Then
$$ \tan(t_i - t_j) = \frac{x - y}{1 + xy} , $$
and the denominator is positive: $1 + xy = \cos(t_i - t_j)/(\cos t_i \cos t_j)$, and all three cosines are positive. Since $\tan$ rises on $\bigl[0, \frac\pi6\bigr]$, the value lies between $\tan 0 = 0$ and $\tan \frac\pi6 = \frac{1}{\sqrt3}$.
:::

::: solution exr:php-board-n
Fill the squares in the order of their numbers, and let $m$ be the first number such that after the square of $m$ is filled, some line is full. Say that it is a row; for a column, swap the words row and column.

If no column is full after step $m$, then every column has a filled square, in the full row, and an empty square. So every column has a filled square next to an empty square, above or below it. This gives $n$ pairs of neighbours in $n$ different columns. Their filled squares hold $n$ different numbers at most $m$, so the least of them is at most $m - n + 1$. Its empty neighbour holds a number at least $m + 1$, and the difference is at least $n$.

If a column is also full after step $m$, the square of $m$ completed both, since no line was full before. Look after step $m - 1$ instead. No line is full. Each column other than the column of $m$ has a filled square in the row of $m$, and the column of $m$ has $n - 1 \ge 1$ filled squares. So every column has a filled and an empty square, and the same argument with $m - 1$ in place of $m$ gives a difference of at least $m - (m - n) = n$.

Writing the numbers row by row gives a largest difference of exactly $n$, so $n$ cannot be replaced by $n + 1$.
:::

::: solution exr:php-dirichlet-minkowski
The region is the part between the lines $x = \pm(N + \frac12)$ of the strip between the lines $y = \alpha x \pm \frac1N$. It is bounded, convex as the common part of two strips, and symmetric about the origin. For each $x$ the points of the region form a segment of length $\frac2N$, so the area is $(2N + 1) \cdot \frac2N = 4 + \frac2N > 4$. By @thm:php-minkowski it holds a lattice point $(q, p) \ne (0, 0)$, with $\lvert q \rvert \le N$ and $\lvert q\alpha - p \rvert < \frac1N$. If $q = 0$, then $\lvert p \rvert < \frac1N \le 1$ gives $p = 0$, which is excluded. If $q < 0$, replace $(q, p)$ by $(-q, -p)$. Then $1 \le q \le N$.
:::

::: solution exr:php-schur-factorial
From $m_r - 1 = r(m_{r-1} - 1) + 1$ we get $u_r = r u_{r-1} + 1$, with $u_1 = 2$. Put $v_r = r! \sum_{k=0}^{r} \frac{1}{k!}$. Then $v_1 = 2$, and
$$ v_r = r \cdot (r - 1)! \sum_{k=0}^{r-1} \frac{1}{k!} + \frac{r!}{r!} = r v_{r-1} + 1 , $$
so $u_r = v_r$ for all $r$. The number $v_r$ is an integer, and
$$ e \cdot r! - v_r = \sum_{k > r} \frac{r!}{k!} = \frac{1}{r + 1} + \frac{1}{(r + 1)(r + 2)} + \dots < \frac1{r+1} + \frac{1}{(r+1)^2} + \dots = \frac1r \le 1 . $$
The difference is positive, so $v_r = \lfloor e \cdot r! \rfloor$ and $m_r = \lfloor e \cdot r! \rfloor + 1$. For $r = 6$ this is $\lfloor 1957.2 \rfloor + 1 = 1958$.
:::

::: solution exr:php-egz-prime
Take the remainders modulo $p$ of the $2p - 1$ integers, and sort them, $0 \le a_1 \le a_2 \le \dots \le a_{2p-1} < p$. If $a_i = a_{i+p-1}$ for some $i$, then $p$ remainders are equal, and their sum is divisible by $p$. Otherwise the differences $d_i = a_{i+p-1} - a_i$ for $i = 1, \dots, p - 1$ are not divisible by $p$. Choose one integer from each pair $(a_i, a_{i+p-1})$, together with $a_{2p-1}$: that is $p$ integers, and their sums are $a_1 + \dots + a_{p-1} + a_{2p-1}$ plus the sum of some of the $d_i$. It remains to show that the sums of the subsets of $d_1, \dots, d_{p-1}$ take all $p$ remainders.

Let $A$ be a set of remainders modulo $p$, and $d \not\equiv 0$. If $A + d = A$, then $A$ holds $a, a + d, a + 2d, \dots$ for each of its elements $a$, and these are all $p$ remainders, since $d$ has an inverse modulo $p$. So for $\lvert A \rvert < p$ the set $A \cup (A + d)$ has more elements than $A$. Start with $A_0 = \{0\}$ and put $A_i = A_{i-1} \cup (A_{i-1} + d_i)$, the set of the sums of subsets of $d_1, \dots, d_i$. Each step adds at least one remainder until all are reached, so $A_{p-1}$ holds all $p$ remainders. Choose the subset whose sum has the remainder of $-(a_1 + \dots + a_{p-1} + a_{2p-1})$. Taking $a_{i+p-1}$ for the $i$ in the subset and $a_i$ for the others, together with $a_{2p-1}$, gives $p$ integers with a sum divisible by $p$.
:::
