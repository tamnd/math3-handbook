---
title: Sheaves of modules
---

## Modules over the structure sheaf

::: definition def:qcoh-module (Sheaf of modules)
Let $X$ be a ringed space. A **sheaf of modules** on $X$, or an $\mathcal{O}_X$-*module*, is a sheaf $\mathcal{F}$ of abelian groups together with the structure of an $\mathcal{O}_X(U)$-module on $\mathcal{F}(U)$ for each open set $U$, such that
$$ (as)|_V = a|_V \, s|_V \qquad \text{for } V \subseteq U,\ a \in \mathcal{O}_X(U),\ s \in \mathcal{F}(U) . $$
A *morphism* $\varphi : \mathcal{F} \to \mathcal{G}$ of $\mathcal{O}_X$-modules is a morphism of sheaves such that each $\varphi_U$ is $\mathcal{O}_X(U)$-linear. An $\mathcal{O}_X$-*submodule* of $\mathcal{F}$ is a subsheaf $\mathcal{F}'$ such that each $\mathcal{F}'(U)$ is a submodule of $\mathcal{F}(U)$.
:::

::: lean def:qcoh-module
:::

The structure sheaf $\mathcal{O}_X$ is an $\mathcal{O}_X$-module. The stalk $\mathcal{F}_x$ is a module over $\mathcal{O}_{X, x}$, by $a_x s_x = (as)_x$. We write $\mathcal{F}|_U$ for the restriction to an open set $U$. It is a module over $\mathcal{O}_U = \mathcal{O}_X|_U$.

Which constructions with sheaves of abelian groups give $\mathcal{O}_X$-modules? The kernel of a morphism $\varphi$ is $U \mapsto \ker \varphi_U$, and this is a submodule. For the cokernel and the image we need the sheafification of a presheaf $\mathcal{P}$ of $\mathcal{O}_X$-modules. A section of the sheafification over $U$ is a family of germs $(p_x)_{x \in U}$ that comes locally from sections of $\mathcal{P}$ (@thm:shv-sheafification). If $a \in \mathcal{O}_X(U)$, then $(a_x p_x)_x$ is again such a family. So the sheafification is an $\mathcal{O}_X$-module, and each morphism from $\mathcal{P}$ to an $\mathcal{O}_X$-module factors through it by a linear map.

::: proposition prop:qcoh-abelian (Kernels, cokernels, exact sequences)
Let $X$ be a ringed space. The kernel, the image and the cokernel of a morphism of $\mathcal{O}_X$-modules, taken for the sheaves of abelian groups, are $\mathcal{O}_X$-modules. The $\mathcal{O}_X$-modules form an abelian category. A sequence of $\mathcal{O}_X$-modules is exact exactly when the sequences of the stalks at all points are exact.
:::

::: proof
We have seen the first claim. The universal properties of kernel and cokernel hold for linear maps, since the maps that they give are linear. A morphism that is an isomorphism of sheaves of abelian groups has a linear inverse. So the axioms of an [[abelian-category|abelian category]] follow from those for sheaves of abelian groups, and so does the test on stalks (@thm:shv-abelian).
:::

::: lean prop:qcoh-abelian
:::

The *direct sum* $\bigoplus_i \mathcal{F}_i$ is the sheafification of $U \mapsto \bigoplus_i \mathcal{F}_i(U)$. For finitely many summands this presheaf is a sheaf already. Its stalks are the direct sums of the stalks, and a morphism from it is a family of morphisms $\mathcal{F}_i \to \mathcal{G}$.

A section $s \in \Gamma(X, \mathcal{F})$ is the same as a morphism $\mathcal{O}_X \to \mathcal{F}$, by $a \mapsto as$. So a family $(s_i)_{i \in I}$ of sections is the same as a morphism from $\mathcal{O}_X^{(I)}$, the direct sum of copies of $\mathcal{O}_X$. The sections *generate* $\mathcal{F}$ if this morphism is onto, that is, if the germs of the $s_i$ generate each stalk $\mathcal{F}_x$.

## Tensor products and sheaves of homomorphisms

::: definition def:qcoh-tensor (Tensor product and sheaf of homomorphisms) {lean="none: the definition is left to a later pass, with the results that use it"}
Let $\mathcal{F}$ and $\mathcal{G}$ be $\mathcal{O}_X$-modules.

1. The **tensor product of sheaves of modules** $\mathcal{F} \otimes_{\mathcal{O}_X} \mathcal{G}$ is the sheafification of the presheaf $U \mapsto \mathcal{F}(U) \otimes_{\mathcal{O}_X(U)} \mathcal{G}(U)$.
2. The **sheaf of homomorphisms** $\mathcal{H}om_{\mathcal{O}_X}(\mathcal{F}, \mathcal{G})$ has as sections over $U$ the morphisms $\mathcal{F}|_U \to \mathcal{G}|_U$ of $\mathcal{O}_U$-modules, with the usual restriction.
:::

