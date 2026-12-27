---
title: Exercises
---

::: exercise exr:cw-product-cells {level=1}
Give one circle the structure with $m$ vertices and $m$ edges, and a second circle the structure with $n$ vertices and $n$ edges. How many cells of each dimension does the product structure on $S^1 \times S^1$ have? Check that the alternating count is $0$. Which values of $m$ and $n$ give the structure of @fig:cw-skeleta?
:::

::: exercise exr:cw-genus-two-word {level=1}
Write a word of an octagon for the surface $M_2$, by @prop:cw-sum-words. Use @alg:cw-word to check that all eight vertices lie in one class and that $\chi = -2$. Then write a presentation of $\pi_1(M_2)$ by @prop:cw-presentation.
:::

::: exercise exr:cw-rp2-cells {level=1}
Give $\mathbb{R}P^2$ the structure of @prop:cw-projective. Describe its three cells as sets of lines through the origin of $\mathbb{R}^3$. Identify $\mathbb{R}P^1$ with $S^1$ by $[\cos \theta, \sin \theta] \mapsto e^{2 i \theta}$, and write the attaching map of the $2$-cell as a map $S^1 \to S^1$. Find $\pi_1(\mathbb{R}P^2)$ from @prop:cw-presentation.
:::

::: exercise exr:cw-lean-closed-cell {level=1 lean=true}
Prove in Lean that each closed cell of a CW complex is compact. In Mathlib a CW complex is a set `C` in a topological space with an instance `CWComplex C`. The type `cell C n` indexes its $n$-cells, and `closedCell n i` is the closed cell of the cell `i`.

```lean
import Mathlib.Topology.CWComplex.Classical.Basic

open Topology RelCWComplex

example {X : Type*} [TopologicalSpace X] (C : Set X) [CWComplex C] (n : ℕ) (i : cell C n) :
    IsCompact (closedCell n i) := by
  sorry
```
:::

::: lean exr:cw-lean-closed-cell
:::

::: exercise exr:cw-sphere-word {level=2}
Take the polygon of the word $a a^{-1}$ as the closed disc $D^2$, with the vertices $1$ and $-1$, so that the gluing identifies $z$ with $\bar{z}$ for $z \in S^1$. For $(x, y) \in D^2$ let $\rho = \sqrt{1 - x^2}$, and let
$$ f(x, y) = \bigl( x, \ \rho \cos(\pi y / \rho), \ \rho \sin(\pi y / \rho) \bigr) \quad (\rho > 0) , \qquad f(\pm 1, 0) = (\pm 1, 0, 0) . $$
Show that $f$ is a continuous map onto $S^2$ that glues exactly the points $z$ and $\bar{z}$ of $S^1$. Conclude that $X_{a a^{-1}} \cong S^2$.
:::

::: exercise exr:cw-cpn-cells {level=2}
Show that the map $\mathbb{C}P^1 \to S^2 \subseteq \mathbb{C} \times \mathbb{R}$ given by
$$ [z_0, z_1] \mapsto \frac{\bigl( 2 z_0 \bar{z}_1, \ |z_0|^2 - |z_1|^2 \bigr)}{|z_0|^2 + |z_1|^2} $$
is well defined and a homeomorphism. Write the attaching map of the $4$-cell of $\mathbb{C}P^2$ in @prop:cw-projective as a map $S^3 \to S^2$, and check that it is onto.
:::

::: exercise exr:cw-s-infinity {level=2}
This exercise gives a second proof that $S^\infty$ is contractible.

1. Use @thm:cw-compact-finite to show that each loop in $S^\infty$ lies in some $S^n$. Deduce that $S^\infty$ is simply connected.
2. Let $O(x) = (0, x_1, 0, x_2, 0, x_3, \ldots)$. Show that $(1 - t) x + t O(x) \neq 0$ for $x \in S^\infty$ and $t \in I$, and that $\cos(\pi t / 2) O(x) + \sin(\pi t / 2) e_1$ is a unit vector.
3. Use these two formulas to build a contraction of $S^\infty$, and check that it is continuous as in the proof of @prop:cw-s-infinity.
:::

::: exercise exr:cw-name-words {level=2}
Find $V$, $\chi$ and the type of the words $a b c d a^{-1} b^{-1} c^{-1} d^{-1}$, $a b c a^{-1} c b$ and $a b a c b c$ with @alg:cw-word, by hand. Name their surfaces by @thm:cw-classification. Then check the answers with the function `Classify` of `examples/G5/surfaces/surfaces.go`.
:::

::: exercise exr:cw-rpn-subcomplexes {level=2}
Find all subcomplexes of $\mathbb{R}P^n$ with the structure of @prop:cw-projective. Then find all subcomplexes of $S^n$ with the structure of two cells in each dimension, and count them.
:::

::: exercise exr:cw-compute-words {level=2 compute=true}
Use the functions `NormalForm` and `Words` of `examples/G5/surfaces/surfaces.go`.

