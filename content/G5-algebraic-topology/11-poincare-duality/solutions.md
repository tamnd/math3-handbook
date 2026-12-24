---
title: Solutions
---

## Check yourself

::: answer chk:pdual-examples
1. The dual cells are $4$ vertices at the centres of the triangles, $6$ edges, one across each edge, and $4$ cells of dimension $2$. Each vertex lies on $3$ edges, so its dual cell is a triangle. They form the surface of a tetrahedron again: the tetrahedron is its own dual.
2. Its dual cell is a pentagon, and $5$ triangles meet the vertex, one at each corner of the pentagon.
3. With coefficients in $\mathbb{Z}/2$ the signs do not matter. The coboundary of $s^*$ is the sum of the simplices that contain $s$ as a face. The boundary of the dual cell of $s$ is the sum of the dual cells of the same simplices.
:::

::: answer chk:pdual-orientation
1. Let $a < x < b$. The boundary map sends $H_1(\mathbb{R} \mid x)$ onto the kernel of the augmentation of $H_0(\mathbb{R} \setminus x) \cong \mathbb{Z}^2$, which $[b] - [a]$ generates. The two local orientations are $\pm ([b] - [a])$: "to the right" and "to the left".
2. A connected manifold whose fundamental group has odd order has no subgroup of index $2$, so part 4 of @prop:pdual-orientation-cover applies.
3. Each circle has two orientations, and they can be chosen independently. So $M$ has $4$ orientations, and $\hat{M}$ has $4$ components, two over each circle.
:::

::: answer chk:pdual-fundamental-class
1. An orientation of $M$ restricts to an open subset $U$, since the balls in $U$ are balls in $M$ and excision identifies the local groups. If a closed connected manifold were orientable, part 1 of @thm:pdual-top-homology would give $H_n(M) \cong \mathbb{Z}$.
2. $[S^2] = \pm ([1, 2, 3] - [0, 2, 3] + [0, 1, 3] - [0, 1, 2])$, the boundary of the solid simplex $[0, 1, 2, 3]$.
3. Yes. By @prop:cell-rpn, $H_3(\mathbb{R}P^3) \cong \mathbb{Z}$, since $3$ is odd. By part 2 of @thm:pdual-top-homology a closed connected nonorientable $3$-manifold has $H_3 = 0$.
:::

::: answer chk:pdual-cap
1. $\varphi \frown \sigma = \varphi([v_0, v_1, v_2]) \, [v_2, v_3]$.
2. Here $p = 0$ and $\varphi \frown \sigma = \varphi(v_0) [v_0, v_1]$, so $\partial (\varphi \frown \sigma) = \varphi(v_0) (v_1 - v_0)$. On the other side, $\varphi \frown \partial \sigma = \varphi(v_1) v_1 - \varphi(v_0) v_0$ and $\delta \varphi \frown \sigma = (\varphi(v_1) - \varphi(v_0)) v_1$. Their difference is $\varphi(v_0) (v_1 - v_0)$.
3. By part 3, $(\alpha \smile \beta) \frown [T] = \beta \frown (\alpha \frown [T]) = \beta \frown [b]$. This is a class in $H_0(T)$, and its augmentation is $\beta(b) = 1$ by @eq:pdual-cap-top, so it is $[\mathrm{pt}]$. By @eq:cup-torus, $\alpha \smile \beta = \gamma$, and $\gamma \frown [T] = [\mathrm{pt}]$ by the computation of Section 11.4.
:::

