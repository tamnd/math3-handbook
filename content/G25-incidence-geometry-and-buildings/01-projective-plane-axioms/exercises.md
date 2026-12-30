---
title: Exercises
---

::: exercise exr:plax-thirteen {level=1}
Show that the thirteen cards $\{ i, i + 1, i + 3, i + 9 \}$ modulo $13$ are a full deck with four pictures on each card. Which plane is this in the language of @prop:plax-deck, and what is its order?
:::

::: exercise exr:plax-pencil-five {level=1}
Write down the lines of the near-pencil with the points $1, 2, 3, 4, 5$, where $5$ is the point off the long line. Check that $r_p = k_L$ for each point $p$ and each line $L$ with $p$ not on $L$.
:::

::: exercise exr:plax-ngon {level=1}
For $n \ge 3$ the ordinary $n$-gon is the geometry with the points $0, 1, \dots, n - 1$ and the lines $\{i, i + 1\}$ modulo $n$. Find the diameter and the girth of its incidence graph. For which $n$ are they $3$ and $6$? Why does @prop:plax-graph not say that this geometry is a projective plane?
:::

::: exercise exr:plax-fano-elations {level=1}
Take the Fano plane with the lines $L_i = \{i, i + 1, i + 3\}$ modulo $7$. Find all elations with the axis $L_0 = \{0, 1, 3\}$, and write each as a permutation of the points $2, 4, 5, 6$.
:::

::: exercise exr:plax-moulton-join {level=1}
Find the line of Moulton's plane through $(0, 3)$ and $(4, -1)$, and the line through $(0, 1)$ and $(2, -1)$. Then find the common point of the two lines.
:::

::: exercise exr:plax-six-seven {level=2}
Find a linear space with six points and seven lines, and show that any two of them are isomorphic.
:::

::: exercise exr:plax-moulton-factor {level=2}
For $c > 0$ let $M_c$ be the geometry on $\mathbb{R}^2$ with three kinds of lines. They are the vertical lines, the usual lines of slope $m \ge 0$, and the bent lines. A bent line is $y = m(x - a)$ for $y \ge 0$, $y = cm(x - a)$ for $y \le 0$, with $m < 0$ and any $a$. So $M_{1/2}$ is Moulton's plane and $M_1$ is the usual plane.

1. Show that $M_c$ is an affine plane.
2. Show that $M_c$ and $M_{1/c}$ are isomorphic.
:::

::: exercise exr:plax-moulton-desargues {level=2}
Let $O = (-3, 0)$, $A = (0, 1)$, $B = (0, 2)$, $C = (-\frac53, 2)$, $A' = (3, 2)$, $B' = (9, 8)$, $C' = (-1, 3)$.

1. Check that in the usual plane the two triangles are in perspective from $O$. Find the points $BC \cap B'C'$, $CA \cap C'A'$ and $AB \cap A'B'$ and the line through them.
2. Show that in Moulton's plane the triangles are in perspective from $O$ as well, that the three points are the same, but that they do not lie on one line.
:::

::: exercise exr:plax-free-diagonal {level=2}
Let $F$ be the free completion of four points without a line, and let $A, B, C, D$ be any quadrangle of $F$. Show that its diagonal points $AB \cap CD$, $AC \cap BD$ and $AD \cap BC$ do not lie on one line.
:::

::: exercise exr:plax-stages {level=2 compute=true}
Let $X$ be four points without a line. Use `FreeStage` of examples/G25/planes to compute the numbers of points and lines of the stages $0$ to $6$ of the free completion. Let $f$ be the number of pairs of a point and a line that contains it. Compute $2(v + b) - f$ for each stage, where $v$ and $b$ are the numbers of points and lines. Prove what you see. What is this number for the Fano plane?
:::

::: exercise exr:plax-ninety-one {level=2 compute=true}
Take the points $0, 1, \dots, 90$ modulo $91$ and the lines $\{0, 1, 3, 9, 27, 49, 56, 61, 77, 81\} + i$. Use `Cyclic` and `IsPlane` to check that this is a projective plane. What is its order? Show that its points are the disjoint union of seven Baer subplanes.
:::

