---
title: Absolute retracts and extensors
---

Borsuk defined the two classes of the chapter by retractions. A space belongs to them when each closed copy of it in a metrizable space is a retract of the space, or of a neighbourhood.

::: definition def:anrs-ar (Absolute retract) {lean="none: Mathlib has no absolute retracts; the tie waits for Math3/G27/Ch09Retracts.lean"}
In this chapter all spaces are metrizable. A space $Y$ is an **absolute retract**, or AR, when for each metrizable space $X$ and each closed set $Y' \subseteq X$ that is homeomorphic to $Y$, the set $Y'$ is a retract of $X$ (@def:htpy-retraction).
:::

::: definition def:anrs-anr (Absolute neighbourhood retract) {lean="none: Mathlib has no absolute neighbourhood retracts; the tie waits for Math3/G27/Ch09Retracts.lean"}
A metrizable space $Y$ is an **absolute neighbourhood retract**, or ANR, when for each metrizable space $X$ and each closed set $Y' \subseteq X$ that is homeomorphic to $Y$, there is an open set $U$ of $X$ with $Y' \subseteq U$ such that $Y'$ is a retract of $U$.
:::

The word "absolute" says that the condition holds for all metrizable spaces $X$. A space homeomorphic to an AR is an AR, and the same holds for ANRs. Each AR is an ANR, with $U = X$. Other books use other classes of spaces $X$: Borsuk took compact metric spaces [@borsuk1932], and Hanner took separable metric spaces [@hanner1951]. The class changes the theory, so we state it once here, and we use it in the whole chapter.

The empty space is an ANR, with $U = \emptyset$. It is not an AR, since there is no map from a nonempty space $X$ into $\emptyset$.

::: definition def:anrs-ae (Absolute extensor) {lean="none: Mathlib has no absolute extensors; the tie waits for Math3/G27/Ch09Retracts.lean"}
A metrizable space $Y$ is an **absolute extensor**, or AE, when for each metrizable space $X$, each closed set $A \subseteq X$ and each map $f \colon A \to Y$, there is a map $F \colon X \to Y$ with $F = f$ on $A$. It is an absolute neighbourhood extensor, or ANE, when each such $f$ extends to a map $F \colon U \to Y$ on some open set $U$ of $X$ with $A \subseteq U$.
:::

In the words of @sec:anrs-opening, the AEs answer yes to question 1, and the ANEs answer yes to question 2. By @sec:anrs-opening the intervals, the cubes $I^n$ and the spaces $\mathbb{R}^n$ are AEs. Two retractions show how the definitions work.

::: example ex:anrs-two-retractions (A point and an edge)
1. Let $c \in D^2$. The constant map $D^2 \to \{ c \}$ is a retraction of the disc onto the point. The same constant map works in each space $X$ that contains a point $c$, so a one point space is an AR.
2. The map $(x, y) \mapsto (x, 0)$ is a retraction of the square $[0, 1]^2$ onto its edge $E = [0, 1] \times \{ 0 \}$. This one retraction does not make $E$ an AR, since the definition asks for all $X$. Let $E' \subseteq X$ be closed and let $h \colon E' \to [0, 1]$ be a homeomorphism. By the Tietze theorem $h$ extends to $H \colon X \to [0, 1]$, and $h^{-1} \circ H \colon X \to E'$ is a retraction. So $[0, 1]$ is an AR.
:::

The second part of the example uses only that $[0, 1]$ is an AE. @sec:anrs-ar-ae shows that this always works, and that the converse holds as well.

::: check chk:anrs-definitions
1. G5 shows that $[0, 1)$ is not a retract of $\mathbb{R}$. Is $[0, 1)$ an AR?
2. Show that a space with two points is an ANR and is not an AR.
3. Let $Y'$ be a retract of $X$, and let $X$ be Hausdorff. Why is $Y'$ closed in $X$? Why does @def:anrs-ar ask that $Y'$ be closed?
:::
