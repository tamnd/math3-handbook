---
title: Continuous bundles
---

G4 has smooth bundles over manifolds. The classification needs bundles over spaces that are not manifolds, such as the infinite Grassmannians, and over products such as $X \times [0, 1]$. So we begin again with continuous bundles over any space. The field $\mathbb{F}$ is $\mathbb{R}$ or $\mathbb{C}$, and $d = \dim_{\mathbb{R}} \mathbb{F}$ is $1$ or $2$.

## Bundles over a space

::: definition def:clsp-bundle (Vector bundle over a space) {lean="none: this is the class VectorBundle of Mathlib with its Bundle.Trivialization, over a field with a norm; the chapter states it in words only"}
Let $B$ be a topological space and $k \geq 0$ an integer. A *vector bundle* of rank $k$ over $B$ is a space $E$ with a continuous map $p \colon E \to B$ such that:

1. each fibre $E_b = p^{-1}(b)$ is a vector space over $\mathbb{F}$ of dimension $k$;
2. each point of $B$ has an open neighbourhood $U$ with a homeomorphism $\Phi \colon p^{-1}(U) \to U \times \mathbb{F}^k$ that maps each fibre $E_b$, $b \in U$, onto $\{ b \} \times \mathbb{F}^k$ by a linear isomorphism $\Phi_b$.

The map $\Phi$ is a *local trivialization*. A *homomorphism* $u \colon E \to F$ of bundles over $B$ is a continuous map with $p_F \circ u = p_E$ that is linear on each fibre. An *isomorphism* is a homomorphism with an inverse that is a homomorphism.
:::

We say real or complex bundle when the field matters. The *trivial bundle* is $\varepsilon^k = B \times \mathbb{F}^k$. A *section* is a continuous map $s \colon B \to E$ with $p \circ s = \mathrm{id}$, and a *frame* over $U$ is a family of $k$ sections over $U$ that is a basis in each fibre.

The definitions of G4 go over with the word "smooth" replaced by "continuous". For two local trivializations, $\Phi_\alpha \circ \Phi_\beta^{-1}(b, v) = (b, g_{\alpha\beta}(b) v)$ defines the transition function $g_{\alpha\beta} \colon U_\alpha \cap U_\beta \to \mathrm{GL}_k(\mathbb{F})$, and it is continuous. The pullback of $E$ by a continuous map $f \colon X \to B$ is the set $f^*E$ of @eq:vbd-pullback with the subspace topology of $X \times E$. The restriction to a subspace $A$ is $E|_A$, the pullback by the inclusion.

These four proofs of G4 hold word for word, if we leave out the steps that make a total space a manifold.

1. The cocycle theorem of G4 (@thm:vbd-cocycle): continuous maps $g_{\alpha\beta}$ with the cocycle condition @eq:vbd-cocycle on an open cover of $B$ are the transition functions of a bundle.
2. The pullback $f^*E$ is a bundle with the transition functions $g_{\alpha\beta} \circ f$ (@def:vbd-pullback).
3. A homomorphism over $B$ that is a linear isomorphism on each fibre is an isomorphism (@lem:vbd-fibrewise-iso). In a local trivialization the inverse is $(b, w) \mapsto (b, A(b)^{-1} w)$, and the inverse matrix depends continuously on $A(b)$.
4. A frame over $U$ gives exactly one local trivialization over $U$ that maps it to the standard basis (@thm:vbd-frame-trivial).

The pullback has two more properties, which follow from the definition. The map $x \mapsto (x, e)$ identifies $(f \circ h)^* E$ with $h^* f^* E$, and $\mathrm{id}^* E$ is $E$. An isomorphism $E \to E'$ gives an isomorphism $f^*E \to f^*E'$.

A *subbundle* of rank $l$ is a subset $F \subseteq E$ such that each point of $B$ has a local trivialization $\Phi$ of $E$ over a set $U$ with $\Phi(F \cap p^{-1}(U)) = U \times (\mathbb{F}^l \times 0)$. Then $F$ is a bundle with the restrictions of these maps.

