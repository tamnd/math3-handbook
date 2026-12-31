---
title: Pappus gives Desargues
---

The theorem of Pappus uses two lines with three points on each. Let $\ell_1 \ne \ell_2$ be the lines. Let $A_1, A_2, A_3$ be different points of $\ell_1$, and $B_1, B_2, B_3$ different points of $\ell_2$, and let none of them be on both lines. We write this as a table with two rows:
$$ \begin{pmatrix} A_1 & A_2 & A_3 \\ B_1 & B_2 & B_3 \end{pmatrix} , \qquad C_{ij} = A_i B_j \cap A_j B_i . $$ {#eq:dsrg-pappus-table}
The theorem says that the three cross points $C_{12}$, $C_{13}$ and $C_{23}$ lie on one line. A plane is a **Pappian plane** if this holds in it for all such tables (@def:rpp-pappian). By @thm:rpp-pappus-commutative the plane $\mathbf{P}^2(D)$ is Pappian if and only if $D$ is a field.

This says nothing about a plane for which no coordinates are known. For them there is a theorem from 1905. G2 stated it as @thm:rpp-hessenberg without a proof. The proof needs no maps and no algebra, only the table three times.

::: theorem thm:dsrg-hessenberg (Hessenberg's theorem) {lean="none: this library has not stated it yet"}
Each Pappian plane is a Desarguesian plane.
:::

We call this **Hessenberg's theorem** [@hessenberg1905].

Let $PQR$ and $P'Q'R'$ be two triangles in perspective from $O$, and let $X$, $Y$, $Z$ be the points of @eq:dsrg-meets. We say that $P'Q'R'$ is inscribed in $PQR$ if $P'$ is on $QR$, $Q'$ is on $PR$ and $R'$ is on $PQ$. The plan:

1. If neither triangle is inscribed in the other, then we can name the vertices so that $P$ is not on $Q'R'$ and $Q'$ is not on $PR$.
2. With such names, two tables give two lines through a helping point $S_1$, one with $Z$ and one with $Y$. A third table connects them with $X$.
3. If one triangle is inscribed in the other, then two other helping points work, and again there are three tables.
4. In each step we check that the points of a table are different and that none is on both lines.

::: proof
We use these facts all the time. The lines $OP$, $OQ$, $OR$ are different. As in the proof of @lem:dsrg-position, a vertex does not lie on a side of the other triangle that contains its partner. For example $P$ is not on $P'Q'$. And $O$ is on none of the six sides.

*The names.* The opposite side of $P$ is $Q'R'$, the opposite side of $P'$ is $QR$, and so on. Suppose that there are no names as in step 1. Then for any two different letters, say $P$ and $Q$, the point $P$ is on its opposite side $Q'R'$, or $Q'$ is on its opposite side $PR$. If all of $P, Q, R$ are on their opposite sides, then $PQR$ is inscribed in $P'Q'R'$. Otherwise some vertex is not, say $P$ is not on $Q'R'$. Then $Q'$ is on $PR$, and $R'$ is on $PQ$. If $P'$ is on $QR$, then $P'Q'R'$ is inscribed in $PQR$. If it is not, then we use $P'$ in place of $P$ and get that $Q$ is on $P'R'$ and $R$ is on $P'Q'$. Then $PQ$ and $P'R'$ both contain $Q$ and $R'$. These points are different, because they lie on different lines through $O$. So $PQ = P'R'$, and this line contains $P$ and $P'$. So it is $OP$, but $O$ is on no side. This is a contradiction.

So there are two cases. In the first, after a change of the names, $P$ is not on $Q'R'$ and $Q'$ is not on $PR$. In the second, one triangle is inscribed in the other.

*The first case.* Let
$$ S = PR \cap Q'R', \quad S_1 = PQ' \cap OR, \quad U = PQ \cap OS, \quad V = P'Q' \cap OS . $$ {#eq:dsrg-hessenberg-points}
The point $S$ is not $P$ and not $Q'$ by the choice of the names. It is not $R$ and not $R'$, since $R$ is not on $Q'R'$ and $R'$ is not on $PR$. So it is not on $OP$, $OQ$ or $OR$, because each of these lines meets $PR$ or $Q'R'$ only in one of the four points. The point $S_1$ is not $P$ and not $Q'$. So it is not on $OP$ and not on $OQ$. It is not $O$, since $O$ is not on $PQ'$. @fig:dsrg-hessenberg shows all these points. We use the tables
$$ \begin{pmatrix} O & Q & Q' \\ P & S & R \end{pmatrix}, \qquad \begin{pmatrix} O & P' & P \\ Q' & S & R' \end{pmatrix}, \qquad \begin{pmatrix} P & Q' & S_1 \\ V & U & S \end{pmatrix} . $$ {#eq:dsrg-three-tables}

The first table has the lines $OQ$ and $PR$. The points $O$ and $Q$ are not on $PR$, and $Q'$ is not on it by the choice of the names. The points $P$, $S$ and $R$ are different, and none is on $OQ$. The cross points are $OS \cap PQ = U$, $OR \cap PQ' = S_1$ and $QR \cap Q'S = QR \cap Q'R' = Z$. So $U$, $S_1$ and $Z$ lie on one line.

The second table has the lines $OP$ and $Q'R'$. The points $O$ and $P'$ are not on $Q'R'$, and $P$ is not on it by the choice of the names. The points $Q'$, $S$ and $R'$ are different, and none is on $OP$. The cross points are $OS \cap P'Q' = V$, $OR' \cap PQ' = S_1$ and $P'R' \cap PS = P'R' \cap PR = Y$. So $V$, $S_1$ and $Y$ lie on one line.

If $U = V$, then this point is on $PQ$ and on $P'Q'$, so it is $X$. It is not $S_1$. Otherwise $S_1$ is on $PQ$ and on $PQ'$, so it is $P$, which is false. So the two lines are both $X S_1$, and they contain $Y$ and $Z$. The figure closes.

If $U \ne V$, then we use the third table, with the lines $PQ'$ and $OS$. The points $P$, $Q'$ and $S_1$ are different. None is on $OS$, because $S$ is on none of the lines $OP$, $OQ$, $OR$, and the three points lie on these lines and are not $O$. The point $S$ is not on $PQ'$, since otherwise $S$ and $P$ give $PQ' = PR$, but $Q'$ is not on $PR$. If $U$ is on $PQ'$, then $U = P$, and if $V$ is on $PQ'$, then $V = Q'$. But $P$ and $Q'$ are not on $OS$. If $U = S$, then $S$ is on $PQ$ and $PR$, so $S = P$. If $V = S$, then $S$ is on $P'Q'$ and $Q'R'$, so $S = Q'$. Both are false. So the table is allowed. Its cross points are $PU \cap Q'V = PQ \cap P'Q' = X$, then $PS \cap S_1 V = Y$, since $Y$ is on $PR$ and on $S_1 V$, and $Q'S \cap S_1 U = Z$ for the same reason. So $X$, $Y$, $Z$ lie on one line.

*The second case.* We may assume that $P'Q'R'$ is inscribed in $PQR$. The point $X$ is not $R$, since $R$ is not on $PQ$. The line $RX$ is not $OP$ or $OQ$, because $R$ is on neither. Let
$$ G = RX \cap OP, \qquad H = RX \cap OQ . $$ {#eq:dsrg-inscribed-points}
@fig:dsrg-inscribed shows them. We use the tables
$$ \begin{pmatrix} O & R' & R \\ X & Q' & P' \end{pmatrix}, \qquad \begin{pmatrix} O & R' & R \\ X & P' & Q' \end{pmatrix}, \qquad \begin{pmatrix} G & P' & P \\ Q' & H & Q \end{pmatrix} . $$ {#eq:dsrg-inscribed-tables}

The first two tables have the lines $OR$ and $P'Q'$. The points $O$ and $R'$ are not on $P'Q'$. If $R$ is on $P'Q'$, then this line contains $R$ and $P'$, so it is $QR$. Then $Q'$ is on $QR$, which is false. The points $P'$ and $Q'$ are not on $OR$. If $X$ is on $OR$, then it is the point $R'$ of $PQ$, but $R'$ is not on $P'Q'$. And $X$ is not $P'$ or $Q'$. So the tables are allowed.

In the first table $R'X = PQ$, $RP' = QR$ and $RQ' = PR$. The cross points are $OQ' \cap R'X = Q$, then $OP' \cap RX = G$, and $R'P' \cap RQ' = P'R' \cap PR = Y$. So $Q$, $G$ and $Y$ lie on one line. The second table has the names $P$ and $Q$ exchanged. Its cross points are $OP' \cap R'X = P$, then $OQ' \cap RX = H$, and $R'Q' \cap RP' = Q'R' \cap QR = Z$. So $P$, $H$ and $Z$ lie on one line.

The third table has the lines $OP$ and $OQ$. The points $P$ and $P'$ are not $O$. If $G = O$, then $X$ is on $OR$, which is false. If $G = P'$, then the line $RX$ contains $R$ and $P'$, so it is $QR$. Then $X$ is on $QR$ and on $PQ$, so it is $Q$, but $Q$ is not on $P'Q'$. If $G = P$, then $RX = PR$, and $X = P$, which is false in the same way. So $G$, $P'$ and $P$ are different and none is $O$. The same holds for $Q'$, $H$ and $Q$. The cross points are $GH \cap P'Q' = RX \cap P'Q' = X$, then $GQ \cap PQ' = GQ \cap PR = Y$, and $P'Q \cap PH = QR \cap PH = Z$. So $X$, $Y$, $Z$ lie on one line, and the figure closes.
:::

::: figure fig:dsrg-hessenberg {fig=g25-dsrg-hessenberg width=0.85}
The first case of the proof. The helping points are $S$ on $PR$ and $Q'R'$, $S_1$ on $PQ'$ and $OR$, and $U$ and $V$ on $OS$. The first table puts $U, S_1, Z$ on a line, the second one $V, S_1, Y$, and the third one $X, Y, Z$.
:::

::: figure fig:dsrg-inscribed {fig=g25-dsrg-inscribed width=0.85}
The second case of the proof, with $P'Q'R'$ inscribed in $PQR$. The helping points are $G$ on $OP$ and $H$ on $OQ$, both on the line $RX$. The first table puts $Q, G, Y$ on a line, the second one $P, H, Z$, and the third one $X, Y, Z$.
:::

::: example ex:dsrg-inscribed (An inscribed triangle over $\mathbb{F}_7$)
In $\mathbf{P}^2(\mathbb{F}_7)$ let $P = [1:0:0]$, $Q = [0:1:0]$, $R = [0:0:1]$ and $O = [1:1:1]$. The line $OP$ is $y = z$, and it meets $QR$ in $P' = [0:1:1]$. In the same way $Q' = [1:0:1]$ and $R' = [1:1:0]$. So $P'Q'R'$ is inscribed in $PQR$. The line $P'Q'$ is $x + y - z = 0$, and it meets $PQ$ in $X = [1:-1:0]$. In the same way $Y = [1:0:-1]$ and $Z = [0:1:-1]$. They lie on the line $x + y + z = 0$.

The proof takes this path. The line $RX$ is $x + y = 0$. It meets $OP$ in $G = [-1:1:1]$ and $OQ$ in $H = [1:-1:1]$. The points $Q$, $G$ and $Y$ lie on the line $x + z = 0$, and $P$, $H$ and $Z$ lie on $y + z = 0$.
:::

::: corollary cor:dsrg-pappian (Pappian planes are the planes over fields) {lean="none: this library has not stated it yet"}
A projective plane is Pappian if and only if it is isomorphic to $\mathbf{P}^2(F)$ for a field $F$. The field is unique up to isomorphism.
:::

::: proof
For a field $F$ the plane $\mathbf{P}^2(F)$ is Pappian by @thm:rpp-pappus. Conversely, a Pappian plane is Desarguesian by @thm:dsrg-hessenberg. So it is isomorphic to $\mathbf{P}^2(D)$ for a division ring $D$ by @thm:dsrg-coordinates, and $D$ is unique up to isomorphism. By @thm:rpp-pappus-commutative $D$ is commutative.
:::

::: check chk:dsrg-pappus
1. In the first table of @eq:dsrg-three-tables, which sides of the triangles contain the three points of the second row?
2. Which triangle of @ex:dsrg-inscribed is inscribed in which? Can each of two triangles in perspective be inscribed in the other?
3. In the plane of order $2$, how many tables @eq:dsrg-pappus-table are there? Why is this plane Pappian?
:::
