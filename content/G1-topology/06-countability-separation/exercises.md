---
title: Exercises
---

::: exercise exr:sax-finite-five {level=1}
On $X = \{ a, b, c \}$ take these five topologies, given by their open sets:

1. all subsets;
2. $\varnothing$ and $X$;
3. $\varnothing$, $\{ a \}$ and $X$;
4. $\varnothing$, $\{ a \}$, $\{ a, b \}$ and $X$;
5. $\varnothing$, $\{ a \}$, $\{ b, c \}$ and $X$.

For each, say whether it is a $T_0$ space and a $T_1$ space, whether points and closed sets lie in disjoint open sets, and whether disjoint closed sets do.
:::

::: exercise exr:sax-cofinite-meet {level=1}
Let $X$ be an infinite set with the cofinite topology. Show that any two nonempty open sets of $X$ meet. Deduce that $X$ is a $T_1$ space that is not a Hausdorff space.
:::

::: exercise exr:sax-sorgenfrey-sequences {level=1}
Show that $x_n \to x$ in the Sorgenfrey line exactly when $x_n \to x$ in $\mathbb{R}$ and $x_n \ge x$ for all large $n$. Which of the sequences $1/n$, $-1/n$ and $(-1)^n/n$ converge to $0$ in the Sorgenfrey line?
:::

::: exercise exr:sax-t1-closed-proof {level=2}
Prove @prop:sax-t1-closed.
:::

::: exercise exr:sax-subspace-regular {level=2}
Let $A$ be a subspace of a regular space $X$. Show that $A$ is regular. (The closed sets of $A$ are the sets $F \cap A$ with $F$ closed in $X$.)
:::

::: exercise exr:sax-second-countable-proof {level=2}
Prove part 1 of @thm:sax-second-countable. For the Lindelöf property, let $\mathcal{U}$ be an open cover, and for each basic set that lies in some set of $\mathcal{U}$ choose one such set.
:::

::: exercise exr:sax-rr-not-first {level=2}
Let $\mathbb{R}^{\mathbb{R}}$ be the product of copies of $\mathbb{R}$, one for each real number, with the product topology. Show that it is not first countable at the zero function. Deduce that it is not metrizable.
:::

::: exercise exr:sax-closed-subspace-normal {level=2}
Show that a closed subspace of a normal space is normal. Then show that the open subspace of the points with $y > 0$ of the Moore plane is normal, although the Moore plane is not.
:::

::: exercise exr:sax-k-line-row {level=2}
Find the row of the table of @fig:sax-table for the space of @ex:sax-k-line.
:::

::: exercise exr:sax-classify-compute {level=2 compute=true}
Use the program of @alg:sax-classify.

1. Run it on four points, and check the counts $355$, $219$, $1$, $15$ and $255$ of @fig:sax-finite.
2. Show that a finite space separates points from closed sets exactly when the sets $U_x$ are the blocks of a partition of the space. (If $y \in U_x$ and $x \notin U_y$, separate $y$ from the closure of $\{ x \}$.) Deduce that the counts are the Bell numbers $1, 2, 5, 15, 52$.
:::

::: exercise exr:sax-lean {level=2 lean=true}
In Lean with Mathlib, prove that each finite set of a $T_1$ space is closed, and that a space with a closed embedding into a normal space is normal. The statements are `s.Finite → IsClosed s` under `[T1Space X]`, and `Topology.IsClosedEmbedding f → NormalSpace X` for `f : X → Y` under `[NormalSpace Y]`. Mathlib's `NormalSpace` does not contain the condition $T_1$.
:::

::: lean exr:sax-lean
:::

::: exercise exr:sax-well-ordered-1c {level=3}
Show that $[0, \omega_1)$ is first countable, and that $[0, \omega_1]$ is not first countable at the point $\omega_1$.
:::

::: exercise exr:sax-moore-regular {level=3}
Show that the Moore plane is regular. (At a point of the axis, show that the closure of the basic set of radius $r/2$ lies in the basic set of radius $r$.)
:::

::: exercise exr:sax-lindelof-compact-product {level=3}
Let $X$ be a Lindelöf space and $K$ a compact space. Show that $X \times K$ is a Lindelöf space. (Use the tube lemma, @thm:tcpt-tube.) Why does this not contradict @prop:sax-sorgenfrey-plane?
:::

::: exercise exr:sax-jones {level=4 source=jones1937}
Jones stated his lemma for spaces that are separable and normal. Read the statement in his paper. Assume that $2^{\aleph_1} > 2^{\aleph_0}$, a statement that the axioms of set theory do not decide. Show that then each closed discrete subset of a separable normal space is countable. Which step of the proof of @thm:sax-jones uses that $D$ is closed?
:::

::: exercise exr:sax-sorgenfrey {level=4 source=sorgenfrey1947}
Sorgenfrey defined his line in a short note on products. Read it. Then prove that the Sorgenfrey plane is not normal without Jones's lemma. Let $A$ be the set of the points $(x, -x)$ with $x$ rational and $B$ the set of those with $x$ irrational. Suppose that $U \supseteq A$ and $V \supseteq B$ are disjoint and open. For each irrational $x$ choose $n$ with $[x, x + 1/n) \times [-x, -x + 1/n) \subseteq V$, and let $K_n$ be the set of the $x$ with this $n$. Use @thm:baire-category to find an $n$ and an interval in which $K_n$ is dense, and reach a contradiction.
:::
