---
title: Solutions
---

## Check yourself

::: answer chk:mrt-matrices
1. The module $R$ itself: the column module $R^3$ is $M^3$ for $M = R$.
2. Six. By @ex:mrt-lattices there are $q + 3$ left ideals for $q = 3$: $0$, the whole ring, and one for each of the four lines of $\mathbb{F}_3^2$.
3. With $M = R^2$, the module $M^2$ is the set of $2 \times 2$ matrices with rows in $R^2$, so it is $M_2(R)$ as a left module over itself.
:::

::: answer chk:mrt-equivalences
1. $GF(f) = \eta_{M'} f \eta_M^{-1}$, so $F(f) = 0$ gives $f = 0$.
2. Simple and finitely generated are Morita invariant, by @thm:mrt-keeps. Free is not, by @prop:mrt-free-not-kept. Dimension $2$ is not: $k^2$ goes to $M_2(k)$, of dimension $4$.
3. The module $(k^3)^3$, which is $M_3(k)$ as a left module over itself.
:::

::: answer chk:mrt-progenerators
1. No. Each map $\mathbb{Z}/3 \to \mathbb{Z}$ is $0$, since $\mathbb{Z}$ has no element of order $3$. So no sum of copies of $\mathbb{Z}/3$ maps onto $\mathbb{Z}$.
2. Yes: $E_{ij} = E_{i2}E_{22}E_{2j}$ for all $i, j$.
3. $\operatorname{End}_R(R) \cong (1R1)^{\mathrm{op}} = R^{\mathrm{op}}$, which is @thm:lmod-end-of-r.
:::

::: answer chk:mrt-theorem
1. $\operatorname{End}_R(R^2)^{\mathrm{op}} \cong M_2(R^{\mathrm{op}})^{\mathrm{op}} \cong M_2(R)$.
2. Step 1: $\operatorname{Hom}_R(P, -)$ commutes with infinite direct sums because $P$ is finitely generated.
3. No. The ring is commutative, so $ReR = Re = k \times 0$, which does not contain $(0, 1)$.
:::

::: answer chk:mrt-invariants
1. No. Their centers $\mathbb{Q} \times \mathbb{Q}$ and $\mathbb{Q}$ are not isomorphic, since $\mathbb{Q}$ has no idempotent other than $0$ and $1$. Use @thm:mrt-center.
2. $M_3(\mathbb{Q} \times \mathbb{Q}) \sim \mathbb{Q} \times \mathbb{Q}$, so the center is isomorphic to $\mathbb{Q} \times \mathbb{Q}$: the scalar matrices with entries in $\mathbb{Q} \times \mathbb{Q}$.
3. Four, as many as $\mathbb{Z}/6$ has, by @prop:mrt-ideals: $0$, $2\mathbb{Z}/6$, $3\mathbb{Z}/6$ and $\mathbb{Z}/6$.
:::

::: answer chk:mrt-basic
1. $\mathbb{H}$: with $e = E_{11}$, the ring $eM_4(\mathbb{H})e$ is $\mathbb{H}E_{11}$.
2. Yes. The modules $(k \times k)e_1$ and $(k \times k)e_2$ are not isomorphic, since $e_1$ acts as $1$ on the first and as $0$ on the second.
3. Yes, $M_1(M_2(\mathbb{H})) \cong M_2(\mathbb{H})$; they are also Morita equivalent over $\mathbb{R}$ by @thm:mrt-matrix.
:::

## Exercises

::: solution exr:mrt-simple-modules
By @thm:mrt-matrix each module is $M^3$ with $M$ a vector space over $\mathbb{Q}$, and $M^3$ is simple exactly when $M$ is, that is, when $\dim M = 1$. So $\mathbb{Q}^3$ is the only simple module. As a left module, $M_3(\mathbb{Q}) = M^3$ with $M = \mathbb{Q}^3$, the matrices with rows in $\mathbb{Q}^3$. Its submodules are the $L^3$, the matrices with rows in a subspace $L$. So the simple left ideals are the sets $\{cv^{\mathsf{T}} : c \in \mathbb{Q}^3\}$, one for each line $\mathbb{Q}v^{\mathsf{T}}$ of row vectors, and there are infinitely many.
:::

::: solution exr:mrt-center-matrix
The matrix $AE_{ij}$ has column $j$ equal to column $i$ of $A$ and $0$ elsewhere, and $E_{ij}A$ has row $i$ equal to row $j$ of $A$. If they are equal for all $i, j$, then $a_{ki} = 0$ for $k \neq i$ and $a_{ii} = a_{jj}$. So the center is the set of the $aI$ with $a \in \mathbb{Z}$, isomorphic to $\mathbb{Z} = Z(\mathbb{Z})$, as @thm:mrt-center predicts for $M_n(\mathbb{Z}) \sim \mathbb{Z}$.
:::

::: solution exr:mrt-z2-columns
The column module $\mathbb{Z}^2$ is $SE_{11}$, the matrices with second column $0$, for $S = M_2(\mathbb{Z})$. By @ex:mrt-matrix-progenerator, $E_{11}$ is full, so $SE_{11}$ is a progenerator, and $\operatorname{End}_S(SE_{11}) \cong (E_{11}SE_{11})^{\mathrm{op}} \cong \mathbb{Z}$. A free $S$-module $S^{(I)}$ is a free abelian group of rank $4|I|$, or of infinite rank. The group $\mathbb{Z}^2$ has rank $2$, so it is not free over $S$.
:::

::: solution exr:mrt-count-f3
$N = M^2$ for $M = \mathbb{F}_3^3$, the module of rows, so by @thm:mrt-matrix its submodules are the $L^2$ for the subspaces $L$ of $\mathbb{F}_3^3$. There are $1 + 13 + 13 + 1 = 28$: the space $0$, the $(27 - 1)/2 = 13$ lines, the $13$ planes and the whole space.
:::

::: solution exr:mrt-two-units
$e$ is an idempotent, and $E_{11} = E_{11}eE_{11}$ lies in $SeS$. By @ex:mrt-matrix-progenerator, $SE_{11}S = S$, so $SeS = S$. The ring $eSe$ is the set of matrices with entries $0$ outside the top left $2 \times 2$ block, which is $M_2(R)$. @cor:mrt-corner gives $M_3(R) \sim M_2(R)$ by $N \mapsto eN$. For $N = R^3$, $eN$ is the set of the columns $(a, b, 0)$, the column module $R^2$ over $M_2(R)$.
:::

::: solution exr:mrt-basic-product
The primitive idempotents $(E_{ii}, 0)$ all give the column module $k^2$, and the $(0, E_{jj})$ give $k^3$; the two are not isomorphic, since $(1, 0)$ acts as $1$ on the first and $0$ on the second. So take $e = (E_{11}, E_{11})$. Then $eRe = kE_{11} \times kE_{11} \cong k \times k$.
:::

::: solution exr:mrt-k-kk
An equivalence $F$ maps simple modules to simple modules (@thm:mrt-keeps). If $FM \cong FM'$, then $M \cong GFM \cong GFM' \cong M'$, and each simple $S$-module $N$ is $F$ of the simple module $G(N)$, up to isomorphism. So $F$ gives a bijection between the classes of simple modules. A simple $k$-module has dimension $1$, so there is one class. A simple $(k \times k)$-module $M$ is $e_1M \oplus e_2M$, so it is $k \times 0$ or $0 \times k$, and these are not isomorphic, since $e_1$ acts as $1$ on the first and as $0$ on the second. So there are two classes, and $k \not\sim k \times k$.
:::

::: solution exr:mrt-z6
By @prop:proj-crt-summands, $R = 3R \oplus 4R$ with $3R \cong \mathbb{Z}/2$ and $4R \cong \mathbb{Z}/3$. So $\mathbb{Z}/2$ is a summand of $R$, finitely generated and projective. Each map $(\mathbb{Z}/2)^n \to R$ has image in the elements $x$ with $2x = 0$, that is, in $\{0, 3\}$. So it is not onto, and $\mathbb{Z}/2$ is not a generator. The ring $R \cong \mathbb{F}_2 \times \mathbb{F}_3$ is semisimple, and by @prop:mrt-semisimple and its proof the progenerators are $(\mathbb{Z}/2)^a \oplus (\mathbb{Z}/3)^b$ with $a, b \geq 1$. For $a = 2$, $b = 1$, the ring is $M_2(\mathbb{F}_2) \times \mathbb{F}_3$, since each map between $\mathbb{Z}/2$ and $\mathbb{Z}/3$ is $0$.
:::

::: solution exr:mrt-t3
The main step is $E_{ai}E_{ii}E_{ib} = E_{ab}$, where $E_{ai} \in \Lambda$ needs $a \leq i$ and $E_{ib} \in \Lambda$ needs $i \leq b$. So $\Lambda E_{ii}\Lambda$ is spanned by the $E_{ab}$ with $a \leq i \leq b$:

- $\Lambda E_{11}\Lambda$: $E_{11}, E_{12}, E_{13}$, the first row;
- $\Lambda E_{22}\Lambda$: $E_{12}, E_{13}, E_{22}, E_{23}$;
- $\Lambda E_{33}\Lambda$: $E_{13}, E_{23}, E_{33}$, the third column;
- $\Lambda(E_{11} + E_{33})\Lambda = \Lambda E_{11}\Lambda + \Lambda E_{33}\Lambda$, spanned by all $E_{ab}$ except $E_{22}$.

For $e = \sum_{i \in I} E_{ii}$, each $E_{ii} = E_{ii}eE_{ii}$ with $i \in I$ lies in $\Lambda e\Lambda$, so $\Lambda e\Lambda = \sum_{i \in I} \Lambda E_{ii}\Lambda$. It contains $E_{jj}$ only for $j \in I$, so only $e = 1$ is full. The modules $\Lambda E_{jj}$ have dimensions $1$, $2$, $3$, so no two are isomorphic. Each is indecomposable, since $\operatorname{End}(\Lambda E_{jj}) \cong (E_{jj}\Lambda E_{jj})^{\mathrm{op}} = k$ has no idempotent other than $0$ and $1$. So $\Lambda$ is basic.
:::

::: solution exr:mrt-converse
$S$ is a finitely generated projective $S$-module, so $P = G(S)$ is finitely generated and projective by @thm:mrt-keeps. The module $F(R)$ is finitely generated and projective, so it is a summand of some $S^n$. Then $R \cong GF(R)$ is a summand of $G(S^n) \cong P^n$, by part 5 of @thm:mrt-keeps, and $P$ is a generator. Since $F$ is fully faithful, $\operatorname{End}_R(P) \cong \operatorname{End}_S(FG(S)) \cong \operatorname{End}_S(S) \cong S^{\mathrm{op}}$, by $\varepsilon_S$ and @thm:lmod-end-of-r. Finally
$$ \operatorname{Hom}_R(GS, M) \cong \operatorname{Hom}_S(FGS, FM) \cong \operatorname{Hom}_S(S, FM) \cong FM , $$
by $f \mapsto F(f)\varepsilon_S^{-1}(1)$. Each step is natural in $M$, and it is $S$-linear for the action of $S$ through $S \cong \operatorname{End}_R(P)^{\mathrm{op}}$.
:::

::: solution exr:mrt-artinian
Let $F$, $G$ be an equivalence between $R\text{-Mod}$ and $S\text{-Mod}$, and let $R$ be left Artinian. The module $G(S)$ is finitely generated and projective (@thm:mrt-keeps), so it is a summand of some $R^n$. Then $S \cong FG(S)$ is a summand of $F(R^n)$. The module $R^n$ is Artinian, so $F(R^n)$ is Artinian by @thm:mrt-keeps, and so is its summand $S$. So $S$ is left Artinian. The same steps work for Noetherian.
:::

::: solution exr:mrt-local
By @thm:mrt-morita and @exr:mrt-converse, the rings Morita equivalent to $R$ are the rings $\operatorname{End}_R(P)^{\mathrm{op}}$ with $P$ a progenerator. The main step: by @prop:jrad-local-free, $P$ is free, $P \cong R^n$, and $n \geq 1$ since $0$ is not a generator. Then @thm:lmod-end-free and the transpose give $\operatorname{End}_R(R^n)^{\mathrm{op}} \cong M_n(R^{\mathrm{op}})^{\mathrm{op}} \cong M_n(R)$.
:::

::: solution exr:mrt-trace
1. The image of an $R$-linear map $f \colon P \to R$ is a left ideal, and $x \mapsto f(x)r$ is $R$-linear with image $f(P)r$. So $\tau(P)$ is a two-sided ideal. If $P$ is a generator, a surjective map $P^n \to R$ has image in $\tau(P)$, so $\tau(P) = R$. If $\tau(P) = R$, then $1 = \sum_{i=1}^n f_i(p_i)$, and $(x_i) \mapsto \sum_i f_i(x_i)$ maps $P^n$ onto $R$. So $P$ is a generator by @lem:mrt-generator.
2. $P$ is a summand of a free module $R^{(I)}$. Let $f_i \colon P \to R$ be the coordinates of the inclusion, and $p_i \in P$ the projection of the basis vector $e_i$. Then $x = \sum_i f_i(x)p_i$ for $x \in P$, a finite sum, with each $f_i(x) \in \tau(P)$. So $P \subseteq \tau(P)P \subseteq P$.
3. $\mathbb{Z}/2 \cong Re$ with the idempotent $e = 3$, as $9 = 3$ in $\mathbb{Z}/6$. The maps $Re \to R$ are $x \mapsto xc$ with $c \in eR$, by @prop:mrt-full-idempotent, so $\tau(\mathbb{Z}/2) = ReR = 3R = \{0, 3\}$.
:::

::: solution exr:mrt-basic-unique
The ring $R$ has finite length by @thm:jrad-hopkins-levitzki. By @thm:flen-krull-schmidt, two decompositions $R = \bigoplus Re_i = \bigoplus Rf_j$ into principal indecomposable modules have the same classes with the same multiplicities. So for two choices $e$ and $e'$, the modules $Re$ and $Re'$ are both sums of one module from each class, and $Re \cong Re'$. By @prop:mrt-full-idempotent, $eRe \cong \operatorname{End}_R(Re)^{\mathrm{op}} \cong \operatorname{End}_R(Re')^{\mathrm{op}} \cong e'Re'$.

