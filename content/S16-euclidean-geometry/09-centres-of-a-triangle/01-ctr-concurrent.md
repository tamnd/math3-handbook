---
title: Lines through one point
---

Two different lines meet in at most one point (@thm:prf-lines-meet-once). If they are not parallel, they meet in exactly one point. With three lines there are more cases. They can be three parallels, or two parallels and a line that crosses both. If no two of them are parallel, each pair meets, and the three meeting points can be three different points or one point.

::: definition def:ctr-concurrent (Concurrent lines)
Three or more lines are **concurrent** if one point lies on all of them.
:::

Three lines drawn at random are almost never concurrent. The three meeting points form a small triangle. So a statement that three lines of a triangle are concurrent is a strong statement, and it needs a proof.

::: pitfall pit:ctr-drawing (A drawing that seems to show a common point)
A pencil line is about 0.3 mm wide. Three lines can miss one point by 0.1 mm, and on paper they still seem to pass through one point. Draw a triangle with $AB = 7$ cm, $BC = 8$ cm and $CA = 9$ cm. Mark the midpoint $D$ of $BC$, the midpoint $E$ of $CA$, and the point $F$ of $AB$ with $AF = 3.6$ cm. The segments $AD$, $BE$ and $CF$ seem to meet at one point. They do not: they form a small triangle with sides of less than 1 mm. With $AF = 3.5$ cm they do meet, by @thm:ctr-centroid. A drawing suggests a theorem. Only a proof decides it.
:::

## The method

Each proof in this chapter has the same shape.

::: remark rem:ctr-method (How to prove that three lines are concurrent)
Let $\ell$, $m$ and $n$ be the three lines. First show that $\ell$ and $m$ meet, at a point $P$. Then show that $P$ lies on $n$. For the second step, use a property that describes the points of $n$. If $n$ is a perpendicular bisector, show that $P$ is equally far from the two ends of the segment. If $n$ is an angle bisector, show that $P$ is equally far from the arms. Then the theorems of Chapter 4 put $P$ on $n$.
:::

The first step is easy to forget. Two lines in a figure seem to meet, but they meet only if they are not parallel, and in a proof this needs a reason. For lines from the vertices of a triangle we also want to know that they meet inside the triangle. The next two lemmas give this. They use only the axioms of Chapter 1, through the theorem of Pasch (@exr:prf-pasch). You may accept them on a first reading and return to their proofs later.

## Two lemmas on lines inside a triangle

The first lemma says that a ray inside an angle crosses every segment that joins the two arms.

::: lemma lem:ctr-crossbar (A ray in the interior of an angle)
Let $ABC$ be a triangle, and let $D$ be a point in the interior of $\angle BAC$. Then the ray $AD$ meets the segment $BC$ at a point between $B$ and $C$.
:::

::: proof
By the ruler axiom there is a point $E$ on the line $AC$ with $A$ between $C$ and $E$. The line $AD$ meets the side $CE$ of the triangle $BCE$ at $A$. It does not pass through $B$, $C$ or $E$: the point $D$ is not on the lines $AB$ and $AC$, so the line $AD$ is different from both. By the theorem of Pasch, the line $AD$ meets the side $BC$ or the side $BE$ at a point $X$.

Suppose that $X$ is on the side $BE$. Then $X \ne E$, because the line $AD$ meets the line $AC$ only at $A$. By @lem:prf-ray-one-side, applied at $E$ on the line $AC$, the point $X$ is on the side of $AC$ that contains $B$. The point $D$ is also on that side, so $X$ is on the ray $AD$. The point $E$ is on the ray opposite to $AC$, so by the same lemma at $A$ it is on the other side of $AB$ from $C$. By the lemma at $B$, the point $X$ of the segment $BE$ is on that side too. But the ray $AD$ lies on the side of $AB$ that contains $C$. This is a contradiction.

So $X$ is on the side $BC$, and $X \ne B, C$. By @lem:prf-ray-one-side at $B$, the point $X$ is on the side of $AB$ that contains $C$, and so are the points of the ray $AD$. The points of the opposite ray are on the other side. So $X$ is on the ray $AD$.
:::

The bisector of the angle $B$ of a triangle $ABC$ is a ray in the interior of $\angle ABC$. By the lemma it meets the opposite side $AC$ at a point between $A$ and $C$. The angle bisector theorem of Chapter 6 (@thm:smr-angle-bisector) used this fact without proof.

The second lemma says that two segments from two vertices to the opposite sides cross (@fig:ctr-cevians).

::: lemma lem:ctr-cevians-cross (Two segments from two vertices cross)
Let $ABC$ be a triangle, let $D$ be a point between $A$ and $C$, and let $E$ be a point between $A$ and $B$. Then the segments $BD$ and $CE$ meet at a point $I$ that is between $B$ and $D$ and between $C$ and $E$. The point $I$ is in the interior of $\angle BAC$.
:::

::: figure fig:ctr-cevians {fig=s16-ctr-cevians width=0.49}
$D$ is on the side $AC$ and $E$ is on the side $AB$. The segments $BD$ and $CE$ cross at the point $I$ inside the triangle.
:::

::: proof
The line $CE$ meets the side $AB$ of the triangle $ABD$ at $E$. It does not pass through $A$ or $B$, because it meets the line $AB$ only at $E$, and not through $D$, because it meets the line $AC$ only at $C$. By the theorem of Pasch, it meets the side $AD$ or the side $BD$. The side $AD$ lies on the line $AC$, which meets the line $CE$ only at $C$, and $C$ is not between $A$ and $D$. So the line $CE$ meets the segment $BD$ at a point $I$ between $B$ and $D$.

The same argument for the triangle $ACE$ and the line $BD$ gives a point $I'$ between $C$ and $E$ on the line $BD$. Both $I$ and $I'$ lie on the lines $BD$ and $CE$, which are different lines. By @thm:prf-lines-meet-once, $I = I'$.

For the last claim, $D$ is on the side of $AB$ that contains $C$ (@lem:prf-ray-one-side), and the segment $DI$ does not meet the line $AB$. So $I$ is on the side of $AB$ that contains $C$. In the same way, $I$ is between $C$ and $E$, so it is on the side of $AC$ that contains $B$. By @def:prf-angle, $I$ is in the interior of $\angle BAC$.
:::

::: check chk:ctr-concurrent
1. Three lines are given, and no two of them are parallel. How many points can lie on two of the lines?
2. In @rem:ctr-method, why is it not enough to show that the point $P$ on $\ell$ and $m$ lies on $n$ only in a drawing?
3. In a triangle $ABC$, $E$ is the midpoint of $AB$ and $D$ is the midpoint of $AC$. Why do the segments $BD$ and $CE$ cross?
4. In Hilbert's system the statement of Pasch is an axiom. From which axiom of this book did Chapter 1 prove it?
:::
