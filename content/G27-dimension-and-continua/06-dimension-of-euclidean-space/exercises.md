---
title: Exercises
---

::: exercise exr:eucd-sphere {level=1}
Let $n \ge 1$. Use @lem:eucd-cube-ball to show that $S^n$ is homeomorphic to the boundary $\partial I^{n+1}$ of the cube. Then prove $\dim \partial I^{n+1} = n$ with the countable sum theorem (@thm:covd-countable-sum) and @prop:covd-closed, and without the cover of $S^n$ by two discs.
:::

::: exercise exr:eucd-open-sets {level=1}
Let $U \subseteq \mathbb{R}^n$ and $V \subseteq \mathbb{R}^m$ be nonempty open sets with $n \ne m$. Show that $\operatorname{ind} U = n$ and $\operatorname{ind} V = m$, and deduce that $U$ and $V$ are not homeomorphic.
:::

::: exercise exr:eucd-no-interior {level=1}
1. Let $F \subseteq \mathbb{R}^n$ be closed with empty interior. Show that $\dim F \le n - 1$.
2. Let $U \subseteq \mathbb{R}^n$ be open. Show that its boundary $\overline{U} \setminus U$ has empty interior, and so has dimension at most $n - 1$.
3. Give a closed set $F \subseteq \mathbb{R}^n$ with empty interior and $\dim F = n - 1$.
:::

::: exercise exr:eucd-book {level=1}
Let $k \ge 2$. A *book* with $k$ pages is a union $X = P_1 \cup \dots \cup P_k$ of copies $P_j$ of $I^2$ in $\mathbb{R}^3$ such that $P_j \cap P_l = E$ for $j \ne l$, where $E$ is a common side of all the pages. Show that $X$ is a $2$-dimensional Cantor-manifold. Give such a book for each $k$.
:::

::: exercise exr:eucd-avoid {level=2}
Let $n \ge 1$ and $M \subseteq I^n$ with $\operatorname{ind} M \le n - 1$.

1. Show that there are partitions $L_i$ between the faces $A_i$ and $B_i$ of $I^n$, for $i = 1, \dots, n$, with $L_1 \cap \dots \cap L_n \cap M = \varnothing$.
2. Deduce again that $\operatorname{ind} I^n \ge n$.
3. Show that the set of the points of $I^n$ with at least one rational coordinate has $\operatorname{ind} \le n - 1$. What does part 1 say for this set?
:::

::: exercise exr:eucd-open-covers {level=2}
Let $n \ge 1$. Show that each finite cover of $I^n$ by open sets of diameter less than $1$ has order at least $n$. Reduce the claim to @cor:eucd-small-covers with @lem:covd-shrink-order.
:::

::: exercise exr:eucd-skeleton {level=2}
Let $0 \le n \le m$. The $n$-*skeleton* of $\Delta^m$ is the union of the faces of $\Delta^m$ with at most $n + 1$ vertices.

1. Show that the $n$-skeleton has dimension $n$.
2. Let $n < m$. Show that the $n$-skeleton has no interior points in the hyperplane $H = \{ t \in \mathbb{R}^{m+1} : t_0 + \dots + t_m = 1 \}$.
:::

::: exercise exr:eucd-brick-order {level=2}
Let $n \ge 1$. Show that the origin of $\mathbb{R}^n$ lies in exactly $n + 1$ of the bricks of @lem:eucd-bricks, so that the brick cover has order exactly $n$. List the bricks for $n = 2$. Use the tails of the proof of @lem:eucd-bricks.
:::

::: exercise exr:eucd-rn-separation {level=2}
Let $n \ge 1$, and let $L \subseteq \mathbb{R}^n$ be closed with $\dim L \le n - 2$. Show that $L$ does not separate $\mathbb{R}^n$. Use large cubes and @prop:eucd-cube-cantor. Why is $\mathbb{R}^n$ itself not a Cantor-manifold?
:::

