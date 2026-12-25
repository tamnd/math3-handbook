---
title: Abelian categories
---

This section defines an abelian category: an additive category with kernels and cokernels in which every monomorphism is a kernel and every epimorphism is a cokernel. Each morphism then factors through its coimage and its image, and the main theorem says that the map between them is an isomorphism. This is the first isomorphism theorem without elements. Free abelian groups and topological abelian groups give additive categories that are not abelian.

## The definition

In $\mathsf{Ab}$ an injective homomorphism $m \colon A \to B$ is the kernel of the quotient map $B \to B / m(A)$, and a surjective homomorphism $e \colon A \to C$ is the cokernel of the inclusion of its kernel. In $\mathsf{Grp}$ the first statement fails: the inclusion of a subgroup that is not normal is a monomorphism, but it is not the kernel of any homomorphism.

::: definition def:abc-abelian (Abelian category)
An **abelian category** is an additive category $\mathcal{A}$ such that

1. each morphism of $\mathcal{A}$ has a kernel and a cokernel,
2. each monomorphism of $\mathcal{A}$ is a kernel of its cokernel, and
3. each epimorphism of $\mathcal{A}$ is a cokernel of its kernel.
:::

::: lean def:abc-abelian
:::

If a monomorphism $m$ is a kernel of some morphism $g$, then it is a kernel of its cokernel $c$. Indeed $g m = 0$, so $g = v c$, and each $h$ with $c h = 0$ satisfies $g h = v c h = 0$, so $h$ factors through $m$. So condition 2 says that each monomorphism is a kernel of some morphism. Conditions 2 and 3 are dual to each other, and the opposite of an abelian category is abelian (@def:cat-opposite).

In an abelian category a morphism that is both mono and epi is an isomorphism. Let $f \colon X \to Y$ be mono and epi. Its cokernel $c \colon Y \to C$ satisfies $c f = 0 = 0 f$, so $c = 0$. A cokernel is epi, and $1_C c = 0 = 0 c$, so $1_C = 0$ and $C$ is a zero object, and $c$ is the morphism $Y \to 0$. By condition 2, $f$ is a kernel of $Y \to 0$. The identity $1_Y$ is another kernel of $Y \to 0$, so $f = 1_Y u$ for an isomorphism $u$, and $f$ is an isomorphism. In $\mathsf{Ring}$ the inclusion $\mathbb{Z} \to \mathbb{Q}$ is mono and epi and not an isomorphism, but $\mathsf{Ring}$ is not additive.

## Coimage and image

Let $\mathcal{A}$ be an additive category with kernels and cokernels, and let $f \colon X \to Y$ have the kernel $k \colon \ker f \to X$ and the cokernel $c \colon Y \to \operatorname{coker} f$. The **coimage** of $f$ is the cokernel $q \colon X \to \operatorname{coim} f$ of $k$. The image of $f$ is the kernel $i \colon \operatorname{im} f \to Y$ of $c$. Since $f k = 0$, there is exactly one $f' \colon \operatorname{coim} f \to Y$ with $f = f' q$. Then $c f' q = c f = 0$, and $q$ is epi, so $c f' = 0$. So $f' = i \bar f$ for exactly one $\bar f \colon \operatorname{coim} f \to \operatorname{im} f$, and
$$ f = i \, \bar f \, q . $$
@fig:abc-coimage-image shows this factorization, and a map between finite cyclic groups.

::: figure fig:abc-coimage-image {fig=f6-abc-coimage-image width=0.95}
Each morphism factors through its coimage and its image, and in an abelian category the map between them is an isomorphism. Left: for $f \colon A \to B$, the coimage is the cokernel of the kernel $\ker f \to A$, and the image is the kernel of the cokernel $B \to \operatorname{coker} f$. The dashed map $\bar f \colon \operatorname{coim} f \to \operatorname{im} f$ is the unique map that makes the diagram commute. Right: the map $f \colon \mathbb{Z}/12 \to \mathbb{Z}/8$ with $f(x) = 2x$. Its kernel $\langle 4 \rangle = \{0, 4, 8\}$ has $3$ elements, its coimage and its image $\langle 2 \rangle = \{0, 2, 4, 6\}$ have $4$ elements each, and its cokernel has $2$. The program checks that $f$ is well defined, lists the four groups, and checks that $\bar f$ sends the $4$ cosets of $\langle 4 \rangle$ to the $4$ elements of $\langle 2 \rangle$ one to one.
:::

::: theorem thm:abc-coimage-image (Coimage and image)
Let $\mathcal{A}$ be an additive category in which each morphism has a kernel and a cokernel. Then $\mathcal{A}$ is abelian exactly when the map $\bar f \colon \operatorname{coim} f \to \operatorname{im} f$ is an isomorphism for each morphism $f$.
:::