The second rule is a sheaf already, because morphisms glue (@lem:lrs-glue-maps). It is not $U \mapsto \operatorname{Hom}(\mathcal{F}(U), \mathcal{G}(U))$: a linear map $\mathcal{F}(U) \to \mathcal{G}(U)$ says nothing about smaller open sets, so this rule has no restriction maps.

The first rule needs the sheafification. In @sec:qcoh-proj we meet two sheaves on $\mathbb{P}^1$ such that one of them has only the section $0$, but the tensor product is $\mathcal{O}$ (@ex:qcoh-minus-one). The stalks are as expected:
$$ (\mathcal{F} \otimes_{\mathcal{O}_X} \mathcal{G})_x \cong \mathcal{F}_x \otimes_{\mathcal{O}_{X,x}} \mathcal{G}_x . $$ {#eq:qcoh-tensor-stalk}
Indeed, sheafification does not change stalks. The germs $s_x \otimes t_x \mapsto (s \otimes t)_x$ give a map from right to left, and the presheaf gives a map from left to right. They are inverse to each other. The universal property is that of modules: a morphism $\mathcal{F} \otimes \mathcal{G} \to \mathcal{H}$ is the same as a family of bilinear maps $\mathcal{F}(U) \times \mathcal{G}(U) \to \mathcal{H}(U)$ that commute with restriction. Restriction to an open set commutes with both constructions.

## Locally free sheaves

::: definition def:qcoh-locally-free (Locally free sheaf) {lean="none: the definition is left to a later pass, with the results that use it"}
An $\mathcal{O}_X$-module is *free* if it is isomorphic to $\mathcal{O}_X^{(I)}$ for a set $I$. It is a **locally free sheaf** if $X$ has an open cover by sets $U$ such that each $\mathcal{F}|_U$ is free. It is *locally free of rank* $r$ if each $\mathcal{F}|_U$ is isomorphic to $\mathcal{O}_U^r$ for the sets $U$ of an open cover.
:::

The sheaves $\mathcal{O}(d)$ on projective space are locally free of rank $1$ (@sec:qcoh-proj). For the locally free modules of A7 see @prop:qcoh-free-modules.

## Change of the space

Let $f : X \to Y$ be a morphism of ringed spaces, with the homomorphism $f^\flat : \mathcal{O}_Y \to f_\ast \mathcal{O}_X$. If $\mathcal{F}$ is an $\mathcal{O}_X$-module, then the direct image $f_\ast \mathcal{F}$ is an $\mathcal{O}_Y$-module: a function $b \in \mathcal{O}_Y(V)$ acts on $\mathcal{F}(f^{-1}(V))$ by $f^\flat(b)$.

In the other direction the inverse image $f^{-1}\mathcal{G}$ of an $\mathcal{O}_Y$-module is only a module over the sheaf of rings $f^{-1}\mathcal{O}_Y$. The homomorphism $f^{-1}\mathcal{O}_Y \to \mathcal{O}_X$ that belongs to $f^\flat$ lets us extend the scalars.

::: definition def:qcoh-pullback (Pullback)
The **pullback of a sheaf of modules** $\mathcal{G}$ on $Y$ under $f : X \to Y$ is the $\mathcal{O}_X$-module $f^\ast \mathcal{G} = \mathcal{O}_X \otimes_{f^{-1}\mathcal{O}_Y} f^{-1}\mathcal{G}$.
:::

::: lean def:qcoh-pullback
:::

By @eq:lrs-pullback-stalk and @eq:qcoh-tensor-stalk its stalks are
$$ (f^\ast \mathcal{G})_x = \mathcal{O}_{X, x} \otimes_{\mathcal{O}_{Y, f(x)}} \mathcal{G}_{f(x)} . $$ {#eq:qcoh-pullback-stalk}
For the inclusion of an open set $U$ the pullback is the restriction $\mathcal{G}|_U$. A section $t$ of $\mathcal{G}$ over $V$ gives the section $f^\ast t = 1 \otimes t$ of $f^\ast \mathcal{G}$ over $f^{-1}(V)$.

::: proposition prop:qcoh-adjunction (Pullback and direct image)
Let $f : X \to Y$ be a morphism of ringed spaces, $\mathcal{F}$ an $\mathcal{O}_X$-module and $\mathcal{G}$ an $\mathcal{O}_Y$-module. There is a bijection, natural in $\mathcal{F}$ and $\mathcal{G}$,
$$ \operatorname{Hom}_{\mathcal{O}_X}(f^\ast \mathcal{G}, \mathcal{F}) \cong \operatorname{Hom}_{\mathcal{O}_Y}(\mathcal{G}, f_\ast \mathcal{F}) . $$ {#eq:qcoh-adjunction}
It sends $\varphi$ to the morphism $t \mapsto \varphi(f^\ast t)$.
:::

::: proof
For sheaves of abelian groups, @thm:shv-image-adjunction gives a natural bijection between the morphisms $\psi : \mathcal{G} \to f_\ast \mathcal{F}$ and the morphisms $\varphi_0 : f^{-1}\mathcal{G} \to \mathcal{F}$. On germs it is $\varphi_0(t_{f(x)}) = \psi(t)_x$ for $x \in X$. Now $\psi$ is $\mathcal{O}_Y$-linear when $\psi(bt) = f^\flat(b)\psi(t)$ for all sections $b, t$. Two sections of $\mathcal{F}$ are equal when their germs are. So this says $\varphi_0(b_{f(x)} t_{f(x)}) = f^\flat(b)_x\, \varphi_0(t_{f(x)})$ for all $x$, that is, $\varphi_0$ is linear over $f^{-1}\mathcal{O}_Y$. By the universal property of the tensor product such a $\varphi_0$ is the same as an $\mathcal{O}_X$-linear map $\varphi : f^\ast\mathcal{G} \to \mathcal{F}$, with $\varphi(a \otimes t) = a\varphi_0(t)$.
:::

::: lean prop:qcoh-adjunction
:::

::: proposition prop:qcoh-pullback-rules (Rules for the pullback)
Let $f : X \to Y$ be a morphism of ringed spaces.

1. $f^\ast \mathcal{O}_Y = \mathcal{O}_X$. The functor $f^\ast$ keeps cokernels and direct sums.
2. $f^\ast(\mathcal{G} \otimes \mathcal{G}') \cong f^\ast\mathcal{G} \otimes f^\ast\mathcal{G}'$, and $(g \circ f)^\ast \cong f^\ast g^\ast$ for $g : Y \to Z$.
3. If $\mathcal{G}$ is locally free of rank $r$, then so is $f^\ast\mathcal{G}$.
:::

::: proof
1. The first claim is $\mathcal{O}_X \otimes_{f^{-1}\mathcal{O}_Y} f^{-1}\mathcal{O}_Y = \mathcal{O}_X$. By @eq:qcoh-adjunction a morphism from $f^\ast \mathcal{G}$ is a morphism from $\mathcal{G}$, and the universal properties of cokernels and direct sums are about morphisms from them.
2. The bilinear maps $(t, t') \mapsto f^\ast t \otimes f^\ast t'$ give a morphism $\mathcal{G} \otimes \mathcal{G}' \to f_\ast(f^\ast\mathcal{G} \otimes f^\ast\mathcal{G}')$, so a morphism from $f^\ast(\mathcal{G} \otimes \mathcal{G}')$. On the stalks it is the isomorphism $B \otimes_A (M \otimes_A M') \cong (B \otimes_A M) \otimes_B (B \otimes_A M')$. For the second claim, $(g \circ f)_\ast = g_\ast f_\ast$, and an adjoint functor is unique up to isomorphism (@thm:adj-unique).
3. If $\mathcal{G}|_V \cong \mathcal{O}_V^r$, then the pullback is $\mathcal{O}^r$ on $f^{-1}(V)$ by part 1.
:::

::: lean prop:qcoh-pullback-rules
:::

The pullback does not keep kernels, because the tensor product of modules does not. The direct image keeps kernels but not cokernels (@prop:lrs-exact, @ex:lrs-not-exact).

::: check chk:qcoh-modules
1. Let $s$ be a section of an $\mathcal{O}_X$-module $\mathcal{F}$. Show that the morphism $\mathcal{O}_X \to \mathcal{F}$, $a \mapsto as$, is injective when $X$ is integral, $\mathcal{F} = \mathcal{O}_X$ and $s \ne 0$.
2. Let $X$ be one point with the ring $A$. What is an $\mathcal{O}_X$-module? What are $\otimes$ and $\mathcal{H}om$?
3. Let $\mathcal{F}$ be locally free of rank $r$ and $\mathcal{G}$ locally free of rank $s$. Show that $\mathcal{F} \otimes \mathcal{G}$ and $\mathcal{H}om(\mathcal{F}, \mathcal{G})$ are locally free, and find the ranks.
4. Let $i : \{\mathfrak{p}\} \to \operatorname{Spec}\mathbb{Z}$ be the inclusion of the point $(5)$, as a morphism from $\operatorname{Spec}\mathbb{F}_5$. Compute $i^\ast$ of the $\mathbb{Z}$-linear map $5 : \mathcal{O} \to \mathcal{O}$. Is $i^\ast$ exact?
:::
