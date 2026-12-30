---
title: Three axioms
---

What are the axioms of a space? Any two points must have a joining line. Two lines need not meet, since space has skew lines. But two lines in one plane must meet, and here is the difficulty. The axioms speak about points and lines only, and the word "plane" is not there. The way out is to say that two lines are in one plane by means of other lines. Look at @fig:vebl-axiom. If the lines $AB$ and $CE$ have a common point, then all four points are in one plane, and so $AC$ and $BE$ must meet as well.

::: figure fig:vebl-axiom {fig=g25-vebl-axiom width=0.85}
Left: the axiom V2. If $AB$ and $CE$ meet, then $AC$ and $BE$ meet. Right: the form that we use most. A line that meets two sides of a triangle $PQR$ in different points that are not $P$ also meets the third side $QR$.
:::

::: definition def:vebl-space (Synthetic projective space) {lean="none: Mathlib has only the projective space of a vector space; the tie waits for Math3/G25/Ch03ProjectiveSpaceAxioms.lean"}
A **synthetic projective space** is a set of points with some subsets that are called lines, such that:

- V1: two different points $A$ and $B$ lie on exactly one line, which we write $AB$;
- V2: if $A, B, C, E$ are four different points and the lines $AB$ and $CE$ have a common point, then $AC$ and $BE$ have a common point;
- V3: each line has at least three points.

The axiom V2 is the **Veblen-Young axiom**.
:::

By V1 two different lines have at most one common point. We say that two lines meet if they have a common point. So a line meets itself.

If the four points of V2 are on one line, then V2 says nothing new. If exactly three of them are on one line, then one of the lines $AC$ and $BE$ is this line, and the other one has one of the three points. So they meet, and V2 is about four points without three on a line.

::: proposition prop:vebl-linear (The space of a vector space) {lean="none: this library has not stated it yet"}
Let $V$ be a right vector space over a division ring $D$. Let the points of $\mathbf{P}(V)$ be the subspaces of dimension $1$ of $V$, and let its lines be the subspaces of dimension $2$, each as the set of its points. Then $\mathbf{P}(V)$ is a synthetic projective space.
:::

::: proof
We write $[v]$ for the point $\{ v \lambda : \lambda \in D \}$ with $v \ne 0$. Two points $[u] \ne [v]$ span one subspace of dimension $2$, and each subspace of dimension $2$ that contains both is this one. This is V1. The line through $[u]$ and $[v]$ also contains $[u + v]$, which is different from both. This is V3.

