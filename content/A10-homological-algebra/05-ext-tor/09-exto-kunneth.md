---
title: Universal coefficients and Künneth
---

## The cohomology of a tensor product

Let $R$ be a principal ideal domain, and let $C$ and $D$ be complexes of $R$-modules. Do $H(C)$ and $H(D)$ determine $H(C \otimes_R D)$? If $R$ is a field, then $H^n(C \otimes D) \cong \bigoplus_{p+q=n} H^p(C) \otimes H^q(D)$. In general Tor gives a second term, and nothing more, because $\operatorname{Tor}_i$ is $0$ for $i \geq 2$.

::: theorem thm:exto-kunneth (Künneth theorem for complexes) {lean="none: the statement uses the tensor product of complexes, which Mathlib does not have"}
Let $C$ be a complex of flat modules over a principal ideal domain $R$, and $D$ a complex of $R$-modules. For each $n$ there is a natural exact sequence
$$ 0 \to \bigoplus_{p+q=n} H^p(C) \otimes_R H^q(D) \to H^n(C \otimes_R D) \to \bigoplus_{p+q=n+1} \operatorname{Tor}_1^R(H^p(C), H^q(D)) \to 0 . $$ {#eq:exto-kunneth}
It splits when all modules $C^p$ and $D^q$ are projective. This is the **Künneth theorem for complexes**.
:::

::: proof
Let $Z^p \subseteq C^p$ be the cocycles and $B^p$ the coboundaries. Submodules of flat modules over $R$ are torsion-free, so they are flat (@thm:injf-flat-torsion-free). Let $Z$ and $B$ be the complexes with these modules and with zero differentials. Up to the sign of $d$ on $B[1]$, which is $0$, the differential of $C$ gives an exact sequence of complexes
$$ 0 \to Z \to C \xrightarrow{\ d\ } B[1] \to 0 . $$ {#eq:exto-zb}
The modules $B^{p+1}$ are flat, so the sequence stays exact after $- \otimes_R D$. The modules $Z^p$ are flat and $Z$ has zero differentials, so $H^n(Z \otimes_R D) = \bigoplus_{p+q=n} Z^p \otimes_R H^q(D)$, and in the same way $H^n(B[1] \otimes_R D) = \bigoplus_{p+q=n+1} B^p \otimes_R H^q(D)$.

The connecting map $H^n(B[1] \otimes_R D) \to H^{n+1}(Z \otimes_R D)$ is induced by the inclusions $B^p \to Z^p$. Indeed, let $b = dc \in B^p$ and let $z \in D^q$ be a cocycle. Then $c \otimes z$ lifts $b \otimes z$, and $d(c \otimes z) = dc \otimes z = b \otimes z$.

The sequence $0 \to B^p \to Z^p \to H^p(C) \to 0$ is a flat resolution of $H^p(C)$. So $B^p \otimes_R H^q(D) \to Z^p \otimes_R H^q(D)$ has the cokernel $H^p(C) \otimes_R H^q(D)$ and the kernel $\operatorname{Tor}_1^R(H^p(C), H^q(D))$ (@thm:exto-tor-balance). The long exact sequence says that $H^n(C \otimes_R D)$ is an extension of the kernel of the connecting map in degree $n$ by the cokernel of the one in degree $n - 1$. This is @eq:exto-kunneth. All steps are natural in $C$ and $D$.

*The splitting.* Let all $C^p$ be projective. Then $B^{p+1}$ is projective (@cor:exto-pid), so $C^p = Z^p \oplus L^p$ for a submodule $L^p$. Define $\rho\colon C \to H(C)$ as the projection to $Z^p$ followed by $Z^p \to H^p(C)$, where $H(C)$ has zero differentials. Then $\rho d = 0$, so $\rho$ is a morphism of complexes, and it induces the identity on cohomology. Take $\rho'\colon D \to H(D)$ in the same way. Then $\rho \otimes \rho'$ induces a map $H^n(C \otimes_R D) \to \bigoplus H^p(C) \otimes_R H^q(D)$ that splits the first map.
:::

With homology indices the Tor term of $H_n(C \otimes_R D)$ has $p + q = n - 1$ (@fig:exto-kunneth).

::: figure fig:exto-kunneth {fig=a10-exto-kunneth width=0.95}
The two sums in the Künneth theorem for homology, with $C = D$ the complex of the projective plane. A dot at $(p, q)$ is the tensor product of $H_p$ and $H_q$, and it counts for $n = p + q$. A colored ring is their $\operatorname{Tor}_1$, and it counts for $n = p + q + 1$.
:::

::: example ex:exto-projective-planes (Two projective planes)
Let $C$ be the complex $\mathbb{Z} \xrightarrow{2} \mathbb{Z} \xrightarrow{0} \mathbb{Z}$ in the homology degrees $2, 1, 0$. It computes the homology of the real projective plane: $H_0 = \mathbb{Z}$, $H_1 = \mathbb{Z}/2$ and $H_2 = 0$. In @fig:exto-kunneth we read
$$ H_0(C \otimes C) = \mathbb{Z}, \quad H_1 = (\mathbb{Z}/2)^2, \quad H_2 = \mathbb{Z}/2, \quad H_3 = \operatorname{Tor}_1(\mathbb{Z}/2, \mathbb{Z}/2) = \mathbb{Z}/2, \quad H_4 = 0 . $$
The tensor product of $H(C)$ with itself does not see $H_3$.
:::

## Universal coefficients

::: theorem thm:exto-universal-coefficients (Universal coefficients) {lean="none: the statement uses the tensor product of complexes, which Mathlib does not have"}
Let $R$ be a principal ideal domain, $M$ an $R$-module and $C$ a complex of projective $R$-modules. For each $n$ there are exact sequences, natural in $C$ and $M$,
$$ 0 \to H_n(C) \otimes_R M \to H_n(C \otimes_R M) \to \operatorname{Tor}_1^R(H_{n-1}(C), M) \to 0 , $$ {#eq:exto-uct-homology}
$$ 0 \to \operatorname{Ext}_R^1(H_{n-1}(C), M) \to H^n(\operatorname{Hom}^\bullet(C, M)) \to \operatorname{Hom}_R(H_n(C), M) \to 0 . $$ {#eq:exto-uct-cohomology}
Both split. This is the **universal coefficient theorem for complexes**.
:::

::: proof
The first sequence is @eq:exto-kunneth for $D = M$ in degree $0$. The map $\rho \otimes 1$ of the last proof splits it, also when $M$ is not projective.

For the second, write $C_n$, $Z_n$ and $B_n$ for the modules, the cycles and the boundaries in homology degree $n$. All are projective, so @eq:exto-zb splits in each degree. The functor $\operatorname{Hom}(-, M)$ gives an exact sequence of complexes with the terms
$$ 0 \to \operatorname{Hom}(B_{n-1}, M) \to \operatorname{Hom}(C_n, M) \to \operatorname{Hom}(Z_n, M) \to 0 , $$
and the outer complexes have zero differentials. Up to a sign, the connecting map $\operatorname{Hom}(Z_n, M) \to \operatorname{Hom}(B_n, M)$ is the restriction: extend $f\colon Z_n \to M$ to $C_n$ and compose with $d$. By the projective resolution $0 \to B_n \to Z_n \to H_n(C) \to 0$ its kernel is $\operatorname{Hom}(H_n(C), M)$ and its cokernel is $\operatorname{Ext}_R^1(H_n(C), M)$. The long exact sequence gives @eq:exto-uct-cohomology. Composition with $\rho$ sends $\operatorname{Hom}(H_n(C), M)$ to classes in $H^n(\operatorname{Hom}^\bullet(C, M))$ and splits the second map.
:::

For $M = \mathbb{Z}/m$ and $R = \mathbb{Z}$ the sequence @eq:exto-uct-homology is @eq:lexh-bockstein of @sec:lexh-bockstein. The theorem adds that it splits.

::: example ex:exto-not-natural (The splittings are not natural)
Let $C$ be the complex $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$ in the homology degrees $1$ and $0$, and let $C'$ be $\mathbb{Z}$ in degree $1$. The identity in degree $1$ is a morphism $f\colon C \to C'$. We have $H_1(C) = 0$ and $H_0(C') = 0$, so $f$ is $0$ on homology. But $H_1(C \otimes \mathbb{Z}/2) \to H_1(C' \otimes \mathbb{Z}/2)$ is the identity of $\mathbb{Z}/2$. With a natural splitting, $f \otimes \mathbb{Z}/2$ would act on the two summands by the maps that $f$ induces on homology, and so it would be $0$.
:::

So the homology groups of $C$ determine the groups with coefficients, but the maps on homology do not determine the maps with coefficients.

::: check chk:exto-kunneth
1. Let $C$ be the complex of the projective plane. Find $H_n(C \otimes \mathbb{Z}/2)$ and $H^n(\operatorname{Hom}^\bullet(C, \mathbb{Z}))$ for all $n$.
2. Let $C$ and $D$ be complexes of free abelian groups with $H(C) = \mathbb{Z}/3$ and $H(D) = \mathbb{Z}/5$, each in one degree. Find $H(C \otimes D)$.
3. Where does the proof use that $R$ is a principal ideal domain?
:::
