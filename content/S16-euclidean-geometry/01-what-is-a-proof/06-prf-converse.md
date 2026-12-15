---
title: If, then, and the converse
---

Most theorems have the form "if $P$, then $Q$". The part $P$ is the hypothesis: what the theorem assumes. The part $Q$ is the conclusion: what it states. @thm:prf-vertical-angles has the hypothesis "two angles are vertically opposite angles" and the conclusion "they are equal". A theorem in another form can often be put in this form. "Two different lines have at most one point in common" says: if two different lines have the points $P$ and $Q$ in common, then $P = Q$.

## The converse

Swap the hypothesis and the conclusion, and you get the converse: "if $Q$, then $P$". The converse is a new statement. It may be true or false, and a proof of the statement does not prove its converse.

::: example ex:prf-vertical-converse (A false converse)
The converse of @thm:prf-vertical-angles is: "if two angles are equal, then they are vertically opposite angles". This is false. Take an angle $\angle AOC$ of $80^\circ$ and the ray $OB$ in its interior with $\angle AOB = 40^\circ$. Then $\angle BOC = 40^\circ$ by Axiom 4 (c). The two angles are equal, and they are not vertically opposite angles, because they share the arm $OB$. Two equal angles in two different triangles are not even at the same point. One counterexample is enough.
:::

::: example ex:prf-square-converse (A statement and its converse as sets)
"If a quadrilateral is a square, then it is a rectangle" is true: a square has four right angles. The converse, "if a quadrilateral is a rectangle, then it is a square", is false: a rectangle of 2 cm by 3 cm is not a square. @fig:prf-converse shows the statement as two sets. The statement says that the set of squares lies inside the set of rectangles. The converse would say the opposite.
:::

::: figure fig:prf-converse {fig=s16-prf-converse width=0.53}
Every square is a rectangle, so the statement "if a figure is a square, then it is a rectangle" is true. The converse is false: the rectangle $R$ is not a square.
:::

When a statement and its converse are both true, we join them with "if and only if": $P$ if and only if $Q$. Such a statement needs two proofs, one for each direction. Every definition is of this kind. The definition of the midpoint says: $M$ is the midpoint of $AB$ if and only if $M$ is between $A$ and $B$ and $AM = MB$. So we may use a definition in both directions without a proof, as @sec:prf-terms said.

::: example ex:prf-statements-table (Statements of this chapter and their converses)
| Statement | Converse | Converse true? |
| --- | --- | --- |
| If two angles are vertically opposite angles, then they are equal. | If two angles are equal, they are vertically opposite angles. | No |
| If two angles form a linear pair, then they add up to $180^\circ$. | If two angles add up to $180^\circ$, they form a linear pair. | No |
| If $M$ is the midpoint of $AB$, then $AM = \frac{1}{2}AB$. | If $AM = \frac{1}{2}AB$, then $M$ is the midpoint of $AB$. | No |
| If $B$ is between $A$ and $C$, then $AB < AC$. | If $AB < AC$, then $B$ is between $A$ and $C$. | No |

For the second row, take an angle of $100^\circ$ in one triangle and an angle of $80^\circ$ in another. For the third, a point $M$ on a circle with centre $A$ and radius $\frac{1}{2}AB$ but not on the line $AB$ has $AM = \frac{1}{2}AB$. For the last row, $B$ need not even be on the line $AC$.
:::

The table shows that a converse is often false. But in geometry many important converses are true, and they are theorems of their own. Chapter 2 proves that if a triangle has two equal sides, then the angles opposite them are equal. Chapter 4 proves the converse: if two angles of a triangle are equal, then the sides opposite them are equal. Each needs its own proof. From now on, after each main theorem, ask about its converse.

## The contrapositive

From "if $P$, then $Q$" we can form two more statements. The contrapositive is "if not $Q$, then not $P$". It is always true when the statement is true: if $Q$ fails and $P$ held, then $Q$ would hold by the statement. A proof by contradiction often proves the contrapositive. In @thm:prf-lines-meet-once we showed: if two lines have two different points in common, then they are the same line. This is the contrapositive of the theorem.

::: pitfall pit:prf-converse-used (Using the converse by mistake)
"Vertically opposite angles are equal. In the figure, $\angle 1 = \angle 3$. So $\angle 1$ and $\angle 3$ are vertically opposite angles, and the lines $AB$ and $CD$ meet at $O$." The step "so they are vertically opposite angles" uses the converse of @thm:prf-vertical-angles, which is false. Before you use a theorem, check that its hypothesis holds in your figure, and that you use it in the right direction.
:::

::: check chk:prf-converse
1. $P$ is the midpoint of $AB$ on a line $\ell$. Write the hypothesis and the conclusion of: "If a point is on the perpendicular to $\ell$ at $P$, then it is equally far from $A$ and $B$".
2. Write the converse of "If two lines are perpendicular, then they meet". Is it true?
3. Write the contrapositive of "If $n^2$ is even, then $n$ is even".
:::