An *orientation* of a real bundle is an orientation of each fibre, such that each point has a local trivialization that preserves the orientations of all fibres over its domain. Chapter 3 studies oriented bundles. Here we need only the word, and the fact that the transition functions between such trivializations have a positive determinant.

## New bundles from old

Each construction of linear algebra gives a construction of bundles. A construction may use several spaces at once, and it may be contravariant in some of them, as $\operatorname{Hom}(V, W)$ is in $V$. We describe it by its effect on isomorphisms. For $\operatorname{Hom}$, a pair of isomorphisms $A \colon V \to V'$ and $C \colon W \to W'$ acts by $h \mapsto C h A^{-1}$.

::: proposition prop:clsp-functors (Constructions on bundles) {lean="none: Mathlib has Bundle.ContinuousLinearMap for the bundle of maps and VectorBundle instances for products, not this general form"}
Let $\mathbb{F}'$ be $\mathbb{R}$ or $\mathbb{C}$. Let $T$ assign a vector space $T(V_1, \dots, V_n)$ over $\mathbb{F}'$ to vector spaces $V_1, \dots, V_n$ over $\mathbb{F}$, of dimensions $k_1, \dots, k_n$. Let $T$ also assign an isomorphism $T(A_1, \dots, A_n)$ to isomorphisms $A_i \colon V_i \to W_i$, with $T(\mathrm{id}, \dots, \mathrm{id}) = \mathrm{id}$ and $T(C_1 A_1, \dots, C_n A_n) = T(C_1, \dots, C_n) \, T(A_1, \dots, A_n)$. Suppose that the matrix of $T(A_1, \dots, A_n)$ on $T(\mathbb{F}^{k_1}, \dots, \mathbb{F}^{k_n})$ depends continuously on the matrices $A_i \in \mathrm{GL}_{k_i}(\mathbb{F})$.

Then for bundles $E_1, \dots, E_n$ over $B$ there is a bundle $T(E_1, \dots, E_n)$ with the fibres $T(E_{1,b}, \dots, E_{n,b})$. For local trivializations $\Phi_i$ of the $E_i$ over one set $U$, the maps $T(\Phi_{1,b}, \dots, \Phi_{n,b})$ form a local trivialization over $U$. Isomorphisms $E_i \to E_i'$ give an isomorphism $T(E_1, \dots, E_n) \to T(E_1', \dots, E_n')$, and $f^* T(E_1, \dots, E_n) \cong T(f^*E_1, \dots, f^*E_n)$.
:::

::: proof
Take an open cover $(U_\alpha)$ of $B$ with local trivializations $\Phi_{i,\alpha}$ of all $E_i$ over $U_\alpha$, and the transition functions $g^i_{\alpha\beta}$. Let $h_{\alpha\beta}(b) = T(g^1_{\alpha\beta}(b), \dots, g^n_{\alpha\beta}(b))$. This map is continuous by the hypothesis, and the rules for $T$ turn the cocycle condition for the $g^i$ into the one for $h$. By the cocycle theorem there is a bundle $E'$ with local trivializations $\Psi_\alpha$ whose transition functions are the $h_{\alpha\beta}$.

For $b \in U_\alpha$ let $\theta_{\alpha, b} = T(\Phi_{1,\alpha,b}, \dots, \Phi_{n,\alpha,b})^{-1} \circ \Psi_{\alpha, b}$, an isomorphism from $E'_b$ onto $T(E_{1,b}, \dots, E_{n,b})$. The rules for $T$ give $\Psi_{\alpha, b} \Psi_{\beta, b}^{-1} = h_{\alpha\beta}(b) = T(\Phi_{\alpha, b}) \, T(\Phi_{\beta, b})^{-1}$, with the short notation $T(\Phi_{\alpha, b})$. So $\theta_{\alpha, b} = \theta_{\beta, b}$. We give the union of the spaces $T(E_{1,b}, \dots, E_{n,b})$ the topology that makes this common map $\theta$ a homeomorphism from $E'$. Then $\Psi_\alpha \circ \theta^{-1}$ is the local trivialization of the statement.

