---
title: Axioms and finite planes
---

The plane $\mathbf{P}^2(F)$ has three properties that use only points, lines and incidence. We take them as axioms, as Chapter 1 did for incidence geometries.

::: definition def:rpp-projective-plane (Projective plane)
A **projective plane** is a set of points and a set of lines, with a relation "the point $P$ lies on the line $\ell$", such that:

- P1: any two distinct points lie on exactly one line;
- P2: any two distinct lines meet in exactly one point;
- P3: there are four points, no three of which lie on one line.

A **finite projective plane** is a projective plane with finitely many points.
:::

::: lean def:rpp-projective-plane
:::

A projective plane is an incidence geometry in the sense of @def:hax-incidence-geometry, since @thm:rpp-counts below shows that each line has at least three points. By P2 it has no parallels. The plane $\mathbf{P}^2(F)$ satisfies P1 and P2 by @thm:rpp-join-meet. For P3 take $[1 : 0 : 0]$, $[0 : 1 : 0]$, $[0 : 0 : 1]$ and $[1 : 1 : 1]$: any three of them have a determinant $\pm 1$, so by @thm:rpp-collinear-det no three are collinear.

## Order and counts

::: theorem thm:rpp-counts (Counts in a projective plane)
In a projective plane all lines have the same number of points. If this number is finite, write it $n + 1$. Then $n \ge 2$, and:

1. each point lies on $n + 1$ lines;
2. there are $n^2 + n + 1$ points;
3. there are $n^2 + n + 1$ lines.
:::

::: proof
Let $A$, $B$, $C$, $D$ be the four points of P3. First, the line $AB$ has a third point. The lines $AB$ and $CD$ meet at a point $E$ by P2. If $E = A$, then $A$ lies on $CD$, and $A$, $C$, $D$ are collinear, which is false. In the same way $E \ne B$.

Next let $\ell \ne m$ be two lines. We find a point $X$ on neither. If one of $A$, $B$, $C$, $D$ is on neither, take it. Otherwise each of the four lies on $\ell$ or on $m$. Each of the two lines holds at most two of them, so each holds exactly two and no point is on both. Say $\ell = AB$ and $m = CD$. Let $X$ be the common point of $AC$ and $BD$. If $X$ were on $AB$, it would be $A$, the common point of $AB$ and $AC$, and then $A$ would lie on $BD$. That is false, and in the same way $X$ is not on $CD$.

For a point $P$ on $\ell$, the line $XP$ meets $m$ at one point $P'$. The same rule from $m$ to $\ell$ undoes $P \mapsto P'$, so this map is a bijection from $\ell$ to $m$. So all lines have the same number $n + 1$ of points, and $n + 1 \ge 3$ by the first step.

(1) Let $P$ be a point. One of the lines $AB$, $AC$, $BC$ misses $P$: if all three held $P$, then $AB$ and $AC$ would share $A$ and $P$, so $P = A$, and in the same way $P = B$. Let $\ell$ be such a line. Each line through $P$ meets $\ell$ at one point, and each point $Q$ of $\ell$ gives the line $PQ$. So the lines through $P$ match the $n + 1$ points of $\ell$.

(2) Each point other than $P$ lies on exactly one of the $n + 1$ lines through $P$, and each of them holds $n$ points other than $P$. So there are $1 + (n + 1)n = n^2 + n + 1$ points.

(3) Count the pairs of a point and a line through it. With $L$ lines, this gives $L(n + 1) = (n^2 + n + 1)(n + 1)$.
:::

::: lean thm:rpp-counts
:::

::: definition def:rpp-order (Order of a projective plane)
The **order of a projective plane** with finitely many points is the number $n$ of @thm:rpp-counts, one less than the number of points on a line.
:::

::: lean def:rpp-order
:::

For a field $\mathbb{F}_q$ with $q$ elements, a line of $\mathbf{P}^2(\mathbb{F}_q)$ is a subspace of dimension $2$. It has $q^2 - 1$ nonzero vectors, and each point has $q - 1$ of them, so the line has $q + 1$ points. So $\mathbf{P}^2(\mathbb{F}_q)$ has the order $q$ and $q^2 + q + 1$ points.

::: proposition prop:rpp-fano (The Fano plane) {lean="none: the proof is long and is left to a later pass"}
The plane $\mathbf{P}^2(\mathbb{F}_2)$ has seven points and seven lines. Its lines are the triples $\{ u, v, u + v \}$ of nonzero vectors of $\mathbb{F}_2^3$, and it is isomorphic to the **Fano plane** of @fig:hax-fano. Each projective plane of order $2$ is isomorphic to it.
:::

