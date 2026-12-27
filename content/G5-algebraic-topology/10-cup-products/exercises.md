---
title: Exercises
---

::: exercise exr:cup-torus-table {level=1}
Take the Delta complex of the torus of @prop:cup-torus.

1. Compute the nine cochains $x^* \smile y^*$ for $x, y \in \{ a, b, c \}$.
2. Recover the products of @eq:cup-torus from them by bilinearity.
3. Show that $c^* \smile c^*$ is $0$ although $c^*$ is not a cocycle.
:::

::: exercise exr:cup-s2xs2 {level=1}
Let $u$ generate $H^2(S^2)$, and let $x = u \times 1$ and $y = 1 \times u$ in $H^*(S^2 \times S^2)$.

1. Use @thm:cup-kunneth to find a basis of each group, and show $x^2 = y^2 = 0$ and $x y = y x = u \times u$.
2. Show that $(x + y)^2 = 2 \, u \times u$.
3. Show that $S^2 \times S^2$ and $S^2 \vee S^2 \vee S^4$ have the same groups but are not homotopy equivalent.
:::

::: exercise exr:cup-odd-square {level=1}
Let $p$ and $q$ be odd, and let $a \in H^p(X)$ and $b \in H^q(X)$.

1. Show that $(a + b)^2 = a^2 + b^2$ and $(a b)^2 = - a^2 b^2$.
2. Show that $2 a^k = 0$ for each $k \ge 2$, using $2 a^2 = 0$ from Section 10.2.
3. Show that $\alpha \smile \alpha = 0$ for each $\alpha \in H^1(T^n)$, using that $H^2(T^n)$ is free or using @prop:cup-tn.
:::

::: exercise exr:cup-h0 {level=1}
Let $X$ be path-connected.

1. Show that $H^0(X; R) \cong R$, spanned by the class $1$ of the constant cochain.
2. Show that $r \smile a = r a$ for $r \in R = H^0(X; R)$ and each class $a$.
3. Let $X$ have two path components $X_1$ and $X_2$, and let $e_i \in H^0(X)$ be $1$ on $X_i$ and $0$ on the other component. Show that $e_1 + e_2 = 1$, $e_i^2 = e_i$ and $e_1 e_2 = 0$.
:::

::: exercise exr:cup-klein {level=2}
Use @ex:cup-klein.

1. Find all $x \in H^1(K; \mathbb{Z}/2)$ with $x \smile x \ne 0$.
2. Show that $H^*(K; \mathbb{Z}/2)$ and $H^*(T^2; \mathbb{Z}/2)$ are not isomorphic as rings, although they have the same groups.
3. Show that $x \mapsto x \smile x$ is a homomorphism $H^1(K; \mathbb{Z}/2) \to H^2(K; \mathbb{Z}/2)$, and find its kernel.
:::

::: exercise exr:cup-genus {level=2}
Use @prop:cup-surfaces.

1. Show that for each $x \ne 0$ in $H^1(M_g)$ there is $y \in H^1(M_g)$ with $x \smile y \ne 0$.
2. Let $g \ge 1$. Show that $M_g$ is not homotopy equivalent to a wedge $X \vee Y$ of two CW complexes with $\tilde{H}^*(X) \ne 0$ and $\tilde{H}^*(Y) \ne 0$.
3. Find the rank of $x \mapsto (y \mapsto x \smile y)$ from $H^1(M_g)$ to $\operatorname{Hom}(H^1(M_g), H^2(M_g))$.
:::

::: exercise exr:cup-cpn-maps {level=2}
1. Show that $\mathbb{C}P^3$ and $S^2 \times S^4$ have the same groups but different rings.
2. Show that each map $S^4 \to \mathbb{C}P^2$ induces $0$ on $H^4$.
3. Let $q \colon \mathbb{C}P^2 \to \mathbb{C}P^2 / \mathbb{C}P^1 \cong S^4$ be the quotient map. Show that there is no map $s \colon S^4 \to \mathbb{C}P^2$ with $q s \simeq 1$.
:::