Let $u_i \colon E_i \to E_i'$ be isomorphisms. On the fibres take $T(u_{1,b}, \dots, u_{n,b})$. In local trivializations this map is $(b, x) \mapsto (b, M(b) x)$, where $M(b)$ is $T$ of the matrices of the $u_{i,b}$. So it is continuous, and it is an isomorphism by @lem:vbd-fibrewise-iso. For the pullback, the trivializations of $f^*E_i$ over $f^{-1}(U_\alpha)$ have the transition functions $g^i_{\alpha\beta} \circ f$. Both bundles have the transition functions $h_{\alpha\beta} \circ f$, and the identity on the fibres is continuous in these trivializations.
:::

The usual constructions satisfy the hypothesis, because their matrices are polynomials in the entries of the $A_i$, of the $A_i^{-1}$ and of their complex conjugates.

1. The sum $E \oplus F$, with the matrix $\operatorname{diag}(A, C)$. This is the Whitney sum of @def:vbd-whitney-sum.
2. The tensor product $E \otimes F$, with the Kronecker product $A \otimes C$.
3. The bundle $\operatorname{Hom}(E, F)$, with $h \mapsto C h A^{-1}$.
4. The exterior power $\Lambda^m E$, with the minors of size $m$ of $A$.
5. The dual $E^* = \operatorname{Hom}(E, \varepsilon^1)$, with the matrix $(A^{-1})^{\mathsf T}$.
6. The conjugate $\bar E$ of a complex bundle. It has the same fibres, with the new product $\lambda \cdot v = \bar\lambda v$, and the matrix $\bar A$.
7. The complexification $E \otimes \mathbb{C}$ of a real bundle, with $\mathbb{F} = \mathbb{R}$ and $\mathbb{F}' = \mathbb{C}$, and the real matrix $A$ acting on $\mathbb{C}^k$.
8. The real bundle $E_{\mathbb{R}}$ of rank $2k$ under a complex bundle $E$, with the real matrix of size $2k$ of $A$.

A natural isomorphism of two constructions gives an isomorphism of the bundles, by the same argument as for the $u_i$. For example $\operatorname{Hom}(E, F) \cong E^* \otimes F$ and $(E \oplus F)^* \cong E^* \oplus F^*$.

## Metrics and complements

A *metric* on $E$ is a continuous function $\langle \cdot, \cdot \rangle$ on the set of the pairs $(v, w) \in E \times E$ with $p(v) = p(w)$, which is an inner product on each fibre. In the complex case it is linear in the first variable and conjugate linear in the second one. On $\mathbb{F}^k$ the standard product is $\langle x, y \rangle = \sum_i x_i \bar y_i$, and we use this side in the whole chapter.

::: proposition prop:clsp-metric (Metrics and orthogonal complements) {lean="none: Mathlib has PartitionOfUnity and the class of a Riemannian bundle, not this statement for VectorBundle"}

1. Each bundle over a paracompact Hausdorff space has a metric.
2. Let $E$ have a metric. Each point has a local trivialization $\Phi$ that is an isometry from each fibre onto $\mathbb{F}^k$. The transition functions between such maps take values in $\mathrm{O}(k)$ for $\mathbb{F} = \mathbb{R}$ and in $\mathrm{U}(k)$ for $\mathbb{F} = \mathbb{C}$.
3. Let $E$ have a metric, and let $F \subseteq E$ be a subbundle. Then the set $F^\perp$ of the vectors orthogonal to the fibres of $F$ is a subbundle, and $(v, w) \mapsto v + w$ is an isomorphism $F \oplus F^\perp \to E$.
:::