::: exercise exr:plax-dual-elations {level=2}
Let $C$ be a point of a projective plane.

1. Show that the elations with the centre $C$ form a group together with $1$.
2. Show that the homologies of $\mathbf{P}^2(\mathbb{R})$ with the centre $C$ do not form a group together with $1$.
:::

::: exercise exr:plax-normal {level=2}
Let $l$ be a line of a projective plane, and let $G$ be the group of all collineations $\beta$ with $\beta(l) = l$. Let $E$ be the group of the elations with axis $l$, with $1$.

1. Show that $E$ is a normal subgroup of $G$, and that $\beta E_C \beta^{-1} = E_{\beta(C)}$ for each $\beta \in G$ and each point $C$ on $l$.
2. Let the plane be $\mathbf{P}^2(F)$ and $l$ the line $z = 0$. Find $E$, and find the group $E_C$ for $C = [1 : 0 : 0]$.
:::

::: exercise exr:plax-chain {level=2}
Let $\Pi_0 \subset \Pi_1 \subset \dots \subset \Pi_k = \Pi$ be subplanes of a projective plane of finite order $n$, each one proper in the next. Show that $n \ge 2^{2^k}$, and give for each $k$ a plane with equality.
:::

::: exercise exr:plax-fisher {level=3}
Let a finite linear space have $v$ points and $b \ge 2$ lines. Let $N$ be the matrix with a row for each point and a column for each line, with the entry $1$ if the point lies on the line and $0$ otherwise. Compute $x^T N N^T x$ for $x \in \mathbb{R}^v$, and show that it is positive for $x \ne 0$. Deduce that $b \ge v$.
:::

::: exercise exr:plax-two-baer {level=3}
Let $\Pi_1$ and $\Pi_2$ be Baer subplanes of a plane of order $m^2$. Show that the number of points that lie in both is equal to the number of lines that lie in both.
:::

::: exercise exr:plax-homology-order {level=3}
Let $\Pi$ be a plane of finite order $n$, let $l$ be a line and $C$ a point.

1. Let $C$ not lie on $l$. Show that the homologies with axis $l$ and centre $C$ form a group together with $1$, and that the order of this group divides $n - 1$.
2. Let $C$ lie on $l$. Show that the order of $E_C$ divides $n$.
3. Show that the order of $E$ divides $n^2$. For which planes and lines is it equal to $n^2$ in the examples of this chapter?
:::

::: exercise exr:plax-lean-seven {level=2 lean=true}
Mathlib writes a projective plane as two types `P` and `L` with a relation `p ∈ l` and the class `Configuration.ProjectivePlane`. The order is `Configuration.ProjectivePlane.order P L`. Prove in Lean that a plane of order $2$ has seven points, and that each of its lines has three points.

```lean
import Mathlib

open Configuration

theorem seven_points {P L : Type*} [Membership P L] [ProjectivePlane P L]
    [Fintype P] [Finite L] (h : ProjectivePlane.order P L = 2) :
    Fintype.card P = 7 ∧ ∀ l : L, pointCount P l = 3 := by
  sorry
```

The lemmas `ProjectivePlane.card_points` and `ProjectivePlane.pointCount_eq` are the two counts of @thm:rpp-counts.
:::

## Talk about it

- A friend says that a projective plane is a drawing with a line at infinity. Which examples of this chapter show that this is too narrow, and what does the graph of @prop:plax-graph add?
- The theorem of de Bruijn and Erdős has a proof with fractions, and @exr:plax-fisher has a proof with a matrix. What does each proof tell you about the case $b = v$?
- In Moulton's plane some figures of Desargues close, and in the free completion of four points none does. Which of the two planes is a stronger warning for someone who wants to prove a theorem from P1, P2 and P3?
- *Teach it.* Bring a deck with seven cards and three pictures on each. Let your listeners find the rule for the number of cards, and then show them the plane.
- Project: Write a program that makes the deck of $57$ cards with eight pictures from the plane over $\mathbb{F}_7$, and print it with pictures of your own. Then remove two cards, and find out if a player can see which pictures were on them.