For V2 let $A = [a]$, $B = [b]$, $C = [c]$, $E = [e]$ be four different points, and let $[v]$ be on $AB$ and on $CE$. Then
$$ v = a \alpha + b \beta = c \gamma + e \varepsilon $$ {#eq:vebl-common}
with scalars $\alpha, \beta, \gamma, \varepsilon$. Let $w = a \alpha - c \gamma = e \varepsilon - b \beta$. If $w \ne 0$, then $[w]$ is on $AC$ and on $BE$. If $w = 0$, then $a \alpha = c \gamma$, and $[a] \ne [c]$ gives $\alpha = \gamma = 0$. In the same way $\beta = \varepsilon = 0$. Then $v = 0$, which is a contradiction.
:::

The number of points follows from the number of vectors. If $D = \mathbb{F}_q$ and $V = \mathbb{F}_q^{n + 1}$, we write $\mathbf{P}^n(\mathbb{F}_q)$. It has $(q^{n + 1} - 1) / (q - 1)$ points, and each line has $q + 1$ points.

::: example ex:vebl-fifteen (Fifteen points)
$\mathbf{P}^3(\mathbb{F}_2)$ has $15$ points and $35$ lines. @fig:vebl-fifteen puts the points on a tetrahedron. The four corners are the unit vectors $1, 2, 4, 8$. The sum of two of them is on the edge between them, the sum of three is in a face, and $15$ is in the middle. The kinds of lines are:

- $6$ edges, as $\{1, 2, 3\}$;
- $12$ lines from a corner through a face to the opposite edge, as $\{1, 6, 7\}$;
- $4$ lines from a corner through the middle to the opposite face, as $\{1, 14, 15\}$;
- $3$ lines through the middle that join opposite edges, as $\{3, 12, 15\}$;
- $4$ lines through the three edge points of a face, as $\{3, 5, 6\}$;
- $6$ lines through two faces and an edge, as $\{7, 11, 12\}$.

The sum is $6 + 12 + 4 + 3 + 4 + 6 = 35$. The last two kinds are not straight in the drawing. Each face carries seven points and seven lines, and this is a Fano plane. The space has $15$ planes, and each of them is a Fano plane. There is one for each equation $ax + by + cz + dw = 0$ with coefficients that are not all $0$.
:::

::: figure fig:vebl-fifteen {fig=g25-vebl-fifteen width=0.8}
The fifteen points of $\mathbf{P}^3(\mathbb{F}_2)$ on a tetrahedron, with one line of each of the six kinds. The number at a point is its vector, read as a binary number. The lines $\{3, 5, 6\}$ and $\{7, 11, 12\}$ are drawn with bends.
:::

::: example ex:vebl-affine (Affine space fails)
Take the points and lines of $\mathbb{R}^3$. V1 and V3 hold. Let $A = (0, 0, 0)$, $B = (2, 2, 0)$, $C = (2, 0, 0)$ and $E = (0, 2, 0)$. The lines $AB$ and $CE$ meet in $(1, 1, 0)$. But $AC$ and $BE$ are the lines $y = 0$ and $y = 2$ of the plane $z = 0$, and they are parallel. So V2 fails. The program finds the same in $\mathbb{F}_3^3$, with its $27$ points and $117$ lines.
:::

## The form that we use

::: lemma lem:vebl-triangle (A line through two sides) {lean="none: this library has not stated it yet"}
Let $P, Q, R$ be three points of a synthetic projective space that are not on one line. Let $Q_1$ be a point of $PQ$ and $R_1$ a point of $PR$, both different from $P$. Then the line $Q_1 R_1$ meets $QR$.
:::

::: proof
The lines $PQ$ and $PR$ meet only in $P$. So $Q_1 \ne R_1$, and the line $Q_1 R_1$ exists. If $Q_1 = Q$ or $R_1 = R$, it has a point on $QR$. Let $Q_1 \ne Q$ and $R_1 \ne R$. Also $Q_1 \ne R$ and $R_1 \ne Q$. So $Q_1, Q, R_1, R$ are four different points. The lines $Q_1 Q = PQ$ and $R_1 R = PR$ meet in $P$. By V2 the lines $Q_1 R_1$ and $QR$ meet.
:::

The planes of Chapter 1 are the smallest interesting case.

::: proposition prop:vebl-plane (Planes are spaces) {lean="none: this library has not stated it yet"}
A projective plane is a synthetic projective space. Conversely, a synthetic projective space with more than one line in which any two lines meet is a projective plane.
:::

::: proof
In a projective plane any two lines meet, so V2 holds. V1 is P1, and each line has at least three points by @thm:rpp-counts. Conversely, let any two lines meet, and let $k \ne m$ be two lines with the common point $O$. V1 gives P1, and two different lines have exactly one common point, which is P2. By V3 there are two points $A, B \ne O$ on $k$ and two points $A', B' \ne O$ on $m$. A line with three of these four points contains two points of $k$ or of $m$, so it is $k$ or $m$. But $k$ contains neither $A'$ nor $B'$, and $m$ contains neither $A$ nor $B$. So no three of the four points are on one line, and this is P3.
:::

A set with one point and no line is also a synthetic projective space, and so are the empty set and one line with at least three points. These small cases look strange, but they save words later: each subspace of a space is then a space.

::: check chk:vebl-axioms
1. How many points and lines has $\mathbf{P}^3(\mathbb{F}_3)$?
2. In @ex:vebl-fifteen take $A = 1$, $B = 2$, $C = 4$, $E = 7$. Do $AB$ and $CE$ meet? Find the point that V2 promises.
3. Which of the axioms hold for the corners and edges of a tetrahedron, with each edge as a line of two points?
:::
