---
title: Solutions
---

## Check yourself

::: answer chk:plax-opening
1. At most $6^2 - 6 + 1 = 31$. There is such a deck, since $\mathbf{P}^2(\mathbb{F}_5)$ has the order $5$ and $31$ lines.
2. Each card has the sun and two pictures of its own, so there are $1 + 7 \cdot 2 = 15$ pictures. The rule that no picture is on all cards fails.
3. The statement that any two pictures are together on exactly one card. It fails for the $\frac{8 \cdot 7}{2} = 28$ pairs of pictures on the lost card.
:::

::: answer chk:plax-graph
1. The point $2$ lies on $L_1 = \{1, 2, 4\}$, $L_2 = \{2, 3, 5\}$ and $L_6 = \{6, 0, 2\}$. These lines meet $L_0$ in the points $1$, $3$ and $0$. So there are three paths: $2, L_1, 1, L_0$, then $2, L_2, 3, L_0$, and $2, L_6, 0, L_0$.
2. The points $(1, 1)$ and $(2, 2)$ have distance $4$, and no distance is larger, so the diameter is $4$. There is no triangle, since two of the three sides would be rows or two would be columns, and these do not meet. Two rows and two columns give a cycle of length $8$. So the girth is $8$.
3. For two points it is P1, and for two lines it is P2.
:::

::: answer chk:plax-linear
1. It is a near-pencil with the long line and $12$ short ones, so it has $13$ lines.
2. By the theorem it is a projective plane or a near-pencil. A near-pencil with seven points has a line with six points. So it is a plane with seven points. By @thm:rpp-counts its order is $2$, and by @prop:rpp-fano it is the Fano plane.
3. In the first step, which shows that no line contains all points and no point is on all lines. For $b = 1$ the space is one line with all $v$ points, and $b < v$.
:::

::: answer chk:plax-moulton
1. The formula @eq:plax-bend with $x_1 = -1$, $y_1 = 1$, $x_2 = 1$, $y_2 = -1$ gives $a = \frac{1 - 2}{1 + 2} = -\frac13$. Then $1 = m(-1 + \frac13)$ gives $m = -\frac32$. The line is $y = -\frac32 (x + \frac13)$ above the axis and $y = -\frac34 (x + \frac13)$ below it.
2. The line has the slope $m = -\frac43$ and the bend $a = 0$. It is $y = -\frac43 x$ for $y \ge 0$ and $y = -\frac23 x$ for $y \le 0$.
3. Joining fails. The lower half of each line would lie on the axis, so no line of negative slope has a point below the axis. The points $(0, 2)$ and $(3, -1)$ have no common line.
:::

::: answer chk:plax-free
1. In the Fano plane each two points have a line and each two lines have a point, so nothing is added: $F(X) = X$. For three points and no line, stage $1$ adds three lines, and any two of them already meet. So the free completion is the triangle, with three points and three lines.
2. In the Fano plane the three diagonal points lie on a seventh line. In stage $2$ there are only six lines, and no line contains two of the diagonal points.
3. A finite set has an element of largest height. An infinite set need not have one. For instance the whole plane $F(X)$ satisfies the other conditions of a confined configuration.
:::

::: answer chk:plax-subplanes
1. For $m = 2$ the theorem asks for $n = 4$ or $n \ge 6$, so $n = 9$ is allowed. For $m = 4$ it asks for $n = 16$ or $n \ge 20$, so $n = 9$ is excluded.
2. The plane has $m^4 + m^2 + 1$ points. Each point that is not in the subplane lies on exactly one line of it, and a point of the subplane lies on $m + 1$. So the number is $m^4 + m^2 + 1 - (m^2 + m + 1) = m^4 - m$.
3. For real $x, y, z$ the two equations are $x + z = 0$ and $y + z = 0$. So the point is $[1 : 1 : -1]$.
:::

::: answer chk:plax-central
1. The points with $x = 0$ are fixed, so this line is the axis. The centre is $[1 : 0 : 0]$, since the lines $by + cz = 0$ are fixed. The centre is not on the axis, so the map is a homology.
2. It is the identity. A collineation $\ne 1$ with the axis $l$ has at most one fixed point off $l$, by @thm:plax-axis-centre.
3. Three, one for each point of the axis. Let $C$ be on the axis $l$. A line $\ne l$ through $C$ has two more points, and an elation must exchange them. So there is at most one elation for each centre. In coordinates the maps $[x : y : z] \mapsto [x + sz : y + tz : z]$ give three.
:::

