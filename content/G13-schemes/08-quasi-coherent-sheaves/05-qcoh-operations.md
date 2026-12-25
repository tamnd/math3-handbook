---
title: What stays quasi-coherent
---

## Operations on one scheme

::: proposition prop:qcoh-operations (Operations with quasi-coherent sheaves) {lean="none: the proof is long and is left to a later pass"}
Let $X$ be a scheme.

1. The kernel, the image and the cokernel of a morphism of quasi-coherent sheaves are quasi-coherent. So are direct sums and the tensor product of two quasi-coherent sheaves.
2. The sum of two quasi-coherent submodules of a quasi-coherent sheaf $\mathcal{F}$, and their intersection, are quasi-coherent submodules.
3. If $f : X \to Y$ is a morphism of schemes and $\mathcal{G}$ is quasi-coherent on $Y$, then $f^\ast\mathcal{G}$ is quasi-coherent.
:::

::: proof
For part 3, $f^\ast$ keeps cokernels, direct sums and the structure sheaf (@prop:qcoh-pullback-rules). So it turns @eq:qcoh-presentation into a sequence of the same kind on $f^{-1}(U)$. For part 1 we may restrict to an affine open set $U = \operatorname{Spec} A$. There the sheaves are associated with $A$-modules, and a morphism comes from a linear map $u : M \to N$ (@prop:qcoh-tilde-functor). By @prop:qcoh-tilde-rules the kernel is the sheaf of $\ker u$, and similarly for the other constructions. For part 2, $\mathcal{F}' + \mathcal{F}''$ is the image of $\mathcal{F}' \oplus \mathcal{F}'' \to \mathcal{F}$, and $\mathcal{F}' \cap \mathcal{F}''$ is the kernel of $\mathcal{F}' \to \mathcal{F}/\mathcal{F}''$.
:::

The sheaf $\mathcal{H}om(\mathcal{F}, \mathcal{G})$ needs a condition on $\mathcal{F}$ (@exr:qcoh-hom).

## Direct images

For the direct image we have to compute sections over open sets that are not affine.

::: theorem thm:qcoh-direct-image (Direct images) {lean="none: the proof is long and is left to a later pass"}
Let $f : X \to Y$ be a quasi-compact and quasi-separated morphism, and $\mathcal{F}$ a quasi-coherent sheaf on $X$. Then $f_\ast\mathcal{F}$ is quasi-coherent. For an affine open set $V$ of $Y$ the sheaf $(f_\ast\mathcal{F})|_V$ is associated with the $\mathcal{O}_Y(V)$-module $\Gamma(f^{-1}(V), \mathcal{F})$.
:::

