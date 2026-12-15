---
title: The test for parallel lines
---

The last section went from parallel lines to equal angles. Now we go the other way. A carpenter cannot follow two lines for ever to see if they meet, but can measure two angles. If the alternate angles are equal, are the lines parallel?

## The test

::: theorem thm:apl-parallel-test (The test for parallel lines)
A transversal crosses two different lines. If two alternate angles are equal, then the two lines are parallel.
:::

The proof uses a half turn, the turn through $180^\circ$. It is one of the moves of the plane (@fig:s12-front-moves), and Chapter 4 studies it. Here we need three facts about the half turn about a point $M$. It takes every line to a line, and it keeps the size of every angle. It takes each point $X$ to the point $X'$ for which $M$ is the middle of $XX'$. So a point of a line through $M$ stays on that line, and a point on one side of the line goes to the other side.

::: proof
Let the transversal $t$ cross the line $l$ at $A$ and the line $m$ at $B$, with equal alternate angles. The other pair of alternate angles are the supplements of these two, so they are equal too.

Suppose that $l$ and $m$ meet at a point $P$, as in @fig:apl-half-turn. The point $P$ is not on $t$, because $l$ meets $t$ only at $A$, $m$ meets $t$ only at $B$, and $A$ and $B$ are different. Take the pair of alternate angles with the angle at $A$ on the side of $P$. Let $M$ be the middle of $AB$, and give the whole figure a half turn about $M$.

The turn takes $A$ to $B$ and $B$ to $A$, so it takes $t$ onto itself. It takes the ray from $A$ through $P$ to a ray from $B$ on the other side of $t$, and this ray makes the same angle with $BA$. The alternate angle at $B$ is the same size and on the same side, so by the protractor fact of @sec:apl-crossing the new ray is a ray of $m$. So the turn takes $l$ onto $m$. In the same way it takes $m$ onto $l$.

The point $P$ is on $l$ and on $m$. So the turn takes it to a point $P'$ that is on $m$ and on $l$. The point $P'$ is on the other side of $t$, so it is not $P$. Then the two different lines $l$ and $m$ have the two points $P$ and $P'$ in common. This is not possible, because only one line goes through two different points. So $l$ and $m$ have no point in common, and they are parallel.
:::

::: figure fig:apl-half-turn {fig=s12-apl-half-turn width=0.9}
If $l$ and $m$ met at $P$, the half turn about $M$ would swap $l$ and $m$ and take $P$ to a second common point $P'$. The figure shows a case that cannot happen.
:::

This is a proof by contradiction. We supposed that the lines meet and found a fact that is not possible, so the supposition is false.

::: corollary cor:apl-test-forms (Two more tests)
A transversal crosses two different lines. If two corresponding angles are equal, or if two co-interior angles add up to $180^\circ$, then the two lines are parallel.
:::

::: proof
Let two corresponding angles be equal, both $x$. One of them lies outside the two lines. The angle that is vertically opposite to it is also $x$. This angle lies between the lines, on the other side of the transversal, so it is alternate to the other angle of the pair. So two alternate angles are equal, and the test gives parallel lines.

Now let two co-interior angles be $y$ and $180^\circ - y$. At the crossing of $y$, the other angle between the lines is $180^\circ - y$, because the two angles are on a line. It is alternate to the angle $180^\circ - y$ at the other crossing. Again the test gives parallel lines.
:::

The basic fact and the test say opposite things. The basic fact goes from parallel lines to equal angles, and the test goes from equal angles to parallel lines. A statement with its "if" and "then" swapped is the converse of the statement. The converse of a true statement can be false, so the test needed its own proof.

## Exactly one parallel through a point

::: theorem thm:apl-one-parallel (One parallel through a point)
Let $l$ be a line, and let $P$ be a point that is not on $l$. Then exactly one line through $P$ is parallel to $l$.
:::

::: proof
Choose a point $A$ of $l$, and let $t$ be the line through $P$ and $A$, as in @fig:apl-one-parallel. Let $x$ be one angle that $t$ makes with $l$ at $A$.

There is a parallel. By the protractor fact, there is a ray from $P$ that makes the angle $x$ with $t$ in the corresponding position. Let $m$ be the line of this ray. The line $m$ is not $l$, because $P$ is on $m$ and not on $l$. The corresponding angles of $m$ and $l$ are equal, so $m$ is parallel to $l$ by @cor:apl-test-forms.

There is only one parallel. Let $n$ be a line through $P$ that is parallel to $l$. Then $n$ is not $t$, because $t$ meets $l$ at $A$. So $t$ is a transversal of $l$ and $n$. By the basic fact, the angle of $n$ at $P$ in the corresponding position is $x$. By the protractor fact, there is only one ray from $P$ on this side of $t$ that makes the angle $x$ with $t$. So $n$ and $m$ share this ray, and $n = m$.
:::

::: figure fig:apl-one-parallel {fig=s12-apl-one-parallel width=0.85}
The line $m$ through $P$ makes the same corresponding angle $x$ with $t$ as $l$ does, so $m \parallel l$. Any other line $n$ through $P$ makes a different angle and meets $l$.
:::

