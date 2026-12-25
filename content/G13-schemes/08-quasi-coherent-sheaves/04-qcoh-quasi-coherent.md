---
title: Quasi-coherent sheaves
---

## Generators and relations near each point

Each $A$-module has generators and relations. In other words, it is the cokernel of a map $A^{(J)} \to A^{(I)}$ of free modules. We take this as the definition of a good sheaf of modules, near each point.

::: definition def:qcoh-quasi-coherent (Quasi-coherent sheaf)
Let $X$ be a scheme. A **quasi-coherent sheaf** on $X$ is an $\mathcal{O}_X$-module $\mathcal{F}$ with the following property. Each point has an open neighbourhood $U$ with an exact sequence
$$ \mathcal{O}_U^{(J)} \longrightarrow \mathcal{O}_U^{(I)} \longrightarrow \mathcal{F}|_U \longrightarrow 0 $$ {#eq:qcoh-presentation}
for some sets $I$ and $J$, finite or infinite.
:::

::: lean def:qcoh-quasi-coherent
:::

A locally free sheaf is quasi-coherent, with $J = \varnothing$. On $\operatorname{Spec} A$ the sheaf $\widetilde{M}$ is quasi-coherent: apply @prop:qcoh-tilde-rules to generators and relations of $M$.

Is there anything else on an affine scheme? First a case where the presentation is given on the whole space.

::: lemma lem:qcoh-presented (A global presentation) {lean="none: the proof is long and is left to a later pass"}
Let $X = \operatorname{Spec} A$, and let $\mathcal{O}_X^{(J)} \to \mathcal{O}_X^{(I)} \to \mathcal{F} \to 0$ be exact. Then $\mathcal{F} \cong \widetilde{M}$ for an $A$-module $M$.
:::

::: proof
The sheaf $\mathcal{O}_X^{(I)}$ is associated with the module $A^{(I)}$. So by @prop:qcoh-tilde-functor the first map comes from a linear map $u : A^{(J)} \to A^{(I)}$. Let $M$ be the cokernel of $u$. By part 1 of @prop:qcoh-tilde-rules the sheaf $\widetilde{M}$ is the cokernel of the first map.
:::

The definition gives such a presentation only near each point. The next lemma passes to the whole space.

::: lemma lem:qcoh-affine-extension (Sections over a basic open set) {lean="none: the proof is long and is left to a later pass"}
Let $X = \operatorname{Spec} A$, let $\mathcal{F}$ be a quasi-coherent sheaf on $X$, and $f \in A$.

1. Let $s \in \Gamma(X, \mathcal{F})$ with $s|_{D(f)} = 0$. Then $f^n s = 0$ for some $n \ge 0$.
2. Let $t \in \Gamma(D(f), \mathcal{F})$. Then for some $n \ge 0$ the section $f^n t$ is the restriction of a section of $\mathcal{F}$ over $X$.
:::

::: proof
Each point has a neighbourhood $D(g)$ inside a set $U$ as in @eq:qcoh-presentation. Since $X$ is quasi-compact, finitely many of them, $D(g_1), \dots, D(g_r)$, cover $X$. By @lem:qcoh-presented for the ring $A_{g_i}$ there is an $A_{g_i}$-module $M_i$ such that $\mathcal{F}|_{D(g_i)}$ is the sheaf of $M_i$. So $\Gamma(D(g_i), \mathcal{F}) = M_i$ and $\Gamma(D(fg_i), \mathcal{F}) = (M_i)_f$.

1. The restriction $s_i \in M_i$ of $s$ becomes $0$ in $(M_i)_f$. So $f^{n_i} s_i = 0$ for some $n_i$. Let $n$ be the largest of the $r$ numbers $n_i$. Then $f^n s$ is $0$ on all $D(g_i)$, so it is $0$.
2. The restriction of $t$ to $D(fg_i)$ is a fraction in $(M_i)_f$. So for a common $n$ there are $m_i \in M_i$ with $m_i|_{D(fg_i)} = f^n t|_{D(fg_i)}$. The sections $m_i$ and $m_j$ may differ on $D(g_i g_j)$, but their difference is $0$ on $D(f g_i g_j)$. Part 1 for the affine scheme $D(g_ig_j)$ gives a number $r_{ij}$ with $f^{r_{ij}}(m_i - m_j) = 0$ on $D(g_ig_j)$. Let $r$ be the largest $r_{ij}$. Then the sections $f^r m_i$ glue to a section over $X$. Its restriction to $D(f)$ is $f^{n + r} t$.
:::

::: theorem thm:qcoh-affine (Quasi-coherent sheaves on affine schemes)
1. Let $X = \operatorname{Spec} A$, and let $\mathcal{F}$ be quasi-coherent on $X$. With $M = \Gamma(X, \mathcal{F})$ the canonical morphism $\widetilde{M} \to \mathcal{F}$ is an isomorphism.
2. The functor $M \mapsto \widetilde{M}$ is an [[equivalence-of-categories|equivalence]] between the $A$-modules and the quasi-coherent sheaves on $\operatorname{Spec} A$. The functor $\mathcal{F} \mapsto \Gamma(X, \mathcal{F})$ is its inverse.
3. An $\mathcal{O}_X$-module $\mathcal{F}$ on a scheme $X$ is quasi-coherent exactly when for each affine open set $U$ and each $f \in \mathcal{O}_X(U)$ the canonical map $\Gamma(U, \mathcal{F})_f \to \Gamma(U_f, \mathcal{F})$ is bijective.
:::

::: proof
1. The canonical morphism belongs to the identity of $M$ in @eq:qcoh-tilde-hom. Over $D(f)$ it is the map $M_f \to \Gamma(D(f), \mathcal{F})$, $m/f^n \mapsto f^{-n}m|_{D(f)}$. By @lem:qcoh-affine-extension it is injective and onto. The sets $D(f)$ are a basis, so the morphism is an isomorphism.
2. The functor is fully faithful by @prop:qcoh-tilde-functor. By part 1 each quasi-coherent sheaf is isomorphic to a sheaf $\widetilde{M}$ with $M = \Gamma(X, \mathcal{F})$.
3. If $\mathcal{F}$ is quasi-coherent, then so is $\mathcal{F}|_U$, and part 1 gives the condition. Conversely, the condition says that $\widetilde{M} \to \mathcal{F}|_U$ with $M = \Gamma(U, \mathcal{F})$ is bijective over all $D(f)$. So $\mathcal{F}|_U \cong \widetilde{M}$ is quasi-coherent for each affine $U$.
:::

::: lean thm:qcoh-affine
:::

So a property that we know for modules is a property of quasi-coherent sheaves on affine schemes. The first use is that global sections are exact there.

::: corollary cor:qcoh-sections-exact (Sections over an affine open set) {lean="none: the proof is long and is left to a later pass"}
Let $0 \to \mathcal{F}' \to \mathcal{F} \to \mathcal{F}'' \to 0$ be an exact sequence of quasi-coherent sheaves on a scheme $X$, and $U$ an affine open set. Then
$$ 0 \to \Gamma(U, \mathcal{F}') \to \Gamma(U, \mathcal{F}) \to \Gamma(U, \mathcal{F}'') \to 0 $$ {#eq:qcoh-sections-exact}
is exact.
:::

::: proof
On $U$ the sequence is associated with the sequence of the modules of sections. By part 1 of @prop:qcoh-tilde-rules both are exact or none.
:::

On an open set that is not affine the last map need not be onto. We see this on $\mathbb{P}^1$ in the questions of @sec:qcoh-proj.

## A sheaf that is not quasi-coherent

::: example ex:qcoh-dvr (Modules on two points)
Let $A$ be a discrete valuation ring with the field of fractions $K$ and the uniformizer $\pi$. Then $X = \operatorname{Spec} A$ has the open sets $\varnothing$, $\{\eta\} = D(\pi)$ and $X$. So an $\mathcal{O}_X$-module is an $A$-module $M = \mathcal{F}(X)$, a vector space $V = \mathcal{F}(\{\eta\})$ over $K$, and an $A$-linear map $\rho : M \to V$. Every such triple is a sheaf, since a cover of $X$ contains $X$ itself. By part 3 of @thm:qcoh-affine it is quasi-coherent exactly when $\rho$ gives an isomorphism $M_\pi = M \otimes_A K \to V$.

So $(A, K)$ with the inclusion is the structure sheaf, and $(K, K)$ is $\widetilde{K}$. The triple $(A, 0)$ is not quasi-coherent, and neither is $(0, K)$. These are the two ways to fail in @lem:qcoh-affine-extension. In $(A, 0)$ the section $1$ vanishes on $D(\pi)$, but no $\pi^n \cdot 1$ is $0$. In $(0, K)$ no $\pi^n \cdot 1$ extends from $D(\pi)$ to $X$.
:::

::: check chk:qcoh-quasi-coherent
1. For a discrete valuation ring $A$ describe the kernel and the cokernel of the morphism $(0, K) \to (A, K)$ of @ex:qcoh-dvr as triples. Which of the sheaves are quasi-coherent?
2. Let $X$ be the disjoint union of $\operatorname{Spec} A$ and $\operatorname{Spec} B$. What is a quasi-coherent sheaf on $X$? Compare with the modules over $A \times B$.
3. Is the constant sheaf $\underline{\mathbb{Z}}$ on $\operatorname{Spec}\mathbb{Z}$ an $\mathcal{O}$-module? Is $\underline{\mathbb{Q}}$ a quasi-coherent sheaf?
4. Where does the proof of @lem:qcoh-affine-extension use that finitely many sets $D(g_i)$ cover $X$?
:::
