---
title: Universal delta functors
---

## Theories with a long exact sequence

The group $T^1(A)$ of @sec:drvf-opening came from a formula, and $R^1$ of the invariants comes from an injective resolution. Both take the lost elements. To compare them we use what they share: a long exact sequence.

::: definition def:drvf-delta-functor (Delta functor) {lean="none: Mathlib has no delta functors and their universality"}
A **delta functor** $T$ from $\mathcal{A}$ to $\mathcal{B}$ consists of additive functors $T^i\colon \mathcal{A} \to \mathcal{B}$ for $i \geq 0$ and a morphism $\delta\colon T^i(C) \to T^{i+1}(A)$ for each $i$ and each short exact sequence $0 \to A \to B \to C \to 0$, such that:

1. the sequence $0 \to T^0(A) \to T^0(B) \to T^0(C) \xrightarrow{\delta} T^1(A) \to T^1(B) \to \cdots$ is exact;
2. for each morphism of short exact sequences the squares with $\delta$ commute.

A morphism $T \to S$ of delta functors is a family of natural transformations $f^i\colon T^i \to S^i$ that commute with every $\delta$. The delta functor $T$ is *universal* when, for every delta functor $S$, each natural transformation $T^0 \to S^0$ extends to exactly one morphism $T \to S$.
:::

So $T^0$ is left exact. If two universal delta functors have isomorphic functors $T^0$, they are isomorphic, by exactly one isomorphism that extends the given one. By @thm:drvf-long-exact the functors $R^iF$ form a delta functor. We want to see that it is universal, and we want a test for other delta functors.

::: definition def:drvf-effaceable (Effaceable functor) {lean="none: the definition uses delta functors and their universality, which Mathlib does not have"}
An additive functor $T\colon \mathcal{A} \to \mathcal{B}$ is an **effaceable functor** when for every object $A$ there is a mono $u\colon A \to B$ with $T(u) = 0$.
:::

The word says that each element of $T(A)$ is wiped out in a larger object. If $T(I) = 0$ for every injective object $I$ and $\mathcal{A}$ has enough injectives, then $T$ is effaceable. So each $R^iF$ with $i > 0$ is effaceable.

::: theorem thm:drvf-universal (Effaceable delta functors are universal) {lean="none: the statement uses delta functors and their universality, which Mathlib does not have"}
Let $T$ be a delta functor from $\mathcal{A}$ to $\mathcal{B}$. If $T^i$ is effaceable for every $i > 0$, then $T$ is universal.
:::

::: proof
Let $S$ be a delta functor, and suppose that natural transformations $f^0, \dots, f^i$ are given that commute with $\delta$ up to the degree $i$. We show that there is exactly one $f^{i+1}$ that continues them.

*Definition.* Let $u\colon A \to B$ be a mono with $T^{i+1}(u) = 0$, and let $C$ be its cokernel. The rows of
$$ \begin{array}{ccccccc} T^i(B) & \to & T^i(C) & \xrightarrow{\delta_u} & T^{i+1}(A) & \to & 0 \\ \downarrow f^i & & \downarrow f^i & & & & \\ S^i(B) & \to & S^i(C) & \xrightarrow{\delta_u} & S^{i+1}(A) & & \end{array} $$
are exact. The composite $T^i(B) \to T^i(C) \to S^i(C) \to S^{i+1}(A)$ is $0$. So there is exactly one $g_u\colon T^{i+1}(A) \to S^{i+1}(A)$ with $g_u \delta_u = \delta_u f^i$. This is the only possible value of $f^{i+1}$ at $A$, as @fig:drvf-universal shows.

