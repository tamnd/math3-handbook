---
title: Solutions
---

## Check yourself

::: answer chk:xtr-largest
1. The proof uses the circle when it says that the largest number has two neighbours and is their average. In a row this fails at the two end numbers, and the numbers need not be equal: in the row $1, 2, 3$ we have $2 = (1 + 3)/2$. The largest number, 3, stands at an end, where the proof says nothing.
2. There are finitely many vertices, so some vertex $v$ carries the largest number $M$. Its neighbours carry numbers at most $M$ with average $M$, so they all carry $M$. The graph is connected, so a path joins $v$ to any vertex, and $M$ passes along the path.
3. The set of positive rational numbers: each $q$ is $\frac q3 + \frac{2q}3$, and $q$, $\frac q3$, $\frac{2q}3$ are three different numbers.
:::

::: answer chk:xtr-graphs
1. The neighbour $v_2$ closes the cycle $v_0 v_1 v_2$, of length 3. The graph has a longer cycle, $v_0 v_1 v_2 v_3 v_5 v_6 v_4 v_0$, through all seven vertices. @prop:xtr-long-cycle gives only a lower bound.
2. Every vertex has a neighbour, so the graph has an edge, and an edge is a path with one edge. A single edge, or any tree, has $\delta = 1$ and no cycle.
3. A single edge: its two ends have degree 1, and each one's only neighbour is the other, so they have no common neighbour.
:::

::: answer chk:xtr-geometry
1. Put $A$ and $B$ at the two ends of a short side and $C$ and $D$ at the ends of the other short side. Move the four people a little so that all six distances differ. Then $A$ and $B$ throw at each other, and so do $C$ and $D$. Everybody is hit.
2. The two diagonals hold three points each: two corners and the centre. The four sides hold two points each, and they are the ordinary lines. There are six lines in all.
3. The line $m$ passes through $P$ and $A$, two points of $S$, so it is a line of $S$. The point $B$ is in $S$ and is not on $m$. So $(B, m)$ is a pair of a point and a line that misses it.
:::

::: answer chk:xtr-descent
1. $3^2 + 27^2 = 738 = 9 \cdot 82$ and $3 \cdot 27 + 1 = 82$. Also $27^2 + 240^2 = 58329 = 9 \cdot 6481$ and $27 \cdot 240 + 1 = 6481$. From $(27, 240)$ the jump replaces 240 by $9 \cdot 27 - 240 = 3$, giving $(27, 3)$. The next jump replaces 27 by $9 \cdot 3 - 27 = 0$, giving $(0, 3)$, and $9 = 3^2$.
2. The equation is $a^2 - ab + b^2 = 1$, that is, $(a - b)^2 + ab = 1$. If $a$ and $b$ are both positive, then $ab \ge 1$, so $ab = 1$ and $a = b = 1$. If one is 0, the other is 1. The pairs are $(1, 1)$, $(1, 0)$ and $(0, 1)$.
3. In the third case, to get $b^2/a \le a$, which needs $b \le a$.
:::

::: answer chk:xtr-arrangements
1. The least sum takes $c$ falling: $1 \cdot 7 + 2 \cdot 5 + 3 \cdot 3 + 4 \cdot 2 = 34$. The largest takes $c$ rising: $1 \cdot 2 + 2 \cdot 3 + 3 \cdot 5 + 4 \cdot 7 = 51$.
2. Take $R_1 = (0, 0)$, $B_1 = (1, -0.1)$, $R_2 = (2, 0)$, $B_2 = (3, 0.1)$. The matching $R_1 B_2$, $R_2 B_1$ has no crossing, since $R_2$ and $B_1$ both lie below the line $R_1 B_2$, and its length is about $4.01$. The matching $R_1 B_1$, $R_2 B_2$ has length about $2.01$.
3. The monovariant is the total length, not the number of crossings. The total length falls at every swap, so no matching can come back, and there are finitely many matchings.
:::

## Exercises

