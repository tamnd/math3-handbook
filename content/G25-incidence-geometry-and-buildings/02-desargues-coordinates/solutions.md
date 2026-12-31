---
title: Solutions
---

## Check yourself

::: answer chk:dsrg-opening
1. The point $(0, 1)$. The line $OP'$ is the $x$-axis, and the line through $P'$ and $X$ is $x = -1$. So $Q = (-1, -1)$. The line $P'B$ is $y = 2x + 2$. Its parallel through $Q$ is $y = 2x + 1$, and it meets $m$ in $(0, 1)$. So for the friend even the order of $A$ and $B$ matters.
2. Let $B = O$. Then $Z = OP \cap l = Y$, and $Q$ and $Z$ are on the line $AY$. So $S = A$. Let $A = O$. Then $AY$ is the line $OP$, so $Q = P$. The line $QZ$ is $PZ$, and it contains $B$. So $S = B$.
3. The shifts $(x, y) \mapsto (x + s, y)$ are collineations of Moulton's plane. The shift that maps $O$ to $A$ maps $P$ to $Q$ and $B$ to $S$, for each helping point. So $S$ is the image of $B$, and it does not depend on $P$.
:::

::: answer chk:dsrg-plane
1. With $z = 0$ the equation is $y = ix$. So the point is $[1 : i : 0]$.
2. The equations of the first pair describe different lines, and the equations of the second pair describe the same line. The rows $(i, j, 0)$ and $(1, b, 0)$ give the same line if and only if $(i, j, 0) = i (1, b, 0)$, so $b = -ij = -k$.
3. It gives $PQ \ne P'Q'$. Without this the point $X$ is not defined.
:::

::: answer chk:dsrg-baer
1. $4$ and $3$.
2. The group $\Gamma(C, l)$ fixes the points of $l$. So it can move $P$ to another point $P'$ only if $P$ is not on $l$.
3. The group has $n - 1 = 2$ elements, so the order is $2$.
:::

::: answer chk:dsrg-coordinates
1. $25$, $5$ and $5$.
2. For the last step of the proof that $\kappa$ is injective we need two different points $C'$ and $C''$ that are not $C$.
3. It is the element $2 = 1 + 1$. It is $0$ if and only if $\tau + \tau = 0$ for all $\tau \in T$, so if each elation $\ne 1$ in $T$ has order $2$. This is the case of characteristic $2$.
:::

::: answer chk:dsrg-drawing
1. The parallel to $IP$ through $(2, 0)$ is $x + y = 2$, so $Q = (0, 2)$. The line $PA$ is $x + 3y = 3$. Its parallel through $Q$ is $x + 3y = 6$, so $S = (6, 0)$.
2. $Q = (0, 4)$. The line $PA$ is $x + 3y = 3$, and its parallel through $Q$ is $x + 3y = 12 = 2$. So $S = (2, 0)$, and $3 \cdot 4 = 2$ in $\mathbb{F}_5$.
3. Run the construction backwards. Let $A \ne O$ and $Z = PA \cap l$. The line $IZ$ meets $OP$ in $Q$. With $W = IP \cap l$ the line $QW$ meets $m$ in $B$.
:::

::: answer chk:dsrg-pappus
1. All three points $P$, $S$ and $R$ are on the side $PR$. The point $S$ is also on the side $Q'R'$.
2. $P'Q'R'$ is inscribed in $PQR$. Both at once is not possible. Then $Q$ would be on $P'R'$ and $R'$ on $PQ$, and the step on the names shows that this leads to a contradiction.
3. There is none. Each line has only two points that are not on the other line, and a table needs three. So the condition is empty, and the plane is Pappian.
:::

::: answer chk:dsrg-dictionary
1. There is no finite one, by @cor:dsrg-finite. The plane $\mathbf{P}^2(\mathbb{H})$ is an infinite one.
2. The vectors are $p = (1, 0, 0)$, $q = (0, i, 0)$ and $r = (0, 0, j)$ after the scaling. So the points are $[0 : i : j]$, $[1 : 0 : j]$ and $[1 : i : 0]$.
3. Over $\mathbb{F}_9$ it holds, since $2 \ne 0$ there. Over $\mathbb{F}_8$ it does not hold.
:::