::: proof
By part 3 of @thm:qcoh-affine we have to show for each affine open $V = \operatorname{Spec} A$ and $a \in A$ that the map
$$ \Gamma(f^{-1}(V), \mathcal{F})_a \to \Gamma(f^{-1}(V_a), \mathcal{F}) $$ {#eq:qcoh-direct-image}
is bijective. We replace $Y$ by $V$ and $X$ by $f^{-1}(V)$. Then $X$ is a quasi-compact and quasi-separated scheme (@def:mph-quasi-compact), and $f^{-1}(V_a) = X_b$ with $b = f^\flat(a)$.

Cover $X$ by finitely many affine open sets $U_i$. Each $U_i \cap U_j$ is a quasi-compact open set, so it is a finite union of affine open sets $U_{ijl}$. A section of $\mathcal{F}$ over $X$ is a family of sections over the $U_i$ that agree on all $U_{ijl}$. So the sequence
$$ 0 \to \Gamma(X, \mathcal{F}) \to \prod_i \Gamma(U_i, \mathcal{F}) \to \prod_{i, j, l} \Gamma(U_{ijl}, \mathcal{F}) $$ {#eq:qcoh-cover-sequence}
is exact, where the last map takes differences. Localization at $a$ keeps the sequence exact, and it commutes with these products because they are finite. The sets $X_b$, $X_b \cap U_i = (U_i)_b$ and $X_b \cap U_{ijl} = (U_{ijl})_b$ give a second exact sequence of the same kind. The canonical maps go from the first sequence to the second. On $U_i$ and on $U_{ijl}$ they are bijective by @thm:qcoh-affine, because these sets are affine. So the map on the kernels, $\Gamma(X, \mathcal{F})_a \to \Gamma(X_b, \mathcal{F})$, is bijective.
:::

Quasi-compact gives the first finite product, and quasi-separated gives the second one. An infinite product does not commute with localization, and @exr:qcoh-infinite-union turns this into a counterexample. For $\mathcal{F} = \mathcal{O}_X$ the theorem contains @lem:schm-qcqs.

::: example ex:qcoh-gaussian (A direct image with rank 2)
Let $f : \operatorname{Spec}\mathbb{Z}[i] \to \operatorname{Spec}\mathbb{Z}$. By part 3 of @prop:qcoh-tilde-rules the direct image $f_\ast\mathcal{O}$ is the sheaf of $\mathbb{Z}[i] = \mathbb{Z} \oplus \mathbb{Z}i$. It is free of rank $2$, although $\mathcal{O}$ has rank $1$. The two dimensions at a prime $p$ belong to the points over $p$: the ring $\mathbb{Z}[i] \otimes \mathbb{F}_p$ is $\mathbb{F}_5 \times \mathbb{F}_5$ for $p = 5$, the field $\mathbb{F}_9$ for $p = 3$, and $\mathbb{F}_2[\varepsilon]$ for $p = 2$. @fig:qcoh-direct-image shows the same for a double cover of a line.

Now let $x$ be the point of $\operatorname{Spec}\mathbb{Z}[i]$ with the ideal $(2 + i)$. The direct image of the skyscraper sheaf $\kappa(x)$ is the skyscraper sheaf $\mathbb{F}_5$ at $(5)$.
:::

::: figure fig:qcoh-direct-image {fig=g13-qcoh-direct-image width=0.95}
A sheaf of rank $1$ on a double cover $X$ of a line, and its direct image. The short segments are the fibres of the sheaf at two points $x_1$ and $x_2$ over $y$. The fibre of the direct image at $y$ is their direct sum, a plane. At the branch point, over $b$, there is one point of $X$, and the fibre is still a plane.
:::

## Coherent sheaves

::: definition def:qcoh-finite-type (Sheaf of finite type) {lean="none: the definition is left to a later pass, with the results that use it"}
An $\mathcal{O}_X$-module $\mathcal{F}$ is *of finite type* if each point has an open neighbourhood $U$ with an onto morphism $\mathcal{O}_U^n \to \mathcal{F}|_U$ for some finite $n$. It is *of finite presentation* if each point has a $U$ with an exact sequence $\mathcal{O}_U^m \to \mathcal{O}_U^n \to \mathcal{F}|_U \to 0$ with finite $m$ and $n$.
:::

::: proposition prop:qcoh-finite-type (Finite type on affine sets) {lean="none: the statement uses sheaves of finite type, which this library has not stated yet"}
A quasi-coherent sheaf $\mathcal{F}$ on a scheme $X$ is of finite type exactly when the $\mathcal{O}_X(U)$-module $\Gamma(U, \mathcal{F})$ is finitely generated for each affine open set $U$.
:::

::: proof
If the modules are finitely generated, then $\mathcal{F}$ is of finite type by @prop:qcoh-tilde-rules. For the converse we use @lem:mph-communication with the condition "$\Gamma(U, \mathcal{F})$ is finitely generated". *Down*: if $M$ is finitely generated over $A$, then $M_f$ is finitely generated over $A_f$. *Up*: let $f_1, \dots, f_n$ generate the unit ideal of $A$, and let the $M_{f_i}$ be finitely generated. The numerators of finitely many generators of all $M_{f_i}$ generate a submodule $N$ of $M$ with $(M/N)_{f_i} = 0$ for all $i$. By @thm:aff-exact $M/N$ embeds in the product of these modules, so $M = N$.

Now let $\mathcal{F}$ be of finite type. Each point has an affine neighbourhood $U$ with an onto morphism $\mathcal{O}_U^n \to \mathcal{F}|_U$. By @cor:qcoh-sections-exact its sections over $U$ are onto. So the sets $U$ satisfy the condition, and they cover $X$.
:::

::: definition def:qcoh-coherent (Coherent sheaf) {lean="none: the definition is left to a later pass, with the results that use it"}
Let $X$ be a locally Noetherian scheme. A **coherent sheaf** on $X$ is a quasi-coherent sheaf of finite type.
:::

So on a locally Noetherian scheme the coherent sheaves are given on affine open sets by finitely generated modules. Submodules of finitely generated modules over a Noetherian ring are finitely generated. Hence quasi-coherent submodules, quotients, kernels, cokernels and finite direct sums of coherent sheaves are coherent. So are tensor products, and the coherent sheaves are of finite presentation. The pullback of a coherent sheaf to a locally Noetherian scheme is coherent, because generators go to generators.

::: pitfall pit:qcoh-coherent
We use the word coherent only on locally Noetherian schemes. On other ringed spaces a sheaf is called coherent when it is of finite type and each morphism $\mathcal{O}_U^n \to \mathcal{F}|_U$, on each open set $U$, has a kernel of finite type. On a scheme that is not locally Noetherian the two conditions differ, and $\mathcal{O}_X$ itself may fail the second one.

The direct image of a coherent sheaf need not be coherent. For $\mathbb{A}^1_k \to \operatorname{Spec} k$ the direct image of $\mathcal{O}$ is the vector space $k[t]$. For a finite morphism it is coherent, by the definition of finite. It is coherent for each proper morphism of locally Noetherian schemes [@grothendieck1961, Theorem 3.2.1]. We do not prove this.
:::

## Sections with poles

@lem:qcoh-affine-extension has a form for schemes that are not affine. On $\mathbb{P}^n$ there are not enough functions, so we take a section of a locally free sheaf in place of the function $f$.

Let $\mathcal{L}$ be locally free of rank $1$ on a scheme $X$, and $f \in \Gamma(X, \mathcal{L})$. Let $X_f$ be the set of the points $x$ at which the germ $f_x$ generates $\mathcal{L}_x$. If $\mathcal{L}|_U = \mathcal{O}_U e$ and $f = f_0 e$, then $X_f \cap U = U_{f_0}$. So $X_f$ is open. We write $\mathcal{L}^n$ for the tensor product of $n$ copies of $\mathcal{L}$, and $f^n \in \Gamma(X, \mathcal{L}^n)$ for the product of $n$ factors $f$.

::: lemma lem:qcoh-extend (Extension of sections) {lean="none: the proof is long and is left to a later pass"}
Let $X$ be a scheme, $\mathcal{L}$ locally free of rank $1$ on $X$, $f \in \Gamma(X, \mathcal{L})$, and $\mathcal{F}$ quasi-coherent on $X$.

1. Let $X$ be quasi-compact, and let $s \in \Gamma(X, \mathcal{F})$ with $s|_{X_f} = 0$. Then $s \otimes f^n = 0$ in $\Gamma(X, \mathcal{F} \otimes \mathcal{L}^n)$ for some $n$.
2. Let $X$ be quasi-compact and quasi-separated, and $t \in \Gamma(X_f, \mathcal{F})$. Then for some $n$ the section $t \otimes f^n$ is the restriction of a section of $\mathcal{F} \otimes \mathcal{L}^n$ over $X$.
:::

::: proof
Cover $X$ by finitely many affine open sets $U_i$ such that $\mathcal{L}|_{U_i}$ has a basis $e_i$. Write $f = f_i e_i$ on $U_i$. Then $X_f \cap U_i = (U_i)_{f_i}$, and each section of $\mathcal{F} \otimes \mathcal{L}^n$ over $U_i$ is $m \otimes e_i^n$ for one $m \in \Gamma(U_i, \mathcal{F})$.

1. By @lem:qcoh-affine-extension there is an $n$ with $f_i^n s|_{U_i} = 0$ for all $i$. So $s \otimes f^n = f_i^n s \otimes e_i^n = 0$ on each $U_i$.
2. By the same lemma there are an $n$ and $m_i \in \Gamma(U_i, \mathcal{F})$ with $m_i = f_i^n t$ on $X_f \cap U_i$. The section $s_i = m_i \otimes e_i^n$ is equal to $t \otimes f^n$ on $X_f \cap U_i$. So $s_i - s_j$ is a section of $\mathcal{F} \otimes \mathcal{L}^n$ over $U_i \cap U_j$ that is $0$ on $X_f \cap U_i \cap U_j$. The open set $U_i \cap U_j$ is quasi-compact. By part 1 for this scheme, $(s_i - s_j) \otimes f^r = 0$ for some $r$, and we take one $r$ for all pairs. So the $s_i \otimes f^r$ glue to a section of $\mathcal{F} \otimes \mathcal{L}^{n + r}$ that extends $t \otimes f^{n + r}$.
:::

## Coherent sheaves on a larger scheme

On an affine scheme each module is the union of its finitely generated submodules. For schemes we assume the Noetherian condition.

::: proposition prop:qcoh-extend-coherent (Extension of coherent sheaves) {lean="none: the statement uses coherent sheaves, which this library has not stated yet"}
Let $X$ be a Noetherian scheme and $U$ an open subscheme.

1. Let $\mathcal{G}$ be quasi-coherent on $X$ and $\mathcal{E} \subseteq \mathcal{G}|_U$ a coherent submodule. Then there is a coherent submodule $\mathcal{F} \subseteq \mathcal{G}$ with $\mathcal{F}|_U = \mathcal{E}$.
2. Each quasi-coherent sheaf on $X$ is the union of its coherent submodules.
3. For each coherent sheaf $\mathcal{E}$ on $U$ there is a coherent sheaf $\mathcal{F}$ on $X$ with $\mathcal{F}|_U \cong \mathcal{E}$.
:::

::: proof
Let $j : U \to X$ be the inclusion. All open subsets of $X$ are quasi-compact, so $j$ is quasi-compact and quasi-separated. By @thm:qcoh-direct-image $j_\ast$ of a quasi-coherent sheaf is quasi-coherent.

1. *$X$ affine.* Let $\mathcal{H}$ be the kernel of $\mathcal{G} \to j_\ast(\mathcal{G}|_U)/j_\ast\mathcal{E}$. It is quasi-coherent, and $\mathcal{H}|_U = \mathcal{E}$. So $\mathcal{H}$ is the sheaf of a module $H$ over $A = \mathcal{O}_X(X)$. Cover $U$ by finitely many sets $D(g_i)$. The module $\Gamma(D(g_i), \mathcal{E}) = H_{g_i}$ is finitely generated over $A_{g_i}$. The numerators of finitely many generators, for all $i$ together, generate a submodule $H' \subseteq H$ with $H'_{g_i} = H_{g_i}$ for all $i$. The sheaf $\mathcal{F}$ of $H'$ is coherent, and $\mathcal{F}|_U = \mathcal{E}$.

   *The general case.* Let $X = U_1 \cup \dots \cup U_m$ with affine $U_i$. We extend $\mathcal{E}$ in $m$ steps from $W_0 = U$ to $W_i = W_{i - 1} \cup U_i$. Let $\mathcal{E}_{i - 1} \subseteq \mathcal{G}|_{W_{i - 1}}$ be found. By the affine case there is a coherent submodule of $\mathcal{G}|_{U_i}$ that agrees with $\mathcal{E}_{i - 1}$ on $U_i \cap W_{i - 1}$. The two submodules glue to a coherent submodule $\mathcal{E}_i$ of $\mathcal{G}|_{W_i}$.
2. Let $s$ be a section of $\mathcal{G}$ over an affine open set $U$. The submodule $\mathcal{O}_U s$ of $\mathcal{G}|_U$ is coherent. By part 1 it is the restriction of a coherent submodule of $\mathcal{G}$. So $s$ is a section of a coherent submodule.
3. Apply part 1 to $\mathcal{G} = j_\ast\mathcal{E}$, with $\mathcal{G}|_U = \mathcal{E}$.
:::

::: check chk:qcoh-operations
1. Let $X$ be quasi-compact and quasi-separated, and $f \in \Gamma(X, \mathcal{O}_X)$. Deduce $\Gamma(X, \mathcal{F})_f \cong \Gamma(X_f, \mathcal{F})$ from @thm:qcoh-direct-image and again from @lem:qcoh-extend.
2. Is $\mathbb{Q}$ a coherent sheaf on $\operatorname{Spec}\mathbb{Z}$? Is it one on $\operatorname{Spec}\mathbb{Q}$?
3. Let $f : \operatorname{Spec} k \to \mathbb{A}^1_k$ be the origin. Describe $f_\ast\mathcal{O}$ and $f^\ast$ of the ideal sheaf of the origin.
4. Which coherent submodules of the sheaf of $\mathbb{Q}$ on $\operatorname{Spec}\mathbb{Z}$ are there? Show that $\mathbb{Q}$ is their union.
:::
