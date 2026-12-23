---
title: Solutions
---

## Check yourself

::: answer chk:qcoh-opening
1. The elements $x$ and $y^2$ are coprime. As in the text, the relations are the multiples of $(y^2, -x)$. This vector is $0$ only at the origin. So the dimension is $2$ at the origin and $1$ elsewhere.
2. The ideal is $(x)$, and it is a free module with one generator. So the dimension is $1$ at all points.
3. The module $\mathbb{Z} \oplus \mathbb{Z}/2 \oplus \mathbb{Z}/2$.
4. It is $1$. Let $K$ be the field of fractions. The localization of $\mathfrak{a}$ at the prime $(0)$ is a nonzero ideal of $K$, so it is $K$.
:::

::: answer chk:qcoh-modules
1. Let $U$ be open and not empty, and $a \in \mathcal{O}_X(U)$ with $a\,s|_U = 0$. On an integral scheme the ring $\mathcal{O}_X(U)$ is a domain and the restriction maps to nonempty open sets are injective. So $s|_U \ne 0$, and $a = 0$.
2. It is an $A$-module $M$, the sections over the whole space. The sections over $\varnothing$ are $0$. The tensor product is $M \otimes_A N$, and $\mathcal{H}om$ is $\operatorname{Hom}_A(M, N)$.
3. Both have the rank $rs$. On an open set where both are free, $\mathcal{O}^r \otimes \mathcal{O}^s \cong \mathcal{O}^{rs}$, because the tensor product commutes with direct sums. A morphism $\mathcal{O}^r \to \mathcal{O}^s$ is a matrix of $rs$ functions.
4. The pullback of $\mathcal{O}$ is the structure sheaf of the point, with the sections $\mathbb{F}_5$. The map becomes multiplication by $5$, which is $0$. On $\operatorname{Spec}\mathbb{Z}$ it is injective. So $i^\ast$ is not exact.
:::

::: answer chk:qcoh-tilde
1. Over $D(t)$ we get $M_t = 0$. On $M$ the element $t - 1$ acts as a bijection, because $t$ is nilpotent on $M$. So the sections over $D(t - 1)$ are $M$. The stalk is $M$ at $t = 0$, and $0$ at all other points.
2. We have $K_f = K$ for $f \ne 0$, and all stalks are $K$. Yes: all restriction maps between nonempty open sets are the identity of $K$. On an irreducible space each open set is connected, so this is the constant sheaf.
3. It is $k[x, y]$, since $\widetilde{M} = \mathcal{O}_X$ and each function on $U$ extends to the plane (@prop:aff-punctured). The theorem is about the sets $D(f)$. The set $U$ is none of them, since a polynomial that is not constant vanishes on a curve.
4. The sheaf $f_\ast\mathcal{O}$ is associated with the $\mathbb{Z}$-module $\mathbb{Z}[1/2]$. The pullback is associated with $\mathbb{Z}[1/2] \otimes \mathbb{Z}/6 = \mathbb{Z}/3$.
:::

::: answer chk:qcoh-quasi-coherent
1. The kernel is $0$. The cokernel is $(A, 0)$, since the presheaf of the quotients is a sheaf already. Here $0$ and $(A, K)$ are quasi-coherent, and $(0, K)$ and $(A, 0)$ are not.
2. It is a pair of an $A$-module $M$ and a $B$-module $N$. Since $X = \operatorname{Spec}(A \times B)$, it is also an $(A \times B)$-module. It has the form $M \times N$, by the idempotents $(1, 0)$ and $(0, 1)$.
3. No. Over $D(2)$ the number $2$ is invertible in $\mathcal{O}$, but multiplication by $2$ on $\mathbb{Z}$ is not bijective. The sheaf $\underline{\mathbb{Q}}$ is quasi-coherent: it is the sheaf of the module $\mathbb{Q}$, by question 2 of the last section.
4. It takes the largest of the numbers $n_i$, of the $n$ for the $m_i$, and of the $r_{ij}$. Infinitely many numbers need not have a largest one.
:::

::: answer chk:qcoh-operations
1. Let $R = \Gamma(X, \mathcal{O}_X)$ and let $g : X \to \operatorname{Spec} R$ be the canonical morphism. It is quasi-compact and quasi-separated, because the target is affine. So $g_\ast\mathcal{F}$ is quasi-coherent, with $\Gamma(X, \mathcal{F})$ as the global sections and $\Gamma(X_f, \mathcal{F})$ over $D(f)$. Second proof: in @lem:qcoh-extend take $\mathcal{L} = \mathcal{O}_X$. Part 1 says that the map is injective, and part 2 says that it is onto.
2. Not on $\operatorname{Spec}\mathbb{Z}$, since $\mathbb{Q}$ is not a finitely generated abelian group. Yes on $\operatorname{Spec}\mathbb{Q}$.
3. The sheaf $f_\ast\mathcal{O}$ is the skyscraper sheaf $k$ at the origin, the sheaf of $k[t]/(t)$. The ideal sheaf is free with the generator $t$. So its pullback is a vector space of dimension $1$.
4. They are the sheaves of the finitely generated subgroups of $\mathbb{Q}$, and these are the groups $\mathbb{Z}q$ with $q \in \mathbb{Q}$. The groups $\frac{1}{n!}\mathbb{Z}$ have the union $\mathbb{Q}$.
:::

