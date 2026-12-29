---
title: Exercises
---

::: exercise exr:lpcx-triangle-faces {level=1}
Let $T$ be the triangle with the rows $-x_1 \le 0$, $-x_2 \le 0$ and $x_1 + x_2 \le 1$.

1. List the faces of $T$. For each nonempty face $F$, give a vector $c$ whose set of minimizers on $T$ is $F$, and give $I(F)$.
2. Check part (3) of @prop:lpcx-faces for each nonempty face.
3. Find all $c$ for which $0$ is the only minimizer of $c^{\mathsf T} x$ on $T$.
:::

::: exercise exr:lpcx-partition {level=1}
Maximize $x_1$ over the set of @ex:lpcx-volume-program, with the slacks $w$ and the prices $p$ of that example.

1. Find all optimal points $x$ and all optimal prices $p$.
2. Find the optimal partition $B$, $N$ of the five variables $x_1, x_2, w_1, w_2, w_3$.
3. Give a strictly complementary pair, and an optimal pair that is not strictly complementary.
:::

::: exercise exr:lpcx-size {level=1}
Take the system $x_1 - 2 x_2 \le 3$ and $\frac12 x_1 + x_2 \le 0$.

1. Compute $\operatorname{size}(A)$, $\operatorname{size}(b)$, $L$ and $L_0$.
2. Find the vertex of the system, and compare its numbers with the bound of @lem:lpcx-vertex-bits.
:::

::: exercise exr:lpcx-polygon {level=1}
Let $P$ be a polygon in $\mathbb{R}^2$ with $n \ge 3$ edges.

1. Show that $G(P)$ is a cycle with $n$ nodes, and that $\delta(P) = \lfloor n/2 \rfloor$.
2. For which $n$ does $\delta(P) = n - 2$ hold? Compare with @thm:lpcx-diameter.
:::

::: exercise exr:lpcx-product {level=1}
Let $P \subseteq \mathbb{R}^p$ and $Q \subseteq \mathbb{R}^q$ be polytopes.

1. Show that the faces of $P \times Q$ are the sets $F \times G$ for faces $F$ of $P$ and $G$ of $Q$, and that $\dim (F \times G) = \dim F + \dim G$ if both are nonempty.
2. Show that $(u, v)$ and $(u', v')$ are adjacent in $P \times Q$ exactly when $u = u'$ and $v, v'$ are adjacent, or $v = v'$ and $u, u'$ are adjacent.
3. Show that $\delta(P \times Q) = \delta(P) + \delta(Q)$. If $P$ and $Q$ have dimension $p$ and $q$ and $n_P$ and $n_Q$ facets, show that $P \times Q$ has $n_P + n_Q$ facets.
:::

::: exercise exr:lpcx-hoffman-box {level=2}
Let $l \le u$ in $\mathbb{R}^n$, and let $P = \{ x : l \le x \le u \}$ with the $2n$ rows $x_i \le u_i$ and $-x_i \le -l_i$.

1. Show that $H(A) = 1$.
2. Show that $d(x, P) = \lVert (A x - b)_+ \rVert$ for each $x$, so @thm:lpcx-hoffman holds with equality.
:::

::: exercise exr:lpcx-farkas-infeasible {level=2}
Let $A x \le b$ have no solution. Then $c^{\mathsf T} x \le \delta$ holds on its solutions for all $c$ and $\delta$.

1. Show that some $y \ge 0$ has $A^{\mathsf T} y = c$ and $b^{\mathsf T} y \le \delta$ exactly when $c = A^{\mathsf T} y$ for some $y \ge 0$. For which $c$ does the equivalence of @thm:lpcx-affine-farkas hold?
2. Give a system in $\mathbb{R}^2$ without a solution for which the equivalence holds for all $c$ and $\delta$.
:::

::: exercise exr:lpcx-strict-pair {level=2}
Take $\min \, -x_1 - x_2$ with $x_1 + x_2 + w = 1$ and $x_1, x_2, w \ge 0$.

1. Find the optimal vertices, the optimal $y$ of the dual and its slack $s$.
2. Show that no optimal vertex is part of a strictly complementary pair, but that the midpoint of the two optimal vertices is.
3. Take a program in standard form such that it and its dual are feasible. Show that an optimal $x$ is part of a strictly complementary pair if and only if $x_j > 0$ for each $j \in B$.
:::

::: exercise exr:lpcx-small-delta {level=2}
1. Give $\Delta(2, n)$ for $2 \le n \le 6$, with a polyhedron that attains it for $n = 5$.
2. Show that $\Delta(3, 4) = 1$ and $\Delta(3, 5) = 2$.
3. Show that $3 \le \Delta(3, 6) \le 5$.
:::