## Exercises

::: solution exr:dsrg-join-quaternion
Let the line be $ax + by + cz = 0$. The two points give $a + bj = 0$ and $bi + c = 0$. With $b = 1$ we get $a = -j$ and $c = -i$. So the line is $-jx + y - iz = 0$. For $(k, i, 0)$ the value is $-jk + i = -i + i = 0$, so this point is on the line. It is in fact $[1 : j : 0]$, since $(1, j, 0) k = (k, i, 0)$. For $(k, -i, 0)$ the value is $-i - i = -2i \ne 0$, so this point is not on the line.
:::

::: solution exr:dsrg-one-plus-one
The line $OP$ is the $y$-axis, and the line $PX$ is $y = 1$. For $A = B = (1, 0)$ the line $AY$ is $x = 1$, so $Q = (1, 1)$. The line $PB$ is $x + y = 1$. Its parallel through $Q$ is $x + y = 2$, so $S = (2, 0)$. For $A = (2, 0)$ and $B = (1, 0)$ we get $Q = (2, 1)$. The parallel to $PB$ through $Q$ is $x + y = 3 = 0$, so $S = (0, 0) = O$. This is $1 + 1 + 1 = 0$.
:::

::: solution exr:dsrg-gamma-five
For $C = [1 : 0 : 0]$ the group consists of the five maps $[x : y : z] \mapsto [x + sz : y : z]$ with $s \in \mathbb{F}_5$. For $C = [0 : 0 : 1]$ it consists of the four maps $[x : y : z] \mapsto [x : y : dz]$ with $d \ne 0$. They are in the groups, and by the count after @def:dsrg-transitive there are no more.

The plane has $31$ points and $31$ lines. It is Desarguesian, so it is $(C, l)$-transitive for all $C$ and $l$ (@cor:dsrg-all). By the same count each group $\Gamma(C, l)$ has $5$ elements if $C$ is on $l$, and $4$ if not. Each line contains $6$ points, so there are $31 \cdot 6 = 186$ pairs with $C$ on $l$, and each gives $4$ elations. There are $31 \cdot 25 = 775$ pairs with $C$ not on $l$, and each gives $3$ homologies. Centre and axis are unique, so nothing is counted twice. The number is $186 \cdot 4 + 775 \cdot 3 = 744 + 2325 = 3069$.
:::

::: solution exr:dsrg-square
Two pairs of opposite sides are parallel. They give the points $[1 : 0 : 0]$ and $[0 : 1 : 0]$ of the line $z = 0$. The other two lines are $y = x$ and $x + y = 1$, and their common point is $[1 : 1 : 2]$. Over $\mathbb{R}$ it is the centre $(\frac12, \frac12)$ of the square. Over $\mathbb{F}_3$ it is $(2, 2)$. Over $\mathbb{F}_4$ it is $[1 : 1 : 0]$, so the two diagonals are parallel. The three points lie on one line if and only if $[1 : 1 : 2]$ is on the line $z = 0$. This means $2 = 0$ in $F$.
:::

::: solution exr:dsrg-groups
We first choose good coordinates. If $C$ is on $l$, take a basis $u_1, u_2, u_3$ of $D^3$ with $C = [u_1]$ such that $u_1, u_2$ span $l$. If $C$ is not on $l$, take one with $C = [u_3]$ such that $u_1, u_2$ span $l$. In coordinates for this basis $l$ is the line $z = 0$, and $C$ is $[1 : 0 : 0]$ or $[0 : 0 : 1]$.

*Part 1.* For $s \in D$ let $\alpha_s$ be the map $[x : y : z] \mapsto [x + sz : y : z]$. It comes from a linear bijection. It fixes the points with $z = 0$. It also maps each line $by + cz = 0$ to itself, and these are the lines through $C$. So $\alpha_s \in \Gamma(C, l)$, and $\alpha_s \alpha_t = \alpha_{s + t}$. Different $s$ give different images $[s : 0 : 1]$ of $[0 : 0 : 1]$. Let $\alpha \in \Gamma(C, l)$. The image of $[0 : 0 : 1]$ is on the line $y = 0$ through $C$, and it is not $C$ and not on $l$. So it is $[s : 0 : 1]$ for some $s$, and $\alpha = \alpha_s$ by @prop:plax-determined.