::: proof
*Part 1.* Take local trivializations $\Phi_\alpha$ over an open cover $(U_\alpha)$, and a partition of unity $(\varphi_\alpha)$ dominated by this cover (@thm:metz-partition). Let
$$ \langle v, w \rangle = \sum_\alpha \varphi_\alpha(b) \, \langle \Phi_{\alpha, b} v, \Phi_{\alpha, b} w \rangle , \qquad v, w \in E_b . $$
Here a term with $b \notin U_\alpha$ is $0$. Near each point only finitely many terms are not $0$, and each of them is continuous, so the sum is continuous. On each fibre it is a sum of inner products with coefficients $\varphi_\alpha(b) \geq 0$ that add up to $1$, so it is an inner product.

*Part 2.* Take a frame $s_1, \dots, s_k$ over $U$, for example $s_i(b) = \Phi^{-1}(b, e_i)$ for some local trivialization. The process of Gram and Schmidt,
$$ t_1 = \frac{s_1}{\lVert s_1 \rVert} , \qquad t_j = \frac{s_j - \sum_{i < j} \langle s_j, t_i \rangle t_i}{\lVert s_j - \sum_{i < j} \langle s_j, t_i \rangle t_i \rVert} , $$
gives continuous sections, since the norms in the denominators are never $0$. The $t_j$ form an orthonormal frame. The local trivialization that maps it to the standard basis is an isometry on each fibre. The map $\Phi_{\alpha, b} \Phi_{\beta, b}^{-1}$ between two such trivializations is an isometry of $\mathbb{F}^k$, so it is in $\mathrm{O}(k)$ or in $\mathrm{U}(k)$.

*Part 3.* Let $b_0 \in B$, and take a local trivialization $\Phi$ over $U \ni b_0$ that maps $F$ to $U \times (\mathbb{F}^l \times 0)$. The sections $s_i(b) = \Phi^{-1}(b, e_i)$ form a frame of $E$, and $s_1, \dots, s_l$ form a frame of $F$. Gram and Schmidt give $t_1, \dots, t_k$. Each $t_j$ with $j \leq l$ is a combination of $s_1, \dots, s_j$, so $t_1, \dots, t_l$ is an orthonormal basis of each fibre of $F$. Then $t_{l+1}, \dots, t_k$ are orthonormal and orthogonal to $F_b$, so they form a basis of $F^\perp_b$, which has the dimension $k - l$. The trivialization that maps the $t_j$ to the standard basis carries $F^\perp$ to $U \times (0 \times \mathbb{F}^{k-l})$. After a permutation of the coordinates, this shows that $F^\perp$ is a subbundle. In these trivializations the map $F \oplus F^\perp \to E$ is $(b, x, y) \mapsto (b, (x, y))$, so it is a homomorphism. It is an isomorphism on each fibre, so it is an isomorphism.
:::

Part 2 says that a metric reduces the transition functions to the orthogonal or the unitary group. For an oriented real bundle we can also take oriented frames, and then they take values in $SO(k)$.

::: proposition prop:clsp-complement (Each bundle over a compact space has a complement) {lean="none: Mathlib has VectorBundle and the trivial bundle Bundle.Trivial, not this statement"}
Let $B$ be a compact Hausdorff space, and let $E$ be a bundle of rank $k$ over $B$. Then there is a homomorphism $\iota \colon E \to \varepsilon^N$, for some $N$, that is injective on each fibre. Its image $\iota(E)$ is a subbundle, and $\iota$ is an isomorphism onto it. There is a bundle $E'$ with $E \oplus E' \cong \varepsilon^N$.
:::

::: proof
A compact space is paracompact, since a finite subcover is a locally finite refinement. Take local trivializations $\Phi_1, \dots, \Phi_m$ over open sets $U_1, \dots, U_m$ that cover $B$, and a partition of unity $(\varphi_i)$ dominated by this cover (@thm:metz-partition). Let $N = km$, and let
$$ \iota(v) = \big( b, \ \varphi_1(b) \, \Phi_{1,b}(v), \ \dots, \ \varphi_m(b) \, \Phi_{m,b}(v) \big) , \qquad v \in E_b , $$
where a term with $b \notin U_i$ is $0$. It is continuous, since $\varphi_i$ is $0$ near each point outside $U_i$. It is linear on each fibre. It is injective there, because $\varphi_i(b) > 0$ for some $i$, and then $\Phi_{i,b}$ is injective.

