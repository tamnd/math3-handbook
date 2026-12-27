---
title: Exercises
---

::: exercise exr:cpct-coprime {level=1}
Join two different positive integers if they have no common prime factor.

1. Find an infinite set in which all pairs are joined. Conclude that the graph has no coloring with finitely many colors.
2. Find a finite subgraph that needs $k + 1$ colors.
3. Find a graph without an infinite set of this kind that also has no finite coloring.
:::

::: exercise exr:cpct-five-cycle {level=1}
Take the cycle with the vertices $1, \dots, 5$.

1. Write the sentences of the proof of @thm:cpct-de-bruijn-erdos for $k = 3$. How many are there?
2. How many 3-colorings does the cycle have?
3. Show that the sentences for $k = 2$ have no model.
:::

::: exercise exr:cpct-two-orders {level=1}
Take the lexicographic order of $\mathbb{Z}^2$ and the order with $\alpha = \sqrt{2}$ from @ex:cpct-orders-z2.

1. Put $(0, 0)$, $(1, -1)$, $(0, 1)$, $(1, 0)$, $(-1, 2)$ in increasing order, for both.
2. Which of the two has a least positive element?
3. Show that $\mathbb{Z}^2$ has uncountably many invariant orders.
:::

::: exercise exr:cpct-universal-axioms {level=1}
Give universal axioms for partial orders, for graphs without triangles, and for graphs with a 2-coloring. In which of the three cases is a finite list not enough?
:::

::: exercise exr:cpct-marriage {level=2}
Each boy in an infinite set $B$ knows finitely many girls. For each $k$, any $k$ boys together know at least $k$ girls.

1. Use @thm:hall and compactness to marry all boys to different girls that they know.
2. Let $b_0$ know all the girls $g_1, g_2, \dots$, and let $b_i$ know only $g_i$ for $i \geq 1$. What goes wrong?
:::

::: exercise exr:cpct-tiles {level=2}
A tile is a unit square with a color on each side. Tiles are not turned, and sides that touch must have the same color.

1. A finite set of tiles covers each square of $n \times n$ cells. Show with predicates that it covers the plane.
2. It covers a quarter of the plane. Does it cover the plane?
3. Find an infinite set of tiles that covers each square, but not the plane.
:::

::: exercise exr:cpct-tree-path {level=2}
An infinite tree has a root, and for each $n$ only finitely many vertices have distance $n$ from the root. Prove by compactness that an infinite path starts at the root. Give an infinite tree without an infinite path.
:::

::: exercise exr:cpct-free-orderable {level=2}
For $n \geq 1$ let $F_n$ be the free group with $n$ generators. Suppose that all groups in the list $F_1, F_2, \dots$ are orderable. Show that each free group is orderable.
:::

::: exercise exr:cpct-finite-degree {level=2}
Show that no theory in the language of graphs has as its models exactly the graphs in which each vertex has finitely many neighbors. What changes if each vertex has at most $d$ neighbors, for a fixed $d$?
:::

::: exercise exr:cpct-left-order {level=2}
Let $K$ be the group of @ex:cpct-klein, with elements $(m, n)$. Let $P$ contain $(m, n)$ if $m > 0$, or if $m = 0$ and $n > 0$. Let $x < y$ mean $x^{-1}y \in P$. Show that this is a linear order and that $x < y$ implies $ux < uy$. Find $x < y$ and $u$ with $yu < xu$.
:::

::: exercise exr:cpct-divisible {level=2}
An abelian group is *divisible* if for each $n \geq 1$ each element has the form $ny$.

1. Show that the theory of divisible groups is inductive, but not universal in $\{+, -, 0\}$.
2. A union of a chain of torsion groups is a torsion group. Is there a theory whose models are the abelian torsion groups?
:::

::: exercise exr:cpct-many-colors {level=2}
Color the pairs of natural numbers with infinitely many colors such that no set with three elements is homogeneous. Which step in the proof of @cor:cpct-finite-ramsey fails for infinitely many colors?
:::

::: exercise exr:cpct-integers {level=2}
1. Show that each infinite indiscernible sequence in $(\mathbb{Z}, +)$ is constant.
2. Show that some elementary extension has an infinite one with different members. By which integers can you divide the differences of its members?
:::

::: exercise exr:cpct-no-universal {level=3}
Let $\sigma$ be $\forall x \, R(x, f(x))$ and $\tau$ be $\forall x \, \exists y \, R(x, y)$. Show that $\sigma \models \tau$, and that no universal sentence is an interpolant.
:::

::: exercise exr:cpct-positive {level=3}
A *positive* formula is built from atomic formulas with $\wedge$, $\vee$, $\forall$ and $\exists$ only. A homomorphism keeps functions, constants, and the truth of atomic formulas.

1. Show that surjective homomorphisms keep the truth of positive sentences.
2. Show that the theory of torsion-free abelian groups has no positive axioms.
3. Each positive sentence that is true in $\mathfrak{M}$ is also true in $\mathfrak{N}$. Find a homomorphism from $\mathfrak{M}$ to an elementary extension of $\mathfrak{N}$.
:::

::: exercise exr:cpct-upward {level=3}
Let $\mathfrak{M}$ be infinite and $\kappa \geq \lvert \mathcal{L} \rvert + \lvert M \rvert$. Show that $\mathfrak{M}$ has an elementary extension of size $\kappa$ with $\kappa$ different elements outside $M$ that form an indiscernible sequence over $M$.
:::

::: exercise exr:cpct-lyndon {level=4}
Let $\mathcal{L}_1 \cap \mathcal{L}_2 = \{P\}$ with a unary predicate $P$. A sentence with $\neg, \wedge, \vee, \forall, \exists$ is *$P$-positive* if each $P$ in it stands under an even number of negations. Let $\sigma$ be a $P$-positive $\mathcal{L}_1$-sentence, $\tau$ an $\mathcal{L}_2$-sentence, and $\sigma \models \tau$. Prove that there is a $P$-positive interpolant.

1. Show that a $P$-positive sentence stays true if the set $P$ gets larger.
2. Let $\theta$ be any interpolant, and suppose that no $P$-positive one exists. Find a model $\mathfrak{N}$ of $\neg \theta$ and a model $\mathfrak{M}$ of $\sigma$ such that $\mathfrak{N}$ satisfies each $P$-positive sentence of $\{P\}$ that is true in $\mathfrak{M}$. Make both countable.
3. Compare the sizes of $P$ and of its complement in both. Find a bijection $M \to N$ that maps $P^{\mathfrak{M}}$ into $P^{\mathfrak{N}}$.
4. Find a contradiction.
:::

::: exercise exr:cpct-lean-coloring {level=2 lean=true}
Prove @thm:cpct-de-bruijn-erdos in Lean with the compactness theorem of Mathlib: if `(G.induce (s : Set V)).Colorable k` for each `s : Finset V`, then `G.Colorable k`. Use a language with a constant for each vertex and $k$ unary relations.
:::

## Talk about it

- Explain the four steps to a friend with the example of a seating plan for infinitely many guests.
- Your friend says: "Each finite set of natural numbers has a largest element, so $\mathbb{N}$ has one." Which of the four steps fails?
- *Teach it.* Show the choice of the sets $X_i$ with twelve cards and two colors.
- Project: Look for proofs by compactness in other volumes. Which of them could give a bound?
