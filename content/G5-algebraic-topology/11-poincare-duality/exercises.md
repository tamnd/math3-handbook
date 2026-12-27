---
title: Exercises
---

::: exercise exr:pdual-torus-form {level=1}
Let $\alpha$, $\beta$ be the basis of $H^1(T)$ of @prop:cup-surfaces, so that $Q_T$ has the matrix $\left( \begin{smallmatrix} 0 & 1 \\ -1 & 0 \end{smallmatrix} \right)$. Compute $Q_T(2 \alpha + \beta, \alpha + \beta)$ and $Q_T(\alpha + \beta, \alpha + \beta)$. Find the matrix of $Q_T$ in the basis $\alpha + \beta$, $\beta$, and check that its determinant is $1$.
:::

::: exercise exr:pdual-three-manifold {level=1}
Let $M$ be a closed connected orientable $3$-manifold. Suppose that $H_1(M) \cong \mathbb{Z}^2$. Find $H_k(M)$ and $H^k(M)$ for all $k$. Then do the same when $H_1(M) \cong \mathbb{Z}^2 \oplus \mathbb{Z}/3$.
:::

::: exercise exr:pdual-cpn-betti {level=1}
Write the Betti numbers of $\mathbb{C}P^2$ and of $\mathbb{C}P^3$ from @prop:cell-cpn, and check the symmetry of @cor:pdual-betti-symmetry. Compute $\chi(\mathbb{C}P^n)$ for all $n$.
:::

::: exercise exr:pdual-lean-det {level=1 lean=true}
Prove in Lean that the matrix of the intersection form of the torus has determinant $1$. Use `Matrix.det_fin_two_of`.

```lean
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Tactic

example : Matrix.det !![(0 : ℤ), 1; -1, 0] = 1 := by
  sorry
```
:::

::: lean exr:pdual-lean-det
:::

::: exercise exr:pdual-rp2 {level=2}
Use $H_\bullet(\mathbb{R}P^2) = \mathbb{Z}, \mathbb{Z}/2, 0$ and @prop:coh-rpn to show that $H^k(\mathbb{R}P^2) \not\cong H_{2-k}(\mathbb{R}P^2)$ for $k = 0$ and for $k = 2$. Then compute the groups with coefficients in $\mathbb{Z}/2$, and check @thm:pdual-closed in each degree.
:::

::: exercise exr:pdual-odd-euler {level=2}
Compute $\chi$ for $\mathbb{R}P^3$, for the lens space $L(m, r)$ and for the $3$-torus $T^3$, which has a CW structure with $1$, $3$, $3$ and $1$ cells. Then give a closed $4$-manifold with $\chi \ne 0$ and one with $\chi = 0$. Why does the proof of @prop:pdual-odd-euler fail for $n = 4$?
:::

::: exercise exr:pdual-cp2-ring {level=2}
Prove directly, for $n = 2$, the result of @prop:pdual-cpn: show that $x^2$ generates $H^4(\mathbb{C}P^2)$. Then let $f \colon \mathbb{C}P^2 \to \mathbb{C}P^2$ be a map with $f^* x = d x$. Show that $f^* (x^2) = d^2 x^2$ and that $f$ has degree $d^2$. Conclude that no map $\mathbb{C}P^2 \to \mathbb{C}P^2$ has degree $-1$.
:::

::: exercise exr:pdual-z2-class {level=2}
Take the triangulation of $\mathbb{R}P^2$ with $6$ vertices of Section 11.1. Show that the sum of its $10$ triangles is a cycle with coefficients in $\mathbb{Z}/2$, and that it is not a cycle with any choice of signs over $\mathbb{Z}$. Explain why this sum is the fundamental class of @thm:pdual-fundamental-class with $\mathbb{Z}/2$ coefficients. Do the same for the Klein bottle as a Delta complex with two triangles.
:::

::: exercise exr:pdual-noncompact {level=2}
Let $M$ be a connected $n$-manifold that is not compact. Show that $H_n(M; R) = 0$ for each ring $R$: with @thm:pdual-duality when $M$ is $R$-oriented, and in general with @lem:pdual-compact. Then use @thm:pdual-duality to find $H^k_c(M; \mathbb{Z})$ for $M = S^1 \times \mathbb{R}$ and $M = M_g \setminus \{ x \}$, and $H^k_c(M; \mathbb{Z}/2)$ for the open Möbius band.
:::

::: exercise exr:pdual-pairing-compute {level=2 compute=true}
Use the functions `DualComplex`, `FundamentalClass` and `Pairing` of `examples/G5/duality` for the torus with $7$ vertices, and for the surfaces of genus $2$ and $3$ built from it with `ConnectedSum`. For each, print the numbers of cells of the dual complex, and the matrix of the pairing on $H^1$ with its determinant. Check that each matrix is antisymmetric with determinant $\pm 1$, and that the matrix modulo $2$ of $\mathbb{R}P^2$ is $(1)$. Before the second sum, renumber the vertices so that the surface of genus $2$ has the triangle $\{ 0, 1, 3 \}$ again.
:::