::: answer chk:plax-involutions
1. It maps $L_i$ to $\{2i, 2i + 2, 2i + 6\} = L_{2i - 1}$ modulo $7$. Its order is $3$, since $2^3 = 8 \equiv 1$. The only fixed point is $0$, since $2i \equiv i$ gives $i = 0$. The only fixed line is $L_1 = \{1, 2, 4\}$. Part 1 fails: the point $0$ lies on no fixed line, and the line $L_1$ contains no fixed point.
2. No, since $10$ is not a square. By @cor:plax-involution-order each involution would be an elation, because $10$ is even.
3. The point $[1 : -1 : 0]$ goes to $[-1 : 1 : 0]$, which is the same point. A line $ax + by + cz = 0$ through it has $a = b$. Its equation is $a(x + y) + cz = 0$, and this does not change when $x$ and $y$ are exchanged.
:::

::: answer chk:plax-map
1. In Chapters 7, 8 and 9, on polar spaces and generalized polygons.
2. The number $n = 3$. The incidence graph of a plane has the diameter $3$ and the girth $6$.
:::

## Exercises

::: solution exr:plax-thirteen
The differences of two different elements of $\{0, 1, 3, 9\}$ are $1, 3, 9, 2, 8, 6$ and their negatives $12, 10, 4, 11, 5, 7$ modulo $13$. So each residue except $0$ occurs exactly once. As in @ex:plax-small-decks, any two cards share exactly one picture. Each picture is on four cards, so none is on all. With $k = 4$ the bound is $16 - 4 + 1 = 13$, so the deck is full. By @prop:plax-deck it is a projective plane of order $3$.
:::

::: solution exr:plax-pencil-five
The lines are $\{1, 2, 3, 4\}$, $\{1, 5\}$, $\{2, 5\}$, $\{3, 5\}$, $\{4, 5\}$. The only line that misses $5$ is the long one, and $r_5 = 4 = k_L$. The point $1$ lies on two lines, and the lines that miss it are $\{2, 5\}$, $\{3, 5\}$, $\{4, 5\}$, with two points each. The points $2, 3, 4$ behave like $1$.
:::

::: solution exr:plax-ngon
The incidence graph is a cycle with $2n$ vertices: point $0$, line $\{0, 1\}$, point $1$, and so on. So the girth is $2n$ and the diameter is $n$. For $n = 3$ the diameter is $3$ and the girth is $6$. The proposition asks for at least three points on each line, and here each line has two. The triangle does not satisfy P3.
:::

::: solution exr:plax-fano-elations
An elation has a centre $C$ on $L_0$. Each of the two other lines through $C$ is fixed, and its two points that are not $C$ are not fixed. So they are exchanged. The lines through $0$ are $L_0$, $L_4 = \{4, 5, 0\}$ and $L_6 = \{6, 0, 2\}$, those through $1$ are $L_0$, $L_1 = \{1, 2, 4\}$ and $L_5 = \{5, 6, 1\}$, and those through $3$ are $L_0$, $L_2 = \{2, 3, 5\}$ and $L_3 = \{3, 4, 6\}$. So there are at most three elations:
$$ C = 0 \colon \ (2 \ 6)(4 \ 5), \qquad C = 1 \colon \ (2 \ 4)(5 \ 6), \qquad C = 3 \colon \ (2 \ 5)(4 \ 6) . $$
All three are collineations. The first exchanges $L_1 = \{1, 2, 4\}$ with $L_5 = \{1, 6, 5\}$ and $L_2 = \{2, 3, 5\}$ with $L_3 = \{6, 3, 4\}$, and it fixes $L_0$, $L_4$ and $L_6$. The second exchanges $L_4$ with $L_6$ and $L_2$ with $L_3$. The third exchanges $L_4$ with $L_6$ and $L_1$ with $L_5$. With $1$ they form a group with four elements, and each element except $1$ has the order $2$.
:::

::: solution exr:plax-moulton-join
For the first line @eq:plax-bend gives $a = \frac{3 \cdot 4 + 2 \cdot 0}{3 + 2} = \frac{12}{5}$, and $3 = m(0 - \frac{12}{5})$ gives $m = -\frac54$. Check: below the axis the slope is $-\frac58$, and $-\frac58 (4 - \frac{12}{5}) = -1$. For the second line $a = \frac{1 \cdot 2 + 2 \cdot 0}{1 + 2} = \frac23$ and $m = -\frac32$. Check: $-\frac34 (2 - \frac23) = -1$.