::: exercise exr:lpcx-half-ball {level=2}
Let $n \ge 2$, let $B$ be the unit ball of $\mathbb{R}^n$, and let $B^+ = \{ x \in B : x_1 \ge 0 \}$.

1. Compute $E(z', Q')$ of @lem:lpcx-half-ellipsoid for $E = B$ and $c = -e_1$. Give its center and its semi-axes.
2. Take the ellipsoids with the center $z e_1$, $0 \le z < \frac12$, and the axes $e_1, \dots, e_n$ whose boundary contains $e_1$ and the sphere $\{ x : x_1 = 0, \ \lVert x \rVert = 1 \}$. Show that the volume of such an ellipsoid is a constant times $(1 - z)^n (1 - 2z)^{-(n - 1)/2}$.
3. Show that this volume is smallest for $z = 1/(n + 1)$, and that this ellipsoid is the one of part (1).
:::

::: exercise exr:lpcx-random-walks {level=2 compute=true}
Use the package `examples/C17/polyhedra`. Make $20$ random polytopes in $\mathbb{R}^3$: take the box $\lvert x_j \rvert \le 20$ and $14$ more rows $a^{\mathsf T} x \le 10$ with random integer entries of $a$ in $[-5, 5]$.

1. For each polytope, compute the number of vertices with `Walk`, the number of facets with `Facets`, and the diameter with `Graph` and `Diameter`.
2. Compare each diameter with $n - 3$.
3. How does `Diameter` find the distances? Count its operations for a graph with $V$ nodes and $E$ edges.
:::

::: exercise exr:lpcx-transportation {level=2}
Let $1 \le k \le n - 1$. The transportation polytope $T$ is the set of $2 \times n$ matrices $x \ge 0$ with the column sums $x_{1 j} + x_{2 j} = 1$ and the row sums $\sum_j x_{1 j} = k$ and $\sum_j x_{2 j} = n - k$.

