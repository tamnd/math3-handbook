---
title: Exercises
---

::: exercise exr:shlt-tower-point {level=1}
The point $(1, 1, 1)$ lies on the surface @eq:shlt-tower. Find the two lines of the surface through it, and check that each of them lies on the surface.
:::

::: exercise exr:shlt-grid-two {level=1}
Take the quadric @eq:shlt-grid over $\mathbb{F}_2$.

1. Use the map of @ex:shlt-grid to list its nine points and its six lines.
2. Let $p = (1 : 0 : 0 : 0)$. For each of the four lines that do not contain $p$, find the points of the line that are collinear with $p$.
:::

::: exercise exr:shlt-symmetric-char-two {level=1}
Let $B(x, y) = x_1 y_1 + x_2 y_2$ on $\mathbb{F}_2^2$.

1. Find all vectors $x$ with $B(x, x) = 0$. Show that they form a subspace, and that $B$ is $0$ on it.
2. Let $B$ be a symmetric bilinear form on a vector space over a field of characteristic $2$. Show that the vectors $x$ with $B(x, x) = 0$ form a subspace, and that $B$ is alternating on it.
:::

::: exercise exr:shlt-anisotropic {level=1}
Let $Q(x, y) = x^2 + x y + y^2$ on $\mathbb{F}_2^2$.

1. Show that $Q$ has no zero other than $0$, and that its bilinear form is nondegenerate.
2. Show that the polynomial $t^2 + t + 1$ is irreducible over $\mathbb{F}_2$.
3. To which of the six families of @sec:shlt-counts does the form $x_0^2 + x_0 y_0 + y_0^2 + x_1 y_1 + x_2 y_2$ on $\mathbb{F}_2^6$ belong? How many singular points and lines has it?
:::

::: exercise exr:shlt-odd-char {level=1}
Let $F$ be a field of characteristic other than $2$, and let $Q$ be a quadratic form on $F^m$ with the bilinear form $B$.

1. Show that a subspace $U$ has $Q(U) = 0$ if and only if $B(U, U) = 0$.
2. Show that the condition of case (c) in @sec:shlt-forms says that $B$ is nondegenerate.
:::

::: exercise exr:shlt-count-p5 {level=1}
Take the hyperbolic quadric $x_1 y_1 + x_2 y_2 + x_3 y_3$ on $\mathbb{F}_3^6$. How many singular points and singular planes has it? How many lines go through a singular point, and how many lines are there? Count the lines in a second way with part 1 of @thm:shlt-two-families.
:::

::: exercise exr:shlt-alternating-even {level=2}
Let $B$ be a nondegenerate alternating form on $F^m$ with $m \ge 1$. Show that $m$ is even, and that the largest dimension of a totally singular subspace is $m / 2$.
:::

::: exercise exr:shlt-hermitian-line {level=2}
Let $q = s^2$, let $\sigma(t) = t^s$ on $\mathbb{F}_q$, and let $B(x, y) = \sigma(x_1) y_1 + \sigma(x_2) y_2$ on $\mathbb{F}_q^2$.

1. Count the singular points of $B$ without @thm:shlt-counts, and compare the result with the theorem for $n = 1$.
2. List the singular points for $q = 4$.
:::

::: exercise exr:shlt-line-count {level=2}
Let the form be as in @thm:shlt-counts, with $n \ge 2$. Let $P_k$ be the number of singular points for the rank $k$ and the same $e$.

1. Show that exactly $P_{n - 1}$ lines go through each singular point.
2. Show that the number of lines is $P_n P_{n - 1} / (q + 1)$.
3. Find the numbers of singular points, lines and singular planes for the alternating form on $\mathbb{F}_2^6$.
:::

::: exercise exr:shlt-dual-basis {level=2}
Let $Q = x_1 y_1 + \dots + x_n y_n$ on $V = F^{2n}$, and let $U, U'$ be totally singular subspaces of dimension $n$ with $U \cap U' = 0$.