::: exercise exr:cup-s1xs2 {level=2}
1. Use @thm:cup-kunneth to find the ring $H^*(S^1 \times S^2)$.
2. Show that $S^1 \times S^2$ and $S^1 \vee S^2 \vee S^3$ have the same groups.
3. Show that their rings differ, and that their fundamental groups do not tell them apart.
:::

::: exercise exr:cup-torus-degree {level=2}
Let $f \colon T^2 \to T^2$ be a map, and let $f^* \alpha = k \alpha + l \beta$ and $f^* \beta = m \alpha + n \beta$ in the basis of @prop:cup-torus.

1. Show that $f^* \gamma = (k n - l m) \gamma$.
2. Deduce that a map of the torus that is the identity on $H^1$ is the identity on $H^2$.
3. Find a map with $f^* \gamma = 5 \gamma$.
:::

::: exercise exr:cup-compute {level=2 compute=true}
Use the functions `FromFacets`, `Cup`, `Coboundary` and `Table` of `examples/G5/cup/cup.go`.

1. Check @eq:cup-leibniz and associativity on random cochains of the torus with $7$ vertices.
2. Compute the matrix of @alg:cup-table for the torus and $M_2$ modulo $2$ and $3$, and for $\mathbb{R}P^2$ with $6$ vertices and the Klein bottle modulo $2$. Compare with Section 10.3, and explain why `Table` fails for the last two modulo $3$.
3. Use `Polygon` to compute the matrix modulo $2$ for the surface $N_3$ of the word $a a b b c c$. Explain the result with a quotient map $N_3 \to \mathbb{R}P^2 \vee \mathbb{R}P^2 \vee \mathbb{R}P^2$, as in the proof of @prop:cup-surfaces.
:::

::: exercise exr:cup-lean-square {level=2 lean=true}
In the exterior algebra over $\mathbb{Z}$, the square of a class of degree $1$ is $0$. Prove this with `ExteriorAlgebra.ι_sq_zero`, and then prove that two classes of degree $1$ anticommute, as in @prop:cup-tn.

```lean
import Mathlib.LinearAlgebra.ExteriorAlgebra.Basic

example {M : Type*} [AddCommGroup M] [Module ℤ M] (x : M) :
    ExteriorAlgebra.ι ℤ x * ExteriorAlgebra.ι ℤ x = 0 := by
  sorry

example {M : Type*} [AddCommGroup M] [Module ℤ M] (x y : M) :
    ExteriorAlgebra.ι ℤ x * ExteriorAlgebra.ι ℤ y =
      -(ExteriorAlgebra.ι ℤ y * ExteriorAlgebra.ι ℤ x) := by
  sorry
```
:::

::: lean exr:cup-lean-square
:::

::: exercise exr:cup-commutative-proof {level=3}
This exercise completes @thm:cup-commutative.

1. Check that $\varepsilon_n = (-1)^n \varepsilon_{n-1}$, and finish Step 1 of the proof.
2. Check $(p+q)(p+q+1)/2 = p(p+1)/2 + q(q+1)/2 + p q$, and the faces of the reversed simplex used in Step 3.
3. Show that the maps $D$ of Step 2 send $C_\bullet(A)$ into $C_\bullet(A)$, and deduce the theorem for $H^*(X, A; R)$.
:::

::: exercise exr:cup-rpn-proof {level=3}
This exercise completes @thm:cup-projective by proving part 1.

1. Show that the restriction $H^k(\mathbb{R}P^n; \mathbb{Z}/2) \to H^k(\mathbb{R}P^{n-1}; \mathbb{Z}/2)$ is an isomorphism for $k \le n - 1$.
2. For $1 \le i \le n - 1$, define $P \cong \mathbb{R}P^i$, $Q \cong \mathbb{R}P^{n-i}$, $A$, $B$ and $U \cong \mathbb{R}^n$ as in Section 10.5, and write the diagram @eq:cup-projective-diagram.
3. Show that the vertical maps are isomorphisms, using @lem:cup-local with $\mathbb{Z}/2$ coefficients, and finish the proof.
:::