1. Show that $x \mapsto (x_{1 1}, \dots, x_{1 n})$ maps $T$ onto $S = \{ y \in [0, 1]^n : \sum_j y_j = k \}$ by an affine bijection.
2. Show that the vertices of $S$ are the vectors $y_U$ with $1$ on a set $U$ of $k$ coordinates and $0$ elsewhere.
3. Show that $y_U$ and $y_{U'}$ are adjacent exactly when $\lvert U \setminus U' \rvert = 1$.
4. Show that $\delta(y_U, y_{U'}) = \lvert U \setminus U' \rvert$ and $\delta(T) = \min(k, n - k)$.
:::

::: exercise exr:lpcx-hoffman-rate {level=2}
Let $P = \{ x : A x \le b \}$ be nonempty, with $\lVert a_i \rVert = 1$ for each row. From $x_k \notin P$, choose a row $i$ with the largest $r = a_i^{\mathsf T} x_k - b_i > 0$, and put $x_{k + 1} = x_k - r a_i$.

1. Show that $\lVert x_{k + 1} - p \rVert^2 \le \lVert x_k - p \rVert^2 - r^2$ for each $p \in P$.
2. Show that $d(x_{k + 1}, P)^2 \le (1 - 1/(m H(A)^2)) \, d(x_k, P)^2$, and that $H(A) \ge 1$.
:::

::: exercise exr:lpcx-kalai-kleitman {level=3}
Use @lem:lpcx-recursion and $\Delta(1, n) \le 1$ to show that $\Delta(d, n) \le n^{\log_2 d + 2}$ for $1 \le d \le n$.
:::

::: exercise exr:lpcx-three-spindle {level=3}
Let $P$ be a $3$-spindle with the apices $u$ and $v$.

1. Show that each vertex $x \notin \{ u, v \}$ is adjacent to $u$ or to $v$.
2. Show that the length of $P$ is at most $3$.
3. Where does the argument of part (1) fail for a $4$-spindle?
:::

::: exercise exr:lpcx-common-facet {level=3}
Let $P \subseteq \mathbb{R}^d$ be a polyhedron of dimension $d$ with a vertex and $n$ facets, where $n - d < d$.

1. Show that each two vertices of $P$ lie in a common facet.
2. Show that $\Delta(d, n) \le \Delta(n - d, 2n - 2d)$ for $d < n < 2d$.
3. Show by an example that part (1) fails for $n = 2d$.
:::

::: exercise exr:lpcx-decision {level=3}
Suppose a procedure decides in polynomial time whether a rational system has a solution. Let $P = \{ x : A x \le b \}$ be a nonempty polytope with rational data, and let $c \in \mathbb{Q}^n$. Put $K = L_0 + \operatorname{size}(c)$.

1. Show that the largest value $w^*$ of $c^{\mathsf T} x$ on $P$ satisfies $\lvert w^* \rvert < 2^K$, and that each value $c^{\mathsf T} v$ at a vertex $v$ is a fraction with a denominator in $[1, 2^K)$.
2. Use bisection on $t$, with tests of $A x \le b$, $c^{\mathsf T} x \ge t$, to find $t_1 \le w^*$ such that $c^{\mathsf T} v < t_1$ for each vertex $v$ with $c^{\mathsf T} v < w^*$.
3. Find an optimal vertex with $m$ more tests and Gaussian elimination. Show that the number of tests and their bit sizes are polynomial in $L + \operatorname{size}(c)$.
:::

::: exercise exr:lpcx-klee-walkup {level=4 source=stephenyusun2015}
Stephen and Yusun write the polyhedron of Klee and Walkup with the rows
$$ \begin{aligned} 6 x_1 + 3 x_2 - x_4 &\le 1 , & 3 x_1 + 6 x_2 - x_3 &\le 1 , \\ 35 x_1 + 45 x_2 - 6 x_3 - 3 x_4 &\le 8 , & 45 x_1 + 35 x_2 - 3 x_3 - 6 x_4 &\le 8 \end{aligned} $$
and $x \ge 0$ [@stephenyusun2015]. Show that it has dimension $4$, $8$ facets and a vertex, that it is unbounded, and that the vertices $0$ and $(1, 1, 8, 8)$ are at distance $5$. Why does this not contradict @thm:lpcx-diameter?
:::

::: exercise exr:lpcx-lean-duality {level=2 lean=true}
Mathlib writes `A *ᵥ x` for the product of a matrix and a vector, `Aᵀ` for the transpose and `v ⬝ᵥ w` for the dot product. Prove weak duality for $\min \{ c^{\mathsf T} x : A x = b, \ x \ge 0 \}$ and a dual point $y$ with $A^{\mathsf T} y \le c$. Then prove that equal values force $x_j = 0$ or $s_j = 0$ for each $j$, where $s = c - A^{\mathsf T} y$. This is the condition behind the optimal partition. First show $(c - A^{\mathsf T} y)^{\mathsf T} x = c^{\mathsf T} x - b^{\mathsf T} y$.

```lean
import Mathlib

open Matrix

variable {m n : Type*} [Fintype m] [Fintype n]

theorem lpcx_gap (A : Matrix m n ℝ) (b : m → ℝ) (c x : n → ℝ) (y : m → ℝ)
    (hx : A *ᵥ x = b) : (c - Aᵀ *ᵥ y) ⬝ᵥ x = c ⬝ᵥ x - b ⬝ᵥ y := by
  sorry

theorem lpcx_weak_duality (A : Matrix m n ℝ) (b : m → ℝ) (c x : n → ℝ) (y : m → ℝ)
    (hx : A *ᵥ x = b) (hx0 : 0 ≤ x) (hy : Aᵀ *ᵥ y ≤ c) : b ⬝ᵥ y ≤ c ⬝ᵥ x := by
  sorry

theorem lpcx_slackness (A : Matrix m n ℝ) (b : m → ℝ) (c x : n → ℝ) (y : m → ℝ)
    (hx : A *ᵥ x = b) (hx0 : 0 ≤ x) (hy : Aᵀ *ᵥ y ≤ c) (heq : c ⬝ᵥ x = b ⬝ᵥ y) (j : n) :
    x j = 0 ∨ (c - Aᵀ *ᵥ y) j = 0 := by
  sorry
```
:::

## Talk about it

- The Hirsch conjecture was open for more than $50$ years, and the first counterexample has dimension $43$. Does it change how people use the simplex method? Which question does the polynomial Hirsch conjecture keep open?
- The ellipsoid method is polynomial, and the simplex method with Dantzig's rule is not. Discuss what a bound in terms of $L$ measures, and what @thm:lpcx-smoothed adds to a worst case bound.
- `TestSantos` checks the $48$ facets and the length $6$ of a spindle. What must a reader trust to accept @cor:lpcx-hirsch-fails, and how could a reader check it without the program?
- Two preprints of November 2026 claim answers to old questions. How should a reader use a claim that no referee has checked?