::: answer chk:qcoh-ideals
1. The point is given by $x_0 = 0$. It does not lie in $U_0$, so $\mathcal{I}_x|_{U_0} = \mathcal{O}$. On $U_1$ it is the ideal $(x_0/x_1)$ of $k[x_0/x_1]$. Both are free of rank $1$.
2. It is $0$ only for $Z = X$, and $\mathcal{O}_X$ only for $Z = \varnothing$. This follows from the bijection of @thm:qcoh-closed.
3. It is $X \sqcup X$, because $\operatorname{Spec}(B \times B)$ is $\operatorname{Spec} B \sqcup \operatorname{Spec} B$ over each affine set $\operatorname{Spec} B$. For $\mathcal{A} = 0$ it is empty.
4. Each function on the punctured plane extends (@prop:aff-punctured), and the same holds over each $D(f)$, as in the solution of @exr:qcoh-many-extensions. So $j_\ast\mathcal{O}_U = \mathcal{O}_X$, and its relative spectrum is $X$. The theorem gives $U$ back only if $j$ is affine. It is not, since $U$ is not affine.
:::

::: answer chk:qcoh-fibres
1. The rank is $3$ at $(2)$, $2$ at $(3)$, and $1$ at all other points, also at the generic point. The open set is $D(6)$.
2. The rank is $1$ at the points with $x = 0$ and $0$ at the other points. So it is not constant, and the theorem says nothing.
3. Yes. The sets with $\operatorname{rk}_x\mathcal{F} = r$ are open and disjoint, and they cover $X$. Since $X$ is connected, only one of them is not empty. Now use the theorem.
4. The sheaf of $k[x, y]/(x^2, y)$. Its annihilator is $(x^2, y)$, and its support is the origin.
:::

::: answer chk:qcoh-proj
1. The sections are the quadratic forms in $x_0, \dots, x_3$ over $\mathbb{Z}$, a free module of rank $\binom{5}{2} = 10$. On $U_0$ we have $x_0x_1 = (x_1/x_0)\,x_0^2$.
2. On $U_0$ the element $x_0$ is a unit and kills $M$, so $M_{(x_0)} = 0$. On $U_1$ we get the part of degree $0$ of $k[x_1, 1/x_1]$, that is $k$. So $\widetilde{M}$ is the structure sheaf of the point $(0 : 1)$.
3. The sheaf $\mathcal{O}(-1)$ is locally free, so the new sequence is exact: $0 \to \mathcal{O}(-2) \to \mathcal{O}(-1) \to i_\ast\mathcal{O}_Z \to 0$. For the last term we used that $\mathcal{O}(-1)$ is free near the point $Z$. The sections of $\mathcal{O}(-1)$ are $0$, and the sections of $i_\ast\mathcal{O}_Z$ are $k$.
4. The module $S/(x_1) = k[x_0]$. All twists of the sheaf of a point are isomorphic to it, so $\Gamma_\ast$ has the dimension $1$ in each degree, also in the negative ones. It is $k[x_0, 1/x_0]$.
:::

::: answer chk:qcoh-serre
1. The ideal sheaf is isomorphic to $\mathcal{O}(-2)$, by multiplication with the form $x_0x_2 - x_1^2$. So the twist by $m$ is $\mathcal{O}(m - 2)$. It is globally generated exactly for $m \ge 2$.
2. All of them. Near $x$ the sheaf $\mathcal{O}(m)$ is free of rank $1$. So $\kappa(x)(m) \cong \kappa(x)$, and the section $1$ generates it.
3. Let the $s_i$ generate $\mathcal{F}$ and the $t_j$ generate $\mathcal{G}$. The germs of $s_i \otimes t_j$ generate $\mathcal{F}_x \otimes \mathcal{G}_x$, and this is the stalk of the tensor product by @eq:qcoh-tensor-stalk.
4. The twist by $m$ has the quotient $\mathcal{O}(m - d)$ for each $d \ge 1$. For $d > m$ this sheaf is not $0$ and has only the section $0$. A quotient of a globally generated sheaf is globally generated, so the twist by $m$ is not. The sums over $d \le D$ are coherent, and their twist by $D$ is globally generated. Their union is the whole sheaf.
:::

