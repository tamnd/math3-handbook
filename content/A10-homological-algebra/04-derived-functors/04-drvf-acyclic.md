---
title: Acyclic objects
---

## Shifting the degree

Injective resolutions are good for proofs and bad for computations. An injective abelian group such as $\mathbb{Q}$ or $\mathbb{Q}/\mathbb{Z}$ is still small, but over a group ring or for sheaves the injective objects are large. We need less than injectivity.

::: definition def:drvf-acyclic (Acyclic object) {lean="none: the definition is left to a later pass, with the results that use it"}
Let $\mathcal{A}$ have enough injectives, and let $F\colon \mathcal{A} \to \mathcal{B}$ be left exact. An object $Q$ of $\mathcal{A}$ is an **acyclic object for a functor** $F$, or $F$-acyclic, when $R^iF(Q) = 0$ for all $i > 0$.
:::

Injective objects are acyclic for every $F$. If $0 \to A \to Q \to C \to 0$ is exact and $Q$ is $F$-acyclic, then every third term of @eq:drvf-long is $0$ in positive degrees. So $R^iF(C) \cong R^{i+1}F(A)$ for $i \geq 1$, and $R^1F(A)$ is the cokernel of $F(Q) \to F(C)$. We repeat this and lower the degree step by step. The method is called **dimension shifting**.

::: proposition prop:drvf-shifting (Dimension shifting) {lean="none: the proof is long and is left to a later pass"}
Let $n \geq 1$, and let $0 \to A \to Q^0 \to \cdots \to Q^{n-1} \to C \to 0$ be exact with $F$-acyclic objects $Q^0, \dots, Q^{n-1}$. Then $R^iF(C) \cong R^{i+n}F(A)$ for all $i \geq 1$, and $R^nF(A)$ is isomorphic to the cokernel of $F(Q^{n-1}) \to F(C)$.
:::

@exr:drvf-shifting asks for the proof. @fig:drvf-shifting shows the cut into short exact sequences on which it rests.

::: figure fig:drvf-shifting {fig=a10-drvf-shifting width=0.95}
A long exact sequence with acyclic terms $Q^j$, cut into short exact sequences. Each cut raises or lowers the degree by one: $R^3F(A)$ is $R^2F(C^1)$, and this is $R^1F(C^2)$.
:::

## Every acyclic resolution will do

::: lemma lem:drvf-acyclic-complex (Acyclic complexes of acyclic objects) {lean="none: the proof is long and is left to a later pass"}
Let $C$ be an acyclic complex that is bounded below, with $F$-acyclic terms $C^i$. Then $F(C)$ is acyclic.
:::

::: proof
The sequences $0 \to Z^i(C) \to C^i \to Z^{i+1}(C) \to 0$ are exact. For small $i$, $Z^i(C) = 0$. If $Z^i(C)$ is $F$-acyclic, then so is $Z^{i+1}(C)$, since $R^jF(Z^{i+1}(C))$ lies between $R^jF(C^i) = 0$ and $R^{j+1}F(Z^i(C)) = 0$ in @eq:drvf-long. So all $Z^i(C)$ are $F$-acyclic, and $0 \to F(Z^i(C)) \to F(C^i) \to F(Z^{i+1}(C)) \to 0$ is exact for every $i$. So the kernel of $F(C^i) \to F(C^{i+1})$ is $F(Z^i(C))$, and it is the image of $F(C^{i-1})$.
:::

::: theorem thm:drvf-acyclic (Acyclic resolutions compute derived functors) {lean="none: the proof is long and is left to a later pass"}
Let $F$ be left exact and let $\mathcal{A}$ have enough injectives. Let $A \to Q$ be a resolution of $A$ by $F$-acyclic objects, that is, a quasi-isomorphism with $Q^i = 0$ for $i < 0$ and all $Q^i$ $F$-acyclic. Let $A \to I$ be an injective resolution. Each lift $\varphi\colon Q \to I$ of $1_A$ induces isomorphisms $H^i(F(Q)) \cong H^i(F(I)) = R^iF(A)$ for all $i$, and these do not depend on $\varphi$.
:::

::: proof
The lift exists, and it is unique up to homotopy, by @thm:resl-comparison. Both complexes have the cohomology $A$ in degree $0$ and $0$ elsewhere, so $\varphi$ is a quasi-isomorphism. By @cor:lexh-cone-qis its cone is acyclic. The cone is bounded below, and its terms $Q^{i+1} \oplus I^i$ are $F$-acyclic. By @lem:drvf-acyclic-complex, $F(\operatorname{cone}(\varphi))$ is acyclic. This complex is $\operatorname{cone}(F(\varphi))$, since $F$ is additive. So $F(\varphi)$ is a quasi-isomorphism.
:::

The isomorphisms are natural. A morphism $A \to A'$ that lifts to a morphism $Q \to Q'$ of acyclic resolutions gives a square that commutes, since both paths into $H^i(F(I'))$ come from homotopic morphisms $Q \to I'$.

::: example ex:drvf-acyclic (A resolution for the group of order two)
The modules $E(M)$ of @ex:drvf-c2 are acyclic for the invariants. The mono $A \to E(A)$, $a \mapsto (a, sa)$, has the cokernel $A'$, which is the group $A$ with $s$ replaced by $-s$: send $(x, y)$ to $y - sx$. So $A \to E(A) \to E(A') \to E(A) \to \cdots$ is an acyclic resolution. The invariants of $E(M)$ are the pairs $(z, z)$, a copy of $M$. So the complex that computes $R^i$ has the group $A$ in each degree, as in @eq:drvf-c2-complex.
:::

## Composition with an exact functor

::: proposition prop:drvf-exact-composite (Composition with an exact functor) {lean="none: the proof is long and is left to a later pass"}
Let $F\colon \mathcal{A} \to \mathcal{B}$ be left exact, and let $\mathcal{A}$ have enough injectives.

1. If $E\colon \mathcal{B} \to \mathcal{C}$ is exact, then $R^i(EF) \cong E(R^iF)$ for all $i$.
2. Let $\mathcal{A}'$ have enough injectives, and let $E\colon \mathcal{A}' \to \mathcal{A}$ be exact and send injective objects to $F$-acyclic ones. Then $R^i(FE) \cong (R^iF)E$ for all $i$.

Both are isomorphisms of delta functors, and they are the identity in degree $0$.
:::

::: proof
An exact functor keeps long exact sequences and short exact sequences. So $E(R^iF)$ and $(R^iF)E$ are delta functors, with $EF$ and $FE$ in degree $0$. For $i > 0$ they are $0$ on injective objects, in the second case by the hypothesis. So they are effaceable, and @cor:drvf-universal applies.
:::

For part 2, @prop:resl-adjoint is the usual tool: a functor $E$ with an exact left adjoint keeps injective objects. If neither functor is exact, the derived functors of $F$, $E$ and $FE$ are related by a spectral sequence, and this is the subject of Chapter 10.

::: check chk:drvf-acyclic
1. Which abelian groups are acyclic for $F(M) = \{m : 2m = 0\}$? Give one that is not injective.
2. Use $0 \to \mathbb{Z} \to \mathbb{Z}[1/2] \to \mathbb{Z}[1/2]/\mathbb{Z} \to 0$ to compute $R^iF(\mathbb{Z})$ for the same $F$.
3. In @lem:drvf-acyclic-complex, why must $C$ be bounded below? (Look at @prop:chcx-not-contractible.)
:::