Let $F \colon R\text{-Mod} \to S\text{-Mod}$ be an equivalence of left Artinian rings. Over a left Artinian ring, which has finite length by @thm:jrad-hopkins-levitzki, the indecomposable finitely generated projective modules are the principal indecomposable modules up to isomorphism, by @thm:flen-krull-schmidt applied to the summands of $R^n$. By @thm:mrt-keeps, $F$ maps these modules for $R$ to these modules for $S$, and it is a bijection on classes, as in @exr:mrt-k-kk. So $F(Re) \cong Sf$, where $f$ is a choice of idempotent for $S$ as in @thm:mrt-basic. Then $eRe \cong \operatorname{End}_R(Re)^{\mathrm{op}} \cong \operatorname{End}_S(Sf)^{\mathrm{op}} \cong fSf$.
:::

::: solution exr:mrt-morita1958
For a left $R$-module $M$, $\operatorname{Hom}_R(M, P)$ is a right $S$-module with $(f \cdot s)(m) = s(f(m))$. Here $\operatorname{Hom}_R(R, P) \cong P_S$ by $f \mapsto f(1)$, and $\operatorname{Hom}_R(P, P) = S_S$.

1. $R$ is a summand of $P^n$, so $P_S = \operatorname{Hom}_R(R, P)$ is a summand of $\operatorname{Hom}_R(P^n, P) \cong S^n$: finitely generated and projective. $P$ is a summand of $R^m$, so $S_S = \operatorname{Hom}_R(P, P)$ is a summand of $\operatorname{Hom}_R(R^m, P) \cong P^m$, and $P_S$ is a generator.
2. The main step is the map $\alpha_M \colon M \to \operatorname{Hom}_S(\operatorname{Hom}_R(M, P), P)$, $m \mapsto (f \mapsto f(m))$. It is natural and additive in $M$, and $\alpha_R$ is $r \mapsto (p \mapsto rp)$ under $\operatorname{Hom}_R(R, P) \cong P$. For $M = P$ the target is $\operatorname{Hom}_S(S_S, P_S) \cong P$ by $\varphi \mapsto \varphi(1)$, and $\alpha_P(p)$ goes to $p$; so $\alpha_P$ is bijective. Then $\alpha$ is bijective on $P^n$ and on each summand of $P^n$, in particular on $R$. The map $r \mapsto (p \mapsto rp)$ is multiplicative, so it is a ring isomorphism.
:::