::: exercise exr:pdual-top-homology-proof {level=3}
Section 11.3 proves @thm:pdual-top-homology from @lem:pdual-compact and treats part 3 in two lines. Prove part 3 in detail. Show first that $H_k(M \mid x; \mathbb{Z}/2) \cong \mathbb{Z}/2$ for $k = n$ and $0$ otherwise, and that each manifold has exactly one $\mathbb{Z}/2$-orientation. Then go through the proof of @lem:pdual-compact with $\mathbb{Z}/2$ in place of $\mathbb{Z}$, and say at which step the orientation is used.
:::

::: exercise exr:pdual-cap-cup-proof {level=3}
Prove @prop:pdual-cap-cup at the level of cochains. Show that $f_\# (f^\# \varphi \frown \sigma) = \varphi \frown f_\# \sigma$, that $\psi(\varphi \frown \sigma) = (\varphi \smile \psi)(\sigma)$, and that $(\varphi \smile \psi) \frown \sigma = \psi \frown (\varphi \frown \sigma)$, for each singular simplex $\sigma$ of the right dimension.
:::

::: exercise exr:pdual-duality-rn {level=3}
Prove @thm:pdual-duality directly for $M = \mathbb{R}^n$ and for each convex open set $U \subseteq \mathbb{R}^n$. Use the cofinal family of the closed balls or of the compact convex sets, @lem:pdual-convex and @eq:pdual-cap-top. Which unit of $R$ appears when the orientation of $U$ is reversed?
:::

::: exercise exr:pdual-cp2-sum {level=3}
For closed connected oriented $4$-manifolds $M$ and $N$, show that $H^2(M \# N) \cong H^2(M) \oplus H^2(N)$ and that $Q_{M \# N}$ is the orthogonal sum of $Q_M$ and $Q_N$. Use the map $M \# N \to M \vee N$ that collapses the sphere along which the two pieces are glued, and @prop:cup-wedge. Then use @thm:cup-kunneth to show that $Q_{S^2 \times S^2}$ has the matrix $\left( \begin{smallmatrix} 0 & 1 \\ 1 & 0 \end{smallmatrix} \right)$. Show that $\mathbb{C}P^2 \# \mathbb{C}P^2$ and $S^2 \times S^2$ do not have the same homotopy type. Do the same for $S^2 \times S^2$ and $\mathbb{C}P^2 \# \overline{\mathbb{C}P^2}$, where the bar reverses the orientation, which have the same signature.
:::

::: exercise exr:pdual-degree-one {level=3}
Let $f \colon M \to N$ be a map of closed connected oriented $n$-manifolds with $f_* [M] = [N]$. Show that $f_*(f^* a \frown [M]) = a \frown [N]$ for each $a \in H^k(N)$. Deduce that $f_* \colon H_k(M) \to H_k(N)$ is onto and $f^* \colon H^k(N) \to H^k(M)$ is injective for each $k$. Show that there is no map $S^2 \to T$ with $f_* [S^2] = [T]$.
:::

::: exercise exr:pdual-hc-mv {level=3}
Compute $H^k_c(S^1 \times \mathbb{R}; \mathbb{Z})$ from @def:pdual-compact-supports, using the cofinal family $S^1 \times [-r, r]$. Compare the result with @exr:pdual-noncompact. Then show that $H^k_c$ is not invariant under homotopy equivalence, and that a proper map, one with compact preimages of compact sets, induces maps on $H^k_c$.
:::

::: exercise exr:pdual-poincare1899b {level=4 source=poincare1899b}
In his first complement Poincaré answered Heegaard's objection to the duality of 1895 with the dual cells. Let $\mathcal{K}$ be a triangulated closed orientable $n$-manifold in which the dual cell of each $k$-simplex is a cell of dimension $n - k$. Show that the cellular chain complex of the dual cells is isomorphic to the simplicial cochain complex of $\mathcal{K}$, with the degree $k$ sent to $n - k$ and with suitable signs, as @prop:pdual-dual-surface shows for $n = 2$. Deduce $H_{n-k}(M) \cong H^k(M)$ and the symmetry of the Betti numbers and of the torsion. Which hypothesis fails for $\mathbb{R}P^2$, and what remains with $\mathbb{Z}/2$?
:::

::: exercise exr:pdual-lefschetz1926 {level=4 source=lefschetz1926}
Lefschetz defined the intersection number of two cycles of complementary dimensions in general position as a sum of signs over the points where they cross. On the torus $\mathbb{R}^2 / \mathbb{Z}^2$, let $c_1$ and $c_2$ be the images of the lines through $0$ in the directions $(p, q)$ and $(r, s)$, with $\gcd(p, q) = \gcd(r, s) = 1$ and $p s - q r \ne 0$. Show that they cross in exactly $|p s - q r|$ points, all with the same sign. Let $a_1$ and $a_2$ be the classes of $H^1(T)$ with $a_i \frown [T] = [c_i]$. Show that $Q_T(a_1, a_2) = \pm (p s - q r)$, so that the intersection number is the intersection form up to a sign fixed by the conventions.
:::