::: exercise exr:eucd-countable-cut {level=2}
Let $M \subseteq \mathbb{R}^2$ be countable. Show directly that $M$ does not cut $\mathbb{R}^2$. For two points $x \ne y$ outside $M$, use the arcs $\gamma_h(s) = x + s (y - x) + h \, s (1 - s) (y - x)^\perp$, $s \in I$, for $h \in \mathbb{R}$, where $v^\perp$ is $v$ turned by a right angle.
:::

::: exercise exr:eucd-triple-compute {level=2 compute=true}
The package examples/G27/lebesgue colours the cells of an $N \times N$ grid of $I^2$, and reads each colour $c$ as the closed set $F_c$, the union of the closed cells of colour $c$. `Valid` checks the face condition, and `TriplePoints` lists the grid vertices in three sets. `Groups` sorts the colours as in the proof of @thm:eucd-lebesgue, and `FullyLabelled(m)` counts the small triangles with three labels in the labelling of $\Delta^2$ with $m$ parts on each side.

1. Explain why a point of $I^2$ in three sets $F_c$ must be a grid vertex.
2. Run `FourSets` and check the triple points and groups of @ex:eucd-four-sets.
3. Run the test `TestRandomCovers` with `go test -v`. It draws $1000$ random valid covers with a fixed seed. Report the least number of triple points and the range of the number of fully labelled triangles for $m = 24$. Why is that number always odd?
:::

::: exercise exr:eucd-q-open {level=2}
Let $V$ be a nonempty open subset of the Hilbert cube $Q$.

1. Show that $V$ contains a copy of $I^n$ for each $n \ge 1$.
2. Show that $V$ contains a copy of $Q$, and deduce that $V$ is not countable-dimensional.
:::

::: exercise exr:eucd-separating-set {level=3}
Let $X$ be a compactum with $\dim X = n \ge 1$. Show that $X$ contains a closed set $L$ with $\dim L = n - 1$ that separates $X$, and so cuts $X$. Use @thm:indd-coincidence and the definition of $\operatorname{ind}$.
:::

::: exercise exr:eucd-all-dimensions {level=3}
Let $X$ be a compactum with $\dim X = n \ge 0$. Show that for each $k = 0, 1, \dots, n$ there is a closed set $X_k \subseteq X$ with $\dim X_k = k$.
:::

::: exercise exr:eucd-mazurkiewicz-three {level=4 source=engelking1978}
Prove Mazurkiewicz's theorem (@rem:eucd-mazurkiewicz) for $n = 3$: if $G \subseteq \mathbb{R}^3$ is a region and $M \subseteq G$ has $\operatorname{ind} M \le 1$, then $M$ does not cut $G$. First show that for each $Z \subseteq I^3$ with $\operatorname{ind} Z \le 1$ some continuum in $I^3 \setminus Z$ meets $A_1$ and $B_1$. Follow the proofs of @lem:eucd-square-continuum and @prop:eucd-plane-cuts.
:::

::: exercise exr:eucd-lean-finite {level=2 lean=true}
A finite subset of the plane has dimension $0$ or $-1$. Prove in Lean that it satisfies `HasSmallInductiveDimensionLE S 0` in the sense of Mathlib. A finite subspace of a Hausdorff space is discrete.

```lean
import Mathlib

example (S : Set (EuclideanSpace ℝ (Fin 2))) (hS : S.Finite) :
    HasSmallInductiveDimensionLE S 0 := by
  sorry
```
:::

## Talk about it

- Cantor's bijection of a segment onto a square shows that the number of points does not see dimension. Explain to a friend which property of $\mathbb{R}^n$ the proof of @thm:eucd-faces uses, and why a bijection does not keep it.
- Lebesgue claimed his covering theorem in 1911 without a correct proof. Discuss what a wall of bricks shows about the theorem, and what it cannot show.
- *Teach it.* Draw a square with two wavy partitions between opposite sides, and let the class try to draw them so that they miss each other. Then show the push of @fig:eucd-faces and its fixed point.