*Naturality.* Let $a\colon A \to A'$, and let $u\colon A \to B$ and $u'\colon A' \to B'$ be monos with $T^{i+1}(u) = 0$ and $T^{i+1}(u') = 0$. Put $w = (u, u'a)\colon A \to B \oplus B'$. Then $w$ is mono and $T^{i+1}(w) = 0$. The projection $B \oplus B' \to B$ gives a morphism from the short exact sequence of $w$ to the one of $u$ that is $1_A$ on $A$. The projection to $B'$ gives a morphism to the sequence of $u'$ that is $a$ on $A$. Let $c'\colon C_w \to C_{u'}$ be its part on the cokernels. All squares with $\delta$ commute, and $f^i$ is natural, so
$$ g_{u'}\, T^{i+1}(a)\, \delta_w = g_{u'}\, \delta_{u'} T^i(c') = \delta_{u'} f^i T^i(c') = \delta_{u'} S^i(c') f^i = S^{i+1}(a)\, \delta_w f^i = S^{i+1}(a)\, g_w\, \delta_w . $$
Since $\delta_w$ is epi, $g_{u'} T^{i+1}(a) = S^{i+1}(a) g_w$. The same computation with $u$ and $1_A$ in place of $u'$ and $a$ gives $g_u = g_w$. So $g_{u'} T^{i+1}(a) = S^{i+1}(a) g_u$. For $a = 1_A$ this says that $g_u$ does not depend on $u$, and we call it $f^{i+1}$. In general it says that $f^{i+1}$ is natural.

*Every sequence.* Let $0 \to A \xrightarrow{u_0} B_0 \to C_0 \to 0$ be exact. Choose a mono $v\colon B_0 \to B$ with $T^{i+1}(v) = 0$, and put $u = v u_0$. Then $T^{i+1}(u) = 0$, and $v$ gives a morphism from the given sequence to the one of $u$, with $1_A$ on $A$ and some $c\colon C_0 \to C$. So $f^{i+1} \delta_{u_0} = f^{i+1} \delta_u T^i(c) = \delta_u f^i T^i(c) = \delta_u S^i(c) f^i = \delta_{u_0} f^i$.
:::

::: figure fig:drvf-universal {fig=a10-drvf-universal width=0.95}
One step of the proof. The top row is exact and ends with $0$, because $T^{i+1}(u) = 0$. So a class in $T^{i+1}(A)$ comes from $T^i(C)$, where $f^i$ is known, and the colored arrow is determined.
:::

::: corollary cor:drvf-universal (Derived functors by their properties) {lean="none: the statement uses delta functors and their universality, which Mathlib does not have"}
Let $\mathcal{A}$ have enough injectives and let $F\colon \mathcal{A} \to \mathcal{B}$ be left exact. The functors $R^iF$ with the morphisms $\delta$ form a universal delta functor. A delta functor $T$ with $T^0 \cong F$ and with $T^i$ effaceable for all $i > 0$ is isomorphic to it, by exactly one isomorphism that extends $T^0 \cong F$.
:::

::: proof
Both delta functors are universal by @thm:drvf-universal. So the isomorphism $T^0 \cong F$ and its inverse extend to morphisms, and their composites extend the identities. By uniqueness the composites are the identities.
:::

In short, two delta functors agree if they agree in degree $0$ and both are effaceable in positive degrees. This is the way to recognize a derived functor that comes from elsewhere.

::: example ex:drvf-c2 (The derived functors of the invariants)
Let $T^i(A)$ be the cohomology of the complex @eq:drvf-c2-complex. A short exact sequence of modules over $\mathbb{Z}[C_2]$ gives a short exact sequence of these complexes, so $T$ is a delta functor by @thm:lexh-long-exact, and $T^0(A) = A^{C_2}$.

It is effaceable. For an abelian group $M$ let $E(M) = M^2$, where $s$ exchanges the two coordinates. On $E(M)$ the map $s - 1$ is $(x, y) \mapsto (y - x, x - y)$, and $s + 1$ is $(x, y) \mapsto (x + y, x + y)$. The kernel of $s + 1$ and the image of $s - 1$ are both the group of the $(-z, z)$. The kernel of $s - 1$ and the image of $s + 1$ are both the group of the $(z, z)$. So $T^i(E(M)) = 0$ for $i > 0$. And $A \to E(A)$, $a \mapsto (a, sa)$, is a mono of modules.

So $T^i$ is the derived functor of degree $i$ of the invariants. For $\mathbb{Z}^-$ the complex is $\mathbb{Z} \xrightarrow{-2} \mathbb{Z} \xrightarrow{0} \mathbb{Z} \xrightarrow{-2} \cdots$. The cohomology is $0$ in the even degrees and $\mathbb{Z}/2$ in the odd degrees. Chapter 6 calls these groups $H^i(C_2, \mathbb{Z}^-)$ and does the same for every group.
:::

The theorem compares two functors, and it also builds natural transformations. If $S$ is any delta functor and $F \to S^0$ is a natural transformation, then it extends to all $R^iF \to S^i$ in one way. @sec:drvf-sheaf uses this to move cohomology classes from one space to another.

There is a dual notion for left derived functors. The morphisms $\delta$ go from $T_{i+1}(C)$ to $T_i(A)$, and a functor is *coeffaceable* when each object $A$ has an epi $P \to A$ that it sends to $0$.

::: check chk:drvf-universal
1. Let $F$ be exact. Which delta functors $T$ with $T^0 = F$ have effaceable functors $T^i$ for all $i > 0$?
2. In @ex:drvf-c2, what are the derived functors on $\mathbb{Z}$ with the trivial action?
3. Where does the proof of @thm:drvf-universal use that $S$ is exact?
:::
