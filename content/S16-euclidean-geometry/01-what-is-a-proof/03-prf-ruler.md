---
title: The ruler and the two sides of a line
---

A ruler puts numbers on a line, and the distance between two marks is the difference of their numbers. Our second axiom makes this a rule of geometry. It joins geometry to the real numbers, so that we can use all the algebra of the earlier books.

::: definition def:prf-axiom-ruler (Axiom 2: the ruler)
(a) To any two points $A$ and $B$ belongs a number $AB \ge 0$, the distance from $A$ to $B$. It has $AB = BA$, and $AB = 0$ only when $A = B$.

(b) The points of each line can be matched with the real numbers, each point with one number and each number with one point. The matching is such that for any two points $P$ and $Q$ of the line with the numbers $p$ and $q$,
$$ PQ = |p - q|. $$

(c) For two different points $A$ and $B$ of a line, the matching can be chosen so that $A$ has the number 0 and $B$ has a positive number.
:::

A matching as in (b) is a ruler on the line, and the number of a point is its coordinate on this ruler. Part (c) says that we may put the zero of the ruler at any point and turn it either way. @fig:prf-ruler shows a ruler with three points.

::: figure fig:prf-ruler {fig=s16-prf-ruler width=1.0}
A ruler on a line. The points $A$, $B$ and $C$ have the numbers $-1$, $1.5$ and $4$, so $AB = 2.5$, $BC = 2.5$ and $AC = 5$.
:::

## Between

::: definition def:prf-between (Between)
A point $B$ is **between** $A$ and $C$ if $A$, $B$ and $C$ are three different collinear points and
$$ AB + BC = AC. $$
:::

In @fig:prf-ruler, $AB + BC = 2.5 + 2.5 = 5 = AC$, so $B$ is between $A$ and $C$. The definition uses distances only, but with a ruler it becomes a fact about numbers.

::: proposition prop:prf-between-numbers (Between on a ruler)
Let $A$, $B$ and $C$ be different points of one line, with the numbers $a$, $b$ and $c$ on a ruler. Then $B$ is between $A$ and $C$ exactly when $b$ is between $a$ and $c$, that is, when $a < b < c$ or $c < b < a$.
:::

::: proof
By Axiom 2, $AB + BC = |a - b| + |b - c|$ and $AC = |a - c|$. If $a < b < c$, then $|a - b| + |b - c| = (b - a) + (c - b) = c - a = |a - c|$, and the case $c < b < a$ is the same with the signs changed. If $b$ is not between $a$ and $c$, say $b > a$ and $b > c$, then $|a - b| + |b - c| = (b - a) + (b - c)$. This is larger than $|a - c|$, which is $c - a$ or $a - c$, because $b > c$ and $b > a$. The case $b < a$ and $b < c$ is the same.
:::

Of three different numbers, exactly one lies between the other two. So the proposition gives at once:

::: corollary cor:prf-one-between (One point between)
Of three different collinear points, exactly one is between the other two.
:::

Now we can define the shapes made of points of a line.

::: definition def:prf-segment-ray (Segments and rays)
Let $A$ and $B$ be different points. The segment $AB$ consists of $A$, $B$ and all points between $A$ and $B$. Its length is the distance $AB$. The ray $AB$ consists of the points of the segment $AB$ and all points $C$ such that $B$ is between $A$ and $C$. The point $A$ is the start of the ray. Two rays $OA$ and $OB$ are **opposite rays** if $O$ is between $A$ and $B$.
:::

Put a ruler with $A$ at 0 and $B$ at a positive number. Then the segment $AB$ is the set of points with numbers from 0 to the number of $B$, and the ray $AB$ is the set of points with numbers $\ge 0$. Two opposite rays from $O$ together make up the whole line.

::: proposition prop:prf-midpoint (Each segment has one midpoint)
For any segment $AB$ there is exactly one point $M$ between $A$ and $B$ with $AM = MB$. It is the midpoint of $AB$.
:::

::: proof
By Axiom 2 (c), put a ruler on the line $AB$ with $A$ at 0 and $B$ at a number $b > 0$. A point $M$ with the number $m$ is between $A$ and $B$ exactly when $0 < m < b$, by @prop:prf-between-numbers. For such $m$, $AM = m$ and $MB = b - m$. So $AM = MB$ means $m = b - m$, that is $m = \frac{b}{2}$. This number is between 0 and $b$, so the midpoint exists, and no other number works, so there is only one.
:::

The proof shows the method of this section: put a ruler on the line, and turn the question into one about numbers.

## The two sides of a line

A line cuts the plane into two parts. To pass from one part to the other, you must cross the line. This is the third axiom.

::: definition def:prf-axiom-plane (Axiom 3: the two sides of a line)
The points that are not on a line $\ell$ form two sets, the two sides of $\ell$, such that:

(a) if $P$ and $Q$ are on the same side of $\ell$, then the segment $PQ$ does not meet $\ell$;

(b) if $P$ and $Q$ are on different sides of $\ell$, then the segment $PQ$ meets $\ell$.
:::

In S14 a side of a line was a half-plane, given by an inequality such as $y > 2x + 1$. Here the sides come from an axiom, with no coordinates. Each point not on $\ell$ is on exactly one of the two sides, as in @fig:prf-sides.

::: figure fig:prf-sides {fig=s16-prf-sides width=0.49}
The line $\ell$ and its two sides. $P$ and $Q$ are on side 1, and $PQ$ does not meet $\ell$. $R$ is on side 2, and $PR$ meets $\ell$ at $X$.
:::

::: example ex:prf-sides-chain (Two crossings bring you back)
Let $A$ and $B$ be on different sides of a line $\ell$, and let $B$ and $C$ be on different sides of $\ell$. We prove that $A$ and $C$ are on the same side.

There are only two sides. $A$ is not on the side of $B$, so $A$ is on the other side. $C$ is not on the side of $B$ either, so $C$ is on that same other side. So $A$ and $C$ are on the same side of $\ell$, and by Axiom 3 (a) the segment $AC$ does not meet $\ell$.
:::

::: check chk:prf-ruler
1. On a ruler, $P$ has the number $-3$ and $Q$ has the number $5$. Find $PQ$ and the number of the midpoint of $PQ$.
2. $A$, $B$ and $C$ are collinear, with $AB = 4$, $BC = 7$ and $AC = 3$. Which point is between the other two?
3. Is $A$ a point of the ray $AB$? Is $B$ a point of the ray $BA$?
4. $P$ and $Q$ are on the same side of $\ell$, and $Q$ and $R$ are on different sides. Does the segment $PR$ meet $\ell$?
:::