1. Print the steps of `NormalForm` for the three words of @exr:cw-name-words and for the word of @exr:cw-reduce-by-hand.
2. For $n \le 4$, count the words with $n$ pairs whose letters first occur in alphabetical order with exponent $+1$, sorted by their surfaces.
3. The counts of the sphere are $1, 2, 5, 14$. Show that the words of $S^2$ in this list are the orientable words in which no two pairs cross. Two pairs $a$ and $b$ cross if the word has the form $a \ldots b \ldots a^{-1} \ldots b^{-1}$.
:::

::: exercise exr:cw-earring {level=2}
Let $C_n$ be the circle of radius $1/n$ about the point $(1/n, 0)$ of $\mathbb{R}^2$, and let $H = \bigcup_{n \ge 1} C_n$. This is the Hawaiian earring. Show that $H \setminus \{ 0 \}$ has infinitely many components. Show that a finite CW complex minus one point has only finitely many components. Deduce from @thm:cw-compact-finite that $H$ is not homeomorphic to a CW complex.
:::

::: exercise exr:cw-hep-deformation {level=3}
Let $A$ be a subcomplex of a CW complex $X$, and let $R = X \times \{ 0 \} \cup A \times I$. Prove that $R$ is a deformation retract of $X \times I$. First show that $D^n \times \{ 0 \} \cup S^{n-1} \times I$ is a deformation retract of $D^n \times I$, by the straight line homotopy to the retraction $r$ of @thm:htpy-disc-hep. Then do the deformation of the $n$-cells in the time interval $[2^{-n-1}, 2^{-n}]$.
:::

::: exercise exr:cw-reduce-by-hand {level=3}
Let $w = a b a^{-1} c b^{-1} c^{-1}$. Find the classes of its vertices. Reduce $w$ to the normal form by the steps of the proof of @thm:cw-classification. For each move, name the step and the part of @lem:cw-moves that it uses.
:::

::: exercise exr:cw-step-four {level=3}
This exercise fills in step 4 of the proof of @thm:cw-classification. Let $w$ be a word with $V = 1$ in which each twisted pair is a block $x x$. Let $a$ be an untwisted pair that is not part of a block $c d c^{-1} d^{-1}$, and write $w = a P a^{-1} Q$.

1. Show that each block of $w$ lies inside $P$ or inside $Q$.
2. Suppose that no pair has one edge in $P$ and the other in $Q$. Show that the vertices from the end of $a$ to the start of $a^{-1}$ form a union of classes that misses the start of $a$. Deduce that a pair $b$ as in step 4 exists.
3. Show that the handle move keeps $V = 1$ and all blocks, and that step 4 ends after at most $E / 2$ handle moves.
4. Apply steps 4 and 5 to the word $x x a b c d a^{-1} b^{-1} c^{-1} d^{-1}$, and check the result with $\chi$.
:::

::: exercise exr:cw-klein-diagonal {level=3}
Cut the square $a b a b^{-1}$ of $K$ along the diagonal $c$ from the start of the first $a$ to the end of $b$. Flip one of the two triangles and paste them along $a$, with @lem:cw-cut-paste. Show that the result is a word of the form $x x y y$. Deduce @prop:cw-klein-rp2 from @prop:cw-sum-words.
:::

::: exercise exr:cw-handle-crosscap {level=3}
1. Use @prop:cw-three-crosscaps and @prop:cw-sum-words to show that $M_g \# \mathbb{R}P^2 \cong N_{2g+1}$ for $g \ge 1$.
2. Deduce that $M_g \# N_h \cong N_{2g+h}$ for $g, h \ge 1$.
3. Check the answer of part 2 with $\chi$ and @thm:cw-classification.
:::

::: exercise exr:cw-dehn1907 {level=4 source=dehn1907}
Dehn and Heegaard [@dehn1907] reduced the polygon of a surface to a normal form by cutting and pasting. A normal form that keeps the handles of a nonorientable surface uses one or two twisted blocks. Let $H_g$ stand for the word $c_1 d_1 c_1^{-1} d_1^{-1} \cdots c_g d_g c_g^{-1} d_g^{-1}$.

1. Show that each $N_h$ is homeomorphic to exactly one of the surfaces $X_{x x H_g}$ and $X_{x x y y H_g}$ with $g \ge 0$.
2. Find $\pi_1$ of these surfaces from the words, and show that the abelianization is visible from the relation.
3. Show that $X_{x x y y H_g} \cong K \# M_g$ for $g \ge 1$.
:::

::: exercise exr:cw-brahana1921 {level=4 source=brahana1921}
Brahana [@brahana1921] gave the first complete proof that each polygon word reduces to a normal form. He started from a surface that is cut into triangles. Let $W$ be a family of $F$ words of length $3$ whose surface is connected.

1. Show that the triangles can be ordered so that each triangle after the first has an edge glued to an edge of an earlier triangle.
2. Paste them in this order. Show that the result is one word of length $F + 2$.
3. Show that this word has the same number $V$ of vertex classes as $W$, and check that its $\chi$ equals $\chi(W)$.
4. For the triangulation of @fig:cw-triangulation, how long is the word, and which surface do you get?
:::
