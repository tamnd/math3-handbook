---
title: New bundles from old
---

Linear algebra makes new vector spaces from old ones: sums, duals, tensor products and spaces of linear maps. Each of these operations works on bundles too, fibre by fibre. The recipe is always the same. We apply the operation to each fibre, and to the transition functions, and @thm:vbd-cocycle gives the smooth structure.

## Subbundles

Start with a picture. Over $S^2$, the trivial bundle $S^2 \times \mathbb{R}^3$ has the fibre $\mathbb{R}^3$ at each point $p$. The tangent plane $T_pS^2 = p^\perp$ is a plane in this fibre, and the normal line $\mathbb{R}p$ is a line in it. Both families of subspaces move smoothly with $p$.

A subbundle of a vector bundle $E \to M$ of rank $k$ is a subset $D \subseteq E$ such that each $D_p = D \cap E_p$ is a linear subspace of dimension $m$. We also ask that each point of $M$ has a neighbourhood $U$ with smooth sections $s_1, \dots, s_m$ over $U$ that are a basis of $D_p$ at each $p \in U$. A subbundle is a vector bundle of rank $m$ in its own right. To see this, extend $s_1(p_0), \dots, s_m(p_0)$ to a basis of $E_{p_0}$ by fixed vectors of a local frame of $E$. The extended family stays a basis near $p_0$, since a determinant that is not zero at $p_0$ stays so nearby. By @thm:vbd-frame-trivial it gives a local trivialization of $E$ that sends $D$ to $U \times (\mathbb{R}^m \times \{0\})$. Then $TS^2$ is a subbundle of $S^2 \times \mathbb{R}^3$, and so is the line bundle $\{ (p, cp) \}$.

