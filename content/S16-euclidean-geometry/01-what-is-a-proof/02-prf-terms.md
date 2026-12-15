---
title: Undefined terms, definitions and the first axiom
---

A definition explains a new word with older words. A midpoint of a segment is a point of the segment that is equally far from its two ends: this uses the words point, segment and distance. If we define these words too, we need still older words, and so on. A dictionary has the same problem: it defines each word with other words, and in the end it goes round in a circle.

Geometry stops the chain at the start. A few words are not defined at all. We call each of them an **undefined term**. The undefined terms of this book are *point*, *line*, *distance* and *angle measure*. We do not say what a point or a line is. Instead, the axioms say how points and lines behave, and every fact that we use about them must come from an axiom or from a theorem. A drawing of a point as a dot and of a line as a thin stroke is a help for the eye, not a definition.

## Good definitions

All other words are defined, and a good definition has three properties.

1. It uses only undefined terms and words that are defined before it.
2. It is exact: for each object we can decide if the word applies.
3. It is not too wide and not too narrow: it includes the objects that we mean, and only those.

::: example ex:prf-bad-definitions (Testing definitions)
"A square is a quadrilateral with four equal sides." This is too wide. A rhombus with an angle of $60^\circ$ has four equal sides and is not a square. A better definition: a square is a quadrilateral with four equal sides and four right angles.

"A circle is a round figure." This is not exact: the word "round" is not defined, and an ellipse is round too. A good definition: the circle with centre $O$ and radius $r > 0$ is the set of all points $P$ with $OP = r$.

"A right angle is an angle of $90^\circ$." This is a good definition, once the measure of angles is in the axioms (Axiom 4 in @sec:prf-angles).
:::

A definition works in both directions. The definition of the circle says two things: each point of the circle has $OP = r$, and each point with $OP = r$ is on the circle. In a proof you can use a definition either way. @sec:prf-converse comes back to this.

## The first axiom

Our first axiom is about points and lines. It says what Euclid's first postulate says: between two points we can draw one straight line.

::: definition def:prf-axiom-incidence (Axiom 1: points and lines)
(a) For any two different points there is exactly one line that contains both of them.

(b) Each line contains at least two points.

(c) There are three points that are not on one line.
:::

We write $AB$ for the line through the points $A$ and $B$ when it is clear that we mean the line, and the text says "the line $AB$". Part (a) says that the line $AB$ exists and that there is only one.

::: definition def:prf-collinear (Collinear points)
Points are **collinear** if there is one line that contains all of them.
:::

Two different points are always collinear, by part (a) of Axiom 1. Three points need not be: part (c) says that there are three points that are not collinear.

::: example ex:prf-four-points (Lines through four points)
Let $A$, $B$, $C$ and $D$ be four points, no three of them collinear. How many lines contain two of these points? By Axiom 1, each pair of points gives exactly one line. There are 6 pairs: $AB$, $AC$, $AD$, $BC$, $BD$ and $CD$. Can two pairs give the same line? If the lines $AB$ and $AC$ were the same, then $A$, $B$ and $C$ would be on one line, which is not allowed. In the same way, no two of the 6 lines are the same, so there are exactly 6 lines.
:::

Axiom 1 is weak. A strange world fits it: 3 points $A$, $B$, $C$ and 3 lines, each line being one of the pairs $\{A, B\}$, $\{B, C\}$, $\{C, A\}$. Each two points lie on exactly one line, each line has two points, and the three points are not on one line. So from Axiom 1 we cannot even prove that a line has a third point. The next axioms rule out such worlds: the ruler of Axiom 2 puts infinitely many points on each line.

::: check chk:prf-terms
1. Name the four undefined terms of this book.
2. "A rectangle is a quadrilateral with two right angles." Is this definition too wide or too narrow? Give a figure.
3. Five points are given, no three of them collinear. How many lines contain two of them?
:::