*Part 2.* For $d \ne 0$ let $\delta_d$ be the map $[x : y : z] \mapsto [x : y : dz]$. It fixes the points with $z = 0$ and maps each line $ax + by = 0$ to itself. So $\delta_d \in \Gamma(C, l)$, and $\delta_d \delta_e = \delta_{de}$. Different $d$ give different images $[1 : 0 : d]$ of $[1 : 0 : 1]$. Let $\delta \in \Gamma(C, l)$. The image of $[1 : 0 : 1]$ is on the line $y = 0$, and it is not $C$ and not on $l$. So it is $[1 : 0 : d]$ with $d \ne 0$, and $\delta = \delta_d$.
:::

::: solution exr:dsrg-quaternion-dual
*Part 1.* The map $q \mapsto \bar q$ is a bijection with $\overline{q + r} = \bar q + \bar r$ and $\overline{qr} = \bar r \bar q$. So it is an isomorphism from $\mathbb{H}$ to $\mathbb{H}^{\mathrm{op}}$. By @thm:dsrg-plane the dual of $\mathbf{P}^2(\mathbb{H})$ is isomorphic to $\mathbf{P}^2(\mathbb{H}^{\mathrm{op}})$, and so to $\mathbf{P}^2(\mathbb{H})$.

*Part 2.* We have $(u \lambda)^* = \bar\lambda u^*$. So the line does not depend on the choice of $u$, by part 2 of @thm:dsrg-plane. Each row is $u^*$ for exactly one column $u$, and $u'^* = \mu u^*$ means $u' = u \bar\mu$. So $\pi$ is a bijection. For $u = (x, y, z)$ and $v = (x', y', z')$ the conjugate of $u^* v = \bar x x' + \bar y y' + \bar z z'$ is $\bar x' x + \bar y' y + \bar z' z = v^* u$. So one is $0$ if and only if the other is.

*Part 3.* For $q = a + bi + cj + dk$ the product $\bar q q$ is the real number $a^2 + b^2 + c^2 + d^2$. So $u^* u$ is a sum of real numbers that are not negative, and at least one of them is positive because $u \ne 0$. So $u^* u \ne 0$.
:::

::: solution exr:dsrg-dual-desargues
Let $\Pi$ be Desarguesian. By @thm:dsrg-coordinates it is isomorphic to $\mathbf{P}^2(D)$ for a division ring $D$. By @thm:dsrg-plane its dual is isomorphic to $\mathbf{P}^2(D^{\mathrm{op}})$. The ring $D^{\mathrm{op}}$ is a division ring, so the dual is Desarguesian by @thm:dsrg-desargues. The dual of the dual plane is $\Pi$. So the other direction follows from the first one.
:::

::: solution exr:dsrg-flags
*Part 1.* Let $P = [u_1]$, and let $u_1, u_2$ be a basis of $k$ and $u_1, u_2, u_3$ a basis of $D^3$. Choose $u_1', u_2', u_3'$ for $P'$ and $k'$ in the same way. The linear bijection of $D^3$ that sends $u_i$ to $u_i'$ gives the collineation.

*Part 2.* As in the proof of @prop:dsrg-fano we can choose vectors $p, q, r, o$ for the four points with $o = p + q + r$, and $p', q', r', o'$ with $o' = p' + q' + r'$. The vectors $p, q, r$ are a basis, and so are $p', q', r'$. The linear bijection that sends $p, q, r$ to $p', q', r'$ sends $o$ to $o'$.
:::

::: solution exr:dsrg-commute-figure
*Part 1.* We have $B \ne O$, so $PB \ne PO$ and $Z \ne Y$. The points $Y$ and $Z$ are not $X$, since $P$ is not on $m$. So $OZ \ne m$. If $OZ = PX$, then this line contains $O$ and $X$, so it is $m$, which is false. So $OZ$ and $PX$ meet in exactly one point. The point $P_2$ is on $OZ$ and on $PX$. If it is on $m$, then it is $PX \cap m = X$. Then $OZ$ contains $X$, so $OZ = m$, which is false. If it is on $l$, then it is $PX \cap l = X$, and we have the same contradiction. So $P_2$ is an allowed helping point.

*Part 2.* The first row is on $m$, and the second row is on $PX$. The common point of these lines is $X$, and it is none of the six points. For $Q$ we see this as follows: if $Q = X$, then $AY$ contains $X$, so $AY = m$ and $Y = X$, which is false. The rest was seen above.

The points of each row are different. By hypothesis $A$ and $S$ are not $O$. If $S = A$, then $QZ = QA = AY$, so $Z = Y$. If $Q = P$, then $AY = PY = OY$, so $A = O$. If $P_2 = P$, then $OZ = OP$, so $Z = Y$. If $P_2 = Q$, then $OZ = QZ$, and this line meets $m$ in $O$ and in $S$, so $S = O$. All this is false. So the table is allowed.

Now $C_{12} = OP \cap AQ = Y$ and $C_{13} = OP_2 \cap SQ = OZ \cap QZ = Z$. By the theorem of Pappus the point $C_{23} = A P_2 \cap S P$ is on $YZ = l$.

The sum of $B$ and $A$ with the helping point $P_2$ takes these steps. The first point on $l$ is $O P_2 \cap l = Z$. Then $P_2 X \cap BZ = PX \cap PB = P$. The second point on $l$ is $P_2 A \cap l = C_{23}$. The line $P C_{23}$ is $PS$, and it meets $m$ in $S$. So the result is $S$.
:::

::: solution exr:dsrg-count-figures
*Part 1.* The numbers are $0$, $2340$, $100800$ and $1581000$, and all figures close.

*Part 2.* There are $n^2 + n + 1$ points $C$ and $\binom{n + 1}{3}$ choices of three lines through $C$. We fix $C$ and the lines $a$, $b$, $c$. Each has $n$ points $\ne C$. We count the ordered pairs of triples $(P, Q, R)$ and $(P', Q', R')$ with $P \ne P'$ on $a$, $Q \ne Q'$ on $b$ and $R \ne R'$ on $c$. There are $n^3 (n - 1)^3$ of them.

A line that does not contain $C$ gives one triple on it, and there are $n^2$ such lines. So in $n^2 (n - 1)^3$ pairs the first triple is on a line, and the same number has the second one on a line. Both are on lines $k$ and $k'$ if $k \cap k'$ is on none of $a, b, c$. For a given $k$ there are $n - 2$ points for $k \cap k'$, and through each of them $n - 1$ lines $k'$ that are not $k$ and do not contain $C$. So there are $n^2 (n - 1)(n - 2)$ such pairs. So the number of the pairs of triangles is
$$ n^3 (n - 1)^3 - 2 n^2 (n - 1)^3 + n^2 (n - 1)(n - 2) = n^2 (n - 1)(n - 2) \big( (n - 1)^2 + 1 \big) . $$
The last factor is $n^2 - 2n + 2$. We divide by $2$, since the order of the triangles does not matter.
:::

::: solution exr:dsrg-third-centre
For $C = A$ and $C = B$ this is given. Let $C$ be another point of $l$, let $m \ne l$ be a line through $C$, and let $P \ne P'$ be points of $m$ off $l$. The lines $PA$ and $P'B$ are different, since a line that contains $A$ and $B$ is $l$. Let $Q$ be their common point. It is not on $l$, since otherwise $Q = A$ and $Q = B$. So some $\alpha \in \Gamma(A, l)$ has $\alpha(P) = Q$, and some $\beta \in \Gamma(B, l)$ has $\beta(Q) = P'$. The product $\beta \alpha$ is in the group of the elations with the axis $l$, by @thm:plax-elation-group. It maps $P$ to $P' \ne P$, so it is an elation. Its centre is on $l$ and on the line $PP' = m$. So the centre is $C$, and $\beta \alpha \in \Gamma(C, l)$.
:::

::: solution exr:dsrg-unit-coordinates
*Part 1.* Let $[v]$ be a point and $r = \sqrt{|x|^2 + |y|^2 + |z|^2}$ for $v = (x, y, z)$. Then $u = v r^{-1}$ is a unit column. Let $u$ and $v$ be unit columns with $[u] = [v]$. Then $v = u \lambda$ for some $\lambda \ne 0$, and $1 = |\lambda|^2 \cdot 1$ by the product rule for norms. The converse holds for the same reason.

*Part 2.* We have $(1, i, 0) j = (j, k, 0)$. So $\frac{1}{\sqrt2} (j, k, 0)$ is a unit column for this point.

*Part 3.* The map $v \mapsto qv$ is a bijection with $q(v \lambda) = (qv) \lambda$. So it is linear on the right space $\mathbb{H}^3$, and it gives a collineation. The point $[1 : i : 0]$ goes to $[q : qi : 0]$. This is the same point if and only if $(q, qi) = (\lambda, i \lambda)$ for some $\lambda$. This means $\lambda = q$ and $qi = iq$. If the map is the identity, then it also fixes $[1 : j : 0]$, so $qj = jq$. For $q = a + bi + cj + dk$ the first condition gives $c = d = 0$, and the second one gives $b = d = 0$. So $q$ is real. For real $q \ne 0$ the map is the identity, since $qv = vq$.
:::

::: solution exr:dsrg-abelian-homologies
By @thm:dsrg-coordinates and @exr:dsrg-groups we may assume that $\Pi = \mathbf{P}^2(D)$, and $\Gamma(O, l)$ is isomorphic to $D^\times$. This group is abelian if and only if $ab = ba$ for all $a, b \ne 0$ in $D$. For $a = 0$ or $b = 0$ the equation always holds. So the group is abelian if and only if $D$ is commutative. By @thm:rpp-pappus-commutative this holds if and only if $\Pi$ is Pappian.
:::

::: solution exr:dsrg-lean-quaternions
Take $i$ and $j$. The coefficient of $k$ is $1$ in $ij$ and $-1$ in $ji$.

```lean
import Mathlib

theorem quaternions_not_commutative :
    ∃ a b : Quaternion ℝ, a * b ≠ b * a := by
  refine ⟨⟨0, 1, 0, 0⟩, ⟨0, 0, 1, 0⟩, fun h => ?_⟩
  have hk := congrArg QuaternionAlgebra.imK h
  rw [Quaternion.imK_mul, Quaternion.imK_mul] at hk
  norm_num at hk
```
:::

::: solution exr:dsrg-prime-power
By @lem:dsrg-translations the group $T$ of the elations with the axis $l$ has one element for each point off $l$. So $|T| = n^2$. Each point of $l$ is the centre of some elation in $T$, so there are two different centres. By @thm:plax-elation-group all elements $\ne 1$ of $T$ have the same prime order $p$, since a finite group has no element of infinite order. Suppose that a prime $q$ divides $|T|$. By Cauchy's theorem $T$ has an element of order $q$, so $q = p$. So $n^2 = |T|$ is a power of $p$, and then $n$ is a power of $p$ as well.
:::

::: solution exr:dsrg-converse
We check the hypotheses of the theorem of Desargues for $P P' Y$ and $Q Q' Z$ with the centre $X$.

If $Y$ is on $PP'$, then $PY = PR$ contains $P'$, and $P'Y = P'R'$ contains $P$. So $PR$ and $P'R'$ are both $PP'$, but they are different. So $PP'Y$ is a triangle. In the same way $QQ'Z$ is a triangle. The point $X$ is not on the list of the six vertices, because $P, P', Q, Q'$ are not on $l$ and $Y$ and $Z$ are not $X$. The partners $P, Q$ are different, and so are $P', Q'$ and $Y, Z$. The line $PQ$ contains $X$, the line $P'Q'$ contains $X$, and $YZ = l$ contains $X$. These three lines are different, since $PQ \ne P'Q'$, and $l$ contains no vertex.

So the figure closes. The three common points of the sides are $PP' \cap QQ'$, then $PY \cap QZ = PR \cap QR = R$, and $P'Y \cap Q'Z = P'R' \cap Q'R' = R'$. They lie on one line. Since $R \ne R'$, this line is $RR'$. So the common point of $PP'$ and $QQ'$ is on $RR'$.
:::

::: solution exr:dsrg-order-four
Each line has $5$ points, and the plane has $21$. Let $E = AC \cap BD$, $F = AD \cap BC$ and $G = AB \cap CD$ be the diagonal points. They are different and none is a vertex. For instance $E = G$ would be on $AC$ and on $AB$, so it would be $A$, but $A$ is not on $CD$.

*Part 1.* Two of the six sides meet in a vertex or, if they have no common vertex, in a diagonal point. So a side has two vertices, one diagonal point and two more points, and these two are on no other side. The number of points on the sides is $4 + 3 + 6 \cdot 2 = 19$. So exactly two points are left.

*Part 2.* Consider the three lines through $G$ that are not $AB$ and not $CD$. Let $k$ be one of them. It contains no vertex, since a line through $G$ and a vertex is $AB$ or $CD$. It has four points $\ne G$. Each of the sides $AC$, $BD$, $AD$, $BC$ meets $k$ in one of these four points, since $G$ is on none of these sides. The point $E$ is on two of the four sides, and so is $F$. The points $U$ and $V$ are on none, and each other point is on at most one. So the four points together lie on the four sides exactly four times. If $k$ contains $E$ and $F$, then its other two points are on no side, so they are $U$ and $V$. If $k$ contains exactly one of $E$ and $F$, then its other three points give two, so exactly one of them is $U$ or $V$.

Suppose that $E$, $F$, $G$ are not on one line. Then the lines $GE$ and $GF$ are different, and each contains exactly one of $U$ and $V$. They do not contain the same one, since they meet only in $G$, and $G$ is on a side. The same holds at $E$ and at $F$, by the same argument with other names. So the three lines $GE$, $GF$, $EF$ contain one of $U$ and $V$ each, and any two of them contain different ones. But there are only two points. This is a contradiction. So $E$, $F$, $G$ lie on one line, and it contains $U$ and $V$.

*Part 3.* No three of $A, B, C, D$ are on a line. A line through two vertices is a side, and it does not contain $U$ or $V$. A line through $U$ and $V$ contains $G$ and $E$ by part 2. If it contained $A$, then it would be $AG = AB$, and also $AE = AC$. But these lines are different. The same argument works for $B$, $C$ and $D$.
:::

::: solution exr:dsrg-both-kinds
*Part 1.* $X$ is a partial plane, since two of the seven points have one common line and $E$ is on no line. The Fano plane has four points without three on a line of $X$. So $\Pi$ is a projective plane by @prop:plax-free-plane. The lines of $\Pi$ through two points of the Fano plane are the lines of $X$, since two points have only one common line. So the four points are a quadrangle of $\Pi$, and its diagonal points are those in the Fano plane. They lie on one line by @prop:dsrg-fano for $D = \mathbb{F}_2$.

*Part 2.* The lines $AB$, $AC$, $BC$ are different lines of $X$, and none contains $E$. So $A, B, C, E$ is a quadrangle. Suppose that its diagonal points $AB \cap CE$, $AC \cap BE$ and $BC \cap AE$ lie on a line $h$. Take the four points with the three diagonal points, and the six sides with $h$. The seven points are different, and so are the seven lines, because a side contains only one diagonal point. Each side contains two vertices and one diagonal point, and $h$ contains the three diagonal points. Each vertex is on three sides, and each diagonal point is on two sides and on $h$. So this is a confined configuration of $F(X)$. By @thm:plax-free it is contained in $X$. But it has lines through $E$, and $X$ has none. This is a contradiction.

*Part 3.* If $\Pi$ is Desarguesian, then it is $\mathbf{P}^2(D)$ for a division ring $D$. By @prop:dsrg-fano either all quadrangles have their diagonal points on a line, or none has. Parts 1 and 2 show that $\Pi$ has quadrangles of both kinds.
:::
