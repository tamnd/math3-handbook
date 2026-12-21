---
title: Exercises
---

::: exercise exr:tsp-five-families {level=1}
Which of these families are topologies?

1. On $\mathbb{R}$: $\varnothing$, $\mathbb{R}$ and the rays $(a, \infty)$.
2. On $\mathbb{R}$: $\varnothing$, $\mathbb{R}$ and the rays $[a, \infty)$.
3. On $\mathbb{N}$: $\varnothing$ and the sets that contain $0$.
4. On $\mathbb{N}$: $\mathbb{N}$ and the finite sets.
5. On $\mathbb{Z}$: the sets $U$ such that $-n \in U$ for each $n \in U$.
:::

::: exercise exr:tsp-two-points {level=1}
List the topologies on the set $\{a, b\}$. Which of them are metrizable?
:::

::: exercise exr:tsp-cofinite-closure {level=1}
Give $\mathbb{Z}$ the cofinite topology. Find the closure, the interior and the boundary of the set of even numbers, of $\{0, 1, 2\}$ and of $\mathbb{Z} \setminus \{0\}$.
:::

::: exercise exr:tsp-order-nat {level=1}
1. Show that the order topology on $\mathbb{N}$ is discrete.
2. Let $[0, \omega] = \mathbb{N} \cup \{\omega\}$, with $n < \omega$ for each $n \in \mathbb{N}$, with its order topology. Show that each $\{n\}$ is open, that $\{\omega\}$ is not open, and that $n \to \omega$.
:::

::: exercise exr:tsp-closure-union {level=2}
Let $X$ be a topological space.

1. Prove that $\overline{A \cup B} = \overline{A} \cup \overline{B}$ with @prop:tsp-closure-limit-points.
2. Show that for an infinite family the closure of the union contains the union of the closures, and find an example in $\mathbb{R}$ where they differ.
3. Show that $\overline{A \cap B} \subseteq \overline{A} \cap \overline{B}$, and find an example where the two sets differ.
:::

::: exercise exr:tsp-cofinite-sequences {level=2}
Give $\mathbb{N}$ the cofinite topology.

1. Show that a sequence in which no value occurs infinitely often converges to every point.
2. Find the limits of the sequence $0, 1, 0, 2, 0, 3, \dots$.
:::

::: exercise exr:tsp-product-order {level=2}
Let $\mathcal{B}$ be a basis on $X$ and $\mathcal{C}$ a basis on $Y$.

1. Show that the sets $B \times C$ with $B \in \mathcal{B}$ and $C \in \mathcal{C}$ form a basis on $X \times Y$.
2. With the open intervals as $\mathcal{B}$ and $\mathcal{C}$, show that this basis generates the standard topology of $\mathbb{R}^2$.
:::

::: exercise exr:tsp-sorgenfrey {level=2}
1. Show that $[a, b)$ is closed in $\mathbb{R}_{\ell}$, so that $\mathbb{R}_{\ell}$ is the union of the two disjoint nonempty open sets $(-\infty, 0)$ and $[0, \infty)$.
2. Show that $1/n \to 0$ in $\mathbb{R}_{\ell}$, and that $-1/n$ does not converge in $\mathbb{R}_{\ell}$.
:::

::: exercise exr:tsp-minimal-basis {level=2}
Let $X$ be a finite space, with the smallest open sets $U_x$. Show that each basis of $X$ contains each $U_x$, so that the sets $U_x$ form the smallest basis.
:::

::: exercise exr:tsp-interior-axioms {level=3}
Let $i$ be a map on the subsets of $X$ with $i(X) = X$, $i(A) \subseteq A$, $i(i(A)) = i(A)$ and $i(A \cap B) = i(A) \cap i(B)$. Show that there is exactly one topology on $X$ whose interior map is $i$.
:::

::: exercise exr:tsp-seven {level=3}
Let $i$ be the interior and $c$ the closure in a topological space.

1. Show that $icic = ic$ and $cici = ci$.
2. Show that $i$ and $c$ make at most seven sets from a set $A$: $A$, $iA$, $cA$, $icA$, $ciA$, $iciA$ and $cicA$.
3. For the set $A$ of @thm:tsp-fourteen, find the seven sets and show that they are different.
:::

::: exercise exr:tsp-fourteen-distinct {level=3}
Show that the set $A$ of @thm:tsp-fourteen gives exactly 14 sets under closure and complement.
:::

::: exercise exr:tsp-kuratowski-paper {level=4 source=kuratowski1922a}
Kuratowski's paper of 1922 takes the four properties of @def:tsp-kuratowski as axioms, for sets of points of Euclidean space.

1. Show from the four properties that $c$ keeps inclusions, and that $c(A) \setminus c(B) \subseteq c(A \setminus B)$.
2. Read the part of the paper on the fourteen sets, and compare its proof with the proof of @thm:tsp-fourteen.
:::

::: exercise exr:tsp-hausdorff-axioms {level=4 source=hausdorff1914}
Hausdorff gave each point $x$ of a set $X$ a family of sets $U_x$, its neighbourhoods, with three axioms. (A) Each $U_x$ contains $x$, and $x$ has at least one $U_x$. (B) Two neighbourhoods of $x$ contain a third neighbourhood of $x$. (C) If $y \in U_x$, then there is a $U_y \subseteq U_x$.

1. Show that the neighbourhoods of all points form a basis on $X$.
2. Show that in the topology that they generate, a set $N$ is a neighbourhood of $x$ in the sense of @def:tsp-neighbourhood exactly when it contains some $U_x$.
3. Hausdorff's fourth axiom (D) asks that two points have disjoint neighbourhoods. Find a space of this chapter that fails it.
:::

::: exercise exr:tsp-count-compute {level=2 compute=true}
Use the program of @alg:tsp-count and @alg:tsp-orbit.

1. Count the topologies on $n \le 6$ points, and compare with @fig:tsp-count.
2. Count the topologies in which the sets $U_x$ are all different. Show that these correspond to the partial orders on $n$ points.
3. For each $n \le 6$, find the largest orbit of a set under closure and complement.
4. Find a space on seven points and a set in it with an orbit of 14 sets.
:::

::: exercise exr:tsp-lean {level=2 lean=true}
In Mathlib, `IsOpen s` says that a set `s` is open, `nhds x` is the family of the neighbourhoods of `x`, and `closure s` is the closure. Prove in Lean that a set is open exactly when it is a neighbourhood of each of its points, and that $\overline{A \cup B} = \overline{A} \cup \overline{B}$.
:::

::: lean exr:tsp-lean
:::
