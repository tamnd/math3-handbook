---
title: Duality
---

The axioms P1 and P2 differ only in the words "point" and "line". This symmetry turns each theorem about projective planes into a second theorem.

::: definition def:rpp-dual-plane (Dual plane)
The dual of a projective plane $\Pi$ is the structure $\Pi^*$ whose points are the lines of $\Pi$ and whose lines are the points of $\Pi$. A point $\ell$ of $\Pi^*$ lies on a line $P$ of $\Pi^*$ when the point $P$ lies on the line $\ell$ in $\Pi$.
:::

::: theorem thm:rpp-duality (Principle of duality)
The dual of a projective plane is a projective plane. So if a statement about points, lines and incidence follows from P1, P2 and P3, then its dual statement also follows from them. The dual statement exchanges the words point and line, "lies on" and "passes through", "collinear" and "concurrent".
:::

::: proof
In $\Pi^*$, axiom P1 says that two distinct lines of $\Pi$ meet in exactly one point, which is P2 for $\Pi$. In the same way P2 for $\Pi^*$ is P1 for $\Pi$. For P3 we need four lines of $\Pi$, no three of which pass through one point. Let $A$, $B$, $C$, $D$ be the four points of P3 for $\Pi$, and take the lines $AB$, $BC$, $CD$, $DA$. Any three of them include two that meet at one of the four points, and the third line misses that point. For example $AB$ and $BC$ meet at $B$, and $B$ is not on $CD$ or on $DA$, because no three of the four points are collinear.

Now let $S$ be a statement proved from the axioms. Its proof is valid in each projective plane, in particular in $\Pi^*$. Read in $\Pi^*$ with the words of $\Pi$, the statement $S$ for $\Pi^*$ is the dual statement for $\Pi$.
:::

This is **projective duality**. A proof of a theorem proves its dual theorem at no cost. In the affine plane there is no such principle, since two points always have a line, while two lines need not have a point.

::: example ex:rpp-dual-statements (Dual statements)
1. The dual of P3 is: there are four lines, no three of which pass through one point.
2. In @thm:rpp-counts, part 1 is the dual of the statement that each line has $n + 1$ points. Part 3 is the dual of part 2.
3. A complete quadrangle is four points, no three collinear, with the six lines that join them in pairs. Its dual is a complete quadrilateral: four lines, no three concurrent, with the six points where they meet in pairs.
4. The dual of "the points $P$, $Q$, $R$ lie on one line" is "the lines $p$, $q$, $r$ pass through one point".
:::

## The dual of $\mathbf{P}^2(F)$

For the plane over a field, the dual is the plane again. The point $[x : y : z]$ lies on the line $[a : b : c]$ when $ax + by + cz = 0$. This condition does not change when the two triples change roles. So the map that sends the point $[a : b : c]$ to the line $[a : b : c]$, and the line $[a : b : c]$ to the point $[a : b : c]$, is an isomorphism from $\mathbf{P}^2(F)^*$ to $\mathbf{P}^2(F)$. In the language of linear algebra, a line is a subspace $W$ of dimension $2$ of $F^3$. It is the kernel of a nonzero element of the [[dual-space]] of $F^3$, unique up to a scalar. So the lines of $\mathbf{P}^2(F)$ are the points of the projective space of the dual space. @thm:rpp-join-meet showed this symmetry already: the same cross product finds joins and meets.

So in $\mathbf{P}^2(F)$ the dual of each true statement about points and lines is true, even when the statement uses more than the axioms. @cor:rpp-dual-desargues is a first use.

::: example ex:rpp-dual-fano (Dual of the Fano plane)
In $\mathbf{P}^2(\mathbb{F}_2)$ the line $[a : b : c]$ is the set of the $x$ with $a \cdot x = 0$. The line $[1 : 1 : 1]$ holds $110$, $101$ and $011$, the circle of @fig:rpp-fano. Dually, the point $111$ lies on the three lines $[1 : 1 : 0]$, $[1 : 0 : 1]$ and $[0 : 1 : 1]$, the three medians.
:::

::: check chk:rpp-duality
1. State the dual of: "any two distinct points lie on exactly one line".
2. A complete quadrilateral has $4$ lines and $6$ points, with $3$ of the points on each line. How many points and lines does its dual have, and how many lines pass through each of its points?
3. Which three points lie on the line $[1 : 0 : 1]$ of $\mathbf{P}^2(\mathbb{F}_2)$?
:::