::: answer chk:pdual-duality
1. By @eq:pdual-hc-rn, $H^1_c(\mathbb{R}) \cong \mathbb{Z}$ and the other groups are $0$. Duality says $H^0_c(\mathbb{R}) \cong H_1(\mathbb{R}) = 0$ and $H^1_c(\mathbb{R}) \cong H_0(\mathbb{R}) \cong \mathbb{Z}$.
2. $H^2(M) \cong H_1(M) \cong \mathbb{Z}$ by @thm:pdual-closed. Also $H_2(M) \cong H^1(M) \cong \operatorname{Hom}(H_1(M), \mathbb{Z}) \cong \mathbb{Z}$ by @eq:coh-uct-z, since $H_0(M)$ is free.
3. $\mathbb{R}^n$ is not compact, so $H^n_c$ is a limit over the compact sets and not $H^n$ of the whole space. In fact $H^n(\mathbb{R}^n) = 0$, since $\mathbb{R}^n$ is contractible, while $H^n_c(\mathbb{R}^n) \cong \mathbb{Z}$.
:::

::: answer chk:pdual-consequences
1. $b_0 = b_4 = 1$, $b_1 = b_3 = 1$ and $b_2 = 3$, so $\chi(M) = 1 - 1 + 3 - 1 + 1 = 3$.
2. The matrix has the blocks $\left( \begin{smallmatrix} 0 & 1 \\ -1 & 0 \end{smallmatrix} \right)$ twice on the diagonal and zeros elsewhere. Its determinant is $1 \cdot 1 = 1$.
3. The pairing $H^2(\mathbb{C}P^2) \times H^2(\mathbb{C}P^2) \to \mathbb{Z}$. Its matrix is $(\langle x \smile x, [\mathbb{C}P^2] \rangle)$, and it has determinant $\pm 1$.
:::

## Exercises

::: solution exr:pdual-torus-form
$Q_T(2 \alpha + \beta, \alpha + \beta) = 2 Q_T(\alpha, \beta) + Q_T(\beta, \alpha) = 2 - 1 = 1$, since $Q_T(\alpha, \alpha) = Q_T(\beta, \beta) = 0$. $Q_T(\alpha + \beta, \alpha + \beta) = 0$, since the form is alternating. In the basis $u = \alpha + \beta$, $v = \beta$, $Q_T(u, v) = Q_T(\alpha, \beta) = 1$ and $Q_T(v, u) = -1$. So the matrix is again $\left( \begin{smallmatrix} 0 & 1 \\ -1 & 0 \end{smallmatrix} \right)$, with determinant $1$.
:::

::: solution exr:pdual-three-manifold
$H_0 = \mathbb{Z}$, $H_3 = \mathbb{Z}$, $H_1 = \mathbb{Z}^2$ and $H_2 \cong H^1 \cong \operatorname{Hom}(H_1, \mathbb{Z}) \cong \mathbb{Z}^2$. By @eq:coh-uct-z, $H^0 = \mathbb{Z}$, $H^1 = \mathbb{Z}^2$, $H^2 = \mathbb{Z}^2$ and $H^3 = \mathbb{Z}$.

With $H_1 = \mathbb{Z}^2 \oplus \mathbb{Z}/3$, still $H_2 \cong H^1 \cong \mathbb{Z}^2$, free. Then $H^2 \cong \mathbb{Z}^2 \oplus \mathbb{Z}/3$, where the torsion moves up from $H_1$, and $H^3 \cong \mathbb{Z}$. This agrees with $H^2 \cong H_1$ from @thm:pdual-closed.
:::

::: solution exr:pdual-cpn-betti
$\mathbb{C}P^2$ has $1, 0, 1, 0, 1$ and $\mathbb{C}P^3$ has $1, 0, 1, 0, 1, 0, 1$. Both read the same from both ends. $\mathbb{C}P^n$ has $n + 1$ cells, all of even dimension, so $\chi(\mathbb{C}P^n) = n + 1$.
:::

::: solution exr:pdual-lean-det
The formula $\det \left( \begin{smallmatrix} a & b \\ c & d \end{smallmatrix} \right) = a d - b c$ gives $0 \cdot 0 - 1 \cdot (-1) = 1$.

