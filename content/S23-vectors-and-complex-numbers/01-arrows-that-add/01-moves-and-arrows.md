---
title: Moves and arrows
---

Trace a triangle $ABC$ on a sheet of tracing paper and slide the sheet across the table without turning it. Each point of the triangle moves, and @fig:same-move shows where $A$, $B$ and $C$ go. The three arrows from $A$ to $A'$, from $B$ to $B'$ and from $C$ to $C'$ are parallel, they have the same length, and they point the same way. The same holds for every other point of the paper. So one arrow tells you the whole move: if you know where $A$ goes, you know where every point goes.

::: figure fig:same-move {fig=s23-same-move width=0.7}
A slide of the plane moves each point by the same arrow. The arrows from $A$, $B$ and $C$ to their images are parallel, equally long and point the same way.
:::

You know this move from geometry: it is a [translation]{.idx}. A translation moves every point of the plane by the same distance in the same direction. Three facts about translations from the geometry volumes are all we use:

1. For any two points $A$ and $B$ there is exactly one translation that moves $A$ to $B$.
2. A translation moves each segment to a parallel segment of the same length.
3. One translation after another is again a translation.

## Directed segments and vectors

An arrow is a segment with a start and an end. We give it a name.

::: definition def:directed-segment (Directed segment)
Let $A$ and $B$ be points of the plane. The **directed segment** from $A$ to $B$ is the segment $AB$ with a direction: $A$ is its start and $B$ is its end. We draw it as an arrow from $A$ to $B$. When $A = B$, the directed segment is the single point $A$.
:::

::: lean def:directed-segment
:::

A directed segment has a place: it starts at one point. The move that it describes has no place: it acts on the whole plane. This move is what we call a vector.

::: definition def:vector-of-segment (The vector of a directed segment)
Let $A$ and $B$ be points. The vector $\overrightarrow{AB}$ is the translation of the plane that moves $A$ to $B$. Two directed segments, from $A$ to $B$ and from $C$ to $D$, give the same vector when this translation moves $C$ to $D$; then we write $\overrightarrow{AB} = \overrightarrow{CD}$.
:::

::: lean def:vector-of-segment
:::

So a [[vector>]] is a move of the plane, and each directed segment from a point to its image is one picture of it, an [arrow]{.idx} of the vector. A vector has infinitely many arrows, one from each point of the plane. We name vectors with bold letters: $\mathbf{u}$, $\mathbf{v}$, $\mathbf{w}$. In handwriting, put a small arrow over the letter, $\vec{v}$, or a line under it.

The translation that moves $A$ to $A$ moves no point at all. It is the [[zero-vector>]], written $\mathbf{0}$, and $\overrightarrow{AA} = \overrightarrow{BB} = \mathbf{0}$ for all points $A$ and $B$.

The [length]{.idx sub="of a vector"} of a vector $\mathbf{v}$ is the length of any of its arrows; by fact 2 all its arrows have the same length. We write it $\lVert \mathbf{v} \rVert$. The zero vector has length $0$, and every other vector has a positive length.

::: example ex:arrows-on-a-grid
@fig:arrows-grid shows four directed segments on a grid of dots. To go from $A$ to $B$ you move 3 steps right and 2 steps up, and the same holds from $C$ to $D$. The translation that moves $A$ to $B$ moves every point 3 right and 2 up, so it moves $C$ to $D$, and $\overrightarrow{AB} = \overrightarrow{CD}$. Both arrows have length $\sqrt{3^2 + 2^2} = \sqrt{13}$ steps.

From $E$ to $F$ you move 2 right and 3 up. This arrow also has length $\sqrt{13}$, but it points another way, so $\overrightarrow{EF} \ne \overrightarrow{AB}$: the same length is not enough. From $G$ to $H$ you move 3 left and 2 down. This arrow is parallel to $AB$ and as long, but it points the other way, so $\overrightarrow{GH} \ne \overrightarrow{AB}$ too.
:::

::: figure fig:arrows-grid {fig=s23-arrows-grid width=0.75}
$\overrightarrow{AB} = \overrightarrow{CD}$: the same move, drawn at two places. $EF$ has the same length but another direction, and $GH$ points the opposite way.
:::

## When two arrows give the same vector

In a picture, $\overrightarrow{AB} = \overrightarrow{CD}$ means that $ABDC$ is a parallelogram. Note the order of the letters: you go from $A$ to $B$, then to $D$, then back through $C$. The diagonals of this parallelogram are $AD$ and $BC$, and the diagonals of a parallelogram cut each other in half. This gives a test that works in every case, even when the four points lie on one line (@fig:equal-arrows).