::: proof
Let $\mathcal{A}$ be abelian, and use the notation above. First we show that $f' = i \bar f$ is mono. By @prop:abc-mono-kernel it suffices to show that each $g \colon W \to \operatorname{coim} f$ with $f' g = 0$ is $0$. Let $e \colon \operatorname{coim} f \to E$ be a cokernel of $g$. Since $f' g = 0$, we get $f' = h e$ for some $h \colon E \to Y$. The composite $e q$ is epi, so by condition 3 it is a cokernel of its kernel $m \colon M \to X$. Now $f m = h e q m = 0$, so $m = k u$ for some $u$, and $q m = q k u = 0$. So $q$ factors through the cokernel $e q$ of $m$: $q = v e q$ for some $v \colon E \to \operatorname{coim} f$. As $q$ is epi, $v e = 1$. Then $e v e = e$, and $e$ is epi, so $e v = 1$. So $e$ is an isomorphism, and $e g = 0$ gives $g = 0$.

The dual argument shows that $\bar f q$ is epi. Since $i \bar f$ is mono, $\bar f$ is mono, and since $\bar f q$ is epi, $\bar f$ is epi. By the remark after @def:abc-abelian, $\bar f$ is an isomorphism.

Conversely, suppose that each $\bar f$ is an isomorphism, and let $m \colon X \to Y$ be mono. By @prop:abc-mono-kernel its kernel is $0 \to X$. The identity $1_X$ is a cokernel of $0 \to X$, so we may take $q = 1_X$. Then $m = i \bar m$ with $\bar m$ an isomorphism. Since $i$ is a kernel of the cokernel $c$ of $m$, so is $m = i \bar m$. So condition 2 holds, and condition 3 is the dual.
:::

::: lean thm:abc-coimage-image
:::

Three instances follow.

1. *Modules.* The category $\mathsf{Mod}_R$ is abelian, and so are $\mathsf{Ab}$ and $\mathsf{Vect}_K$. The coimage of $f$ is $M / \ker f$, the image is the submodule $f(M)$, and $\bar f$ is the isomorphism of the first isomorphism theorem (@thm:modh-isomorphism-theorems). @exr:abc-prove-coimage checks these identifications.
2. *Finite abelian groups.* The finite abelian groups form an abelian category. Kernels and cokernels in $\mathsf{Ab}$ of maps between finite groups are finite, so the full subcategory has the kernels and the cokernels of $\mathsf{Ab}$, and the maps $\bar f$ are those of $\mathsf{Ab}$. The finitely generated abelian groups and the finite dimensional vector spaces form abelian categories in the same way.
3. *Functor categories.* By @prop:abc-functor-category below, the functors from a small category to an abelian category form an abelian category.

## Additive categories that are not abelian

An additive category with kernels and cokernels can fail to be abelian. @fig:abc-not-abelian shows the reason in the free abelian groups of finite rank.

::: figure fig:abc-not-abelian {fig=f6-abc-not-abelian width=0.9}
Multiplication by $2$ on $\mathbb{Z}$ is a monomorphism and an epimorphism in the category of free abelian groups of finite rank, but it is not an isomorphism. Left: the map $2 \colon \mathbb{Z} \to \mathbb{Z}$ has kernel $0$. Its cokernel in $\mathsf{Ab}$ is $\mathbb{Z}/2$, which is not free, and its cokernel among the free groups is $0$. Right: if $g, h \colon \mathbb{Z} \to \mathbb{Z}^n$ satisfy $g \circ 2 = h \circ 2$, then $2(g(1) - h(1)) = 0$ in $\mathbb{Z}^n$, so $g = h$. The program checks the tests for mono and epi on all maps between $\mathbb{Z}$ and $\mathbb{Z}^2$ with entries from $-3$ to $3$. It checks that each such map $q$ with $q \circ 2 = 0$ is $0$, and that $2k$ is even for each integer $k$, so that $2k = 1$ has no solution.
:::

::: proposition prop:abc-free-not-abelian (Free abelian groups do not form an abelian category)
The full subcategory $\mathcal{F}$ of $\mathsf{Ab}$ of the free abelian groups of finite rank is additive and has kernels and cokernels, but it is not abelian.
:::

::: proof
The category $\mathcal{F}$ contains $0$ and is closed under direct sums, so it is additive. Let $f \colon \mathbb{Z}^k \to \mathbb{Z}^n$. Its kernel in $\mathsf{Ab}$ is a subgroup of $\mathbb{Z}^k$, so it is free of finite rank (@thm:snf-submodule-free). It lies in $\mathcal{F}$, so it is a kernel in $\mathcal{F}$. For the cokernel, let $S$ be the set of $y \in \mathbb{Z}^n$ with $a y \in \operatorname{im} f$ for some integer $a \ne 0$. Then $S$ is a subgroup, and $\mathbb{Z}^n / S$ has no torsion, so it is free (@cor:snf-torsion-free). Let $h \colon \mathbb{Z}^n \to F$ with $F$ free and $h f = 0$. For $y \in S$ with $a y \in \operatorname{im} f$, we get $a h(y) = 0$, so $h(y) = 0$ as $F$ has no torsion. So $h$ vanishes on $S$ and factors through $\mathbb{Z}^n \to \mathbb{Z}^n / S$ in exactly one way. So this map is a cokernel of $f$ in $\mathcal{F}$.