1. Show that $V = U \oplus U'$.
2. Let $u_1, \dots, u_n$ be a basis of $U$. Show that $U'$ has a basis $u'_1, \dots, u'_n$ with $B(u_i, u'_j) = 1$ for $i = j$ and $B(u_i, u'_j) = 0$ for $i \ne j$.
3. Show that in the coordinates of the basis $u_1, \dots, u_n, u'_1, \dots, u'_n$ the form $Q$ is again $x_1 y_1 + \dots + x_n y_n$.
:::

::: exercise exr:shlt-four-lines {level=2}
Let $L_1, L_2, L_3$ be the lines of @ex:shlt-regulus, and let $L_4 = \langle e_1 + e_4, e_2 - e_3 \rangle$, over a field $F$ of characteristic other than $2$.

1. Compute the Plücker coordinates of $L_4$, and show that $L_4$ is skew to $L_1$, $L_2$ and $L_3$.
2. Show that a line meets all four lines if and only if it is a line $M_{(s : t)}$ of @ex:shlt-regulus with $s^2 + t^2 = 0$.
3. How many lines meet all four lines for $F = \mathbb{R}$ and for $F = \mathbb{C}$? Give them.
:::

::: exercise exr:shlt-compute-counts {level=2 compute=true}
Use `New`, `Make`, `Points` and `Subspaces` of examples/G25/polar, or write your own program. For the six families with $n = 2$ and $n = 3$, count the singular points and the totally singular subspaces of dimension $n$. Work over $\mathbb{F}_3$ for the four families of alternating and quadratic forms, and over $\mathbb{F}_4$ for the two Hermitian families. Compare the numbers with @thm:shlt-counts. Which two families give the same numbers, and why?
:::

::: exercise exr:shlt-lean-one-or-all {level=2 lean=true}
The proof of P2 in @thm:shlt-forms uses one fact: a linear form on a space of dimension $2$ is $0$, or its kernel has dimension $1$. Prove this in Lean.

```lean
import Mathlib

theorem one_or_all {K V : Type*} [Field K] [AddCommGroup V] [Module K V]
    [FiniteDimensional K V] (h : Module.finrank K V = 2) (f : V →ₗ[K] K) :
    f = 0 ∨ Module.finrank K (LinearMap.ker f) = 1 := by
  sorry
```

If $f \ne 0$, then the range of $f$ is a subspace of $K$ that is not $0$. The lemma `LinearMap.finrank_range_add_finrank_ker` gives the rest.
:::

::: exercise exr:shlt-meet-of-maximal {level=3}
Let $S$ be a singular subspace of an axiomatic polar space of finite rank $n$. Show that $S$ is the intersection of the maximal singular subspaces that contain it. Use these steps.

1. Let $p \notin S$ be a point that is not collinear with some point of $S$. Show that no maximal singular subspace through $S$ contains $p$.
2. Let $M$ be a maximal singular subspace. Show that there is a maximal singular subspace $M'$ with $M \cap M' = \emptyset$. Read the proof of part 4 of @thm:shlt-maximal again, and look at which subspace stays fixed in it.
3. Let $M$ and $M'$ be disjoint maximal singular subspaces. For a subspace $T$ of $M$ let $f(T) = T^\perp \cap M'$. Show that $\dim f(T) = n - 2 - \dim T$.
4. Let $p \notin S$ be a point that is collinear with all points of $S$. Find a maximal singular subspace that contains $S$ and not $p$.
:::

::: exercise exr:shlt-planes-count {level=3}
Let $Q = x_1 y_1 + x_2 y_2 + x_3 y_3$ on $\mathbb{F}_q^6$, and let $U$ be a singular plane.

1. Show that two different singular planes of the same family meet in exactly one point.
2. Let $p$ be a point of $U$. Use @prop:shlt-residue to count the singular planes through $p$ that are in the family of $U$ and are not $U$.
3. How many planes are in each family? How many planes of the other family meet $U$ in a line, and how many are disjoint from $U$? Compare with @ex:shlt-planes-meet.
:::

::: exercise exr:shlt-three-points {level=3}
Let $\mathcal{S}$ be a finite axiomatic polar space of rank $2$ with exactly $3$ points on each line and exactly $t + 1$ lines through each point. Show that $t \le 4$. Use these steps.

1. Let $x \not\sim y$, let $T = \{x, y\}^\perp$, and let $V$ be the set of the points that are collinear with neither $x$ nor $y$. Show that $T$ has $t + 1$ points and $V$ has $3t - 2$ points.
2. For $z \in V$ let $a_z$ be the number of points of $T$ that are collinear with $z$. Show that
$$ \sum_{z \in V} a_z = 2 (t + 1)(t - 1), \qquad \sum_{z \in V} a_z (a_z - 1) = (t + 1) t (t - 1). $$
3. Use the inequality $\big( \sum_z a_z \big)^2 \le |V| \sum_z a_z^2$ to show that $t \le 4$.
:::

::: exercise exr:shlt-perfect {level=3}
Let $F$ be a field of characteristic $2$ in which each element is a square, so that $\alpha \mapsto \alpha^2$ is a bijection of $F$. Such a field is called perfect, and each finite field of characteristic $2$ is perfect. Let $n \ge 2$, and let
$$ Q = x_0^2 + x_1 y_1 + \dots + x_n y_n $$
on $V = F^{2n + 1}$. Show that the polar space of $Q$ is isomorphic to the polar space of a nondegenerate alternating form on $F^{2n}$. That is, there is a bijection between the points that maps the lines onto the lines. Start with the bilinear form $B$ of $Q$ and the vector $e_0$ of the coordinate $x_0$.
:::