::: answer chk:qcoh-computing
1. The module is $k[x, y]/(x) \oplus k[x, y]/(y)$. The rank is $2$ at the origin, $1$ on the two axes without the origin, and $0$ elsewhere. Over $\mathbb{F}_p$ these are $1$, $2(p - 1)$ and $(p - 1)^2$ points.
2. The rank of $\Phi(x)$ is at most $m$. So the rank of the cokernel is at least $n - m$. It is equal to $n - m$ when the first $m$ rows are the identity matrix.
3. The module has the basis $1, x_0$. So the dimension is $1$ for $d = 0$ and $d = 1$, and $0$ otherwise. The sheaf is $0$, because a power of each $x_i$ kills $M$.
4. No. Take the matrix with the one entry $x^p - x$. It vanishes at all points of $\mathbb{F}_p^2$, so the cokernel has the rank $1$ there. At the generic point the rank is $0$. A locally free sheaf on the plane has a constant rank, because the plane is connected.
:::

## Exercises

::: solution exr:qcoh-z60
We have $\mathbb{Z}/60 = \mathbb{Z}/4 \oplus \mathbb{Z}/3 \oplus \mathbb{Z}/5$. The rank is $1$ at $(2)$, $(3)$ and $(5)$, and $0$ at all other points. A group with $60$ elements is the sum of a group with $4$ elements and $\mathbb{Z}/15$. The group with $4$ elements is $\mathbb{Z}/4$ with rank $1$ at $(2)$, or $\mathbb{Z}/2 \oplus \mathbb{Z}/2$ with rank $2$. So the only answer is $\mathbb{Z}/2 \oplus \mathbb{Z}/30$. In general the group is not determined: $\mathbb{Z}/8 \oplus \mathbb{Z}/2$ and $\mathbb{Z}/4 \oplus \mathbb{Z}/4$ both have $16$ elements and the rank $2$ at $(2)$.
:::

::: solution exr:qcoh-cubics
By @thm:qcoh-sections the monomials of degree $3$ are a basis: $x_0^3$, $x_0^2x_1$, $x_0^2x_2$, $x_0x_1^2$, $x_0x_1x_2$, $x_0x_2^2$, $x_1^3$, $x_1^2x_2$, $x_1x_2^2$, $x_2^3$. There are $\binom{5}{2} = 10$ of them. A cubic form vanishes at $(1 : 0 : 0)$ exactly when its coefficient at $x_0^3$ is $0$. So the dimension is $9$.
:::

::: solution exr:qcoh-cross-support
Both supports are the union of the two axes. The annihilator of $M$ is $(xy)$. The annihilator of $N$ is $(x) \cap (y) = (xy)$. The rank of $\widetilde{M}$ is $1$ on the axes and $0$ elsewhere. The rank of $\widetilde{N}$ is $2$ at the origin, $1$ at the other points of the axes and $0$ elsewhere. So the sheaves are not isomorphic, although the supports and the annihilators agree.
:::

::: solution exr:qcoh-pullback-z12
By part 3 of @prop:qcoh-tilde-rules we compute $B \otimes_{\mathbb{Z}} \mathbb{Z}/12 = B/12B$. The results are $\mathbb{F}_2$, $\mathbb{Z}/4$, $\mathbb{Z}[1/2]/12 = \mathbb{Z}/3$ and $0$.
:::

::: solution exr:qcoh-zero-fibres
1. If $\widetilde{M} = 0$, then all fibres are $0$. Conversely, the stalks $M_{\mathfrak{p}}$ are finitely generated, and $M_{\mathfrak{p}}/\mathfrak{p}M_{\mathfrak{p}} = 0$. By Nakayama's lemma $M_{\mathfrak{p}} = 0$ for all $\mathfrak{p}$. So $\widetilde{M} = 0$.
2. Each element of $\mathbb{Q}/\mathbb{Z}$ is killed by a positive integer, so $\mathbb{Q}/\mathbb{Z} \otimes \mathbb{Q} = 0$. Multiplication by a prime $p$ on $\mathbb{Q}/\mathbb{Z}$ is onto. So $\mathbb{Q}/\mathbb{Z} \otimes \mathbb{F}_p = (\mathbb{Q}/\mathbb{Z})/p(\mathbb{Q}/\mathbb{Z}) = 0$. The module is not $0$, so part 1 fails for modules that are not finitely generated.
:::

