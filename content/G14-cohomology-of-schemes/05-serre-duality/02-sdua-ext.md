---
title: Ext groups and Ext sheaves
---

## Two functors, derived

Duality on $\mathbb{P}^n$ will say that $H^{n-i}(\mathcal{F})$ is dual to $\operatorname{Ext}^i(\mathcal{F}, \omega)$. So we need to compute $\operatorname{Ext}$ groups of sheaves. The plan is this: first compute near each point, where $\operatorname{Ext}$ is algebra over a ring, and then put the local results together by cohomology.

Let $(X, \mathcal{O}_X)$ be a ringed space, and let $\mathcal{F}$ and $\mathcal{G}$ be $\mathcal{O}_X$-modules. By @thm:shfc-injectives there are enough injective modules. So the groups $\operatorname{Ext}^i_X(\mathcal{F}, \mathcal{G})$ of @def:exto-ext are there: they are the right derived functors of $\operatorname{Hom}_{\mathcal{O}_X}(\mathcal{F}, -)$. The functor $\mathcal{H}om(\mathcal{F}, -)$ is left exact too, but its values are sheaves.

::: definition def:sdua-sheaf-ext (Ext sheaves) {lean="none: not in Mathlib for sheaves of modules at the pinned version"}
Let $(X, \mathcal{O}_X)$ be a ringed space, and let $\mathcal{F}$ and $\mathcal{G}$ be $\mathcal{O}_X$-modules. The **Ext sheaf** $\mathcal{E}xt^i(\mathcal{F}, \mathcal{G})$ is the value at $\mathcal{G}$ of the $i$-th right derived functor of $\mathcal{H}om(\mathcal{F}, -)$. For an injective resolution $\mathcal{G} \to \mathcal{I}^\bullet$ it is the $i$-th cohomology sheaf of the complex $\mathcal{H}om(\mathcal{F}, \mathcal{I}^\bullet)$.
:::

::: lemma lem:sdua-injective (Injective modules and sheaves of homomorphisms) {lean="none: not in Mathlib for sheaves of modules at the pinned version"}
Let $(X, \mathcal{O}_X)$ be a ringed space, $\mathcal{I}$ an injective $\mathcal{O}_X$-module and $\mathcal{F}$ any $\mathcal{O}_X$-module.

1. For each open set $U$ the $\mathcal{O}_U$-module $\mathcal{I}|_U$ is injective.
2. The sheaf $\mathcal{H}om(\mathcal{F}, \mathcal{I})$ is flasque.
3. The functor $\mathcal{H}om(-, \mathcal{I})$ is exact.
:::

::: proof
Let $j : U \to X$ be the inclusion and $\mathcal{A}$ an $\mathcal{O}_U$-module. The restriction to $U$ is a bijection $\operatorname{Hom}_X(j_!\mathcal{A}, \mathcal{G}) \to \operatorname{Hom}_U(\mathcal{A}, \mathcal{G}|_U)$ for each $\mathcal{O}_X$-module $\mathcal{G}$. It is injective because $j_!\mathcal{A}$ has the stalk $0$ outside of $U$. Now let $\psi : \mathcal{A} \to \mathcal{G}|_U$. A section of $j_!\mathcal{A}$ on $V$ is a section $s \in \mathcal{A}(U \cap V)$ whose support is closed in $V$, by @prop:shfc-extension-zero. The section $\psi(s)$ on $U \cap V$ and the section $0$ on $V \setminus \operatorname{Supp}(s)$ agree where both are defined, so they glue to a section of $\mathcal{G}(V)$. This extends $\psi$ to $j_!\mathcal{A}$.

