---
title: The extremal principle
---

Seven points in @fig:xtr-opening span nine lines. Six of the lines hold three of the points, and three hold only two. In 1893 J. J. Sylvester asked whether this must always happen: if finitely many points do not all lie on one line, is there always a line through exactly two of them? The answer is yes. The shortest proof finds the line without a search. Among all pairs of a point and a line through two other points, take the pair at the least distance. That line holds exactly two of the points.

::: figure fig:xtr-opening {fig=d11-xtr-opening}
The corners of a triangle, the midpoints of its sides and its centroid $P$. The six solid lines hold three of the points each, and the three dashed lines hold two. Of all pairs of a point and a line that misses it, $P$ and the thick line $\ell$ are the closest, and $\ell$ holds exactly two of the points.
:::

This is the method of the chapter. To prove that an object exists, or that a configuration is impossible, choose an object that makes some quantity as large or as small as possible, and look at what the choice gives. The choice is possible when the quantity takes finitely many values, or takes values in the natural numbers. Then a small argument shows that the extremal object has the property we want, because otherwise there would be a better object.

Section 1 states the method and tries it on numbers. Section 2 takes a longest path in a graph and finds long cycles. Section 3 takes a closest pair of points, and proves the theorem of Sylvester and Gallai. Section 4 takes a smallest counterexample, and turns it into an infinite descent, with Problem 6 of the olympiad of 1988. Section 5 takes the arrangement that makes a sum least, and joins red and blue points by segments that do not cross. The last proof also gives a process, and the monovariant of Chapter 3 returns.

## Goals

After this chapter you can:

- choose an extremal object for a problem, and say why it exists;
- use a longest path, a vertex of largest degree and a closest pair of points in proofs;
- prove the Sylvester-Gallai theorem by Kelly's argument;
- prove a statement about natural numbers by a least counterexample or by an infinite descent, including the descent of IMO 1988, Problem 6;
- improve an arrangement by a local change, and conclude that the best arrangement has no defect, as in Putnam 1979, Problem A4.

## Prerequisites

You need the [[well-ordering-principle|well-ordering principle]] and the [[least-element|least element]] of a set of natural numbers from F1 Chapter 7, [[proof-by-contradiction|proof by contradiction]] and [[irrational-number|irrational numbers]], both from F1 Chapter 3. From D1 you need [[graph-path|paths]], [[graph-cycle|cycles]] and the [[vertex-degree|degree]] of a vertex, from Chapters 9 and 10. From Chapter 3 of this book you need the [[monovariant|monovariant]], for Section 5.