```lean
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Tactic

example : Matrix.det !![(0 : ℤ), 1; -1, 0] = 1 := by
  rw [Matrix.det_fin_two_of]
  norm_num
```
:::

::: solution exr:pdual-rp2
By @prop:coh-rpn, $H^\bullet(\mathbb{R}P^2) = \mathbb{Z}, 0, \mathbb{Z}/2$. So $H^0 = \mathbb{Z}$ but $H_2 = 0$, and $H^2 = \mathbb{Z}/2$ but $H_0 = \mathbb{Z}$. With $\mathbb{Z}/2$ coefficients, @thm:coh-uct-homology gives $H_k(\mathbb{R}P^2; \mathbb{Z}/2) \cong \mathbb{Z}/2$ for $k = 0, 1, 2$: in degree $2$ from $\operatorname{Tor}(\mathbb{Z}/2, \mathbb{Z}/2)$, in degree $1$ from $\mathbb{Z}/2 \otimes \mathbb{Z}/2$. @prop:coh-rpn gives $\mathbb{Z}/2$ in each degree for the cohomology. So the groups of @thm:pdual-closed agree in each degree, and the map is $a \mapsto a \frown [\mathbb{R}P^2]$ with the $\mathbb{Z}/2$ fundamental class.
:::

::: solution exr:pdual-odd-euler
$\chi(\mathbb{R}P^3) = 1 - 0 + 0 - 1 = 0$, $\chi(L(m, r)) = 1 - 0 + 0 - 1 = 0$, and $\chi(T^3) = 1 - 3 + 3 - 1 = 0$. In dimension $4$, $\chi(\mathbb{C}P^2) = 3$ and $\chi(S^4) = 2$, while $S^1 \times S^3$ has cells in the dimensions $0, 1, 3, 4$ and $\chi = 1 - 1 - 1 + 1 = 0$. For $n = 4$, $(-1)^{4-k} = (-1)^k$, so the terms of $k$ and $4 - k$ are equal and add instead of cancelling.
:::

::: solution exr:pdual-cp2-ring
$\mathbb{C}P^2$ is a closed oriented $4$-manifold with $H^2 = \mathbb{Z} x$ and $H^4 \cong \mathbb{Z}$, as in the proof of @prop:pdual-cpn. The pairing $H^2 \times H^2 \to \mathbb{Z}$ has the $1 \times 1$ matrix $(\langle x \smile x, [\mathbb{C}P^2] \rangle)$, of determinant $\pm 1$ by @thm:pdual-pairing. So $x^2$ evaluates to $\pm 1$ on the generator $[\mathbb{C}P^2]$ of $H_4$, and $x^2$ generates $H^4$.

Since $f^*$ preserves cup products, $f^*(x^2) = (d x)^2 = d^2 x^2$. Let $f_* [\mathbb{C}P^2] = e [\mathbb{C}P^2]$. By naturality,
$$ e \langle x^2, [\mathbb{C}P^2] \rangle = \langle x^2, f_* [\mathbb{C}P^2] \rangle = \langle f^* x^2, [\mathbb{C}P^2] \rangle = d^2 \langle x^2, [\mathbb{C}P^2] \rangle , $$
and $\langle x^2, [\mathbb{C}P^2] \rangle = \pm 1$, so $e = d^2 \ge 0$.
:::

::: solution exr:pdual-z2-class
Each edge of a triangulated surface lies on exactly two triangles. So the boundary of the sum of all $10$ triangles is twice the sum of the edges, which is $0$ modulo $2$. There are no simplices of dimension $3$, so the integer $2$-cycles are $H_2(\mathbb{R}P^2) = 0$ by @thm:shom-simplicial-singular. A sum of the triangles with signs $\pm 1$ is not $0$, so it is not a cycle. The sum is a nonzero element of $H_2(\mathbb{R}P^2; \mathbb{Z}/2) \cong \mathbb{Z}/2$, and by part 2 of @thm:pdual-fundamental-class this is $[\mathbb{R}P^2]$.