::: proof
Over $\mathbb{F}_2$ the only nonzero scalar is $1$, so the points are the seven nonzero vectors. The line through $u$ and $v$ is the subspace $\{ 0, u, v, u + v \}$, so its points are $u$, $v$ and $u + v$. @fig:rpp-fano places the seven vectors on the Fano plane of Chapter 1 so that each of its seven lines is such a triple. The last statement is @exr:rpp-order-two.
:::

::: figure fig:rpp-fano {fig=g2-rpp-fano width=0.45}
The Fano plane as $\mathbf{P}^2(\mathbb{F}_2)$. Each point is a nonzero vector of $\mathbb{F}_2^3$, written as three binary digits. Three points are collinear exactly when the sum of their vectors is $0$: the circle holds $011$, $101$ and $110$.
:::

Which numbers are orders of projective planes? Each prime power $q$ is one, by $\mathbf{P}^2(\mathbb{F}_q)$. Richard Bruck and Herbert Ryser proved a condition in 1949 [@bruck1949]. Let $n$ leave the rest $1$ or $2$ on division by $4$. If a plane of order $n$ exists, then $n$ is a sum of two squares. So no plane of order $6$ exists. The order $10$ passes this test, and a long computer search reported by Clement Lam in 1991 showed that no plane of order $10$ exists [@lam1991]. Whether a plane of order $12$ exists is not known.

## From affine to projective and back

The extended plane of @def:rpp-point-at-infinity links the two kinds of planes.

::: theorem thm:rpp-affine-completion (Affine and projective planes) {lean="none: the proof is long and is left to a later pass"}
1. For each affine plane $A$, the extended plane $\bar{A}$ is a projective plane. If $A$ has the order $n$, then $\bar{A}$ has the order $n$.
2. Let $\ell$ be a line of a projective plane $\Pi$. The points not on $\ell$, with the lines $m \ne \ell$ cut down to these points, form an affine plane, and its extended plane is isomorphic to $\Pi$.
:::

::: proof
(1) We check P1. Two points $P$, $Q$ of $A$ lie on the line $\overline{PQ}$. Each other line of $\bar{A}$ through them would be $\bar{m}$ with $P$ and $Q$ on $m$, so $m = PQ$. A point $P$ of $A$ and a class $c$ of parallels lie on $\bar{m}$, where $m$ is the line of $c$ through $P$. There is exactly one such line, by the parallel axiom. Two points at infinity lie only on the line at infinity, since each $\bar{m}$ has one point at infinity.

For P2, let $\bar{\ell} \ne \bar{m}$. If $\ell \parallel m$, they meet only at their class. Otherwise they meet at one point of $A$, and their classes differ. The line $\bar{\ell}$ meets the line at infinity only at the class of $\ell$. For P3, let $X$, $Y$, $Z$ be three points of $A$ that are not collinear. The parallel to $XY$ through $Z$ and the parallel to $XZ$ through $Y$ meet at a point $W$, since lines parallel to $XY$ and to $XZ$ cannot be parallel to each other. A short check shows that $W$ lies on none of the lines $XY$, $XZ$, $YZ$. If $A$ has the order $n$, each line has $n$ points and gets one more, so $\bar{A}$ has the order $n$. Part 2 is @exr:rpp-affine-minus-line.
:::

The finite affine planes and the finite projective planes come in pairs: a projective plane of order $n$ exists exactly when an affine plane of order $n$ exists.

::: example ex:rpp-moulton-plane (The Moulton plane)
The points of the Moulton plane are those of $\mathbb{R}^2$. Its lines are the vertical lines and the usual lines of slope $m \ge 0$. A line of negative slope is bent where it crosses the $x$-axis: for $m < 0$ and each $a$, the set of the points with $y = m(x - a)$ for $y \ge 0$ and $y = (m/2)(x - a)$ for $y \le 0$ is a line. Forest Ray Moulton showed in 1902 that this is an affine plane [@moulton1902]. Its extended plane is a projective plane, and @thm:rpp-moulton shows that it is not $\mathbf{P}^2(F)$ for any field $F$.
:::

::: check chk:rpp-axioms
1. How many points does a line of $\mathbf{P}^2(\mathbb{F}_5)$ have, and how many points does the plane have?
2. In @fig:rpp-fano, which line holds the points $100$ and $011$, and what is its third point?
3. An affine plane has $25$ points. How many points and lines does its extended plane have?
:::
