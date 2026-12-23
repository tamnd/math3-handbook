---
title: Incidence
---

Hilbert does not say what points and lines are. He takes "point", "line" and "lies on" as undefined terms, and the axioms are the only facts about them that a proof may use. We follow the usual modern form, in which a line is a [[set]] of points and "lies on" means "is an element of" [@hartshorne2000, Chapter 2]. Points are collinear when one line contains them all.

::: definition def:hax-incidence-geometry (Incidence geometry)
An **incidence geometry** is a set whose elements are called points, with a family of subsets called lines, such that:

- I1: for each two distinct points $A$ and $B$ there is exactly one line that contains both;
- I2: each line contains at least two points;
- I3: there are three points that are not collinear.
:::

::: lean def:hax-incidence-geometry
:::

When $A \ne B$, we call the line through $A$ and $B$ the line $AB$. By I1 two distinct lines have at most one common point (@exr:hax-two-lines). Two lines are parallel, $\ell \parallel m$, when they have no common point.

## Models

The axioms are statements about undefined terms. When we give the terms a meaning, each axiom becomes a statement that is true or false.

::: definition def:hax-model (Model)
A **model of an axiom system** is a choice of a meaning for each undefined term such that each axiom becomes a true statement.
:::

::: lean def:hax-model
:::

The plane $\mathbb{R}^2$ with its usual lines is a model of I1 to I3, and @sec:hax-cartesian proves that it is a model of all of Hilbert's axioms. The small models of @fig:hax-models and @fig:hax-fano are more useful for our first questions.

::: example ex:hax-small-models (Three small models)
Each of these is an incidence geometry. The check of I1 is a look at each pair of points, and I2 and I3 are clear.

- The three-point model: the points $A$, $B$, $C$, and the three lines $\{ A, B \}$, $\{ B, C \}$, $\{ A, C \}$.
- The four-point model: the points $A$, $B$, $C$, $D$, and the six lines of two points each.
- The [Fano plane]{.idx}: the points $0, 1, \dots, 6$, and the seven lines $\{ 0, 1, 4 \}$, $\{ 0, 2, 5 \}$, $\{ 0, 3, 6 \}$, $\{ 1, 2, 6 \}$, $\{ 2, 3, 4 \}$, $\{ 1, 3, 5 \}$, $\{ 4, 5, 6 \}$.
:::

::: figure fig:hax-models {fig=g2-hax-models width=1}
(a) The three-point model, with three lines. (b) The four-point model, with six lines. The segments in the pictures only show which points form a line; a line of a model has no other points.
:::

::: figure fig:hax-fano {fig=g2-hax-fano width=0.45}
The Fano plane. Its seven lines are the three sides, the three medians and the inscribed circle. Each line has three points, and each point lies on three lines.
:::

## Parallels in the models

The three models give three answers to the question of parallels. In the three-point model, take the line $\{ A, B \}$ and the point $C$. The lines through $C$ are $\{ A, C \}$ and $\{ B, C \}$, and both meet $\{ A, B \}$. So there is no parallel. In the four-point model, the lines through $C$ are $\{ A, C \}$, $\{ B, C \}$ and $\{ C, D \}$, and only $\{ C, D \}$ misses $\{ A, B \}$. Each line and each point off it behave in the same way, so the four-point model satisfies Playfair's axiom with exactly one parallel. In the model with five points and all ten lines of two points, the line $\{ A, B \}$ has the two parallels $\{ C, D \}$ and $\{ C, E \}$ through $C$.

::: proposition prop:hax-fano-no-parallels (The Fano plane has no parallels)
In the Fano plane any two lines meet.
:::

::: proof
The list shows that each point lies on exactly three lines. Let $\ell$ be a line and $P$ a point not on $\ell$. For each of the three points $Q$ of $\ell$, I1 gives the line $PQ$ through $P$ and $Q$. These three lines are distinct: if one line held $P$ and two points of $\ell$, it would be $\ell$ by I1, and $P$ is not on $\ell$. So the three lines through $P$ all meet $\ell$, and no line through $P$ is parallel to $\ell$. Two distinct lines $\ell$ and $m$ always give such a pair, with $P$ a point of $m$ not on $\ell$, so $m$ meets $\ell$.
:::

::: lean prop:hax-fano-no-parallels
:::

## Consistency and independence

A model answers two questions about an axiom system. The first is consistency. If the axioms had a contradiction among their consequences, then the contradiction would be true in each model, which is impossible. So an axiom system with a model is consistent, as long as the mathematics in which we build the model is consistent. The three-point model is a finite set, so the incidence axioms are consistent if the arithmetic of finite sets is.

The second question is independence. A statement $S$ is independent of an axiom system when neither $S$ nor its negation follows from the axioms. To prove this, we give one model of the axioms in which $S$ holds and one in which it fails.

::: proposition prop:hax-parallels-independent (Parallels and the incidence axioms)
Each of these three statements is independent of I1, I2 and I3. (a) There are no parallels. (b) Through a point off a line there is exactly one parallel. (c) Through some point off some line there are at least two parallels.
:::

::: proof
Each statement holds in some of the models above and fails in the others. Statement (a) holds in the three-point model and the Fano plane, (b) in the four-point model, and (c) in the five-point model.
:::

::: lean prop:hax-parallels-independent
:::

So the incidence axioms leave the question of parallels open. Euclid's plane, the sphere of Chapter 7 with its antipodal points identified, and the disc of Chapter 11 all satisfy I1 to I3, with one, none and many parallels.

Two models are isomorphic when they differ only in the names of their points. An isomorphism of incidence geometries is a bijection between their sets of points that maps each line onto a line, and whose inverse does the same. Each incidence geometry with three points is isomorphic to the three-point model, and @exr:hax-seven-points counts the points and lines of each geometry that looks like the Fano plane.

::: check chk:hax-incidence
1. Let the points be $1, 2, 3, 4$ and the lines $\{ 1, 2, 3 \}$, $\{ 1, 4 \}$, $\{ 2, 4 \}$, $\{ 3, 4 \}$. Is this an incidence geometry? Does it have parallel lines?
2. In the four-point model, which line through $B$ is parallel to $\{ A, D \}$?
3. Let the points be the points of a sphere and the lines its great circles. Which incidence axiom fails?
:::