For the Klein bottle, @eq:coh-klein-boundary gives $\partial (\sigma + \tau) = 2 b \equiv 0$ modulo $2$. Over $\mathbb{Z}$, $\partial (x \sigma + y \tau) = (y - x) a + (x + y) b + (x - y) c$ is $0$ only for $x = y = 0$.
:::

::: solution exr:pdual-noncompact
If $M$ is $R$-oriented, $H_n(M; R) \cong H^0_c(M; R)$. For compact $K \subseteq M$, a class of $H^0(M \mid K; R)$ is a locally constant function on $M$, so a constant, that vanishes on $M \setminus K \ne \emptyset$. So $H^0(M \mid K; R) = 0$ and $H_n(M; R) = 0$.

In general, let $z$ be a cycle that represents $\alpha \in H_n(M; R)$. Its image is compact, so it lies in an open set $U$ with compact closure. Let $V = M \setminus \bar{U}$. For $x \in V$ the chain $z$ lies in $M \setminus x$, so $\alpha_x = 0$. The points where the consistent family $x \mapsto \alpha_x$ vanishes form an open and closed set, so it vanishes on all of $M$, which is connected. By part 2 of @lem:pdual-compact, the image of $\alpha$ in $H_n(M \mid \bar{U}; R) = H_n(M, V; R)$ is $0$. In the sequence of the triple $(M, U \cup V, V)$,
$$ H_{n+1}(M, U \cup V; R) \to H_n(U \cup V, V; R) \to H_n(M, V; R) , $$
the first group is $H_{n+1}(M \mid \bar{U} \setminus U; R) = 0$ by part 1 of @lem:pdual-compact. So $z$ is $0$ in $H_n(U \cup V, V; R) \cong H_n(U; R)$, and $z$ bounds in $U$, so in $M$.

By duality, $H^k_c(S^1 \times \mathbb{R}) \cong H_{2-k}(S^1)$, which is $0$, $\mathbb{Z}$, $\mathbb{Z}$ for $k = 0, 1, 2$. $M_g \setminus \{ x \}$ deformation retracts onto a wedge of $2 g$ circles, so $H^k_c$ is $0$, $\mathbb{Z}^{2g}$, $\mathbb{Z}$. The open Möbius band has the homotopy type of a circle, and with $\mathbb{Z}/2$, $H^k_c$ is $0$, $\mathbb{Z}/2$, $\mathbb{Z}/2$.
:::

::: solution exr:pdual-pairing-compute
The program of `examples/G5/duality` gives the dual cells $14, 21, 7$ for the torus, $26, 39, 11$ for genus $2$ and $38, 57, 15$ for genus $3$, the numbers of triangles, edges and vertices. The pairing matrices have the sizes $2$, $4$ and $6$, are antisymmetric, and have determinant $1$. For the torus the matrix is $\left( \begin{smallmatrix} 0 & -1 \\ 1 & 0 \end{smallmatrix} \right)$. For $\mathbb{R}P^2$ the integer pairing fails, since the triangles cannot be oriented, and the pairing modulo $2$ is $(1)$. The tests `TestDualTorus`, `TestDualGenusTwoAndRP2` and `TestPairing` check these values.
:::

::: solution exr:pdual-top-homology-proof
By @thm:coh-uct-homology, $H_k(M \mid x; \mathbb{Z}/2) \cong H_k(M \mid x) \otimes \mathbb{Z}/2 \oplus \operatorname{Tor}(H_{k-1}(M \mid x), \mathbb{Z}/2)$. The integer groups are $\mathbb{Z}$ in degree $n$ and $0$ otherwise, so this is $\mathbb{Z}/2$ in degree $n$ and $0$ otherwise. The group $\mathbb{Z}/2$ has one generator, so there is exactly one choice of $\mu_x$ at each point. For a ball $B$ the nonzero class of $H_n(M \mid B; \mathbb{Z}/2) \cong \mathbb{Z}/2$ restricts to the nonzero class at each point of $B$ by @lem:pdual-convex. So these choices are locally consistent, and they form the only $\mathbb{Z}/2$-orientation.