::: solution exr:qcoh-twists
1. The product gives a morphism $\mathcal{O}(e - d) \otimes \mathcal{O}(d) \to \mathcal{O}(e)$ (@prop:qcoh-twist). So a section $s$ of $\mathcal{O}(e - d)$ over an open set gives the morphism $u \mapsto su$. On $U_i$ a morphism $\mathcal{O}(d) \to \mathcal{O}(e)$ sends the basis $x_i^d$ to $ax_i^e$ for one function $a$. This is multiplication by $ax_i^{e - d}$. So the map $\mathcal{O}(e - d) \to \mathcal{H}om(\mathcal{O}(d), \mathcal{O}(e))$ is an isomorphism on each $U_i$.
2. Let $\mathcal{O}(d) \cong \mathcal{O}(e)$ with $d > e$. Tensor with $\mathcal{O}(-d)$ to get $\mathcal{O} \cong \mathcal{O}(e - d)$. The left side has the sections $A \ne 0$. The right side has only the section $0$, because $e - d < 0$ and $n \ge 1$. This is a contradiction.
3. For $d, e \ge 0$ it is onto: each monomial of degree $d + e$ is a product of a monomial of degree $d$ and one of degree $e$. If $d < 0$ or $e < 0$, then the left side is $0$. So the map is onto exactly when $\Gamma(\mathcal{O}(d + e)) = 0$, that is, when $d + e < 0$. In all, it is onto when $d, e \ge 0$ or $d + e < 0$.
:::

::: solution exr:qcoh-square-map
1. The morphism belongs to $k[t] \to k[x]$ with $t \mapsto x^2$. By part 3 of @prop:qcoh-tilde-rules $f_\ast\mathcal{O}$ is the sheaf of the $k[t]$-module $k[x]$. Each polynomial is $a(x^2) + b(x^2)x$ for exactly one pair $a, b$. So $1, x$ is a basis. Since $x \cdot 1 = x$ and $x \cdot x = t$, the matrix is
   $$ \begin{pmatrix} 0 & t \\ 1 & 0 \end{pmatrix} . $$
2. The skyscraper sheaf at $x = 0$ is the sheaf of $k[x]/(x)$. As a $k[t]$-module it is $k[t]/(t)$, the skyscraper sheaf at $t = 0$. For $x = 1$ we get $k[t]/(t - 1)$, the skyscraper sheaf at $t = 1$.
3. The sheaf $\mathcal{F}$ belongs to a finitely generated module $N$ over $k[x]$ (@prop:qcoh-finite-type). Its localizations are free, so $N$ has no torsion. By @cor:snf-torsion-free $N \cong k[x]^r$. So $f_\ast\mathcal{F} \cong (f_\ast\mathcal{O})^r$ is free of rank $2r$.
:::

::: solution exr:qcoh-extension-by-zero
1. The restriction maps of $\mathcal{O}_X$ respect the ideals $\mathcal{J}(V)$, because $V' \subseteq V \subseteq U$ gives $V' \subseteq U$. So $\mathcal{J}$ is a presheaf of ideals. Let $V = \bigcup V_i$ with nonempty $V_i$, and let $s \in \mathcal{O}_X(V)$ have restrictions $s_i \in \mathcal{J}(V_i)$. We have to show $s \in \mathcal{J}(V)$. If $V \subseteq U$, this holds by the definition. If not, then some $V_i$ is not contained in $U$, so $s_i = 0$. The line is integral, so $s = 0$. Hence $\mathcal{J}$ is a subsheaf. The stalk at $x \in U$ is $\mathcal{O}_{X, x}$. A point $x \notin U$ has no neighbourhood inside $U$, so the stalk is $0$.
2. The space $X$ is affine, and $\mathcal{J}(X) = 0$ because $X \not\subseteq U$. If $\mathcal{J}$ were quasi-coherent, it would be $0$ by @thm:qcoh-affine. But its stalks on $U$ are not $0$.
3. For $V \subseteq U$ we have $V \cap Z = \varnothing$, so $\mathcal{I}_Z(V) = \mathcal{O}_X(V) = \mathcal{J}(V)$. For other $V$ we have $\mathcal{J}(V) = 0$.
:::

::: solution exr:qcoh-onto-iso
1. This can be tested on affine open sets $V = \operatorname{Spec} A$ on which both sheaves are free. There $\varphi$ is a square matrix $P$ over $A$ with $r$ rows. The map $A^r \to A^r$ is onto (@cor:qcoh-sections-exact). Choose preimages of the basis vectors. They are the columns of a matrix $Q$ with $PQ = 1$. So $\det P \cdot \det Q = 1$, the determinant of $P$ is a unit, and $P$ is invertible.
2. The multiplication by $2$ on $\mathcal{O}$ over $\operatorname{Spec}\mathbb{Z}$ is injective and not onto. For infinite rank take the shift on $\mathcal{O}^{(\mathbb{N})}$ over a nonempty scheme, $(a_0, a_1, a_2, \dots) \mapsto (a_1, a_2, \dots)$. It is onto, and its kernel is $\mathcal{O}$.
:::

