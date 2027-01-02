---
title: Desargues without an axiom
---

The tent at the start of the chapter proves the theorem of Desargues for two triangles in different planes. But what if both triangles are drawn in one plane? Then the two planes of the tent are the same, and the argument has nothing to say. The answer has three steps. Lift one corner of each triangle out of the plane, use the tent, and look at its shadow.

We use the words of @sec:dsrg-plane in a space. Let $PQR$ and $P'Q'R'$ be two triangles, and let $C$ be a point that is none of the six vertices. The triangles are in perspective from $C$ if $P \ne P'$, $Q \ne Q'$, $R \ne R'$, and if $PP'$, $QQ'$, $RR'$ are three different lines through $C$. These lines need not be in one plane. The lines $PQ$ and $P'Q'$ are different, since otherwise $PP' = QQ'$. They are in the plane $\langle C, P, Q \rangle$, so they have exactly one common point. So the points
$$ X = PQ \cap P'Q', \qquad Y = PR \cap P'R', \qquad Z = QR \cap Q'R' $$ {#eq:vebl-meets}
exist, as in @eq:dsrg-meets. The figure closes if $X$, $Y$ and $Z$ are on one line.

::: theorem thm:vebl-desargues (Desargues in space) {lean="none: this library has not stated it yet"}
Let $\mathcal{P}$ be a synthetic projective space of dimension at least $3$. Then the figure of Desargues closes for each two triangles of $\mathcal{P}$ that are in perspective from a point.
:::

::: proof
*Three lines that are not in one plane.* Suppose that $CP$, $CQ$, $CR$ are not in one plane. Let $S = \langle C, P, Q, R \rangle$. Its dimension is $3$. The planes $E = \langle P, Q, R \rangle$ and $E' = \langle P', Q', R' \rangle$ are contained in $S$. They are different. Otherwise $E$ contains $P$ and $P'$, so it contains $C$ and the three lines. So $\langle E, E' \rangle = S$, and @eq:vebl-dimension gives $\dim (E \cap E') = 2 + 2 - 3 = 1$. The points $X$, $Y$ and $Z$ are in $E$ and in $E'$. So they are on the line $E \cap E'$.

*The lift.* Now suppose that the three lines are in one plane $E$. Then all vertices are in $E$. Since $\dim \mathcal{P} \ge 3$, there is a point $O$ that is not in $E$. Let $P_1$ be a third point of the line $OP$. It is not in $E$, since $OP$ meets $E$ only in $P$. The lines $CP_1$ and $OP'$ are in the plane $\langle O, C, P \rangle$. They are different: if $OP'$ contains $P_1$, then it is the line $OP$, and it meets $E$ in $P$ and in $P'$. So they have exactly one common point $P_2$.

We check that the triangles $P_1 Q R$ and $P_2 Q' R'$ are in perspective from $C$. The line $OP'$ meets $E$ only in $P'$. So $P_2 \ne C$. Also $P_2 \ne P'$, since otherwise the line $CP_1$ is the line $CP'$ of $E$. So $P_2$ is not in $E$. We saw that $P_1$ is not on $OP'$, so $P_2 \ne P_1$. The points $P_1$ and $P_2$ are not in $E$, so $P_1 Q R$ and $P_2 Q' R'$ are triangles. The lines $CP_1$, $CQ$ and $CR$ are three different lines, and they are not in one plane, since $CQ$ and $CR$ generate $E$.

*The shadow.* By the first case the points $X_1 = P_1 Q \cap P_2 Q'$, $Y_1 = P_1 R \cap P_2 R'$ and $Z = QR \cap Q'R'$ are on one line $k$. We show that $X$ is on the line $O X_1$. The planes $\langle O, P, Q \rangle$ and $\langle O, P', Q' \rangle$ meet $E$ in the lines $PQ$ and $P'Q'$. So they are different, and their common points form at most a line. The point $O$ is in both, and so is $X$. The point $X_1$ is on $P_1 Q$ and on $P_2 Q'$, so it is in both as well. And $X_1 \ne O$, since otherwise $P_1 Q$ is the line $OP$, which meets $E$ only in $P$. So $X$ is on the line $O X_1$. In the same way $Y$ is on $O Y_1$.

So $X$, $Y$ and $Z$ are in $\langle O, k \rangle$. This subspace has at most the dimension $2$, and it contains the point $O$, which is not in $E$. So its intersection with $E$ has at most the dimension $1$. The points $X$, $Y$ and $Z$ are in this intersection, so they are on one line.
:::

The proof uses nothing but dimensions. It has no coordinates, no lengths and no commutative law. And the proof needs the point $O$. Without a third dimension there is no place to put it.

::: example ex:vebl-lift (A lift over $\mathbb{F}_3$)
In $\mathbf{P}^3(\mathbb{F}_3)$ let $E$ be the plane $w = 0$. Take $C = [1 : 1 : 1 : 0]$, $P = [1 : 0 : 0 : 0]$, $Q = [0 : 1 : 0 : 0]$, $R = [0 : 0 : 1 : 0]$ and
$$ P' = [2 : 1 : 1 : 0], \qquad Q' = [1 : 2 : 1 : 0], \qquad R' = [1 : 1 : 2 : 0] . $$
The vectors are $p' = p + c$, $q' = q + c$ and $r' = r + c$, so $X = [1 : 2 : 0 : 0]$, $Y = [1 : 0 : 2 : 0]$ and $Z = [0 : 1 : 2 : 0]$. Let $O = [0 : 0 : 0 : 1]$ and $P_1 = [1 : 0 : 0 : 1]$. The point $P_2$ is on $C P_1$ and on $O P'$. It is $[2 : 1 : 1 : 1]$, with the vector $p_1 + c$. So $X_1 = [1 : 2 : 0 : 1]$, from $p_1 - q$, and $Y_1 = [1 : 0 : 2 : 1]$. The line $k$ through $X_1$ and $Y_1$ contains $Z$, because $x_1 - y_1 = (0, 2, 1, 0)$ is $2z$. If we set the last coordinate to $0$, then $X_1$ and $Y_1$ become $X$ and $Y$. This is the shadow from the point $O$.
:::

## Which planes lie in a space?

::: corollary cor:vebl-embedding (Planes in a space) {lean="none: this library has not stated it yet"}
A projective plane is isomorphic to a plane of a synthetic projective space of dimension at least $3$ if and only if it is isomorphic to $\mathbf{P}^2(D)$ for a division ring $D$.
:::

::: proof
Let $E$ be a plane of such a space. By @thm:vebl-desargues all figures of Desargues in $E$ close, so $E$ is a [[desarguesian-plane|Desarguesian plane]]. By part 2 of @thm:dsrg-coordinates it is isomorphic to $\mathbf{P}^2(D)$. Conversely, $\mathbf{P}^2(D)$ is isomorphic to the plane of $\mathbf{P}^3(D)$ that belongs to the linear subspace $D^3 \oplus 0$ of $D^4$.
:::

So Moulton's plane is not a plane of any space of dimension at least $3$, and the free plane on four points is not one either (@cor:plax-free-desargues). No set of points and lines with V1, V2 and V3 can contain these planes and one more point.

The statement also explains why Desargues is the right axiom for a plane. It says what a plane must satisfy, if it has a space around it. Pappus says more: the numbers commute. The space $\mathbf{P}^3(\mathbb{H})$ has a plane in which Pappus fails.

::: check chk:vebl-desargues
1. In the proof, why must the line $OP$ have a third point $P_1$? What would go wrong with $P_1 = O$?
2. The space has dimension $3$, and two triangles in perspective from $C$ lie in two different planes. Is it possible that $CP$, $CQ$ and $CR$ are in one plane?
3. Let $\Pi$ be a projective plane of order $9$ that is not Desarguesian. Can $\Pi$ be a plane of a projective space of dimension at least $3$?
:::