Now take $A = M$ in @lem:pdual-compact with $R = \mathbb{Z}/2$. Part 1 gives $H_k(M; \mathbb{Z}/2) = 0$ for $k > n$. Part 3, applied to the orientation, gives a class with nonzero value at each point, so $H_n(M; \mathbb{Z}/2) \ne 0$. By part 2, a class is determined by its consistent family. For connected $M$ two consistent families agree on an open and closed set, so a family is determined by its value at one point. That value lies in $\mathbb{Z}/2$, so $H_n(M; \mathbb{Z}/2) \cong \mathbb{Z}/2$. Over $\mathbb{Z}$ the orientation enters in part 3: a family whose values are generators exists only if $M$ is orientable. With $\mathbb{Z}/2$ this step is free.
:::

::: solution exr:pdual-cap-cup-proof
Let $\varphi$ have degree $p$, and write $\sigma \vert [v_i, \ldots, v_j]$ for a face of $\sigma \colon \Delta^n \to X$. Then
$$ f_\# (f^\# \varphi \frown \sigma) = \varphi(f \sigma \vert [v_0, \ldots, v_p]) \, f \sigma \vert [v_p, \ldots, v_n] = \varphi \frown f_\# \sigma . $$
If $\psi$ has degree $n - p$, then $\psi(\varphi \frown \sigma) = \varphi(\sigma \vert [v_0, \ldots, v_p]) \, \psi(\sigma \vert [v_p, \ldots, v_n])$, which is $(\varphi \smile \psi)(\sigma)$ by @eq:cup-cup. If $\psi$ has degree $q$ with $p + q \le n$, put $\tau = \sigma \vert [v_p, \ldots, v_n]$. Then
$$ \psi \frown (\varphi \frown \sigma) = \varphi(\sigma \vert [v_0, \ldots, v_p]) \, \psi(\sigma \vert [v_p, \ldots, v_{p+q}]) \, \sigma \vert [v_{p+q}, \ldots, v_n] , $$
since the first $q + 1$ vertices of $\tau$ are $v_p, \ldots, v_{p+q}$. This is $(\varphi \smile \psi) \frown \sigma$. All three identities are linear in $\sigma$, so they hold for chains. By @prop:pdual-cap-boundary the cap product of a cocycle and a cycle is a cycle, and it changes by a boundary when either changes by a coboundary or a boundary. So the identities pass to classes.
:::

::: solution exr:pdual-duality-rn
The convex hull of a compact set $K \subseteq U$ is compact and lies in $U$, so the compact convex sets $C \subseteq U$ are cofinal. By excision and @lem:pdual-convex, $H_\bullet(U \mid C)$ is $\mathbb{Z} g_C$ in degree $n$ and $0$ elsewhere, and the restrictions between two such sets are isomorphisms, since both restrict isomorphically to a common point. By @thm:coh-uct, $H^n(U \mid C; R) \cong \operatorname{Hom}(\mathbb{Z} g_C, R) \cong R$ and the other groups are $0$. So $H^n_c(U; R) \cong R$ and $H^k_c(U; R) = 0$ for $k \ne n$. Since $U$ is contractible, $H_0(U; R) \cong R$ by the augmentation and $H_j(U; R) = 0$ for $j > 0$.

So in the degrees $k \ne n$ both groups are $0$, and in degree $n$ it suffices to find the image of a generator. Let $\varphi(g_C) = 1$, and let $\mu_C = u g_C$ with a unit $u$ of $R$. By @eq:pdual-cap-top, $\varepsilon(\varphi \frown \mu_C) = \varphi(\mu_C) = u$. So $D_U$ maps the generator to $u$ times the generator, and it is an isomorphism. The reversed orientation replaces $u$ by $-u$.
:::

