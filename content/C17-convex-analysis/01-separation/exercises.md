---
title: Exercises
---

::: exercise exr:csep-core-five {level=1}
Find the algebraic interior and the interior of each set.

1. The square $[0, 1]^2$ in $\mathbb{R}^2$.
2. The set $\mathbb{R}^2 \setminus \{ (s, t) : s > 0 , \ 0 < t < s^2 \}$, at the point $0$ only.
3. The set $\{ x \in \ell^2 : \lvert x_n \rvert \le 1/n \text{ for each } n \}$.
4. The set $C$ of $c_{00}$ after @thm:csep-core.
5. The segment from $0$ to $e_1$ in $\mathbb{R}^3$.
:::

::: exercise exr:csep-polar-triangle {level=1}
Find the polar of the triangle with the corners $(1, 0)$, $(0, 1)$ and $(-1, -1)$, and check that its polar is the triangle again.
:::

::: exercise exr:csep-recession-polyhedron {level=1}
Let $P = \{ x \in \mathbb{R}^n : M x \le q \}$ be a nonempty polyhedron (@def:cvxs-polyhedron). Show that $P_\infty = \{ d : M d \le 0 \}$. Find $P_\infty$ for $P = \{ (s, t) : s \ge 0 , \ t \ge 0 , \ s + t \ge 1 , \ t - s \le 2 \}$.
:::

::: exercise exr:csep-polar-of-cone {level=1}
Let $K$ be a cone in $X$ for a dual pair $(X, Y)$. Show that $K^\circ = K^-$. Find $K^-$ for the quadrant $\{ x \in \mathbb{R}^2 : x_1 \ge 0 , \ x_2 \ge 0 \}$ and for the half-plane $\{ x \in \mathbb{R}^2 : x_2 \ge 0 \}$.
:::

::: exercise exr:csep-support-ball-segment {level=1}
For a normed space $X$ and the dual pair $(X, X^*)$, find the support function of the ball $\overline{B}(c, r)$ and of the segment from $a$ to $b$.
:::

::: exercise exr:csep-discontinuous {level=2}
Let $X$ be an infinite-dimensional Banach space. Let $(u_n)$ be a linearly independent sequence of unit vectors, and extend it to a basis of the vector space $X$ with @thm:cho-zorn. Define a linear $\varphi$ with $\varphi(u_n) = n$, and $\varphi = 0$ on the other basis vectors. Show that $A = \{ x : \lvert \varphi(x) \rvert \le 1 \}$ is convex, that $0 \in \operatorname{core} A$, and that $A$ has no interior point.
:::

::: exercise exr:csep-cones-sum {level=2}
Let $L$ be the Lorentz cone of $\mathbb{R}^3$ and $R = \{ t (1, 0, -1) : t \ge 0 \}$. Show that $(0, 1, 0)$ lies in the closure of $L + R$ and not in $L + R$.
:::

::: exercise exr:csep-qri-l2 {level=2}
Let $A$ be the cone of the $u \in L^2[0, 1]$ with $u \ge 0$ a.e. Show that $\operatorname{int} A = \emptyset$ and that $\operatorname{qri} A$ is the set of the $u$ with $u > 0$ a.e.
:::

::: exercise exr:csep-last-entry-fill {level=2}
Let $A$ be the set of @ex:csep-last-entry. Show that $c_{00}$ is the disjoint union of $A$, $-A$ and $\{ 0 \}$. Deduce that $A$ is a maximal convex subset of $c_{00} \setminus \{ 0 \}$.
:::

::: exercise exr:csep-same-support {level=2}
Give two different subsets of $\mathbb{R}^2$ with the same support function, and two different convex subsets with the same support function. Explain why this does not contradict @prop:csep-support-function.
:::

::: exercise exr:csep-gap-compute {level=2 compute=true}
Use the function `Gap` of @sec:csep-opening.

1. Compute $\lVert x - c - y \rVert$ for $N = 1, \dots, 10$, and compare with @eq:csep-opening-gap.
2. For the same $x$ and $y$, find $\lVert x \rVert$ and $\lVert y \rVert$. Explain why the near pairs do not converge.
:::

::: exercise exr:csep-farkas-compact-base {level=2}
Let $X$ and $Z$ be normed spaces, let $S \subseteq X$ be nonempty, compact and convex, and let $K = \{ t s : t \ge 0 , \ s \in S \}$. Let $T : X \to Z$ be bounded and linear with $0 \notin T(S)$. Show that $T(K)$ is closed, and state the alternative of @thm:csep-farkas for $T x = b$, $x \in K$.
:::

::: exercise exr:csep-ks-fails {level=3}
Let $X = c_{00}$ with the norm of $\ell^2$, so that $X^* = \ell^2$, and let $z = (1, \frac12, \frac13, \dots)$. Show that $C = \{ f \in \ell^2 : \langle f, z \rangle = 0 \}$ has $C \cap r \overline{B}_{X^*}$ weak-star closed for each $r$, and that $C$ is not weak-star closed.

Hint: on bounded sets the weak-star topology agrees with the weak topology of $\ell^2$. For the second half use @thm:csep-dual-pair: the functional $f \mapsto \langle f, z \rangle$ is not given by an element of $c_{00}$.
:::

::: exercise exr:csep-extreme-rn {level=3}
Let $C \subseteq \mathbb{R}^n$ be nonempty, closed and convex, and let $C$ contain no line. Show that $C$ has an extreme point (@def:cvxs-extreme-point).

Hint: use induction on the dimension of $\operatorname{aff} C$ and a supporting hyperplane at a relative boundary point.
:::

::: exercise exr:csep-qri-uncountable {level=3}
Let $I$ be an uncountable set, and let $A$ be the cone of the $x \in \ell^2(I)$ with $x_i \ge 0$ for each $i$. Show that $\operatorname{qri} A = \emptyset$. Which hypothesis of @thm:csep-qri-nonempty fails?
:::

::: exercise exr:csep-weakly-compact {level=3}
Let $X$ and $Z$ be normed spaces and $T : X \to Z$ bounded and linear.

1. Let $A \subseteq X$ be convex and weakly compact. Show that $T(A)$ is closed.
2. Let $X = Z = \ell^2$ and $T x = (x_n / n)$. Show that $T(\ell^2)$ is not closed.
3. Let $A$ be convex and weakly compact, and $B$ closed and convex. Show that $A - B$ is closed.
:::

::: exercise exr:csep-support-hull {level=3}
Let $C$ be a nonempty bounded closed convex subset of a Banach space $X \ne \{ 0 \}$. Show that $C$ is the closed convex hull of its support points. Show by an example that boundedness is necessary.
:::

::: exercise exr:csep-lean {level=2 lean=true}
In Lean with Mathlib, let `E` be a real inner product space. Define the polar cone of a set `K` as the set of the `y` with `⟪x, y⟫ ≤ 0` for each `x ∈ K`. Prove part 1 of @prop:csep-cone-calculus for sets that contain `0`, with `Set.mem_add` and `inner_add_left`.
:::

## Talk about it

- In the opening example each finite piece of the two sets meets, and the whole sets do not. Compare this with the role of compactness in the proof of @thm:csep-separation.
- @thm:csep-core, @thm:csep-qri-nonempty, @thm:csep-bishop-phelps and @thm:csep-krein-smulian need completeness. Find the step in each proof that uses it.
- A certificate for Farkas's lemma is cheap to check. Discuss what a reader can conclude when neither certificate of @sec:csep-farkas can be found.