::: solution exr:qcoh-lean
Mathlib has the functor `tilde.functor R` from $R$-modules to sheaves of modules on $\operatorname{Spec} R$, and it is additive. An additive functor keeps finite direct sums, and the line with `have` gives this for two objects. Then `Functor.mapBiprod` is the isomorphism for the direct sum `M ⊞ N`.

```lean
import Mathlib.AlgebraicGeometry.Modules.Tilde

open CategoryTheory AlgebraicGeometry Limits

universe u

noncomputable example (R : CommRingCat.{u}) (M N : ModuleCat.{u} R) :
    (tilde.functor R).obj (M ⊞ N) ≅
      (tilde.functor R).obj M ⊞ (tilde.functor R).obj N :=
  have := preservesBinaryBiproducts_of_preservesBiproducts (tilde.functor R)
  (tilde.functor R).mapBiprod M N
```

On paper: over $D(f)$ the sections are $(M \oplus N)_f = M_f \oplus N_f$, and this isomorphism respects the restriction maps.
:::

::: solution exr:qcoh-random-strata
1. Fix a point $v = (x, y)$. The map $(a, b, c) \mapsto a + bx + cy$ from $\mathbb{F}_p^3$ to $\mathbb{F}_p$ is linear and onto. So each value is taken $p^2$ times. If $\Phi$ goes through all matrices, then $\Phi(v)$ goes through all $p^{mn}$ matrices over $\mathbb{F}_p$, each the same number of times. So the part of the $\Phi$ with rank $n - r$ at $v$ is $N_{n - r}/p^{mn}$. The sum over the $p^2$ points is the claim. The points are not independent, but an average of a sum is the sum of the averages.
2. There is one matrix of rank $0$. An invertible matrix has a first column that is not $0$, and a second column that is no multiple of the first. So $N_2 = (p^2 - 1)(p^2 - p)$, and $N_1 = p^4 - 1 - N_2 = (p^2 - 1)(p + 1)$. The averages for the ranks $0, 1, 2$ are $N_2/p^2$, $N_1/p^2$ and $1/p^2$:

   | $p$ | rank $0$ | rank $1$ | rank $2$ |
   | --- | --- | --- | --- |
   | $3$ | $5.333$ | $3.556$ | $0.111$ |
   | $5$ | $19.200$ | $5.760$ | $0.040$ |
   | $7$ | $41.143$ | $7.837$ | $0.020$ |

3. The function `TestRandom` in `examples/G13/modules` does this with the function `Strata`. One run with a fixed seed gave these means:

   | $p$ | rank $0$ | rank $1$ | rank $2$ |
   | --- | --- | --- | --- |
   | $3$ | $5.346$ | $3.534$ | $0.121$ |
   | $5$ | $19.241$ | $5.715$ | $0.044$ |
   | $7$ | $41.167$ | $7.811$ | $0.022$ |

   All of them are close to the averages of part 2.
:::

::: solution exr:qcoh-hom
1. The claim is local. So let $\mathcal{O}_X^m \to \mathcal{O}_X^n \to \mathcal{F} \to 0$ be exact. A morphism from $\mathcal{F}$ to $\mathcal{G}$ over an open set is a morphism from $\mathcal{O}^n$ whose composition with $\mathcal{O}^m \to \mathcal{O}^n$ is $0$. A morphism $\mathcal{O}^n \to \mathcal{G}$ is a family of $n$ sections. So
   $$ 0 \to \mathcal{H}om(\mathcal{F}, \mathcal{G}) \to \mathcal{G}^n \to \mathcal{G}^m $$
   is exact. The kernel of a morphism of quasi-coherent sheaves is quasi-coherent (@prop:qcoh-operations).
2. On a locally Noetherian scheme a coherent sheaf is of finite presentation. By part 1 the sheaf is locally a quasi-coherent submodule of the coherent sheaf $\mathcal{G}^n$. So it is coherent.
3. A morphism $\mathcal{O}^{(\mathbb{N})} \to \mathcal{O}$ over $D(f)$ is a sequence of elements of $\mathbb{Z}[1/f]$. So the sections over $X$ are $P = \prod_{\mathbb{N}}\mathbb{Z}$, and the sections over $D(2)$ are $\prod_{\mathbb{N}}\mathbb{Z}[1/2]$. The sequence $(1/2^n)_n$ is not in $P[1/2]$, because no power of $2$ clears all denominators. By part 3 of @thm:qcoh-affine the sheaf is not quasi-coherent.
:::