Above the axis the lines are $y = 3 - \frac54 x$ and $y = 1 - \frac32 x$. They are equal for $\frac14 x = -2$, so for $x = -8$, and then $y = 13$. This is above the axis, so the common point is $(-8, 13)$. There is no other one, since the lines have different slopes.
:::

::: solution exr:plax-six-seven
No line has six points, since $b = 7$. If a line has five points, then the space is a near-pencil with six lines. Suppose that a line $L$ has four points, and let $p$ and $q$ be the other two. The line $pq$ contains at most one point of $L$. If it contains one, then the other three points of $L$ are joined to $p$ and to $q$ by six different lines with two points, and $b = 1 + 1 + 6 = 8$. If it contains none, then $b = 1 + 1 + 8 = 10$. So each line has two or three points. Let $s$ be the number of lines with three points. The $15$ pairs of points give $3s + (7 - s) = 15$, so $s = 4$.

A point $p$ lies on at most two lines with three points, since these contain two other points each, and there are five other points. The four lines have $12$ incidences with the six points, so each point lies on exactly two of them. There are $6$ pairs of these four lines, and each point gives one pair. Two lines have at most one common point. So each pair of the four lines meets in exactly one of the six points.

So the six points can be named by the pairs $\{i, j\}$ with $1 \le i < j \le 4$, and line $i$ contains the three pairs with $i$. The other three lines join disjoint pairs: $\{1, 2\}$ with $\{3, 4\}$, $\{1, 3\}$ with $\{2, 4\}$, and $\{1, 4\}$ with $\{2, 3\}$. This is a linear space with seven lines, and any such space has this form. You see it as four lines in general position with their six common points, and the three diagonals.
:::

::: solution exr:plax-moulton-factor
1. Replace $\psi$ in the proof of @thm:plax-moulton by $\psi(y) = y$ for $y \ge 0$ and $\psi(y) = \frac{y}{c}$ for $y \le 0$. This is a strictly increasing bijection. A point is on the bent line with $m$ and $a$ if and only if $\psi(y) = m(x - a)$. Nothing else changes.
2. Let $\rho(x, y) = (-x, -y)$. It maps vertical lines to vertical lines and lines of slope $m \ge 0$ to lines of slope $m$. Let $(x, y)$ be on the bent line of $M_c$ with $m$ and $a$, and let $(x', y') = (-x, -y)$. If $y \ge 0$, then $y' \le 0$ and $y' = -m(-x' - a) = m(x' + a)$. If $y \le 0$, then $y' \ge 0$ and $y' = cm(x' + a)$. So $(x', y')$ is on the line with the upper slope $m' = cm$, the bend $-a$ and the lower slope $m = \frac1c m'$. This is a line of $M_{1/c}$. Each bent line of $M_{1/c}$ is reached, with $m = \frac{m'}{c}$. So $\rho$ is an isomorphism.
:::

::: solution exr:plax-moulton-desargues
1. The lines $AA'$, $BB'$ and $CC'$ are $y = 1 + \frac{x}{3}$, $y = 2 + \frac{2x}{3}$ and $y = \frac92 + \frac{3x}{2}$, and all contain $(-3, 0)$. The line $BC$ is $y = 2$ and $B'C'$ is $y = \frac72 + \frac{x}{2}$, so $P = BC \cap B'C' = (-3, 2)$. The line $CA$ is $y = 1 - \frac{3x}{5}$ and $C'A'$ is $y = \frac{11}{4} - \frac{x}{4}$, so $Q = CA \cap C'A' = (-5, 4)$. The line $AB$ is $x = 0$ and $A'B'$ is $y = x - 1$, so $R = AB \cap A'B' = (0, -1)$. The points $P, Q, R$ lie on $y = -x - 1$.
2. The lines $AA'$, $BB'$, $CC'$, $BC$, $B'C'$, $AB$ and $A'B'$ are vertical or have a slope $\ge 0$. So they are lines of Moulton's plane too. The lines $CA$ and $C'A'$ have negative slopes. In Moulton's plane they are bent, but only below the axis. The points $C, A, C', A'$ and $Q$ are above the axis, so $Q$ is again the common point. The line of Moulton's plane through $P$ and $Q$ has the slope $-1$ and the bend $(-1, 0)$. Below the axis it is $y = -\frac12 (x + 1)$, and at $x = 0$ it has $y = -\frac12$. So $R = (0, -1)$ is not on it.
:::

