---
title: Planes inside planes
---

The points of $\mathbf{P}^2(\mathbb{C})$ with real coordinates form a copy of $\mathbf{P}^2(\mathbb{R})$. In the same way $\mathbf{P}^2(\mathbb{F}_4)$ contains the seven points with coordinates $0$ and $1$. How large can a plane inside a plane be?

::: definition def:plax-subplane (Subplane) {lean="none: Mathlib has no subplanes; the tie waits for Math3/G25/Ch01ProjectivePlaneAxioms.lean"}
Let $\Pi$ be a projective plane. A **subplane** $\Pi_0$ of $\Pi$ is a set of points and lines of $\Pi$ with three properties. The line through two different points of $\Pi_0$ is in $\Pi_0$. The common point of two different lines of $\Pi_0$ is in $\Pi_0$. There are four points of $\Pi_0$ of which no three lie on one line. The subplane is proper if $\Pi_0 \ne \Pi$.
:::

::: lean def:plax-subplane
:::

With the incidence of $\Pi$, a subplane satisfies P1, P2 and P3. So it is a projective plane. A line of $\Pi_0$ contains at least three points of $\Pi_0$, and a line of $\Pi$ that is not in $\Pi_0$ contains at most one. Dually, a point of $\Pi$ that is not in $\Pi_0$ lies on at most one line of $\Pi_0$. The points and lines of $\Pi_0$ form a subplane of the dual of $\Pi$ too: no three of the lines $AB, BC, CD, DA$ of a quadrangle go through one point.

## The theorem of Bruck

