---
title: Extremal objects in geometry
---

A finite set of points in the plane gives finitely many pairs, triangles and lines. So there is a closest pair of points, a triangle of largest area, a lowest point and a point farthest to the left. Each of these is a candidate for step 1 of the extremal principle. This section uses the closest pair twice, first in a puzzle and then in the theorem of the chapter opening.

## The closest pair

::: example ex:xtr-pie (A pie fight)
An odd number of people stand in a field, and the distances between any two of them are all different. At a signal, each person throws a pie at the person nearest to them. Show that at least one person is not hit.
:::

We prove this by induction on the odd number $n$ of people. For $n = 1$ nobody throws, and the one person in the field stays dry. Let $n \ge 3$, and let $A$ and $B$ be the closest pair, at the least distance of all. Then $B$ is nearest to $A$ and $A$ is nearest to $B$, so $A$ and $B$ throw at each other. There are two cases.

- Some other person throws at $A$ or at $B$. Then $A$ and $B$ together receive at least three of the $n$ pies, and the other $n - 2$ people receive at most $n - 3$. So one of them is not hit.
- Nobody else throws at $A$ or $B$. Then the other $n - 2$ people throw among themselves, each at the nearest person of the smaller group. Since $n - 2$ is odd, the induction hypothesis gives a person of the smaller group who is not hit.

@fig:xtr-closest-pair shows seven people. The closest pair throws at each other, and three people stay dry.

::: figure fig:xtr-closest-pair {fig=d11-xtr-closest-pair}
Seven people in a field, with all distances different. Each arrow goes from a person to the nearest person. The closest pair, at the lower left, throws at each other. The three hollow dots receive no pie.
:::

The closest pair was the right object because it is a pair that the rest of the field cannot disturb. Its two members are each other's targets, whatever the others do, and the problem shrinks by two people.

## Lines through two points

For a point $P$ and a line $\ell$, the distance $d(P, \ell)$ is the least distance from $P$ to a point of $\ell$. It is reached at the foot $Q$ of the perpendicular from $P$ to $\ell$, and it is $0$ only when $P$ lies on $\ell$. For a finite set $S$ of points, a line that holds at least two points of $S$ is a line of $S$. A line of $S$ that holds exactly two points of $S$ is an ordinary line.

::: theorem thm:xtr-sylvester-gallai (Sylvester-Gallai theorem)
Let $S$ be a finite set of points in the plane, not all on one line. Then $S$ has an ordinary line.
:::

Before the proof, here are some false starts. A closest pair of points does not work: the line through it can hold a third point farther out. A line of $S$ with the fewest points of $S$ is what we want, but nothing tells us that the fewest is 2. Kelly's choice measures a point against a line. Look at all pairs $(P, \ell)$ in which $\ell$ is a line of $S$ and $P$ is a point of $S$ not on $\ell$. Since the points are not all on one line, there is at least one such pair, and there are finitely many. Take a pair with the least distance $d(P, \ell)$. In @fig:xtr-opening this pair is the centroid and the line through two midpoints, at distance $\frac56$.

::: proof
Let $(P, \ell)$ have the least distance among all such pairs, and let $Q$ be the foot of the perpendicular from $P$ to $\ell$. Suppose that $\ell$ holds at least three points of $S$. The point $Q$ cuts $\ell$ into two closed half lines, and each of the three points lies in one of them, so two of the points lie in the same half line. Call them $A$ and $B$, with $B$ nearer to $Q$; possibly $B = Q$. Let $m$ be the line through $P$ and $A$. It is a line of $S$, and $B$ is not on it, since $m$ meets $\ell$ only at $A$.

The points of the segment from $Q$ to $A$ get nearer to the line $m$ as they move towards $A$, where the distance is 0. So $d(B, m) \le d(Q, m)$. The triangle $PQA$ has a right angle at $Q$, and $d(Q, m)$ is its height on the side $PA$. Twice the area of the triangle is $|PQ| \cdot |QA| = |PA| \cdot d(Q, m)$, so
$$ d(Q, m) = |PQ| \cdot \frac{|QA|}{|PA|} < |PQ| , $$
because $|QA| < |PA|$. In all, $d(B, m) < |PQ| = d(P, \ell)$, and the pair $(B, m)$ is closer than $(P, \ell)$. This contradicts the choice of $(P, \ell)$. So $\ell$ holds exactly two points of $S$.
:::

@fig:xtr-kelly draws both cases of the proof. On the left, $B$ lies strictly between $Q$ and $A$; on the right, $B$ is the foot $Q$. In both, the short thick segment from $B$ to $m$ is shorter than $PQ$.

::: figure fig:xtr-kelly {fig=d11-xtr-kelly}
The step of Kelly's proof. Left: the line $\ell$ holds three points $C$, $B$, $A$, and $B$ lies between the foot $Q$ and $A$. Right: $B$ is the foot $Q$. In both panels the distance from $B$ to the line $m = PA$ is less than $|PQ|$.
:::

The proof used two facts of the real plane: distance, and the order of points on a line, which let us find two points on one side of $Q$. Both are needed. In the plane of complex numbers there are nine points such that every line through two of them holds a third, @exr:xtr-hesse. So the theorem is a fact about the real numbers, and no proof can avoid them.

The theorem has a counting form, due to de Bruijn and Erdős. A set of $n \ge 3$ points, not all on one line, has at least $n$ lines. The proof is by induction, and the step removes one point of an ordinary line, @exr:xtr-de-bruijn-erdos.

## Other extremal choices

A triangle of largest area is the right object for many questions about areas, as in @exr:xtr-area-four. A lowest point of a set, or a point farthest to the left, lies on the boundary of the smallest convex polygon that holds the set. From it, all the other points lie in a half plane, so they can be sorted by angle, as in @exr:xtr-polygon.

::: check chk:xtr-geometry
1. With four people at the corners of a long thin rectangle, all distances are not different. Move the people a little so that they are, and check that everybody can be hit.
2. Find the ordinary lines of the four corners of a square together with its centre.
3. In the proof of @thm:xtr-sylvester-gallai, why is $(B, m)$ one of the pairs that the choice was made from?
:::