::: figure fig:equal-arrows {fig=s23-equal-arrows width=0.85}
The test of equal arrows. (a) When $\overrightarrow{AB} = \overrightarrow{CD}$, the diagonals $AD$ and $BC$ of the parallelogram $ABDC$ meet at their common midpoint $M$. (b) On one line the same holds: $AD$ and $BC$ have the same midpoint $M$.
:::

::: proposition prop:equal-arrows-midpoint (Equal arrows and midpoints)
Let $A$, $B$, $C$ and $D$ be points. Then $\overrightarrow{AB} = \overrightarrow{CD}$ if and only if the segments $AD$ and $BC$ have the same midpoint.
:::

::: proof
Let $t$ be the translation that moves $A$ to $B$. We look at two cases.

First, suppose that the four points do not all lie on one line. If $t$ moves $C$ to $D$, then $AB$ and $CD$ are arrows of one translation, so they are parallel, equally long, and point the same way. If $C$ were on the line $AB$, then $D$ would be on it too, because $t$ moves the line $AB$ along itself. This is not the case, so $ABDC$ is a quadrilateral, and its opposite sides $AB$ and $DC$ are parallel and equal. Such a quadrilateral is a parallelogram, and the diagonals $AD$ and $BC$ of a parallelogram bisect each other. So they have the same midpoint. Conversely, suppose that $AD$ and $BC$ have the same midpoint $M$. Then $A \ne D$, $B \ne C$, and the lines $AD$ and $BC$ are different: otherwise all four points would lie on one line through $M$. A quadrilateral whose diagonals bisect each other is a parallelogram, so $ABDC$ is a parallelogram, and $CD$ is parallel to $AB$, equally long, and points the same way. The translation $t$ moves $C$ to the point at that distance in that direction, which is $D$.

Second, suppose that the four points lie on one line. Put a number line on it, and let $a$, $b$, $c$ and $d$ be the numbers of $A$, $B$, $C$ and $D$. The translation $t$ moves each point $x$ of the line to $x + (b - a)$. So $t$ moves $C$ to $D$ exactly when $d = c + b - a$, that is, when $a + d = b + c$. Divide by 2: this says that $\tfrac{a + d}{2} = \tfrac{b + c}{2}$, so the midpoints of $AD$ and $BC$ are one point.
:::

::: lean prop:equal-arrows-midpoint
:::

You can turn the parallelogram around: $ABDC$ is a parallelogram exactly when $ACDB$ is one. In terms of vectors, $\overrightarrow{AB} = \overrightarrow{CD}$ exactly when $\overrightarrow{AC} = \overrightarrow{BD}$. The proposition proves this too, because both statements say that $AD$ and $BC$ have the same midpoint.

The next fact says that you can draw a vector from any point you like, and the end point is fixed.

::: proposition prop:arrow-from-any-point (One arrow from each point)
Let $\mathbf{v}$ be a vector and let $P$ be a point. Then there is exactly one point $Q$ with $\overrightarrow{PQ} = \mathbf{v}$.
:::

::: proof
The vector $\mathbf{v}$ is a translation. Let $Q$ be the image of $P$ under it. The vector $\overrightarrow{PQ}$ is the translation that moves $P$ to $Q$, and by fact 1 there is only one, so $\overrightarrow{PQ} = \mathbf{v}$. If also $\overrightarrow{PR} = \mathbf{v}$, then $\mathbf{v}$ moves $P$ to $R$; a translation moves $P$ to one point only, so $R = Q$.
:::

::: lean prop:arrow-from-any-point
:::

We say that $\mathbf{v}$ moves $P$ to $Q$, or that we draw $\mathbf{v}$ from $P$.

::: pitfall pit:vector-has-no-place (A vector has no place)
A point has a place but no direction. A vector has a direction and a length but no place. The question "where is the vector $\mathbf{v}$?" has no answer; the question "where does $\mathbf{v}$ move the point $P$?" has exactly one. In @fig:arrows-grid, the arrows from $A$ to $B$ and from $C$ to $D$ are two different directed segments, but one vector. If you think of $\overrightarrow{AB}$ as "the arrow that sits at $A$", you will not see that it also sits at $C$.
:::

::: check chk:moves-and-arrows
1. In @fig:arrows-grid, is $\overrightarrow{BA} = \overrightarrow{GH}$?
2. $ABCD$ is a parallelogram, with the vertices in this order around it. Which of these are true: $\overrightarrow{AB} = \overrightarrow{DC}$, $\overrightarrow{AB} = \overrightarrow{CD}$, $\overrightarrow{AD} = \overrightarrow{BC}$?
3. The segments $PS$ and $QR$ have the same midpoint. Which vector equals $\overrightarrow{PQ}$?
:::