::: exercise exr:cup-borsuk-ulam-proof {level=3}
This exercise completes @thm:cup-borsuk-ulam with its other forms.

1. Show that part 2 implies part 1, so the two parts are equivalent.
2. Show that if $S^n$ is the union of closed sets $F_1, \ldots, F_{n+1}$, then some $F_i$ contains a pair $x$, $-x$. Use $f(x) = (d(x, F_1), \ldots, d(x, F_n))$.
3. Show that each odd map $g \colon S^n \to \mathbb{R}^n$ has a zero.
:::

::: exercise exr:cup-ham-sandwich {level=3}
This exercise completes @cor:cup-ham-sandwich.

1. Show that $|f_i(u) - f_i(v)| \le \operatorname{vol}(A_i \cap (S_u \triangle S_v))$, where $\triangle$ is the symmetric difference.
2. Let $A_i$ lie in the ball of radius $r$. Show that $\operatorname{vol}(A_i \cap (S_u \triangle S_v)) \to 0$ as $v \to u$, both for $u' \ne 0$ and for $u = (\pm 1, 0)$, and deduce that $f$ is continuous.
3. Two finite sets of points in the plane are given. Show that one line splits each set into two halves, where the points on the line may be counted on either side.
:::

::: exercise exr:cup-tn-cover {level=3}
An open set $U \subseteq X$ is contractible in $X$ if the inclusion $U \to X$ is homotopic to a constant map.

1. Show that $\alpha_1 \alpha_2 \cdots \alpha_n \ne 0$ in $H^n(T^n)$, and that each product of $n + 1$ classes of positive degree in $H^*(T^n)$ is $0$.
2. Let $U \subseteq X$ be open and contractible in $X$, and let $a \in H^k(X; R)$ with $k \ge 1$. Show that $a$ is the image of a class of $H^k(X, U; R)$.
3. Let $X = U_1 \cup \cdots \cup U_m$ with each $U_i$ open and contractible in $X$. Show that each product of $m$ classes of positive degree is $0$. Deduce that $T^n$ is not a union of $n$ such sets.
:::

::: exercise exr:cup-whitney1938b {level=4 source=whitney1938b}
Whitney defined products of cochains on a simplicial complex whose vertices are ordered, by the front faces and the back faces.

1. Give two orders of the vertices of the boundary of a tetrahedron, and two $1$-cochains whose products differ for the two orders.
2. Show with part 3 of @thm:cup-properties that the two products agree in cohomology.
3. Whitney also defined a product of a cochain and a chain. Define $\varphi \frown \sigma = \varphi(\sigma | [v_0, \ldots, v_p]) \, \sigma | [v_p, \ldots, v_n]$, and show that $\psi(\varphi \frown \sigma) = (\varphi \smile \psi)(\sigma)$.
:::

::: exercise exr:cup-hopf1931 {level=4 source=hopf1931}
Hopf defined his invariant by linking numbers of the preimages of two points.

1. Show that $h^{-1}([1 : 0])$ and $h^{-1}([0 : 1])$ are the circles $C_1 = \{ (\lambda, 0) \}$ and $C_2 = \{ (0, \lambda) \}$ in $S^3$.
2. The stereographic projection from $(0, -1) \in \mathbb{C}^2$ sends $C_2$ minus that point to a line, and $C_1$ to a circle. Show that the line meets a disc bounded by the circle in one point.
3. Show that $S^3 \setminus C_1$ deformation retracts onto $C_2$, and deduce that $C_2$ cannot be shrunk to a point in the complement of $C_1$.
:::