1. The functor $j_!$ is exact, as the stalks show. So $\operatorname{Hom}_U(-, \mathcal{I}|_U) = \operatorname{Hom}_X(j_!(-), \mathcal{I})$ is exact.
2. The sections of $\mathcal{H}om(\mathcal{F}, \mathcal{I})$ on $U$ are $\operatorname{Hom}_U(\mathcal{F}|_U, \mathcal{I}|_U) = \operatorname{Hom}_X(j_!(\mathcal{F}|_U), \mathcal{I})$. The restriction from $X$ to $U$ is the composition with the monomorphism $j_!(\mathcal{F}|_U) \to \mathcal{F}$ of @eq:shfc-open-closed. It is onto, because $\mathcal{I}$ is injective. If the restrictions from $X$ are onto, then so are all restrictions.
3. Let $0 \to \mathcal{F}' \to \mathcal{F} \to \mathcal{F}'' \to 0$ be exact. By part 1 the sequence of the groups $\operatorname{Hom}_U(-, \mathcal{I}|_U)$ is exact on each open set $U$. So the sequence of sheaves is exact. $\square$
:::

::: proposition prop:sdua-ext-rules (Rules for Ext sheaves) {lean="none: not in Mathlib for sheaves of modules at the pinned version"}
Let $(X, \mathcal{O}_X)$ be a ringed space, and let $\mathcal{F}$ and $\mathcal{G}$ be $\mathcal{O}_X$-modules.