::: solution exr:pdual-cp2-sum
Let $M' = M \setminus B$ and $N' = N \setminus B'$, for small open balls, so that $M \# N = M' \cup N'$ with $M' \cap N'$ a collar $S^3 \times (-1, 1)$ of the gluing sphere $S$. Mayer-Vietoris, with $H^1(S^3) = H^2(S^3) = 0$, gives $H^2(M \# N) \cong H^2(M') \oplus H^2(N')$. The same argument for $M = M' \cup \bar{B}$ gives $H^2(M) \cong H^2(M')$, and likewise for $N$. The collapse $c \colon M \# N \to M \vee N$ of $S$ to a point induces these isomorphisms. It preserves cup products, and by @prop:cup-wedge the products of classes from $M$ and from $N$ vanish. The composite of $c$ with the collapse $M \vee N \to M$ is a homeomorphism near each interior point of $M'$, so it maps $[M \# N]$ to $[M]$ by @thm:pdual-top-homology. Hence $Q_{M \# N} = Q_M \oplus Q_N$.

By @thm:cup-kunneth, $H^2(S^2 \times S^2)$ has the basis $a = \mathrm{pr}_1^* u$, $b = \mathrm{pr}_2^* u$, with $a^2 = b^2 = 0$ and $a b$ a generator of $H^4$. So the matrix is $\left( \begin{smallmatrix} 0 & 1 \\ 1 & 0 \end{smallmatrix} \right)$, of signature $0$. The form of $\mathbb{C}P^2 \# \mathbb{C}P^2$ is $\left( \begin{smallmatrix} 1 & 0 \\ 0 & 1 \end{smallmatrix} \right)$, of signature $2$. A homotopy equivalence $h$ maps $[X]$ to $\pm [Y]$ and gives $Q_Y(a, b) = \pm Q_X(h^* a, h^* b)$ by @prop:pdual-cap-cup. So it preserves the absolute value of the signature, and the two spaces differ.

$\mathbb{C}P^2 \# \overline{\mathbb{C}P^2}$ has the form $\left( \begin{smallmatrix} 1 & 0 \\ 0 & -1 \end{smallmatrix} \right)$, of signature $0$. It has a vector with $Q(v, v) = 1$, which is odd. On $S^2 \times S^2$, $Q(x a + y b, x a + y b) = 2 x y$ is always even. A change of sign does not change parity, so these two spaces differ as well.
:::

::: solution exr:pdual-degree-one
By naturality (@prop:pdual-cap-cup), $f_*(f^* a \frown [M]) = a \frown f_* [M] = a \frown [N]$. Each $y \in H_k(N)$ is $a \frown [N]$ for some $a \in H^{n-k}(N)$ by @thm:pdual-closed, so $y = f_*(f^* a \frown [M])$ and $f_*$ is onto. If $f^* a = 0$, then $a \frown [N] = 0$, so $a = 0$, and $f^*$ is injective. A map $S^2 \to T$ with $f_* [S^2] = [T]$ would give an onto map $H_1(S^2) = 0 \to H_1(T) \cong \mathbb{Z}^2$, which is impossible.
:::

::: solution exr:pdual-hc-mv
Let $M = S^1 \times \mathbb{R}$ and $C_r = S^1 \times [-r, r]$. Each compact set lies in some $C_r$. The space $M$ has the homotopy type of $S^1$, and $M \setminus C_r$ is two copies of $S^1$, up to homotopy. In the cohomology sequence of the pair $(M, M \setminus C_r)$ the restrictions $H^j(M) \cong \mathbb{Z} \to H^j(M \setminus C_r) \cong \mathbb{Z}^2$ for $j = 0, 1$ are the diagonal maps, which are injective. So $H^0(M \mid C_r) = 0$, and $H^1(M \mid C_r)$ and $H^2(M \mid C_r)$ are the cokernels $\mathbb{Z}^2 / \Delta \cong \mathbb{Z}$. The restrictions for $r < s$ are isomorphisms, so $H^\bullet_c(M) = 0, \mathbb{Z}, \mathbb{Z}$, as duality predicts in @exr:pdual-noncompact.

$M$ has the homotopy type of $S^1$, but $H^2_c(S^1) = H^2(S^1) = 0$. So $H^\bullet_c$ is not a homotopy invariant. Let $f \colon M \to N$ be proper. For compact $K \subseteq N$, $f$ maps $(M, M \setminus f^{-1}(K))$ to $(N, N \setminus K)$, and gives $H^k(N \mid K) \to H^k(M \mid f^{-1}(K)) \to H^k_c(M)$. These maps commute with the restrictions for $K \subseteq L$. So they define a map on the sum that kills the relations, and so a map $H^k_c(N) \to H^k_c(M)$.
:::

::: solution exr:pdual-poincare1899b
For a $k$-simplex $s$, the dual cell $s^\vee$ has dimension $n - k$, and its boundary is the union of the cells $t^\vee$ for the $(k+1)$-simplices $t$ that contain $s$. Orient $s^\vee$ so that $s$ and $s^\vee$ together give the orientation of $M$ at the centre of $s$. Then the cellular boundary is $\partial s^\vee = \epsilon_k \sum_t [t : s] \, t^\vee$, where $[t : s]$ is the incidence number of $\delta s^* = \sum_t [t : s] \, t^*$ and $\epsilon_k = \pm 1$ depends only on $k$, as @eq:pdual-dual-matrices shows for $n = 2$. So $s^* \mapsto s^\vee$, with signs fixed in each degree, is an isomorphism from the cochain complex of $\mathcal{K}$ to the cellular chain complex of the dual cells, with $k$ sent to $n - k$. By @thm:cell-cellular-singular and @thm:shom-simplicial-singular with @cor:coh-quasi-iso, this gives $H_{n-k}(M) \cong H^k(M)$. Then @eq:coh-uct-z gives the symmetry of the Betti numbers and of the torsion, as in @cor:pdual-betti-symmetry. For $\mathbb{R}P^2$ the simplices cannot be oriented coherently, so the signs $\epsilon_k [t : s]$ cannot be chosen, and the isomorphism exists only modulo $2$, as part 2 of @prop:pdual-dual-surface says.
:::

::: solution exr:pdual-lefschetz1926
The curve $c_1$ is $t \mapsto t (p, q)$ for $t \in [0, 1)$, and $c_2$ is $u \mapsto u (r, s)$. They cross where $t (p, q) - u (r, s) \in \mathbb{Z}^2$, that is, where $A (t, u) \in \mathbb{Z}^2$ for the matrix $A$ with columns $(p, q)$ and $(- r, - s)$. The set $A^{-1} \mathbb{Z}^2$ is a lattice that contains $\mathbb{Z}^2$ with index $|\det A| = |p s - q r|$. Its points in $[0, 1)^2$ represent the cosets, so there are $|p s - q r|$ crossings. At each crossing the tangent vectors are $(p, q)$ and $(r, s)$, so all crossings have the sign of $p s - q r$.

In homology $[c_1] = p [a] + q [b]$ and $[c_2] = r [a] + s [b]$. Since $\alpha \frown [T] = [b]$ and $\beta \frown [T] = - [a]$, the classes are $a_1 = q \alpha - p \beta$ and $a_2 = s \alpha - r \beta$. By part 2 of @prop:pdual-cap-cup,
$$ Q_T(a_1, a_2) = \langle a_2, a_1 \frown [T] \rangle = (s \alpha - r \beta)(p a + q b) = p s - q r . $$
So the form agrees with the count of crossings with signs.
:::
