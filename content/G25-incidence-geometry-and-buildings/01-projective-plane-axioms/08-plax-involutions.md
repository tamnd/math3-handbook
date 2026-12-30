---
title: Collineations of order two
---

In this section an involution is a collineation $\alpha$ with $\alpha^2 = 1$ and $\alpha \ne 1$. On $\mathbf{P}^2(\mathbb{C})$ there are two well-known kinds. The map $[x : y : z] \mapsto [-x : y : z]$ is a homology. Complex conjugation, $[x : y : z] \mapsto [\bar x : \bar y : \bar z]$, fixes the points with real coordinates, and these form a Baer subplane. The theorem of this section, due to Baer [@baer1946b], says that there is no third kind, in any plane.

::: theorem thm:plax-involution (Baer's theorem on involutions) {lean="none: this library has not stated it yet"}
Let $\alpha$ be an involution of a projective plane $\Pi$.

1. Each point of $\Pi$ lies on a fixed line, and each line of $\Pi$ contains a fixed point.
2. Either $\alpha$ is a central collineation, or the fixed points and the fixed lines of $\alpha$ form a Baer subplane of $\Pi$.
:::

::: proof
*Part 1.* Let $P$ be a point and $P' = \alpha(P)$. If $P' \ne P$, then $\alpha$ exchanges $P$ and $P'$, so the line $PP'$ is fixed. Let $P' = P$. Take a line $L$ through $P$. If $L$ is fixed, we are done. Otherwise $L' = \alpha(L)$ is another line through $P$. Take two points $Q \ne R$ on $L$ that are not $P$, and let $Q' = \alpha(Q)$ and $R' = \alpha(R)$. They are on $L'$ and they are not $P$. So $Q'$ and $R'$ are not on $L$. The lines $QQ'$ and $RR'$ are fixed. They are different, since a line with $Q$ and $R$ is $L$ and does not contain $Q'$. So their common point $S$ is fixed. If $S = P$, then $QQ'$ contains $P$ and $Q$, so it is $L$, but $Q'$ is not on $L$. So $S \ne P$, and $PS$ is a fixed line through $P$. The second claim is the dual of the first.

*Part 2.* Suppose first that there are four fixed points of which no three lie on one line. The line through two fixed points is fixed, and the common point of two fixed lines is fixed. So the fixed points and the fixed lines form a subplane. It is proper, since $\alpha \ne 1$. By part 1 it is a Baer subplane.

Suppose now that there are no four such points. By @lem:plax-no-quadrangle there is a line $l$ that contains all fixed points, or all of them but one. We show that each point $X$ of $l$ is fixed. If there is a fixed point that is not on $l$, call it $C$. There are at least three lines through $X$. So one of them, say $m$, is not $l$ and does not contain $C$, if $C$ exists. By part 1, $m$ contains a fixed point. It is not $C$, so it is on $l$, and it is $m \cap l = X$. So $X$ is fixed, and $l$ is an axis of $\alpha$. By @thm:plax-axis-centre, $\alpha$ is a central collineation.
:::

::: corollary cor:plax-involution-order (Involutions of finite planes) {lean="none: this library has not stated it yet"}
Let $\alpha$ be an involution of a plane of finite order $n$.

1. If $\alpha$ is a central collineation, then it is an elation if $n$ is even, and a homology if $n$ is odd.
2. If $\alpha$ is not a central collineation, then $n$ is a square and the fixed points form a subplane of order $\sqrt{n}$.

So if $n$ is not a square, then each involution is an elation for even $n$ and a homology for odd $n$.
:::

::: proof
*Part 1.* Let $l$ be the axis and $C$ the centre. Take a line $m \ne l$ through $C$. It is fixed, so $\alpha$ permutes its $n + 1$ points. The fixed points on $m$ are $C$ and $m \cap l$ by @thm:plax-axis-centre. The other points of $m$ form pairs $\{Q, \alpha(Q)\}$, so their number is even. For an elation $C = m \cap l$, so $n$ is even. For a homology there are two fixed points, so $n - 1$ is even.

*Part 2.* By @thm:plax-involution the fixed points and lines form a Baer subplane. By @thm:plax-bruck its order $m$ has $n = m^2$.
:::

::: example ex:plax-frobenius (Squaring the coordinates over $\mathbb{F}_4$)
Let $\mathbb{F}_4 = \{0, 1, \omega, \omega^2\}$ with $\omega^2 = \omega + 1$. Squaring is an automorphism of $\mathbb{F}_4$ that exchanges $\omega$ and $\omega^2$. So $\alpha \colon [x : y : z] \mapsto [x^2 : y^2 : z^2]$ maps the line $ax + by + cz = 0$ onto the line $a^2 x + b^2 y + c^2 z = 0$, and it is a collineation of $\mathbf{P}^2(\mathbb{F}_4)$. We have $\alpha^2 = 1$, since $x^4 = x$ in $\mathbb{F}_4$. Let $[x : y : z]$ be fixed, and scale it so that one coordinate is $1$. Then the squares are the same coordinates, so all coordinates are $0$ or $1$. These are the seven points of $\mathbf{P}^2(\mathbb{F}_2)$. No line contains six of them, so $\alpha$ is no central collineation. It is an involution of the second kind.

The same plane has involutions of the first kind. The order $4$ is even, so they are elations. An example is $[x : y : z] \mapsto [y : x : z]$. Its axis is the line $x = y$, and its centre is $[1 : 1 : 0]$, which lies on the axis. Over $\mathbb{F}_5$ the same formula gives a homology with the axis $x = y$ and the centre $[1 : -1 : 0]$.
:::

Part 1 of the theorem can fail for collineations whose order is not $2$. The next questions contain an example.

::: check chk:plax-involutions
1. In the Fano plane with the lines $L_i = \{i, i + 1, i + 3\}$ the map $i \mapsto 2i$ is a collineation. Find its order, its fixed points and its fixed lines. Which claim of @thm:plax-involution fails for it?
2. Can a plane of order $10$ have an involution with a Baer subplane of fixed points? What are its involutions, if such a plane has any?
3. Check that the centre $[1 : -1 : 0]$ in @ex:plax-frobenius is a fixed point, and that each line through it is fixed.
:::