::: solution exr:plax-free-diagonal
Let $E_1, E_2, E_3$ be the diagonal points, and suppose that they lie on a line $h$ of $F$. The six lines that join two of the points $A, B, C, D$ are different, because no three of these points lie on a line. The seven points $A, B, C, D, E_1, E_2, E_3$ are different too. For instance $E_1 = A$ would put $A$ on $CD$. And $E_1 = E_2$ would lie on $AB$ and on $AC$, so it would be $A$. The line $h$ is none of the six: the line $AB$ contains $E_1 = AB \cap CD$. If it contained $E_2 = AC \cap BD$ too, then $E_2$ would be $AB \cap AC = A$, but $A$ is not on $BD$. By symmetry the same holds for the other lines. So we have seven points and seven lines. Each line contains three of the points. Each point lies on three of the lines: $A$ on $AB, AC, AD$, and $E_1$ on $AB, CD, h$. This is a confined configuration of $F$. By @thm:plax-free it lies in the start, which has no line. This is a contradiction.
:::

::: solution exr:plax-stages
The test `TestFreeStages` computes the numbers:

| Stage | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $v$ | 4 | 4 | 7 | 7 | 13 | 13 | 295 |
| $b$ | 0 | 6 | 6 | 9 | 9 | 33 | 33 |

In each stage $2(v + b) - f = 8$. For stage $0$ this is $2 \cdot 4 - 0$. Each new line contains exactly two points of the stage before, and each new point lies on exactly two lines. So a new element adds $2$ to $2(v + b)$ and $2$ to $f$, and the number does not change. For the Fano plane it is $2 \cdot 14 - 21 = 7$.
:::

::: solution exr:plax-ninety-one
The test `TestCyclicPlanes` confirms the axioms. Each line has ten points, so the order is $9$, and indeed $81 + 9 + 1 = 91$. Since $7$ divides $91$, we can look at the residues modulo $7$. The ten numbers $0, 1, 3, 9, 27, 49, 56, 61, 77, 81$ are $0, 1, 3, 2, 6, 0, 0, 5, 0, 4$ modulo $7$. So the residue $0$ occurs four times and each other residue once. So each line contains four points of one class modulo $7$ and one point of each other class.

Let $S$ be one of the seven classes. It has $13$ points. A line that contains two of them contains four, and there are $13$ such lines, one for each $i$ in a class modulo $7$. So $S$ with these lines is a linear space with $v = b = 13$, and no line contains $12$ of its points. By @thm:plax-de-bruijn-erdos it is a projective plane, and its order is $3$. It is a subplane, and $9 = 3^2$, so it is a Baer subplane by @thm:plax-bruck. The seven classes are disjoint, and their union is the set of all points.
:::

::: solution exr:plax-dual-elations
1. The dual of an elation with the axis $l$ is an elation of the dual plane with the centre $l$. So this is the dual of part 1 of @thm:plax-elation-group.
2. By a change of coordinates let $C = [0 : 0 : 1]$. The homologies $[x : y : z] \mapsto [x : y : 2z]$, with the axis $z = 0$, and $[x : y : z] \mapsto [2x : 2y : z + x]$ have the centre $C$. The second fixes a point $[x : y : z]$ with $2z = z + x$, so its axis is $z = x$, and $C$ is not on it. The first map after the second is $[x : y : z] \mapsto [2x : 2y : 2z + 2x] = [x : y : z + x]$. It fixes the points with $x = 0$, so its axis is $x = 0$. This line contains $C$, so the product is an elation.
:::

::: solution exr:plax-normal
1. Let $\alpha \in E_C$ and $\alpha \ne 1$. The map $\beta \alpha \beta^{-1}$ fixes each point $\beta(P)$ with $P$ on $l$. These are all points of $\beta(l) = l$. It fixes each line $\beta(m)$ with $m$ through $C$, and these are all lines through $\beta(C)$. The point $\beta(C)$ is on $l$. So $\beta \alpha \beta^{-1}$ is in $E_{\beta(C)}$. This shows that $\beta E_C \beta^{-1} \subseteq E_{\beta(C)}$. The same for $\beta^{-1}$ and $\beta(C)$ gives the other inclusion. The group $E$ is the union of the groups $E_C$, so $\beta E \beta^{-1} = E$.
2. The maps $\tau_{s,t} \colon [x : y : z] \mapsto [x + sz : y + tz : z]$ with $s, t \in F$ fix each point with $z = 0$, and $\tau_{s,t}$ with $(s, t) \ne (0, 0)$ has the centre $[s : t : 0]$, as in @ex:plax-elation-three. Let $\alpha \in E$ and let $\alpha([0 : 0 : 1]) = [s : t : 1]$. Then $\tau_{s,t}^{-1} \alpha$ is in $E$ and fixes $[0 : 0 : 1]$, which is not on $l$. So it is $1$, and $\alpha = \tau_{s,t}$. So $E = \{ \tau_{s,t} : s, t \in F \}$, and $E_C = \{ \tau_{s,0} : s \in F \}$.
:::