Let $b_0 \in B$, and let $s_1, \dots, s_k$ be a frame of $E$ over a neighbourhood of $b_0$. The vectors $\iota(s_1(b_0)), \dots, \iota(s_k(b_0))$ are independent in $\mathbb{F}^N$. Add vectors $w_{k+1}, \dots, w_N$ to get a basis. Let $M(b)$ be the matrix with the columns $\iota(s_1(b)), \dots, \iota(s_k(b)), w_{k+1}, \dots, w_N$. Its determinant is continuous and is not $0$ at $b_0$, so it is not $0$ on a neighbourhood $V$ of $b_0$. Then $(b, x) \mapsto (b, M(b)^{-1} x)$ is a local trivialization of $\varepsilon^N$ over $V$, and it maps $\iota(E)$ onto $V \times (\mathbb{F}^k \times 0)$. So $\iota(E)$ is a subbundle. The map $\iota \colon E \to \iota(E)$ is a homomorphism and a bijection on each fibre, so it is an isomorphism. By part 3 of @prop:clsp-metric, with the standard metric on $\varepsilon^N$, we can take $E' = \iota(E)^\perp$.
:::

## Bases

The classification works over paracompact Hausdorff spaces. Cohomology, from Chapter 2 on, works best for CW complexes. So we fix a class of spaces that has both properties.

::: definition def:clsp-base (Base) {lean="none: Mathlib has ParacompactSpace, T2Space and Topology.CWComplex, but not this definition"}
A *base* is a paracompact Hausdorff space that is homotopy equivalent to a CW complex.
:::

Neither @def:cw-complex nor @def:metz-paracompact asks for the Hausdorff property. So it is part of the definition. Sections 1.2 to 1.5 need only paracompact Hausdorff spaces, so their theorems hold for each compact metric space too. Chapters 2 to 5 use a CW structure, and they speak only about bases. The next proposition shows that each CW complex is a base.

::: proposition prop:clsp-cw-paracompact (CW complexes are paracompact) {lean="none: Mathlib has ParacompactSpace and PartitionOfUnity, and its CW complexes do not yet have this theorem"}
Let $X$ be a CW complex, and let $(U_\beta)$ be an open cover of $X$.

1. There are continuous functions $\lambda_j \colon X \to [0, 1]$, for $j$ in a set $J$, with indices $\beta(j)$, such that $\{ \lambda_j > 0 \} \subseteq U_{\beta(j)}$ and $\sum_j \lambda_j = 1$. Each point of $X$ has a neighbourhood that meets $\{ \lambda_j > 0 \}$ for finitely many $j$ only.
2. The points of $X$ are closed, and $X$ is Hausdorff.
3. $X$ is paracompact. So each CW complex is a base, and each open cover of $X$ has a partition of unity dominated by it.
:::

::: proof
*Plan.* We build the functions on the skeleta $X^n$ by induction, and extend them over each new cell with a cutoff near its boundary. The cutoff makes the local finiteness hold in all of $X$. Then two functions separate two points, and the sets $\{ \lambda_j > 0 \}$ form the refinement.

*Part 1.* For a set $K \subseteq S^n$ and $a \in [0, 1]$ we write $[a, 1] K$ for the set of the points $r y$ of $D^{n+1}$ with $a \leq r \leq 1$ and $y \in K$. We construct functions $\lambda^n_j \colon X^n \to [0, 1]$, $j \in J_n$, with these properties. Here $P^n_j = \{ \lambda^n_j > 0 \}$.