::: solution exr:xtr-choose
(a) Take a longest path $v_0 \dots v_m$. The tree is connected with at least two vertices, so $m \ge 1$. By @lem:xtr-end every neighbour of $v_0$ is on the path. A neighbour $v_j$ with $j \ge 2$ would close the cycle $v_0 v_1 \dots v_j$, and a tree has no cycle. So $v_1$ is the only neighbour, and $v_0$ has degree 1.

(b) Some three points are not on one line, so there are triangles of positive area. Take one, $ABC$, of least area. A point $D$ of the set inside it gives the triangle $DAB$ of smaller positive area. A point $D$ on a side, say strictly between $A$ and $B$, gives the triangle $DBC$, of area $\frac{|DB|}{|AB|}$ times that of $ABC$. Both contradict the choice.

(c) Take the least element. It is not the sum of two smaller elements, since there are none.
:::

::: solution exr:xtr-integer-board
(a) Add 10 to every number. The new numbers are natural numbers, and each is still the average of its four neighbours, since adding 10 to four numbers adds 10 to their average. By @ex:xtr-board the new numbers are all equal, so the old ones are too.

(b) Put $c + r$ in the square of column $c$ and row $r$. The four neighbours hold $c + r \pm 1$ twice, with average $c + r$. No row and no column is constant. Step 2 fails: there is no least number.
:::

::: solution exr:xtr-path-length
Take a longest path $v_0 v_1 \dots v_m$. By @lem:xtr-end the at least $d$ neighbours of $v_0$ are among $v_1, \dots, v_m$, so $m \ge d$. In the complete graph $K_{d+1}$ every vertex has degree $d$, and a path has at most $d + 1$ vertices, so at most $d$ edges.
:::

::: solution exr:xtr-imo1988-chain
$240^2 + 27^2 = 58329$ and $240 \cdot 27 + 1 = 6481$, and $58329 = 9 \cdot 6481$, so $k = 9$. The jump replaces 240 by $9 \cdot 27 - 240 = 3$, giving $(3, 27)$. The next jump replaces 27 by $9 \cdot 3 - 27 = 0$, giving $(3, 0)$. So the descent ends at $(\sqrt 9, 0)$.
:::

::: solution exr:xtr-rearrange-small
The least sum takes $c$ falling: $1 \cdot 4 + 2 \cdot 3 + 3 \cdot 2 + 4 \cdot 1 = 20$. The largest takes $c$ rising: $1 + 4 + 9 + 16 = 30$. The numbers $1, 2, 3, 4$ are different, and by @ex:xtr-rearrange every least order is falling. Only one order of $1, 2, 3, 4$ is falling, so only one order gives 20.
:::

::: solution exr:xtr-pie-even
Put the people in pairs. In each pair the two people stand 1 metre apart, with slightly different distances for different pairs, and the pairs stand 100 metres from each other, at places chosen so that all distances differ. Then each person's nearest person is the partner, and the partners throw at each other. Everybody is hit.
:::

::: solution exr:xtr-descent-three
A square is $0$ or $1$ modulo 3. So $x^2 + y^2 \equiv 0$ modulo 3 forces $x \equiv y \equiv 0$. If $z = 0$, then $x^2 + y^2 = 0$ and $x = y = 0$. Otherwise take a solution with the least positive $\lvert z \rvert$. Since $3z^2 = x^2 + y^2$ is divisible by 3, both $x$ and $y$ are multiples of 3. Then $x^2 + y^2$ is divisible by 9, so $3$ divides $z^2$, and $3$ divides $z$. Now $(x/3, y/3, z/3)$ is a solution with $0 < \lvert z/3 \rvert < \lvert z \rvert$, which is a contradiction.
:::

::: solution exr:xtr-sqrt-three
Suppose $\sqrt3 = a/b$ with positive integers, and take $b$ least. Since $1 < \sqrt3 < 2$, we have $b < a < 2b$, so $0 < a - b < b$, and also $3b - a > 0$. From $a^2 = 3b^2$,
$$ (3b - a)^2 - 3(a - b)^2 = 6b^2 - 2a^2 = 0 . $$
So $\sqrt3 = (3b - a)/(a - b)$, with the smaller positive denominator $a - b$. This contradicts the choice of $b$.
:::

