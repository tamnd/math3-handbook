---
title: The plane over a division ring
---

A [[division-ring|division ring]] is a ring in which $1 \ne 0$ and each nonzero element has an inverse. A field is a commutative one. The quaternions $\mathbb{H}$ are the best known example that is not commutative. G2 used division rings for a plane without the theorem of Pappus, and it left a part of the linear algebra out (@sec:rpp-desargues-pappus). We fill this in now.

Let $D$ be a division ring. In this volume a vector space over $D$ is a right space: scalars stand on the right of vectors, and $(v \lambda) \mu = v (\lambda \mu)$. The space $D^3$ consists of columns $(x, y, z)$. The rules for bases and dimension are those over a field. The proofs use sums, products and inverses of scalars, and never the commutative law. This is the remark in the proof of @thm:lmod-ibn-division, and a right space over $D$ is a left space over the [[opposite-ring|opposite ring]] $D^{\mathrm{op}}$ by @prop:lmod-right-is-left. In particular, for subspaces $U$ and $W$ of a space of finite dimension
$$ \dim U + \dim W = \dim (U + W) + \dim (U \cap W) . $$ {#eq:dsrg-dimension}

The points of $\mathbf{P}^2(D)$ are the subspaces of dimension $1$ of $D^3$. We write $[v] = \{ v \lambda : \lambda \in D \}$ for $v \ne 0$, and $[x : y : z]$ for the point of the column $(x, y, z)$. The lines are the subspaces of dimension $2$. A point lies on a line if it is contained in it.

A row $r = (a, b, c) \ne 0$ of $D$ gives a map $v \mapsto rv = ax + by + cz$ from $D^3$ to $D$. It is linear, since $r(v \lambda) = (rv) \lambda$. So the coefficients of an equation stand on the left. This is the reason for scalars on the right.

::: theorem thm:dsrg-plane (The plane over a division ring) {lean="none: this library has not stated it yet"}
Let $D$ be a division ring.

1. $\mathbf{P}^2(D)$ is a projective plane.
2. Its lines are the sets $\{ [v] : rv = 0 \}$ for the rows $r \ne 0$. Two rows $r$ and $r'$ give the same line if and only if $r' = \mu r$ for some $\mu \ne 0$.
3. The dual plane of $\mathbf{P}^2(D)$ is isomorphic to $\mathbf{P}^2(D^{\mathrm{op}})$.
:::

::: proof
*Part 1.* Two points $[u] \ne [v]$ span a subspace of dimension $2$, and it is the only one that contains both. This is P1. Let $U \ne W$ be two lines. Then $U + W$ is larger than $U$, so it is $D^3$. By @eq:dsrg-dimension the dimension of $U \cap W$ is $2 + 2 - 3 = 1$. This is P2. The unit vectors $e_1, e_2, e_3$ and their sum are four vectors of which any three are a basis. This is P3.

*Part 2.* Let $r \ne 0$. The map $v \mapsto rv$ is onto $D$, so its kernel has dimension $2$, and it is a line. Now let $U$ be a line. Take a basis $u_1, u_2$ of $U$ and add a vector $u_3$ to a basis of $D^3$. The linear map to $D$ that sends $u_1, u_2, u_3$ to $0, 0, 1$ is $v \mapsto rv$ for a row $r$, whose entries are the images of $e_1, e_2, e_3$. Its kernel is $U$. Let $r'$ be another row with the kernel $U$, and $\mu = r' u_3$. Then $\mu \ne 0$, and $r'$ and $\mu r$ agree on $u_1$, $u_2$ and $u_3$. So $r' = \mu r$. The converse holds since $(\mu r) v = \mu (r v)$.

*Part 3.* The rows form a left space over $D$ of dimension $3$. So they are a right space over $D^{\mathrm{op}}$, and its subspaces of dimension $1$ are the points of $\mathbf{P}^2(D^{\mathrm{op}})$. By part 2 the map that sends the subspace $D r$ of the row space to the line $rv = 0$ is a bijection from these points to the lines of $\mathbf{P}^2(D)$. For a point $[v]$, the rows $r$ with $rv = 0$ form a left subspace of dimension $2$. This is part 2 with left and right exchanged, and it also shows that each subspace of dimension $2$ of the row space belongs to exactly one point $[v]$. So the lines through $[v]$ correspond to the points of a line of $\mathbf{P}^2(D^{\mathrm{op}})$, and each line of this plane occurs once.
:::

::: example ex:dsrg-quaternion-line (A line over the quaternions)
Take $u = (1, i, 0)$ and $v = (j, 0, 1)$ over $\mathbb{H}$. We look for the line $ax + by + cz = 0$ through $[u]$ and $[v]$. The two conditions are $a + bi = 0$ and $aj + c = 0$. With $b = 1$ we get $a = -i$ and $c = -aj = ij = k$. So the line is
$$ -i x + y + k z = 0 . $$ {#eq:dsrg-quaternion-line}
Is the point $[1 : i : 0]$ also $[i : -1 : 0]$? Yes, since $(1, i, 0) i = (i, -1, 0)$. And is it $[k : j : 0]$? We have $(1, i, 0) k = (k, ik, 0) = (k, -j, 0)$. So $[k : -j : 0]$ is the same point, and $[k : j : 0]$ is a different one. If you multiply on the wrong side, you get $k \cdot i = j$ and a wrong answer.
:::

## The figure of Desargues

We repeat the statement, with the names that we use in the whole chapter. A triangle is three points that are not on one line.

Let $PQR$ and $P'Q'R'$ be two triangles, and let $C$ be a point that is none of the six vertices. The triangles are in perspective from $C$ if $P \ne P'$, $Q \ne Q'$, $R \ne R'$, and if $PP'$, $QQ'$, $RR'$ are three different lines through $C$. Then the sides $PQ$ and $P'Q'$ are different, since otherwise $PP' = QQ'$. The same holds for the other sides. So there are three points
$$ X = PQ \cap P'Q', \qquad Y = PR \cap P'R', \qquad Z = QR \cap Q'R' . $$ {#eq:dsrg-meets}
We say that the figure closes if $X$, $Y$ and $Z$ lie on one line. A plane is a [[desarguesian-plane|Desarguesian plane]] if the figure closes for each pair of triangles in perspective from a point (@def:rpp-desarguesian).

::: lemma lem:dsrg-position (Positions in the figure) {lean="none: this library has not stated it yet"}
Let the triangles $PQR$ and $P'Q'R'$ be in perspective from $C$, in any plane. Then $X$, $Y$, $Z$ are different from each other. If two of them lie on a line $l$, then none of the six vertices is on $l$.
:::

::: proof
The point $P$ is not on $P'Q'$. Otherwise $P'Q'$ contains $P$ and $P'$, so it is the line $CP$, and $Q'$ is on it. Then $CQ' = CP$, but these lines are different. By the same argument no vertex lies on a side of the other triangle that contains its partner. So $X$ is none of $P, Q, P', Q'$, and the same holds for $Y$ and $Z$ with their sides.

If $X = Y$, then this point is on $PQ$ and on $PR$, so it is $P$. This was excluded. So $X \ne Y$, and in the same way $Z$ is different from both. Let $X$ and $Y$ lie on $l$, so $l = XY$. If $P$ is on $l$, then $l$ contains $P$ and $X$, so $l = PQ$. In the same way $l = PR$, and this is a contradiction. If $Q$ is on $l$, then $l$ contains $Q$ and $X$, so $l = PQ$. Then $Y$ is on $PQ$ and on $PR$, so $Y = P$, which was excluded. The same argument works for $R$, and with the other triangle for $P'$, $Q'$, $R'$.
:::

::: theorem thm:dsrg-desargues (Desargues over a division ring) {lean="none: this library has not stated it yet"}
Let $D$ be a division ring. Then $\mathbf{P}^2(D)$ is a Desarguesian plane.
:::

::: proof
Let $C = [c]$, $P = [p]$ and $P' = [p']$. The point $P'$ is on the line $CP$, and it is not $C$ and not $P$. So $p' = p \lambda + c \mu$ with $\lambda, \mu \ne 0$. We replace $p$ by $p \lambda \mu^{-1}$ and $p'$ by $p' \mu^{-1}$. The points do not change, and now $p' = p + c$. In the same way we choose vectors with $q' = q + c$ and $r' = r + c$.

Then $p - q = p' - q'$. This vector is not $0$. It lies in the span of $p$ and $q$ and in the span of $p'$ and $q'$. So $X = [p - q]$, and in the same way $Y = [p - r]$ and $Z = [q - r]$. The sum of $p - q$ and $q - r$ is $p - r$. So $X$, $Y$ and $Z$ lie in the subspace that $p - q$ and $q - r$ span. It has dimension $2$, because $p$, $q$, $r$ are linearly independent.
:::

The proof is the one over a field, with an eye on the side of the scalars. It adds vectors and scales each vector on its own, and it never exchanges two scalars.

::: check chk:dsrg-plane
1. Find the common point of the line $-ix + y + kz = 0$ of $\mathbf{P}^2(\mathbb{H})$ and the line $z = 0$.
2. In $\mathbf{P}^2(\mathbb{H})$, do the equations $ix + jy = 0$ and $x + ky = 0$ describe the same line? And $ix + jy = 0$ and $x - ky = 0$?
3. In the proof of @thm:dsrg-desargues, where is it used that the line $CP$ is not the line $CQ$?
:::