::: solution exr:qcoh-projection-formula
1. The identity of $f_\ast\mathcal{F}$ belongs to a morphism $f^\ast f_\ast\mathcal{F} \to \mathcal{F}$ (@prop:qcoh-adjunction). So we have
   $$ f^\ast(f_\ast\mathcal{F} \otimes \mathcal{E}) \cong f^\ast f_\ast\mathcal{F} \otimes f^\ast\mathcal{E} \to \mathcal{F} \otimes f^\ast\mathcal{E} , $$
   and the adjunction gives the morphism. It sends $s \otimes e$ to $s \otimes f^\ast e$. To see that it is an isomorphism we may replace $Y$ by an open set on which $\mathcal{E}$ is free, and $X$ by its preimage. Both sides commute with finite direct sums in $\mathcal{E}$. So we may take $\mathcal{E} = \mathcal{O}_Y$, and then the morphism is the identity of $f_\ast\mathcal{F}$.
2. Let $\mathcal{F} = \mathcal{O}$. We have $f_\ast\mathcal{O} = \mathcal{O}$, since the functions on $\mathbb{P}^n_{A_g}$ are $A_g$ for each $g \in A$ (@prop:schm-projective-functions). So $f_\ast f^\ast\widetilde{P} \cong \widetilde{P}$, and the sections are $P$.
3. Here $j_\ast\mathcal{O}_U = \mathcal{O}$ (question 4 of @sec:qcoh-ideals). So the left side is $\kappa(0) \ne 0$. The restriction of $\kappa(0)$ to $U$ is $0$. So the right side is $0$. The sheaf $\kappa(0)$ is not locally free.
:::

::: solution exr:qcoh-infinite-union
1. Over $D(f)$ the sections of $f_\ast\mathcal{O}_X$ are $\prod_n \mathbb{Z}[1/f]$. As in the solution of @exr:qcoh-hom, the sequence $(1/2^n)_n$ over $D(2)$ is not in $\left(\prod_n \mathbb{Z}\right)[1/2]$. So the sheaf is not quasi-coherent.
2. The morphism is not quasi-compact, since the preimage $X$ of the affine scheme $\operatorname{Spec}\mathbb{Z}$ is an infinite disjoint union of nonempty open sets. It is quasi-separated: for affine open sets $V, W \subseteq X$ each $V \cap X_n$ and $W \cap X_n$ is affine, only finitely many of them are not empty, and the intersection of affine open sets of $\operatorname{Spec}\mathbb{Z}$ is affine.
3. Yes. The sections over $\operatorname{Spec}\mathbb{Z}$ are $M = \prod_n \mathbb{Z}/2$. For even $f \neq 0$ the sections over $D(f)$ are $0$, and $M_f = 0$ too. For odd $f$ both are $M$, because $f$ acts as the identity on $\mathbb{Z}/2$. For $f = 0$ both are $0$. So the condition of @thm:qcoh-affine holds for the sets $D(f)$, and the sheaf is $\widetilde{M}$. So the hypothesis of @thm:qcoh-direct-image is not necessary for each single sheaf.
:::

::: solution exr:qcoh-large-degrees
1. All degrees in $S$ are at least $0$. So $S_cM_d \subseteq M_{c + d} \subseteq M_{\ge e}$ for $d \ge e$. The functor to sheaves is exact, so the sheaf of $M_{\ge e}$ is a submodule of $\widetilde{M}$. On $U_i$ a section $m/x_i^d$ with $m \in M_d$ is also $x_i^rm/x_i^{d + r}$, and $x_i^rm \in M_{\ge e}$ for $d + r \ge e$. So both have the same sections over $U_i$.
2. If $M_d = 0$ for $d \ge e$, then $M_{\ge e} = 0$, and $\widetilde{M} = 0$ by part 1. Conversely, let $\widetilde{M} = 0$, so $M_{(x_i)} = 0$ for all $i$. The part of degree $d$ of $M_{x_i}$ is $x_i^dM_{(x_i)}$, so $M_{x_i} = 0$. Let $m_1, \dots, m_q$ be homogeneous generators of $M$ of the degrees $d_1, \dots, d_q$. There is one $r \ge 1$ with $x_i^rm_l = 0$ for all $i$ and $l$. Each element of $M_d$ is a combination over $A$ of products $x^am_l$ with $|a| = d - d_l$. If $d - d_l > (n + 1)(r - 1)$, then some exponent in $a$ is at least $r$, and the product is $0$. So $M_d = 0$ for all large $d$.
3. The ideals $(x_0)$ and $(x_0^2, x_0x_1)$ agree in all degrees $d \ge 2$, and they differ in degree $1$. Both give the point $(0 : 1)$. For the second claim let $M = \bigoplus_{e \ge 0} S/(x_0, \dots, x_n)$, where the summand with the number $e$ is put into the degree $e$. Each $x_i$ kills $M$, so $\widetilde{M} = 0$. But $M_d = A$ for all $d \ge 0$, and this is not $0$ for $A \ne 0$.
:::