::: solution exr:xtr-pie-five
Let $A$ and $B$ be two people who throw at $P$. Since $P$ is nearest to $A$, $\lvert AP \rvert < \lvert AB \rvert$, and in the same way $\lvert BP \rvert < \lvert AB \rvert$. So $AB$ is the longest side of the triangle $APB$, and the angle at $P$ is its largest angle. The three angles add up to $180°$ and are not all equal, so the largest is more than $60°$. In particular, $A$ and $B$ are not in the same direction from $P$. Now sort the people who throw at $P$ by their direction from $P$. Neighbouring directions make angles of more than $60°$, and these angles add up to $360°$. So there are at most five of them.
:::

::: solution exr:xtr-polygon
Let $O$ be the lowest point, and of the lowest points the one farthest to the left. Every other point lies above the horizontal line through $O$, or on it to the right of $O$. So the directions from $O$ to the other points have angles in $[0°, 180°)$. No two of them are equal, since no three points are on a line. List the other points as $P_1, \dots, P_k$ by increasing angle, and take the polygon $O P_1 P_2 \dots P_k O$. The side $P_i P_{i+1}$ lies in the sector between the rays $O P_i$ and $O P_{i+1}$, and different sectors meet only along these rays. So two sides that are not neighbours do not meet, and neighbouring sides meet only at their common corner.
:::

::: solution exr:xtr-max-principle
There are finitely many squares, so some square holds the largest number $M$. If it is on the border, we are done. Otherwise its four neighbours hold numbers at most $M$ with average $M$, so they all hold $M$, and in particular the square to its left holds $M$. Repeat with that square. After finitely many steps to the left we reach the first column, which is on the border, and the square there holds $M$.
:::

::: solution exr:xtr-rearrange-max
Take an order with the largest sum, and suppose that $c_i > c_j$ for some $i < j$. Swapping them changes the sum by $(a_i - a_j)(c_j - c_i)$, a product of two negative numbers, so the sum rises. This is impossible, so the order rises. When both lists rise, the order $b_1, \dots, b_n$ rises and gives the largest sum, and the order $b_n, \dots, b_1$ falls and gives the least, by @ex:xtr-rearrange. This proves the inequality.
:::

::: solution exr:xtr-matching-code
Generate the points as `randomPoints` in the tests does, and run `Uncross` from `rand.Perm(n)`. Then compare the length of the last matching with the length of `Least`. We ran 300 sets for each $n$. The shares of runs that stopped at the least matching were about 0.44 for $n = 3$, 0.36 for $n = 4$, 0.22 for $n = 5$, 0.13 for $n = 6$ and 0.04 for $n = 7$. The largest numbers of swaps were 3, 6, 7, 9 and 9. Your numbers will differ a little, but the share falls fast as $n$ grows.
:::

::: solution exr:xtr-lean
For a nonempty `s : Finset ℝ`, the lemma `Finset.exists_max_image s id h` gives an `x ∈ s` with `y ≤ x` for every `y ∈ s`; here `h : s.Nonempty`. For a nonempty `s : Set ℕ`, the term `wellFounded_lt.min s h` is an element of `s` by `WellFounded.min_mem`, and `WellFounded.not_lt_min` says that no element of `s` is less than it. The first statement needs finiteness and allows any linear order. The second needs no finiteness, but it needs a well-founded order, such as the order of ℕ. These are the two cases of step 2.
:::

::: solution exr:xtr-area-four
Take a triangle $ABC$ of largest area among the triangles with corners among the points; its area is at most 1. Draw through each corner the line parallel to the opposite side. The three lines make a triangle $A'B'C'$ whose sides have midpoints $A$, $B$, $C$, so its area is 4 times that of $ABC$, at most 4. Let $X$ be one of the points. Suppose that $X$ is beyond the line through $A$ parallel to $BC$, on the side away from $BC$. Then $X$ is farther from $BC$ than $A$, and the triangle $XBC$ has a larger area than $ABC$, which is impossible. The same holds for the other two lines. So $X$ lies in $A'B'C'$.
:::