The set square of @fig:apl-slide draws the line $m$ of the proof: put the ruler along $t$, slide the set square from $A$ to $P$, and draw. In Chapter 3 you draw the same parallel with a ruler and a pair of compasses.

## Perpendiculars and parallels

::: corollary cor:apl-two-perpendiculars (Two perpendiculars to one line)
Two different lines that are perpendicular to the same line are parallel.
:::

::: proof
Let $m$ and $n$ be different lines that are perpendicular to $l$, as in @fig:apl-perps (a). They do not cross $l$ at the same point, because at a point of $l$ there is only one perpendicular to $l$ (@prop:apl-one-perpendicular). So $l$ is a transversal of $m$ and $n$. Its corresponding angles at the two crossings are both $90^\circ$, so $m \parallel n$ by @cor:apl-test-forms.
:::

::: figure fig:apl-perps {fig=s12-apl-perps width=0.95}
(a) Two lines perpendicular to $l$ are parallel. (b) The perpendicular from $P$ to $l$ is the parallel through $P$ to a perpendicular $k$ at a point $A$ of $l$. (c) If $a$ and $b$ met at $P$, there would be two parallels to $c$ through $P$.
:::

We write $m \perp l$ when the line $m$ is perpendicular to the line $l$.

::: proposition prop:apl-one-perpendicular-through (One perpendicular through a point)
Let $l$ be a line and $P$ a point. Exactly one line through $P$ is perpendicular to $l$.
:::

::: proof
If $P$ is on $l$, this is @prop:apl-one-perpendicular. Let $P$ be a point that is not on $l$.

There is a perpendicular. Choose a point $A$ of $l$ and the perpendicular $k$ to $l$ at $A$, as in @fig:apl-perps (b). If $P$ is on $k$, then $k$ is the line we want. If not, let $m$ be the parallel to $k$ through $P$, from @thm:apl-one-parallel. The point $A$ is on $k$, so it is not on $m$. If $l$ did not meet $m$, then $l$ and $k$ would be two different lines through $A$ that are both parallel to $m$, and @thm:apl-one-parallel says that this is not possible. So $l$ crosses $m$, and $l$ is a transversal of $k$ and $m$. By the basic fact, the angle of $m$ with $l$ is the corresponding angle $90^\circ$, so $m \perp l$.

There is only one. Two different perpendiculars to $l$ through $P$ would be parallel by @cor:apl-two-perpendiculars. But they meet at $P$, and parallel lines never meet.
:::

The proof shows a general fact: a line that crosses one of two parallel lines crosses the other one too. If it did not, there would be two parallels to the other line through one point.

::: corollary cor:apl-parallel-transitive (Two parallels to one line)
If $a \parallel c$ and $b \parallel c$, and $a$ and $b$ are different lines, then $a \parallel b$.
:::

::: proof
Suppose that $a$ and $b$ meet at a point $P$, as in @fig:apl-perps (c). The point $P$ is not on $c$, because $a$ does not meet $c$. Then $a$ and $b$ are two different lines through $P$ that are parallel to $c$. This is not possible by @thm:apl-one-parallel. So $a$ and $b$ do not meet, and $a \parallel b$.
:::

## A bent path between parallel lines

::: example ex:apl-zigzag (The angle at a bend)
In @fig:apl-zigzag, $l \parallel m$, and the point $P$ lies between them. The segment $PC$ makes $40^\circ$ with $l$ at $C$, and the segment $PE$ makes $30^\circ$ with $m$ at $E$. Find the angle $\angle CPE$.

The figure has no transversal through $P$, so we draw a line. Let $k$ be the line through $P$ parallel to $l$, from @thm:apl-one-parallel. By @cor:apl-parallel-transitive, $k$ is parallel to $m$ too. The line $PC$ is a transversal of $l$ and $k$, and the angle between $PC$ and $k$ at $P$ is alternate to the angle $40^\circ$ at $C$. So it is $40^\circ$, by @thm:apl-alternate. In the same way, the angle between $k$ and $PE$ at $P$ is alternate to the angle $30^\circ$ at $E$, so it is $30^\circ$. The two angles together make $\angle CPE$, so $\angle CPE = 40^\circ + 30^\circ = 70^\circ$.
:::

::: figure fig:apl-zigzag {fig=s12-apl-zigzag width=0.6}
A bent path between two parallel lines. The dashed line $k$ through $P$ is parallel to $l$ and $m$, and it cuts the angle at $P$ into $40^\circ$ and $30^\circ$.
:::

A line that the question does not give, and that the solver draws, such as $k$, is an auxiliary line. Chapter 2 uses an auxiliary line of the same kind to prove that the angles of every triangle add up to $180^\circ$.

::: check chk:apl-parallel-test
1. A transversal makes the alternate angles $57^\circ$ and $57^\circ$ with two lines. Are the lines parallel? Which result do you use?
2. A transversal makes the co-interior angles $88^\circ$ and $93^\circ$ with two lines. Are the lines parallel? On which side of the transversal do they meet?
3. Write the converse of the sentence: "If a shape is a square, then it has four right angles." Is the converse true?
4. In @fig:apl-zigzag, the angles at $C$ and $E$ change to $55^\circ$ and $25^\circ$. Find $\angle CPE$.
:::