::: solution exr:qcoh-many-extensions
1. Let $\mathfrak{m} = (x, y)$. For each $n \ge 0$ the sheaf of the ideal $\mathfrak{m}^n$ is coherent. On $D(x)$ and on $D(y)$ the ideal contains a unit, so the restriction to $U$ is $\mathcal{O}_U$. The fibre at the origin is $\mathfrak{m}^n/\mathfrak{m}^{n + 1}$, with the basis of the $n + 1$ monomials of degree $n$. So the ranks at the origin are different, and no two of the sheaves are isomorphic.
2. The adjunction gives a morphism $\mathcal{E} \to j_\ast(\mathcal{E}|_U)$. It is local on $X$ whether this is an isomorphism, so we may restrict to a set $D(f)$ on which $\mathcal{E}$ is free. By finite direct sums the case $\mathcal{E} = \mathcal{O}$ is enough. Then the claim is $\mathcal{O}(D(f) \cap U) = A_f$ with $A = k[x, y]$. The set $D(f) \cap U$ is $D(fx) \cup D(fy)$. So the sections are $A_{fx} \cap A_{fy}$ in the field $k(x, y)$. Let $a/x^n = b/y^m$ with $a, b \in A_f$. Then $y^ma = x^nb$ in the unique factorization domain $A_f$. In it $x$ is a prime or a unit, and it does not divide $y$ if it is a prime. So $x^n$ divides $a$, and the element lies in $A_f$.

   If $\mathcal{E}$ and $\mathcal{E}'$ are two extensions of one sheaf $\mathcal{G}$ on $U$, both locally free of finite rank, then both are isomorphic to $j_\ast\mathcal{G}$.
:::

::: hint exr:qcoh-curve-splitting
For part 3 construct a morphism $\mathcal{F} \to i_{z\ast}T_z$ from a linear map on the stalks at $z$. The local rings at the closed points are discrete valuation rings, and there the torsion splits off.
:::

::: solution exr:qcoh-curve-splitting
A closed point $z$ is not the generic point $\eta$. So $\mathcal{O}_{X, z}$ is a Noetherian domain that is integrally closed, and its dimension is $1$. By @thm:dede-dvr it is a discrete valuation ring, and so it is a principal ideal domain.