::: solution exr:mrt-bass1968
1. The map is well defined, since $(p \cdot s, f)$ and $(p, sf)$ both go to $f(s(p))$, and it is a map of $(R, R)$-bimodules. Its image is $\tau(P) = R$ by @exr:mrt-trace. For injectivity, write $1 = \sum_j g_j(q_j)$ with $g_j \in Q$, $q_j \in P$. Let $s_{ij} \in S$ be the map $x \mapsto f_i(x)q_j$. Then $f_i g_j(q_j) = s_{ij}g_j$, and if $\sum_i f_i(p_i) = 0$,
$$ \sum_i p_i \otimes f_i = \sum_{i,j} p_i \otimes s_{ij}g_j = \sum_{i,j} p_i \cdot s_{ij} \otimes g_j = \sum_j \Bigl(\sum_i f_i(p_i)\Bigr)q_j \otimes g_j = 0 . $$
2. $P$ is a summand of some $R^m$; let $\iota$ and $\pi$ be the inclusion and the projection, $f_k$ the $k$-th coordinate of $\iota$ and $p_k = \pi(e_k)$. Then $x = \sum_k f_k(x)p_k$ for all $x \in P$. So $1_P$ is the image of $\sum_k f_k \otimes p_k$, and the image, a two-sided ideal of $S$, is $S$. If $\sum_i f_i(x)p_i = 0$ for all $x$, then
$$ \sum_i f_i \otimes p_i = \sum_{i,k} f_i f_k(p_i) \otimes p_k = 0 , $$
since $\sum_i f_i(x)f_k(p_i) = f_k\bigl(\sum_i f_i(x)p_i\bigr) = 0$ for each $x$.
3. The tensor product is associative, by the balanced maps on pure tensors. So $Q \otimes_R (P \otimes_S N) \cong (Q \otimes_R P) \otimes_S N \cong S \otimes_S N \cong N$ and $P \otimes_S (Q \otimes_R M) \cong R \otimes_R M \cong M$, naturally, by 1, 2 and @prop:tnsm-unit.
:::