(a) The closure of $P^n_j$ in $X^n$ lies in $U_{\beta(j)}$.

(b) $\sum_j \lambda^n_j = 1$ on $X^n$.

(c) Each point of $X^n$ has an open neighbourhood in $X^n$ that meets $P^n_j$ for finitely many $j$ only.

(d) $J_{n-1} \subseteq J_n$, the function $\lambda^n_j$ extends $\lambda^{n-1}_j$ for $j \in J_{n-1}$, and $\lambda^n_j = 0$ on $X^{n-1}$ for the other $j$.

For $n = 0$ the space $X^0$ is discrete. For each point $x$, let $\lambda^0_x$ be $1$ at $x$ and $0$ elsewhere, and choose $\beta(x)$ with $x \in U_{\beta(x)}$.

Now let $\gamma$ be an $(n+1)$-cell with the characteristic map $\Phi_\gamma$. The sphere $S^n$ is compact, so by (c) only finitely many $j$ have $\lambda^n_j \Phi_\gamma \neq 0$ on $S^n$. For these $j$ let $K_{\gamma, j}$ be the closure of $\{ y \in S^n : \lambda^n_j \Phi_\gamma(y) > 0 \}$. It is compact, and $\Phi_\gamma(K_{\gamma, j})$ lies in the closure of $P^n_j$, so in $U_{\beta(j)}$. By the compactness of $K_{\gamma, j}$ there is an $\varepsilon_\gamma \in (0, 1)$ with $\Phi_\gamma([1 - \varepsilon_\gamma, 1] K_{\gamma, j}) \subseteq U_{\beta(j)}$ for these finitely many $j$. Let $\rho \colon [0, 1] \to [0, 1]$ be continuous, with $\rho = 0$ on $[0, 1 - \varepsilon_\gamma]$ and $\rho = 1$ on $[1 - \varepsilon_\gamma/2, 1]$. The sets $\Phi_\gamma^{-1}(U_\beta)$ cover the compact disc, so @thm:metz-partition for a finite subcover gives a finite partition of unity $(\mu_{\gamma, i})$ on $D^{n+1}$ with $\operatorname{supp} \mu_{\gamma, i} \subseteq \Phi_\gamma^{-1}(U_{\beta(\gamma, i)})$. On the closed cell we put
$$ \lambda^{n+1}_j(\Phi_\gamma(r y)) = \rho(r) \, \lambda^n_j(\Phi_\gamma(y)) , \qquad \lambda^{n+1}_{\gamma, i}(\Phi_\gamma(z)) = (1 - \rho(\lvert z \rvert)) \, \mu_{\gamma, i}(z) . $$
The first formula is $0$ for $r \leq 1 - \varepsilon_\gamma$, so it is also defined at $z = 0$. Outside the open cell $e_\gamma$ the new function $\lambda^{n+1}_{\gamma, i}$ is $0$. At $r = 1$ the first formula gives the old values, and $\Phi_\gamma$ is injective on the open disc. So the functions are well defined, and they are continuous, since $X^{n+1}$ has the final topology of $X^n$ and the maps $\Phi_\gamma$. They satisfy (d), and on the cell their sum is $\rho + (1 - \rho) = 1$.

For (a), let $C_j$ be the union of the closure of $P^n_j$ in $X^n$ and of the sets $\Phi_\gamma([1 - \varepsilon_\gamma, 1] K_{\gamma, j})$ over all $\gamma$. Its intersection with $X^n$ is the closure of $P^n_j$. Its preimage under each $\Phi_\delta$ is the union of $[1 - \varepsilon_\delta, 1] K_{\delta, j}$ and a closed subset of $S^n$, since $\Phi_\gamma$ maps the open disc into $e_\gamma$. So $C_j$ is closed in $X^{n+1}$. It contains $P^{n+1}_j$ and lies in $U_{\beta(j)}$. In the same way $\Phi_\gamma(\operatorname{supp} \mu_{\gamma, i} \cap \{ \lvert z \rvert \leq 1 - \varepsilon_\gamma/2 \})$ is closed, contains $P^{n+1}_{\gamma, i}$ and lies in $U_{\beta(\gamma, i)}$.