::: theorem thm:plax-bruck (Bruck's bound for subplanes) {lean="none: this library has not stated it yet"}
Let $\Pi$ be a projective plane of finite order $n$ with a proper subplane $\Pi_0$ of order $m$. Then $n = m^2$ or $n \ge m^2 + m$. Moreover, these are equivalent:

1. $n = m^2$;
2. each line of $\Pi$ contains a point of $\Pi_0$;
3. each point of $\Pi$ lies on a line of $\Pi_0$.
:::

::: proof
A line of $\Pi_0$ has $m + 1$ points in $\Pi_0$ and $n + 1$ points in $\Pi$, so $m \le n$. If $m = n$, then $\Pi_0$ has as many points and lines as $\Pi$, so $\Pi_0 = \Pi$. So $m < n$.

*The bound.* Let $L$ be a line of $\Pi_0$, and let $p$ be one of the $n - m$ points of $L$ that are not in $\Pi_0$. The line $L$ is the only line of $\Pi_0$ through $p$. The subplane has $m^2 + m + 1$ points, and $m + 1$ of them are on $L$. Join $p$ to the other $m^2$ points. These lines are not $L$, so they are not in $\Pi_0$, and each contains only one point of $\Pi_0$. So they are $m^2$ different lines through $p$, and none of them is $L$. There are $n$ lines through $p$ other than $L$, so $m^2 \le n$.

Let $m^2 < n$. Then there is a line $M$ through $p$ that contains no point of $\Pi_0$. Each of the $m^2 + m + 1$ lines of $\Pi_0$ meets $M$. The point where they meet is not in $\Pi_0$, so it lies on only one line of $\Pi_0$. So these are $m^2 + m + 1$ different points of $M$. The line $M$ has $n + 1$ points, so $n + 1 \ge m^2 + m + 1$. This is $n \ge m^2 + m$.

*The equivalence.* If $n \ne m^2$, then $n > m^2$, and the line $M$ shows that 2 fails. So 2 implies 1. Let $n = m^2$, and let $M$ be a line of $\Pi$. A line of $\Pi_0$ contains a point of $\Pi_0$, so let $M$ be not in $\Pi_0$. Take any line $L$ of $\Pi_0$ and the point $p = L \cap M$. If $p$ is in $\Pi_0$, we are done. Otherwise the $m^2$ lines from $p$ to the points of $\Pi_0$ off $L$ are all $n$ lines through $p$ other than $L$. So $M$ is one of them, and it contains a point of $\Pi_0$. This shows that 1 and 2 are equivalent. The dual of $\Pi_0$ is a subplane of order $m$ of the dual plane, which has the order $n$. So 1 and 3 are equivalent as well.
:::

For $m = 2$ the theorem allows $n = 4$ and $n \ge 6$. For $m = 3$ it allows $n = 9$ and $n \ge 12$. So a plane of order $8$ has no subplane of order $3$, and a plane of order $5$ has no proper subplane at all.

::: definition def:plax-baer (Baer subplane) {lean="none: Mathlib has no subplanes; the tie waits for Math3/G25/Ch01ProjectivePlaneAxioms.lean"}
Let $\Pi$ be a projective plane, finite or infinite. A **Baer subplane** of $\Pi$ is a proper subplane $\Pi_0$ such that each line of $\Pi$ contains a point of $\Pi_0$ and each point of $\Pi$ lies on a line of $\Pi_0$.
:::

::: lean def:plax-baer
:::

By @thm:plax-bruck a proper subplane of order $m$ of a plane of finite order $n$ is a Baer subplane if and only if $n = m^2$. Baer subplanes are the largest proper subplanes of finite planes. A line that is not in the Baer subplane contains exactly one of its points, and a point that is not in it lies on exactly one of its lines.

::: example ex:plax-baer-field (Quadratic extensions)
Let $F$ be a subfield of a field $K$ such that $K$ has dimension $2$ as a vector space over $F$, with the basis $1, \theta$. The points of $\mathbf{P}^2(K)$ that have coordinates in $F$, and the lines that have an equation with coefficients in $F$, form a subplane that is a copy of $\mathbf{P}^2(F)$. Indeed the joining line and the common point are cross products (@thm:rpp-join-meet), and these have coordinates in $F$. The points $[1:0:0]$, $[0:1:0]$, $[0:0:1]$, $[1:1:1]$ are a quadrangle.

This is a Baer subplane. The point $[1 : \theta : 0]$ is not in it, so it is proper. Let a line of $\mathbf{P}^2(K)$ have the coefficients $u = s + \theta t$ with $s, t \in F^3$. The two equations $s \cdot x = 0$ and $t \cdot x = 0$ for $x \in F^3$ are two linear equations in three unknowns, so they have a solution $x \ne 0$ in $F^3$. The point $[x]$ is in $\mathbf{P}^2(F)$ and on the line. The same argument with points and lines exchanged shows that each point lies on a line of $\mathbf{P}^2(F)$.

So $\mathbf{P}^2(\mathbb{R})$ is a Baer subplane of $\mathbf{P}^2(\mathbb{C})$: each complex line has a real point. And $\mathbf{P}^2(\mathbb{F}_q)$ is a Baer subplane of $\mathbf{P}^2(\mathbb{F}_{q^2})$.
:::

::: example ex:plax-order-four (A plane with 21 points)
Take the points $0, 1, \dots, 20$ as residues modulo $21$, and the lines
$$ M_i = \{ 3 + i, \ 6 + i, \ 7 + i, \ 12 + i, \ 14 + i \} \pmod{21}, \qquad i = 0, 1, \dots, 20 . $$ {#eq:plax-order-four}
The $20$ differences of two different elements of $\{3, 6, 7, 12, 14\}$ are $1, 2, 3, 4, 5, 6, 7, 8, 9, 11$ and their negatives $20, 19, 18, 17, 16, 15, 14, 13, 12, 10$. So each residue except $0$ occurs exactly once. As in @ex:plax-small-decks, any two points lie on exactly one line and any two lines meet in exactly one point. By @prop:plax-meeting this is a projective plane, since no line has $20$ points. Its order is $4$.

Modulo $3$ the elements $3, 6, 7, 12, 14$ are $0, 0, 1, 0, 2$. So a line $M_i$ contains three multiples of $3$ if $i$ is a multiple of $3$, and otherwise one. The seven multiples of $3$, with the seven lines $M_0, M_3, \dots, M_{18}$, are a linear space with $v = b = 7$. No line has six of its points. So by @thm:plax-de-bruijn-erdos it is a projective plane. It is a subplane of order $2$, and it is a Baer subplane since $4 = 2^2$. @fig:plax-baer shows it with two lines.

The map $x \mapsto x + 1$ maps $M_i$ to $M_{i+1}$, so it is a collineation. It maps the multiples of $3$ to the residues $1$ modulo $3$, and these to the residues $2$ modulo $3$. So the $21$ points are the disjoint union of three Baer subplanes.
:::

::: figure fig:plax-baer {fig=g25-plax-baer width=0.65}
The 21 points of a plane of order 4, with the seven points of a Baer subplane in black. The solid pentagon joins the five points of the line $M_0$, which contains three black points. The dashed pentagon joins the five points of the line $M_1$, which contains one black point. Each line of the plane is of one of these two kinds.
:::

::: check chk:plax-subplanes
1. Does @thm:plax-bruck allow a subplane of order $2$ in a plane of order $9$? And one of order $4$?
2. A plane of order $m^2$ has a Baer subplane of order $m$. How many points of the plane lie on exactly one line of the subplane?
3. Find the real point on the line $x + i y + (1 + i) z = 0$ of $\mathbf{P}^2(\mathbb{C})$.
:::