::: solution exr:mrt-compute-basic
The program gives:

| $p$ | sizes | $\dim R$ | $\dim ReR$ | $\dim eRe$ |
|---|---|---|---|---|
| $2$ | $2, 2, 3$ | $17$ | $17$ | $3$ |
| $3$ | $1, 2, 2$ | $9$ | $9$ | $3$ |
| $5$ | $3, 1, 1, 2$ | $15$ | $15$ | $4$ |

Here $\dim R = \sum_i n_i^2$. The ring $eRe$ is the product of the rings $E_{11}M_{n_i}(\mathbb{F}_p)E_{11} = \mathbb{F}_pE_{11}$, so it is $\mathbb{F}_p^r$, of dimension $r$, and $ReR = R$ as in @ex:mrt-matrix-progenerator. For $e = 1$, $eRe = R$ is not commutative when some $n_i > 1$, since $E_{12}E_{21} \neq E_{21}E_{12}$; then $R$ is not basic, and the check that $eRe$ is commutative fails.
:::

::: solution exr:mrt-lean
The product of matrix units is `Matrix.single_mul_single_same`, and then $1 \cdot 1 = 1$.

```lean
example : IsIdempotentElem (Matrix.single (0 : Fin 2) (0 : Fin 2) (1 : ℚ)) := by
  rw [IsIdempotentElem, Matrix.single_mul_single_same, mul_one]
```
:::