In the example the complement of $T_pS^2$ is its orthogonal complement in $\mathbb{R}^3$. Each vector bundle has inner products that make this work. A bundle metric on $E$ is an inner product on each fibre $E_p$ such that $\langle s, t \rangle$ is a smooth function for all smooth sections $s$ and $t$. To build one, take local trivializations $\Phi_\alpha$ over a cover $(U_\alpha)$, and a smooth partition of unity $(\psi_\alpha)$ with $\operatorname{supp}\psi_\alpha \subseteq U_\alpha$ (@thm:pou-partition-exists). Let
$$ \langle v, w \rangle = \sum_\alpha \psi_\alpha(p) \, \mathrm{pr}_2\Phi_\alpha(v) \cdot \mathrm{pr}_2\Phi_\alpha(w) , \qquad v, w \in E_p , $$ {#eq:vbd-bundle-metric}
with the dot product of $\mathbb{R}^k$. Each term is a symmetric bilinear form that is not negative, and at least one term is positive definite, so the sum is an inner product. If $D$ is a subbundle, choose near $p_0$ a local frame of $E$ whose first $m$ sections span $D$, as above, and apply the Gram-Schmidt process to it. The result is a local frame whose last $k - m$ sections span the orthogonal complement $D^\perp$. So $D^\perp$ is a subbundle, and $E \cong D \oplus D^\perp$ in the sense of the next definition.

## Whitney sums

::: definition def:vbd-whitney-sum (Whitney sum)
Let $E$ and $F$ be vector bundles over $M$ of ranks $k$ and $l$. Their **Whitney sum** $E \oplus F$ is the bundle with the fibre $E_p \oplus F_p$ at $p$. If $E$ and $F$ have the transition functions $g_{\alpha\beta}$ and $h_{\alpha\beta}$ on one cover, then $E \oplus F$ is the bundle of rank $k + l$ with the transition functions
$$ \begin{pmatrix} g_{\alpha\beta} & 0 \\ 0 & h_{\alpha\beta} \end{pmatrix} . $$ {#eq:vbd-sum-transition}
:::

The block matrices satisfy @eq:vbd-cocycle since each block does, so @thm:vbd-cocycle applies. We can always use one cover for both bundles: take the intersections $U_\alpha \cap V_\beta$ of the two covers. The trivializations $\Phi_\alpha \oplus \Psi_\alpha$ identify $E_p \oplus F_p$ with $\mathbb{R}^k \times \mathbb{R}^l$, and their transition functions are @eq:vbd-sum-transition. The name recalls Whitney, who began the study of sphere bundles in 1935.

::: example ex:vbd-sum-tangent-normal (Tangent plus normal)
Let $\nu$ be the line subbundle $\{ (p, cp) : p \in S^2, c \in \mathbb{R} \}$ of $S^2 \times \mathbb{R}^3$. Each fibre $\mathbb{R}^3$ is the orthogonal sum $T_pS^2 \oplus \mathbb{R}p$. So $S^2 \times \mathbb{R}^3$ is the Whitney sum of $TS^2$ and $\nu$. The line bundle $\nu$ is trivial, with the global frame $p \mapsto (p, p)$.
:::

The surprise is the following result. A nontrivial bundle can become trivial when we add a trivial bundle to it.

::: proposition prop:vbd-ts2-sum (The tangent bundle of S^2 plus a line)
The map
$$ TS^2 \oplus \varepsilon^1 \to S^2 \times \mathbb{R}^3 , \qquad (p, v, c) \mapsto (p, \, v + cp) $$ {#eq:vbd-ts2-sum}
is an isomorphism of vector bundles. So $TS^2 \oplus \varepsilon^1$ is trivial, but $TS^2$ is not.
:::

::: proof
The map is smooth and linear on each fibre. On the fibre over $p$ it sends $T_pS^2 \oplus \mathbb{R}$ to $\mathbb{R}^3$. It is injective: if $v + cp = 0$ with $v \perp p$, then $c = \langle v + cp, p \rangle = 0$ and $v = 0$. Both spaces have dimension $3$, so it is an isomorphism, and @lem:vbd-fibrewise-iso finishes the proof. The second claim is @thm:vbd-ts2-nontrivial.
:::

@fig:vbd-whitney-sum shows the isomorphism at a few points. A bundle $E$ with $E \oplus \varepsilon^m$ trivial for some $m$ is called stably trivial. So the rank of a bundle and its stable class do not fix it up to isomorphism. The same map shows that $TS^n \oplus \varepsilon^1$ is trivial for each $n$ (@exr:vbd-tsn-sum).

::: figure fig:vbd-whitney-sum {fig=g4-vbd-whitney-sum width=1.0}
The isomorphism @eq:vbd-ts2-sum. (a) At six points $p$ of $S^2$, a tangent vector $v$ (blue) and the normal vector $cp$ (orange) of $\varepsilon^1$. (b) Their sum $v + cp$ is a vector of $\mathbb{R}^3$, drawn from the origin. Each vector of $\mathbb{R}^3$ comes from exactly one pair $(v, c)$.
:::

## Duals, tensor products and Hom

Let $E$ and $F$ have the transition functions $g_{\alpha\beta}$ and $h_{\alpha\beta}$ on one cover. In the fibre $E_p^*$, the trivialization $\Phi_\alpha$ gives the dual basis. A change of basis by the matrix $g$ changes the dual coordinates by $(g^{-1})^{\mathsf T}$, as for [[dual-space|dual spaces]]. So:

1. The dual bundle $E^*$ has the fibres $E_p^*$ and the transition functions $(g_{\alpha\beta}^{-1})^{\mathsf T}$.
2. The tensor product $E \otimes F$ has the fibres $E_p \otimes F_p$, the [[tensor-product|tensor product]] of the fibres, and the transition functions $g_{\alpha\beta} \otimes h_{\alpha\beta}$, the Kronecker products.
3. The bundle $\mathrm{Hom}(E, F)$ has the fibres $\mathrm{Hom}(E_p, F_p)$, and its transition functions send a $l \times k$ matrix $A$ to $h_{\alpha\beta} A g_{\alpha\beta}^{-1}$.

Each of these families is a cocycle, since the operation respects products: $(g g')^{-1 \mathsf T} = g^{-1 \mathsf T} g'^{-1 \mathsf T}$, and $(g \otimes h)(g' \otimes h') = gg' \otimes hh'$. The cotangent bundle is the dual of the tangent bundle: $T^*M = (TM)^*$. With the transition functions @eq:tgt-change-components of $TM$, the rule $(g^{-1})^{\mathsf T}$ gives the change of the components of a covector. The usual isomorphism $V^* \otimes W \to \mathrm{Hom}(V, W)$, $\lambda \otimes w \mapsto \lambda(\cdot) w$, does not depend on a basis, so it gives an isomorphism $E^* \otimes F \cong \mathrm{Hom}(E, F)$. A section of $\mathrm{Hom}(E, F)$ is a bundle homomorphism $E \to F$ over the identity. Chapter 7 uses these constructions to build the tensor bundles of $M$.

For line bundles, the transition functions are nonzero numbers, and they commute. Then $L \otimes L'$ has the transition functions $g_{\alpha\beta} h_{\alpha\beta}$, and $L^*$ has $1/g_{\alpha\beta}$. For the Möbius band, $g_{12} = \pm 1$, so $E_1 \otimes E_1$ has the transition function $1$ and is trivial (@exr:vbd-line-bundles).

## Pullbacks

A smooth map $f \colon N \to M$ lets us move a bundle over $M$ back to $N$. The fibre over $q \in N$ is the fibre of $E$ over $f(q)$.

::: definition def:vbd-pullback (Pullback bundle)
Let $\pi \colon E \to M$ be a vector bundle of rank $k$, and $f \colon N \to M$ a smooth map. The **pullback bundle** is
$$ f^*E = \{ (q, v) \in N \times E : f(q) = \pi(v) \} , \qquad (q, v) \mapsto q , $$ {#eq:vbd-pullback}
with the fibre $(f^*E)_q = \{ q \} \times E_{f(q)}$. If $E$ has the transition functions $g_{\alpha\beta}$ on the cover $(U_\alpha)$, then $f^*E$ has the transition functions $g_{\alpha\beta} \circ f$ on the cover $(f^{-1}(U_\alpha))$.
:::

The local trivializations are $(q, v) \mapsto (q, \mathrm{pr}_2 \Phi_\alpha(v))$ over $f^{-1}(U_\alpha)$, and their transition functions are $g_{\alpha\beta}(f(q))$. These form a cocycle, so @thm:vbd-cocycle gives the smooth structure. The map $(q, v) \mapsto v$ is a bundle homomorphism $f^*E \to E$ over $f$ that is an isomorphism on each fibre.

::: example ex:vbd-pullback-examples (Three pullbacks)
1. If $f$ is a constant map with the value $p_0$, then $f^*E = N \times E_{p_0}$ is trivial.
2. If $S \subseteq M$ is a submanifold and $\iota$ its inclusion, then $\iota^*E$ is the restriction $E|_S = \pi^{-1}(S)$. For example, $TM|_S$ has the fibre $T_pM$ at $p \in S$, which contains $T_pS$.
3. Let $f \colon S^1 \to S^1$ be $f(z) = z^2$. Then $f^*E_1$ is trivial: going once round the circle upstairs goes twice round downstairs, and the two flips cancel (@exr:vbd-pullback-double).
:::

For two maps $g \colon P \to N$ and $f \colon N \to M$ we have $(f \circ g)^*E \cong g^*(f^*E)$, since both have the fibre $E_{f(g(x))}$ at $x$. Pullbacks also respect the constructions above: $f^*(E \oplus F) \cong f^*E \oplus f^*F$, and the same for duals and tensor products.

::: check chk:vbd-constructions
1. What are the ranks of $E \oplus F$, $E^*$, $E \otimes F$ and $\mathrm{Hom}(E, F)$, for ranks $k$ and $l$?
2. Write the transition function of $E_1 \oplus E_0$ over the lower arc $B$, with the cocycle of @prop:vbd-mobius.
3. Find the vector $(v, c)$ of $T_pS^2 \oplus \mathbb{R}$ that @eq:vbd-ts2-sum sends to $(p, (1, 2, 2))$, for $p = (0, 0, 1)$.
:::