1. Let $U = \operatorname{Spec} A$ and $M = \Gamma(U, \mathcal{F})$. An element $m \in M$ is torsion if $am = 0$ for some $a \ne 0$ in $A$. The torsion elements form a submodule $M'$. For $f \ne 0$ we have $(M_f)' = (M')_f$: if $a/f^i$ kills $m/f^j$ and $a \ne 0$, then $f^lam = 0$ for some $l$, so $m \in M'$. Let $\mathcal{T}(V)$ be the set of the sections of $\mathcal{F}$ over $V$ with the germ $0$ at $\eta$, for $V$ open and not empty. This is a subsheaf, and on an affine $U$ it is the torsion submodule. So $\mathcal{T}$ is quasi-coherent by part 3 of @thm:qcoh-affine. It is coherent, since $X$ is Noetherian. In the same way $\mathcal{T}_x$ is the torsion of $\mathcal{F}_x$ for each point $x$. So the stalks of $\mathcal{F}/\mathcal{T}$ are finitely generated without torsion. At $\eta$ the stalk is a vector space, and at $z$ it is a module over a principal ideal domain, so it is free by @cor:snf-torsion-free. By @prop:qcoh-free-modules $\mathcal{F}/\mathcal{T}$ is locally free.
2. We have $\mathcal{T}_\eta = 0$. So the support of $\mathcal{T}$ is a closed set without $\eta$ (@thm:qcoh-semicontinuous). It has finitely many irreducible components, and since $\dim X = 1$ each of them is a closed point. Let $z_1, \dots, z_q$ be these points. The maps to the germs give a morphism from $\mathcal{T}$ to the direct sum of the $i_{z_l\ast}T_{z_l}$. The stalk of the skyscraper sheaf at $z_l$ is $T_{z_l}$ at $z_l$ and $0$ elsewhere, because $z_l$ is closed. So the morphism is an isomorphism on all stalks.
3. By @cor:snf-torsion-split there is a linear map $r_z : \mathcal{F}_z \to T_z$ that is the identity on $T_z$. For each open $V$ that contains $z$ the map $s \mapsto r_z(s_z)$ gives a morphism $\mathcal{F} \to i_{z\ast}T_z$. The sum over $z_1, \dots, z_q$ is a morphism $r : \mathcal{F} \to \mathcal{T}$ by part 2. It is the identity on $\mathcal{T}$, since it is so on the stalks. Hence $\mathcal{F} = \mathcal{T} \oplus \ker r$, and $\ker r \cong \mathcal{F}/\mathcal{T}$.
4. Let $A = k[t^2, t^3]$ and $\mathfrak{m} = (t^2, t^3)$. The sheaf of $\mathfrak{m}$ has no torsion. At the generic point it has the rank $1$. The fibre at the point of $\mathfrak{m}$ is $\mathfrak{m}/\mathfrak{m}^2$, with $\mathfrak{m}^2 = (t^4, t^5, t^6)$. So the rank is $2$ there, and the sheaf is not locally free.
:::

::: hint exr:qcoh-line-bundles-sum
In part 4 assume a relation $\sum c_i s^{d_i}e_i \in sM_1$. Choose $l$ with $c_l \ne 0$ and $d_l$ as large as possible, and replace $e_l$ by $\sum c_i t^{d_l - d_i}e_i$.
:::

::: solution exr:qcoh-line-bundles-sum
1. The ring $\Gamma(U_0, \mathcal{O}) = k[t]$ is a principal ideal domain. The module $M_0$ is finitely generated (@prop:qcoh-finite-type), and its localizations are free of rank $r$. So it has no torsion, and by @cor:snf-torsion-free it is free. The same holds for $M_1$ over $k[s]$. Also $L = M_0[1/t] = M_1[1/s]$ is free of rank $r$ over $R = k[t, 1/t]$.
2. Since $e \in M_1[1/s]$, we have $s^de \in M_1$ for all large $d$. If $s^de \in M_1$, then also $s^{d + 1}e \in M_1$. Let $e$ have the coordinates $u_1, \dots, u_r \in R$ in a basis of $M_1$. Some $u_i$ is not $0$. If $d$ is negative and $|d|$ is large, then $s^du_i$ is not in $k[s]$. So there is a least $d$.
3. Let $g_1, \dots, g_r$ be a basis of $M_1$. Let $C$ be the matrix over $R$ that writes $e_1, \dots, e_r$ in it. Both families are bases of $L$ over $R$. So $\det C$ is a unit of $R$, that is, $\det C = cs^{N}$ with $c \in k^\times$ and $N \in \mathbb{Z}$. For another basis of $M_0$ the determinant changes by a unit of $k[t]$, an element of $k^\times$. So $N$ does not depend on the basis. The elements $h_i = s^{d_i}e_i$ lie in $M_1$, and their matrix has entries in $k[s]$ and the determinant $cs^{N + \sum d_i}$. So $\sum d_i \ge -N$ for each basis. A nonempty set of integers with a lower bound has a least element.
4. Assume that $\sum c_ih_i \in sM_1$ with $c_i \in k$, not all $0$. Choose $l$ with $c_l \ne 0$ such that $d_l$ is as large as possible among the $d_i$ with $c_i \ne 0$. Let
   $$ e_l' = \sum_{c_i \neq 0} c_i\,t^{d_l - d_i}\,e_i . $$
   The exponents are at least $0$, so $e_l' \in M_0$. The coefficient of $e_l$ is $c_l \ne 0$. So $e_l'$ and the other $e_i$ are a basis of $M_0$. But $s^{d_l}e_l' = \sum c_is^{d_i}e_i \in sM_1$, so $s^{d_l - 1}e_l' \in M_1$ and $\delta(e_l') < d_l$. The new basis has a smaller sum, a contradiction. So the $h_i$ are independent in $M_1/sM_1$, a vector space of dimension $r$ over $k$. Hence the matrix of the $h_i$ is invertible at $s = 0$. Its determinant $cs^{N + \sum d_i}$ is not $0$ at $s = 0$, so $N + \sum d_i = 0$, and the determinant is the constant $c \ne 0$. So $h_1, \dots, h_r$ is a basis of $M_1$.
5. *Existence.* On $U_0$ the sheaf $\mathcal{E}$ has the basis $e_i$, and on $U_1$ the basis $s^{d_i}e_i = t^{-d_i}e_i$. So it is the direct sum of the submodules $\mathcal{L}_i$ that these elements generate. The sheaf $\mathcal{O}(m)$ has the basis $x_0^m$ on $U_0$ and $x_1^m = t^mx_0^m$ on $U_1$. So $\mathcal{L}_i \cong \mathcal{O}(-d_i)$, and $m_i = -d_i$.

   *Uniqueness.* By @thm:qcoh-sections the dimension of $\Gamma(\mathbb{P}^1_k, \mathcal{E}(j))$ is $h(j) = \sum_i \max(m_i + j + 1, 0)$. For $g(u) = \max(u + 1, 0)$ the number $g(u) - 2g(u - 1) + g(u - 2)$ is $1$ for $u = 0$, and $0$ for all other integers $u$. So $h(j) - 2h(j - 1) + h(j - 2)$ is the number of the $i$ with $m_i = -j$. The sheaf determines $h$, and $h$ determines the $m_i$ up to their order.
:::
