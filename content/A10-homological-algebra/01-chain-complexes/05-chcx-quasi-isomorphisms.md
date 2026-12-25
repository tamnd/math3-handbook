---
title: Quasi-isomorphisms
---

## The definition

::: definition def:chcx-quasi-isomorphism (Quasi-isomorphism)
Let $\mathcal{A}$ be abelian. A morphism of complexes $f\colon A \to B$ is a **quasi-isomorphism** when $H^i(f)$ is an isomorphism for every $i$.
:::

::: lean def:chcx-quasi-isomorphism
:::

So $C$ is acyclic exactly when $0 \to C$ is a quasi-isomorphism. Two composable morphisms and their composite have the property of *two out of three*: if two of them are quasi-isomorphisms, so is the third. A homotopy equivalence is a quasi-isomorphism, since $H^i$ is a functor on $\mathsf{K}(\mathcal{A})$. The converse is false.

::: example ex:chcx-no-inverse (A quasi-isomorphism without an inverse)
Let $P$ be $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$ in the degrees $-1$ and $0$, and let $f\colon P \to \mathbb{Z}/2$ be the quotient map in degree $0$. Then $H^{-1}(P) = 0$ and $H^0(P) = \mathbb{Z}/2$, so $f$ is a quasi-isomorphism. Each homomorphism $\mathbb{Z}/2 \to \mathbb{Z}$ is $0$. So the only morphism $\mathbb{Z}/2 \to P$ is $0$, and $f$ has no inverse in $\mathsf{K}(\mathsf{Ab})$. A quasi-isomorphism does not give one in the other direction. The functor $- \otimes \mathbb{Z}/2$ sends $f$ to a morphism from $\mathbb{Z}/2 \xrightarrow{0} \mathbb{Z}/2$ to $\mathbb{Z}/2$, and this is not a quasi-isomorphism.
:::

The complex $P$ is the module $\mathbb{Z}/2$ in another form, with free terms. Chapter 3 builds such a $P$ for every module.

::: proposition prop:chcx-not-contractible (An acyclic complex that is not contractible) {lean="none: the proof is long and is left to a later pass"}
The complex $C$ of @eq:chcx-periodic, with $C^i = \mathbb{Z}/4$ and $d^i = 2$ for every $i \in \mathbb{Z}$, is acyclic and not contractible.
:::

::: proof
It is acyclic by @sec:chcx-opening. A homotopy $s$ consists of multiplications by elements $s^i \in \mathbb{Z}/4$. The equation $1 = ds + sd$ says that $1 = 2s^i + 2s^{i+1}$ in $\mathbb{Z}/4$. The right side is $0$ or $2$, so there is no solution.
:::

There is a second proof. If $C$ were contractible, so would be $C \otimes \mathbb{Z}/2$, by @prop:chcx-additive-homotopy. But its cohomology is $\mathbb{Z}/2$ in every degree. @fig:chcx-periodic shows both complexes.

::: figure fig:chcx-periodic {fig=a10-chcx-periodic width=0.95}
The complex $\mathbb{Z}/4$ with all maps $2$, and its image under $- \otimes \mathbb{Z}/2$. Top: each map sends $1$ and $3$ to $2$, and $0$ and $2$ to $0$, so the kernel $\{0, 2\}$ is the image. Bottom: every map is $0$, and the cohomology is $\mathbb{Z}/2$ in each degree.
:::

## Which functors keep quasi-isomorphisms

::: proposition prop:chcx-exact-functors (Exact functors) {lean="none: the proof is long and is left to a later pass"}
Let $F\colon \mathcal{A} \to \mathcal{B}$ be an exact functor between abelian categories. Then $H^i(F(C)) \cong F(H^i(C))$, naturally in the complex $C$, and $F$ keeps quasi-isomorphisms and acyclic complexes.
:::

::: proof
An exact functor keeps kernels, cokernels and images. So it sends $Z^i(C)$, $B^i(C)$ and their quotient to the ones of $F(C)$. The statements on quasi-isomorphisms follow.
:::

The converse holds as well (@exr:chcx-keeps-qis). So a functor such as $- \otimes \mathbb{Z}/2$ or $\operatorname{Hom}(\mathbb{Z}/2, -)$ must destroy some quasi-isomorphisms.

On two classes of complexes the difference disappears. An acyclic complex of vector spaces is contractible (@exr:chcx-vector-spaces), and so is a bounded above acyclic complex of projective modules (@exr:chcx-bounded-projective). The complex of @prop:chcx-not-contractible has free terms over $\mathbb{Z}/4$, and it is not bounded above. Chapter 3 proves that a quasi-isomorphism between bounded above complexes of projective objects is a homotopy equivalence. Chapter 12 makes all quasi-isomorphisms invertible, in the derived category.

::: check chk:chcx-quasi-isomorphisms
1. Let $f\colon A \to B$ and $g\colon B \to C$ be morphisms of complexes such that $gf$ and $g$ are quasi-isomorphisms. Why is $f$ one?
2. Is the morphism from $\mathbb{Z} \xrightarrow{1} \mathbb{Z}$ to $0$ a homotopy equivalence?
3. Apply $\operatorname{Hom}(\mathbb{Z}/2, -)$ to $f$ of @ex:chcx-no-inverse. Is the result a quasi-isomorphism?
:::