For (c), the open cell $e_\gamma$ is open in $X^{n+1}$, since all its preimages are open, and it meets finitely many sets $P^{n+1}_j$. Let $W$ be an open set of $X^n$ that meets finitely many $P^n_j$. Let $W^+$ be the union of $W$ and of the sets $\Phi_\gamma(\{ r y : 1 - \varepsilon_\gamma/2 < r < 1, \ \Phi_\gamma(y) \in W \})$. Its preimage under $\Phi_\gamma$ is open in $D^{n+1}$, and $W^+ \cap X^n = W$, so $W^+$ is open in $X^{n+1}$. On $W^+$ the new functions are $0$, and an old function is positive at $\Phi_\gamma(r y)$ only if it is positive at $\Phi_\gamma(y) \in W$. So $W^+$ meets the same sets $P_j$ as $W$.

By (d) the functions $\lambda^n_j$ define functions $\lambda_j$ on $X$. Each one is continuous on each $X^n$, so it is continuous by part 3 of @def:cw-complex, and $\sum_j \lambda_j = 1$. Since $\{ \lambda_j > 0 \} \cap X^n = P^n_j$ for each $n$, we get $\{ \lambda_j > 0 \} \subseteq U_{\beta(j)}$. Let $x$ lie in an open $n$-cell $e$, and let $W_n = e$. The sets $W_{m+1} = W_m^+$ are open, and their union $W_\infty$ meets $X^m$ in $W_m$. So $W_\infty$ is an open neighbourhood of $x$ in $X$ that meets only finitely many sets $\{ \lambda_j > 0 \}$.

*Part 2.* First, each point $x$ is closed in each $X^n$ that contains it, by induction on $n$. In $X^0$ this holds since $X^0$ is discrete. Let it hold in $X^{n-1}$. If $x \in X^{n-1}$, its preimage under each $\Phi_\gamma$ with $\gamma$ of dimension $n$ is the preimage of $\{ x \}$ under the attaching map on $S^{n-1}$, which is closed. If $x$ lies in an open $n$-cell, its preimage is one point of one disc. In both cases $\{ x \}$ is closed in $X^n$, by the quotient topology of $X^n$. So $\{ x \} \cap X^n$ is closed for each $n$, and $\{ x \}$ is closed in $X$.

Let $x \neq y$. Then $X \setminus \{ x \}$ and $X \setminus \{ y \}$ form an open cover. Take the functions of part 1, and let $f$ be the sum of the $\lambda_j$ with $U_{\beta(j)} = X \setminus \{ y \}$. It is continuous, since near each point it is a finite sum. Each of its terms is $0$ at $y$, so $f(y) = 0$. The other terms are $0$ at $x$, so $f(x) = 1$. The sets $\{ f > 1/2 \}$ and $\{ f < 1/2 \}$ are disjoint open sets that contain $x$ and $y$.

*Part 3.* The sets $\{ \lambda_j > 0 \}$ are open, they cover $X$ since the sum is $1$, and each lies in some $U_\beta$. By part 1 they form a locally finite family. So $X$ is paracompact. With part 2, @thm:metz-partition gives the partitions of unity.
:::

::: check chk:clsp-bundles

1. Let $E$ have the transition functions $g_{\alpha\beta}$. Write the transition functions of $E^*$, of $\Lambda^k E$ for the rank $k$ of $E$, and of $\operatorname{Hom}(E, E)$.
2. Why do we not choose an inner product on each fibre of $E$ separately? What can fail?
3. In the proof of @prop:clsp-cw-paracompact, suppose that the old functions were extended by $\lambda_j(\Phi_\gamma(r y)) = \lambda_j(\Phi_\gamma(y))$, without the cutoff $\rho$. Which two properties would fail?
:::