::: solution exr:plax-chain
Let $n_i$ be the order of $\Pi_i$. Then $n_0 \ge 2$, and $n_{i+1} \ge n_i^2$ by @thm:plax-bruck. So $n_i \ge 2^{2^i}$ by induction, and $n = n_k \ge 2^{2^k}$. For equality take $\mathbf{P}^2(\mathbb{F}_q)$ with $q = 2^{2^k}$. The field with $2^{2^{i+1}}$ elements contains the field with $2^{2^i}$ elements, since $2^i$ divides $2^{i+1}$. So the planes over the fields with $2, 4, 16, \dots, 2^{2^k}$ elements are such a chain, as in @ex:plax-baer-field.
:::

::: solution exr:plax-fisher
The entry of $N N^T$ at two points $p$ and $q$ is the number of lines that contain both. It is $r_p$ for $p = q$ and $1$ for $p \ne q$. So
$$ x^T N N^T x = \sum_p r_p x_p^2 + \sum_{p \ne q} x_p x_q = \sum_p (r_p - 1) x_p^2 + \Bigl( \sum_p x_p \Bigr)^2 . $$
Since $b \ge 2$, no line contains all points, as in the proof of @thm:plax-de-bruijn-erdos. Suppose that only one line $L$ goes through $p$. There is a point $q$ that is not on $L$, and the line $pq$ is a second line through $p$. So $r_p \ge 2$ for each $p$, and the sum is positive for $x \ne 0$. So $N^T x \ne 0$ for $x \ne 0$. The $v$ rows of $N$ are linearly independent vectors in $\mathbb{R}^b$, so $v \le b$.
:::

::: solution exr:plax-two-baer
Let $s$ be the number of common points and $t$ the number of common lines. Count the pairs $(P, L)$ of a point $P$ of $\Pi_2$ and a line $L$ of $\Pi_1$ with $P$ on $L$.

Let $L$ be a line of $\Pi_1$. If it is in $\Pi_2$, it contains $m + 1$ points of $\Pi_2$, and otherwise exactly one, since $\Pi_2$ is a Baer subplane. There are $m^2 + m + 1$ lines in $\Pi_1$, so the number of pairs is $(m^2 + m + 1) + tm$. Now let $P$ be a point of $\Pi_2$. If it is in $\Pi_1$, it lies on $m + 1$ lines of $\Pi_1$, and otherwise on exactly one. So the number of pairs is $(m^2 + m + 1) + sm$. So $s = t$.
:::

::: solution exr:plax-homology-order
1. A product of two such maps, and the inverse of one, fixes each point of $l$ and each line through $C$. So it is $1$ or a homology with this axis and this centre. Let $H$ be the group. Take a line $m$ through $C$. The group $H$ acts on the $n - 1$ points of $m$ that are not $C$ and not on $l$. By @thm:plax-axis-centre an element that fixes one of these points is $1$. So each orbit has $\lvert H \rvert$ points, and $\lvert H \rvert$ divides $n - 1$.
2. Take a line $m \ne l$ through $C$. The group $E_C$ acts on the $n$ points of $m$ that are not $C$, and an element $\ne 1$ fixes none of them. So $\lvert E_C \rvert$ divides $n$.
3. The group $E$ acts on the $n^2$ points that are not on $l$, and an element $\ne 1$ fixes none of them. So $\lvert E \rvert$ divides $n^2$. By @exr:plax-normal it is $n^2$ for each plane $\mathbf{P}^2(\mathbb{F}_q)$ and the line $z = 0$. A linear map with an inverse can move this line to any other line, so the same holds for each line.
:::

::: solution exr:plax-lean-seven
The two counts of Mathlib give $2^2 + 2 + 1$ and $2 + 1$.

```lean
import Mathlib

open Configuration

theorem seven_points {P L : Type*} [Membership P L] [ProjectivePlane P L]
    [Fintype P] [Finite L] (h : ProjectivePlane.order P L = 2) :
    Fintype.card P = 7 ∧ ∀ l : L, pointCount P l = 3 := by
  have : Finite P := Finite.of_fintype P
  refine ⟨?_, fun l => ?_⟩
  · rw [ProjectivePlane.card_points P L, h]; norm_num
  · rw [ProjectivePlane.pointCount_eq P l, h]
```
:::