::: solution exr:xtr-de-bruijn-erdos
Induction on $n$. For $n = 3$ the three points form a triangle with three lines. Let $n \ge 4$. By @thm:xtr-sylvester-gallai there is an ordinary line through two points $P$ and $Q$ of $S$. Remove $P$, and let $S' = S \setminus \{P\}$, with $n - 1 \ge 3$ points.

If the points of $S'$ lie on one line $m$, then $P$ is not on $m$. The lines of $S$ are $m$ and the $n - 1$ lines from $P$ to the points of $S'$, which are all different. That is $n$ lines.

Otherwise, by induction $S'$ has at least $n - 1$ lines, and each is a line of $S$. The line $PQ$ is a line of $S$, but not a line of $S'$, since it holds only $Q$ from $S'$. So $S$ has at least $n$ lines.
:::

::: solution exr:xtr-empty-circle
Let $A$ and $B$ be a closest pair. For every other point $X$, the side $AB$ is a shortest side of the triangle $AXB$, so the angle $AXB$ is at most $60°$. A point on the line $AB$ gives the angle 0, and some point is off this line. Take a point $C$ that makes the angle $ACB$ largest; then $0 < \angle ACB \le 60°$. Let $\Gamma$ be the circle through $A$, $B$, $C$. A point $D$ inside $\Gamma$ on the same side of $AB$ as $C$ would see $AB$ at an angle larger than $\angle ACB$, by the inscribed angle theorem, against the choice of $C$. Since $\angle ACB < 90°$, the arc of $\Gamma$ on the other side of $AB$ is the smaller arc. A point $D$ inside $\Gamma$ on that side sees $AB$ at an angle more than $180° - \angle ACB > 90°$, against $\angle ADB \le 60°$. A point inside $\Gamma$ on the line $AB$ lies between $A$ and $B$, and is nearer to $A$ than $B$ is, against the choice of $A$ and $B$. So no point is inside $\Gamma$.
:::

::: hint exr:xtr-even-cycle
Let $v_0 v_1 \dots v_m$ be a longest path. By @lem:xtr-end, $v_0$ has three neighbours on the path, $v_1$, $v_i$ and $v_j$ with $1 < i < j$. Look at the three cycles $v_0 v_1 \dots v_i$, $v_0 v_1 \dots v_j$ and $v_0 v_i v_{i+1} \dots v_j$. Their lengths are $i + 1$, $j + 1$ and $j - i + 2$. If the first two are odd, then $i$ and $j$ are even, and the third is even.
:::

::: hint exr:xtr-imo2007
Modulo $4ab - 1$ we have $4ab \equiv 1$, so $b(4a^2 - 1) = a \cdot 4ab - b \equiv a - b$. Deduce that $4ab - 1$ divides $(a - b)^2$. Suppose that some pair with $a \ne b$ has $(a - b)^2 = k(4ab - 1)$ with $k \ge 1$, and take such a pair with $a + b$ least and $a > b$. As a quadratic in $a$, the equation is $a^2 - (2b + 4kb)a + b^2 + k = 0$, and the other root $a' = (2 + 4k)b - a = (b^2 + k)/a$ is a positive integer. It is not $b$, since $a' = b$ would give $k = 0$. The pair $(a', b)$ is in the family, so by the choice $a' + b \ge a + b$. Then $a' \ge a$, so $b^2 + k = a a' \ge a^2$. But $k = (a - b)^2/(4ab - 1) < (a - b)^2 < (a - b)(a + b) = a^2 - b^2$. This is a contradiction.
:::

::: hint exr:xtr-hesse
All nine points lie on the curve $x^3 + y^3 + z^3 = 0$. The three points with $z = 0$ lie on the line $z = 0$, and in the same way for $x = 0$ and $y = 0$. Every other line through two of the points holds one point from each of the three groups. Multiplying one coordinate by $\omega$, and moving the coordinates round in a cycle, takes the set to itself and keeps lines, so only a few determinants need to be computed. There are 12 lines, each point lies on 4 of them, and the 36 pairs of points split into 12 lines of 3 pairs each.
:::