1. We have $\mathcal{E}xt^0(\mathcal{F}, \mathcal{G}) = \mathcal{H}om(\mathcal{F}, \mathcal{G})$ and $\mathcal{E}xt^i(\mathcal{F}, \mathcal{G})|_U = \mathcal{E}xt^i(\mathcal{F}|_U, \mathcal{G}|_U)$ for open sets $U$.
2. A short exact sequence $0 \to \mathcal{F}' \to \mathcal{F} \to \mathcal{F}'' \to 0$ gives a long exact sequence
$$ \cdots \to \mathcal{E}xt^i(\mathcal{F}'', \mathcal{G}) \to \mathcal{E}xt^i(\mathcal{F}, \mathcal{G}) \to \mathcal{E}xt^i(\mathcal{F}', \mathcal{G}) \xrightarrow{\ \partial\ } \mathcal{E}xt^{i+1}(\mathcal{F}'', \mathcal{G}) \to \cdots , $$ {#eq:sdua-ext-long}
and the same holds for the groups $\operatorname{Ext}^i_X$.

3. Let $\mathcal{L}$ be locally free of finite rank, with the dual $\mathcal{L}^\vee$. Then $\operatorname{Ext}^i_X(\mathcal{F} \otimes \mathcal{L}, \mathcal{G}) \cong \operatorname{Ext}^i_X(\mathcal{F}, \mathcal{L}^\vee \otimes \mathcal{G})$ and $\mathcal{E}xt^i(\mathcal{F} \otimes \mathcal{L}, \mathcal{G}) \cong \mathcal{E}xt^i(\mathcal{F}, \mathcal{L}^\vee \otimes \mathcal{G}) \cong \mathcal{L}^\vee \otimes \mathcal{E}xt^i(\mathcal{F}, \mathcal{G})$. In particular $\operatorname{Ext}^i_X(\mathcal{L}, \mathcal{G}) \cong H^i(X, \mathcal{L}^\vee \otimes \mathcal{G})$.
4. Let $\cdots \to \mathcal{E}_1 \to \mathcal{E}_0 \to \mathcal{F} \to 0$ be exact with all $\mathcal{E}_j$ locally free of finite rank. Then $\mathcal{E}xt^i(\mathcal{F}, \mathcal{G})$ is the $i$-th cohomology sheaf of the complex $\mathcal{H}om(\mathcal{E}_\bullet, \mathcal{G})$.
:::

::: proof
Let $\mathcal{G} \to \mathcal{I}^\bullet$ be an injective resolution.

1. The first claim holds because $\mathcal{H}om(\mathcal{F}, -)$ is left exact. For the second, $\mathcal{I}^\bullet|_U$ is an injective resolution of $\mathcal{G}|_U$ by @lem:sdua-injective.
2. By part 3 of @lem:sdua-injective the sequence $0 \to \mathcal{H}om(\mathcal{F}'', \mathcal{I}^\bullet) \to \mathcal{H}om(\mathcal{F}, \mathcal{I}^\bullet) \to \mathcal{H}om(\mathcal{F}', \mathcal{I}^\bullet) \to 0$ of complexes is exact. Its long exact sequence is @eq:sdua-ext-long. For the groups we take $\operatorname{Hom}_X(-, \mathcal{I}^\bullet)$.
3. A morphism $\mathcal{F} \otimes \mathcal{L} \to \mathcal{G}$ is the same as a morphism from $\mathcal{F}$ to $\mathcal{H}om(\mathcal{L}, \mathcal{G}) = \mathcal{L}^\vee \otimes \mathcal{G}$. So $\operatorname{Hom}_X(-, \mathcal{L}^\vee \otimes \mathcal{I}^j) = \operatorname{Hom}_X(- \otimes \mathcal{L}, \mathcal{I}^j)$ is exact, and $\mathcal{L}^\vee \otimes \mathcal{I}^j$ is injective. The functor $\mathcal{L}^\vee \otimes -$ is exact, and so $\mathcal{L}^\vee \otimes \mathcal{I}^\bullet$ is an injective resolution of $\mathcal{L}^\vee \otimes \mathcal{G}$. Now take the cohomology of $\operatorname{Hom}_X(\mathcal{F}, \mathcal{L}^\vee \otimes \mathcal{I}^\bullet) = \operatorname{Hom}_X(\mathcal{F} \otimes \mathcal{L}, \mathcal{I}^\bullet)$, and in the same way for $\mathcal{H}om$. Finally, $\mathcal{H}om(\mathcal{F}, \mathcal{L}^\vee \otimes \mathcal{I}^j) = \mathcal{L}^\vee \otimes \mathcal{H}om(\mathcal{F}, \mathcal{I}^j)$, as we see where $\mathcal{L}$ is free. The case $\mathcal{F} = \mathcal{O}_X$ is @prop:shfc-ext-one.
4. Let $T^i(\mathcal{G})$ be the $i$-th cohomology sheaf of $\mathcal{H}om(\mathcal{E}_\bullet, \mathcal{G})$. The functors $\mathcal{H}om(\mathcal{E}_j, -) = \mathcal{E}_j^\vee \otimes -$ are exact. So the $T^i$ form a delta functor in $\mathcal{G}$. We have $T^0 = \mathcal{H}om(\mathcal{F}, -)$ by left exactness. For injective $\mathcal{G}$ and $i > 0$ we have $T^i(\mathcal{G}) = 0$ by part 3 of @lem:sdua-injective. So $T^i$ and $\mathcal{E}xt^i(\mathcal{F}, -)$ are effaceable for $i > 0$ and agree for $i = 0$, and by @thm:drvf-universal they are isomorphic. $\square$
:::

## Near a point it is algebra

::: proposition prop:sdua-ext-affine (Ext sheaves on affine schemes) {lean="none: not in Mathlib for sheaves of modules at the pinned version"}
Let $A$ be a Noetherian ring and $X = \operatorname{Spec} A$. Let $M$ be a finitely generated $A$-module and $N$ any $A$-module. Then $\mathcal{E}xt^i(\widetilde{M}, \widetilde{N})$ is the sheaf of the $A$-module $\operatorname{Ext}^i_A(M, N)$ for all $i \geq 0$.
:::

::: proof
Since $A$ is Noetherian, $M$ has a resolution $E_\bullet$ by free modules of finite rank. By @prop:qcoh-tilde-rules the sheaves of the $E_j$ form a resolution of $\widetilde{M}$. The complex $\mathcal{H}om(\widetilde{E_\bullet}, \widetilde{N})$ consists of finite powers of $\widetilde{N}$, and it is the sheaf of the complex $\operatorname{Hom}_A(E_\bullet, N)$. Passing to the sheaf is exact, so it commutes with cohomology. The cohomology of $\operatorname{Hom}_A(E_\bullet, N)$ is $\operatorname{Ext}^i_A(M, N)$ by @thm:exto-ext-balance. Now use part 4 of @prop:sdua-ext-rules. $\square$
:::

::: corollary cor:sdua-ext-coherent (Ext sheaves of coherent sheaves) {lean="none: not in Mathlib for sheaves of modules at the pinned version"}
Let $X$ be a locally Noetherian scheme, $\mathcal{F}$ a coherent and $\mathcal{G}$ a quasi-coherent sheaf on $X$. Then all $\mathcal{E}xt^i(\mathcal{F}, \mathcal{G})$ are quasi-coherent, and coherent if $\mathcal{G}$ is coherent. The stalk of $\mathcal{E}xt^i(\mathcal{F}, \mathcal{G})$ at a point $x$ is $\operatorname{Ext}^i_{\mathcal{O}_{X, x}}(\mathcal{F}_x, \mathcal{G}_x)$.
:::

::: proof
The claims are local, so let $X = \operatorname{Spec} A$, $\mathcal{F} = \widetilde{M}$ and $\mathcal{G} = \widetilde{N}$. The first claim is @prop:sdua-ext-affine. If $N$ is finitely generated, then so is each $\operatorname{Hom}_A(E_j, N)$, and therefore the cohomology. Localization at a prime ideal $\mathfrak{p}$ is exact. It turns $E_\bullet$ into a free resolution of $M_\mathfrak{p}$ and $\operatorname{Hom}_A(E_j, N)$ into $\operatorname{Hom}_{A_\mathfrak{p}}((E_j)_\mathfrak{p}, N_\mathfrak{p})$. $\square$
:::

::: example ex:sdua-ext-point (A point and a line on a plane)
Let $A = k[x, y]$. The origin $P$ has the ring $k = A/(x, y)$, and the line $L$ with the equation $x = 0$ has the ring $A/(x)$. By @thm:exto-koszul-regular the complex $0 \to A \to A^2 \to A \to 0$ with the maps $c \mapsto (-yc, xc)$ and $(a, b) \mapsto xa + yb$ is a free resolution of $k$. So $\operatorname{Ext}^i_A(k, N)$ is the cohomology of
$$ N \to N^2 \to N , \qquad u \mapsto (xu, yu) , \quad (v, w) \mapsto xw - yv . $$
For $N = k$ both maps are $0$. For $N = A/(x) = k[y]$ the maps are $u \mapsto (0, yu)$ and $(v, w) \mapsto -yv$. For $N = A$ only the cokernel $A/(x, y)$ of the second map is not $0$. And $0 \to A \xrightarrow{x} A$ is a resolution of $A/(x)$. This gives the dimensions over $k$:

| $\dim_k$ of | $i = 0$ | $i = 1$ | $i = 2$ |
| --- | --- | --- | --- |
| $\operatorname{Ext}^i_A(k, k)$ | $1$ | $2$ | $1$ |
| $\operatorname{Ext}^i_A(k, A/(x))$ | $0$ | $1$ | $1$ |
| $\operatorname{Ext}^i_A(A/(x), k)$ | $1$ | $1$ | $0$ |
| $\operatorname{Ext}^i_A(k, A)$ | $0$ | $0$ | $1$ |

The second and the third row are mirror images of each other. The first row is its own mirror image. This is local duality on a plane, before we have a word for it.
:::

## From local to global

The sections of $\mathcal{H}om(\mathcal{F}, \mathcal{G})$ on $X$ are $\operatorname{Hom}_X(\mathcal{F}, \mathcal{G})$. So $\operatorname{Hom}_X(\mathcal{F}, -)$ is a composition of two functors, and its derived functors come from the two steps.

::: theorem thm:sdua-local-global (Local-to-global spectral sequence) {lean="none: not in Mathlib for sheaves of modules at the pinned version"}
Let $(X, \mathcal{O}_X)$ be a ringed space, and let $\mathcal{F}$ and $\mathcal{G}$ be $\mathcal{O}_X$-modules. There is a first quadrant spectral sequence
$$ E_2^{p,q} = H^p(X, \mathcal{E}xt^q(\mathcal{F}, \mathcal{G})) \Rightarrow \operatorname{Ext}^{p+q}_X(\mathcal{F}, \mathcal{G}) , $$ {#eq:sdua-local-global}
the **local-to-global spectral sequence for Ext**. It is natural in $\mathcal{G}$.
:::

::: proof
We apply @thm:grss-grothendieck to the functors $\mathcal{H}om(\mathcal{F}, -)$, from $\mathcal{O}_X$-modules to sheaves of abelian groups, and $\Gamma(X, -)$. Both are left exact. For an injective $\mathcal{I}$ the sheaf $\mathcal{H}om(\mathcal{F}, \mathcal{I})$ is flasque by @lem:sdua-injective. Flasque sheaves have no cohomology in positive degrees by @thm:drvf-flasque, so the hypothesis on injective objects holds. $\square$
:::

On $X = \operatorname{Spec} A$ with $A$ Noetherian, for $\mathcal{F}$ coherent and $\mathcal{G}$ quasi-coherent, only the column $p = 0$ is not $0$, by @thm:cech-affine. So there $\operatorname{Ext}^i_X(\widetilde{M}, \widetilde{N}) = \operatorname{Ext}^i_A(M, N)$. The next examples show the two other extremes.

::: example ex:sdua-ext-plane (Points and lines on a projective plane)
On $\mathbb{P}^2_k$ let $P$ be a rational point and $L$ a line. All sheaves $\mathcal{E}xt^q(k(P), \mathcal{G})$ live at $P$ and have no higher cohomology. So for points the global groups are the local ones of @ex:sdua-ext-point: the groups $\operatorname{Ext}^i(k(P), k(P))$ have the dimensions $1, 2, 1$. For $P \in L$ the groups $\operatorname{Ext}^i(k(P), \mathcal{O}_L)$ have the dimensions $0, 1, 1$. If $Q$ is another point, all $\operatorname{Ext}^i(k(P), k(Q))$ are $0$, and so are all $\operatorname{Ext}^i(k(P), \mathcal{O}_L)$ for $P \notin L$.

For $\operatorname{Ext}^i(\mathcal{O}_L, \mathcal{O}_L)$ the cohomology of $L$ enters. The resolution $0 \to \mathcal{O}(-1) \to \mathcal{O} \to \mathcal{O}_L \to 0$ gives the complex $\mathcal{O}_L \xrightarrow{0} \mathcal{O}_L(1)$. So $\mathcal{E}xt^0 = \mathcal{O}_L$, $\mathcal{E}xt^1 = \mathcal{O}_L(1)$, and the others are $0$. Since $H^1$ vanishes for both sheaves on $L \cong \mathbb{P}^1$, the groups $\operatorname{Ext}^i(\mathcal{O}_L, \mathcal{O}_L)$ have the dimensions $1, 2, 0$. The number $2$ is the number of parameters of a line in the plane.
:::

After a large twist the cohomology disappears, and then the global groups are the sections of the local ones (@fig:sdua-local-global).

::: proposition prop:sdua-ext-twist (Ext after a large twist) {lean="none: not in Mathlib for sheaves of modules at the pinned version"}
Let $A$ be a Noetherian ring, $X$ a closed subscheme of $\mathbb{P}^N_A$, and let $\mathcal{F}$ and $\mathcal{G}$ be coherent sheaves on $X$. For each $i \geq 0$ there is an integer $m_0$ such that for all $m \geq m_0$
$$ \operatorname{Ext}^i_X(\mathcal{F}(-m), \mathcal{G}) \cong \operatorname{Ext}^i_X(\mathcal{F}, \mathcal{G}(m)) \cong H^0\bigl(X, \mathcal{E}xt^i(\mathcal{F}, \mathcal{G})(m)\bigr) . $$ {#eq:sdua-ext-twist}
:::

::: proof
The first isomorphism is part 3 of @prop:sdua-ext-rules with $\mathcal{L} = \mathcal{O}_X(-m)$. The same part gives $\mathcal{E}xt^q(\mathcal{F}, \mathcal{G}(m)) \cong \mathcal{E}xt^q(\mathcal{F}, \mathcal{G})(m)$. The sheaves $\mathcal{E}xt^q(\mathcal{F}, \mathcal{G})$ are coherent by @cor:sdua-ext-coherent. There are finitely many of them with $q \leq i$. So by @thm:sfin-serre there is an $m_0$ such that $H^p(X, \mathcal{E}xt^q(\mathcal{F}, \mathcal{G})(m)) = 0$ for $p > 0$, $q \leq i$ and $m \geq m_0$. In the spectral sequence for $\mathcal{F}$ and $\mathcal{G}(m)$ the only term with $p + q = i$ that can be different from $0$ is $E_2^{0,i}$. A differential $d_r$ with $r \geq 2$ goes from $E_r^{0,i}$ to $E_r^{r, i-r+1}$, which is $0$, and none arrives at the column $p = 0$. So $E_2^{0,i} = \operatorname{Ext}^i_X(\mathcal{F}, \mathcal{G}(m))$. $\square$
:::

::: figure fig:sdua-local-global {fig=g14-sdua-local-global width=0.95}
The page $E_2$ of the local-to-global spectral sequence for $\mathcal{F}$ and $\mathcal{G}(m)$. Left: a general $m$. Right: a large $m$. In the rows $q \leq i$ only the column $p = 0$ remains, and the differential from the place $(0, i)$ goes to $0$.
:::

The integer $m_0$ depends on $\mathcal{F}$, $\mathcal{G}$ and $i$. If the sheaves $\mathcal{E}xt^q(\mathcal{F}, \mathcal{G})$ are $0$ for all large $q$, one $m_0$ is enough for all $i$.

::: example ex:sdua-ext-extension (Extensions of the structure sheaf by the canonical sheaf)
On $\mathbb{P}^1_k$ we have $\omega = \mathcal{O}(-2)$ and $\operatorname{Ext}^1(\mathcal{O}, \omega) = H^1(\mathbb{P}^1, \omega) \cong k$. By @thm:exto-extensions there is, up to a factor in $k^\times$, one extension $0 \to \omega \to \mathcal{E} \to \mathcal{O} \to 0$ that does not split. We know it: the sections $x_0, x_1$ of $\mathcal{O}(1)$ give the exact sequence
$$ 0 \to \mathcal{O}(-2) \xrightarrow{(-x_1, x_0)} \mathcal{O}(-1)^2 \xrightarrow{(x_0, x_1)} \mathcal{O} \to 0 . $$
It does not split, because $H^0(\mathcal{O}(-1)^2) = 0$ and $H^0(\mathcal{O}) = k$. In Section 5.8 we find such an extension on each smooth projective curve.
:::

::: check chk:sdua-ext

1. Let $Q \in \mathbb{P}^1$ be a rational point. Find $\mathcal{E}xt^i(k(Q), \mathcal{O})$ for all $i$, and then $\operatorname{Ext}^i(k(Q), \mathcal{O}(m))$ for all $m$. Why does the twist change nothing?
2. Let $L$ and $L'$ be two different lines in $\mathbb{P}^2_k$. Find the dimensions of $\operatorname{Ext}^i(\mathcal{O}_L, \mathcal{O}_{L'})$.
3. Find the smallest $m_0$ in @prop:sdua-ext-twist for $X = \mathbb{P}^1_k$, $\mathcal{F} = \mathcal{G} = \mathcal{O}$ and $i = 1$.
:::