Now let $f = 2 \colon \mathbb{Z} \to \mathbb{Z}$. Its kernel is $0$, so $f$ is mono by @prop:abc-mono-kernel. Here $S = \mathbb{Z}$, so its cokernel in $\mathcal{F}$ is $\mathbb{Z} \to 0$, and $f$ is epi by the dual statement. But $f$ is not an isomorphism, since $1 \notin 2 \mathbb{Z}$. By the remark after @def:abc-abelian, $\mathcal{F}$ is not abelian.
:::

::: lean prop:abc-free-not-abelian
:::

In the language of @thm:abc-coimage-image, the map $2$ has the coimage $\mathbb{Z} / 0 = \mathbb{Z}$ and the image $\ker(\mathbb{Z} \to 0) = \mathbb{Z}$, and $\bar f = 2$ is not an isomorphism. Two more categories fail in other ways.

1. *Topological abelian groups.* They form an additive category with kernels and cokernels. The identity of $\mathbb{R}$, from the discrete topology to the usual topology, is continuous, mono and epi. Its coimage is $\mathbb{R}$ with the discrete topology and its image is $\mathbb{R}$ with the usual topology, and $\bar f$ is not a homeomorphism.
2. *Groups and pointed sets.* $\mathsf{Grp}$ and $\mathsf{Set}_\ast$ have zero objects, kernels and cokernels, but they are not additive. In $\mathsf{Grp}$ a subgroup that is not normal is a monomorphism and not a kernel.

## Functor categories

::: proposition prop:abc-functor-category (Functor categories are abelian)
Let $\mathcal{C}$ be a small category and $\mathcal{A}$ an abelian category. Then the [[functor-category|functor category]] $[\mathcal{C}, \mathcal{A}]$ is abelian. Its sums, zero object, biproducts, kernels and cokernels are computed at each object $X$ of $\mathcal{C}$, and a natural transformation $\alpha$ is mono, epi or an isomorphism exactly when each $\alpha_X$ is.
:::

::: proof
For natural transformations $\alpha, \beta \colon F \Rightarrow G$, the family $(\alpha_X + \beta_X)_X$ is natural, since $G(g) \circ (\alpha_X + \beta_X) = (\alpha_{X'} + \beta_{X'}) \circ F(g)$ by bilinearity. So $[\mathcal{C}, \mathcal{A}]$ is preadditive. Biproducts, kernels and cokernels are finite limits and colimits, and by @thm:lim-pointwise and its dual they exist in $[\mathcal{C}, \mathcal{A}]$ and are computed at each $X$. The constant functor $0$ is a zero object. A transformation $\alpha$ is mono exactly when its kernel is $0$ (@prop:abc-mono-kernel), that is when each $\ker \alpha_X$ is $0$, that is when each $\alpha_X$ is mono. If $\alpha$ is mono, then each $\alpha_X$ is a kernel of its cokernel, so $\alpha$ is a kernel of its cokernel, as both are computed at each $X$. Dually for epimorphisms. A transformation with each $\alpha_X$ an isomorphism is an isomorphism, with the inverse $(\alpha_X^{-1})_X$.
:::

::: lean prop:abc-functor-category
:::

Three instances follow.

1. *Representations.* For a group $G$ and a field $K$, the functors $\mathsf{B}G \to \mathsf{Vect}_K$ are the representations of $G$ on vector spaces, and they form an abelian category. The kernel of a map of representations is the kernel of the linear map, with the action of $G$ restricted.
2. *Chains of maps.* For the poset $\{0 < 1 < 2\}$, the functors to $\mathsf{Ab}$ are the diagrams $A_0 \to A_1 \to A_2$ of abelian groups. A morphism is a commuting ladder of three maps, and its kernel is the diagram of the three kernels.
3. *Presheaves.* For a space $T$, the [[presheaf|presheaves]] of abelian groups on $T$ are the functors from the opposite of the poset of open sets to $\mathsf{Ab}$, and they form an abelian category. Chapter 12 shows that the sheaves also form an abelian category, but their cokernels are not computed at each open set.

::: check chk:abc-abelian
1. For $f \colon \mathbb{Z}/12 \to \mathbb{Z}/8$, $f(x) = 2x$, write $\bar f$ as a map of cosets.
2. In $\mathsf{Ab}$, is the inclusion $\mathbb{Z} \to \mathbb{Q}$ an epimorphism? Find its coimage, its image and its cokernel.
3. In the category of free abelian groups of finite rank, find the cokernel of $\left(\begin{smallmatrix} 2 \\ 4 \end{smallmatrix}\right) \colon \mathbb{Z} \to \mathbb{Z}^2$.
:::
