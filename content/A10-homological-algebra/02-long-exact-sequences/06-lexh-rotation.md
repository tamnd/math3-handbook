---
title: Turning the triangle
---

## The triangle of a morphism

A morphism $f\colon A \to B$ of complexes in an additive category gives the sequence
$$ A \xrightarrow{\ f\ } B \xrightarrow{\ \iota\ } \operatorname{cone}(f) \xrightarrow{\ \pi\ } A[1] . $$ {#eq:lexh-triangle}
We call it the *cone triangle* of $f$. The next morphism would be $f[1]\colon A[1] \to B[1]$, so the sequence goes on without end. On cohomology it is @eq:lexh-cone-long. There no term is special. We now show that this is true for the complexes themselves, in $\mathsf{K}(\mathcal{A})$. The cone triangle of $\iota\colon B \to \operatorname{cone}(f)$ has the complex $\operatorname{cone}(\iota)$ in the third place, and this is a large complex: it contains $B$ twice.

::: theorem thm:lexh-rotation (Rotation)
Let $f\colon A \to B$ be a morphism of complexes in an additive category, and let $\iota\colon B \to \operatorname{cone}(f)$ be as in @eq:lexh-iota-pi. The morphism
$$ \rho\colon \operatorname{cone}(\iota) \to A[1], \qquad \rho(b', a, b) = a , $$
is a homotopy equivalence, with the inverse $\sigma(a) = (-fa, a, 0)$. The composite of $\operatorname{cone}(f) \to \operatorname{cone}(\iota)$ with $\rho$ is $\pi$, and the composite of $\sigma$ with $\operatorname{cone}(\iota) \to B[1]$ is $-f[1]$. So the cone triangle of $\iota$ is isomorphic in $\mathsf{K}(\mathcal{A})$ to
$$ B \xrightarrow{\ \iota\ } \operatorname{cone}(f) \xrightarrow{\ \pi\ } A[1] \xrightarrow{\ -f[1]\ } B[1] . $$ {#eq:lexh-rotated}
:::

::: proof
By @eq:lexh-cone, $\operatorname{cone}(\iota)^i = B^{i+1} \oplus A^{i+1} \oplus B^i$ with
$$ d(b', a, b) = (-db',\ -da,\ b' + fa + db) . $$
So $\rho d = -d\rho$, and $\rho$ is a morphism to $A[1]$. For $\sigma$ we compute $d\sigma(a) = (dfa,\ -da,\ -fa + fa) = (fda,\ -da,\ 0) = \sigma(-da)$, so $\sigma$ is a morphism from $A[1]$. We have $\rho\sigma = 1$. Put $h(b', a, b) = (b, 0, 0)$. Then
$$ \begin{aligned} (dh + hd)(b', a, b) &= (-db,\ 0,\ b) + (b' + fa + db,\ 0,\ 0) \\ &= (b' + fa,\ 0,\ b) = (1 - \sigma\rho)(b', a, b) . \end{aligned} $$
The morphism $\operatorname{cone}(f) \to \operatorname{cone}(\iota)$ is $(a, b) \mapsto (0, a, b)$, and $\rho$ sends this to $a$. The morphism $\operatorname{cone}(\iota) \to B[1]$ is $(b', a, b) \mapsto b'$, and it sends $\sigma(a)$ to $-fa$.
:::

The minus sign is necessary. The term $b'$ in the differential must cancel $fa$, so $\sigma$ has the component $-fa$. @fig:lexh-rotation shows three turns.

::: figure fig:lexh-rotation {fig=a10-lexh-rotation width=0.95}
Three turns of a cone triangle. Each turn drops the first object and adds its shift at the end, with a minus sign on the new morphism. After three turns the three objects are back, shifted by $1$, and all three morphisms have changed their sign.
:::

Apply the theorem again to @eq:lexh-rotated. The triangles after two and three turns are
$$ \operatorname{cone}(f) \xrightarrow{\ \pi\ } A[1] \xrightarrow{-f[1]} B[1] \xrightarrow{-\iota[1]} \operatorname{cone}(f)[1], \qquad A[1] \xrightarrow{-f[1]} B[1] \xrightarrow{-\iota[1]} \operatorname{cone}(f)[1] \xrightarrow{-\pi[1]} A[2] . $$
The second one agrees with a direct computation: the complex $\operatorname{cone}(-f[1])$ is equal to $\operatorname{cone}(f)[1]$, since both have the differential $(a, b) \mapsto (da,\ -fa - db)$. Chapter 11 takes these properties as axioms for a triangulated category.

## Long exact sequences of homotopy classes

The cohomology of a complex of modules is a group of homotopy classes, $H^n(C) = \operatorname{Hom}_{\mathsf{K}}(R, C[n])$, by @thm:chcx-hom-cohomology with the module $R$ in degree $0$. So the next result contains @eq:lexh-cone-long, and it holds in every additive category.

::: corollary cor:lexh-hom-sequence (Homotopy classes and the cone)
Let $f\colon A \to B$ be a morphism of complexes in an additive category $\mathcal{A}$, and let $X$ be a complex. Write $[X, Y]$ for $\operatorname{Hom}_{\mathsf{K}(\mathcal{A})}(X, Y)$. The sequences of abelian groups
$$ \cdots \to [X, A[n]] \to [X, B[n]] \to [X, \operatorname{cone}(f)[n]] \to [X, A[n+1]] \to [X, B[n+1]] \to \cdots $$ {#eq:lexh-hom-out}
$$ \cdots \to [A[1], X[n]] \to [\operatorname{cone}(f), X[n]] \to [B, X[n]] \to [A, X[n]] \to [\operatorname{cone}(f), X[n+1]] \to \cdots $$ {#eq:lexh-hom-into}
are exact. The morphisms are the composition with the shifts of $f$, $\iota$ and $\pi$, in @eq:lexh-hom-into up to signs.
:::

::: proof
For the first sequence we show that $\operatorname{Hom}^\bullet(X, \operatorname{cone}(f))$ is the cone of the morphism $f_*\colon \operatorname{Hom}^\bullet(X, A) \to \operatorname{Hom}^\bullet(X, B)$. An element of degree $n$ is a pair $(u, v)$ with $u \in \operatorname{Hom}^{n+1}(X, A)$ and $v \in \operatorname{Hom}^n(X, B)$. By @eq:chcx-hom-complex its differential is
$$ \bigl(-d_A u - (-1)^n u d_X,\ fu + d_B v - (-1)^n v d_X\bigr) = (-d(u),\ f_*u + d(v)) , $$
since $d(u) = d_A u - (-1)^{n+1} u d_X$. This is @eq:lexh-cone. Now @prop:lexh-cone-sequence and @thm:chcx-hom-cohomology give @eq:lexh-hom-out.

For the second sequence compose with $\pi$ and $\iota$. The sequence of complexes
$$ 0 \to \operatorname{Hom}^\bullet(A[1], X) \to \operatorname{Hom}^\bullet(\operatorname{cone}(f), X) \to \operatorname{Hom}^\bullet(B, X) \to 0 $$
is exact in each degree, because $\operatorname{cone}(f)^i = A^{i+1} \oplus B^i$. Its long exact sequence contains the connecting morphism $[B, X[n]] \to [A[1], X[n+1]] = [A, X[n]]$. A cocycle $v\colon B \to X$ of degree $n$ lifts to $(0, v)$, whose differential has the component $-(-1)^n vf$ on $A[1]$. So this morphism is $v \mapsto (-1)^{n+1} vf$.
:::

The case $n = 0$ of @eq:lexh-hom-into has a direct meaning: a morphism $v\colon B \to X$ extends to $\operatorname{cone}(f)$ exactly when $vf$ is homotopic to $0$. The extensions are the pairs $(s, v)$ with $vf = ds + sd$.

The corollary turns @thm:lexh-cone-contractible into a statement about all $X$ at once. The groups $[X, \operatorname{cone}(f)[n]]$ are $0$ for all $X$ and $n$ exactly when every $[X, A[n]] \to [X, B[n]]$ is bijective. By the Yoneda lemma this says that $f$ is an isomorphism in $\mathsf{K}(\mathcal{A})$.

## The signs of this chapter {#sec:lexh-signs}

These rows extend the table of @sec:chcx-signs.

| Object | Convention |
| --- | --- |
| Cone | $\operatorname{cone}(f)^i = A^{i+1} \oplus B^i$ and $d(a, b) = (-da,\ fa + db)$; $\iota(b) = (0, b)$ and $\pi(a, b) = a$ |
| Connecting morphism of a long exact sequence | $\delta[c] = [a]$ for $gb = c$ and $fa = db$, without a sign; for the sequence of a cone it is $H(f)$ |
| Triangle of a short exact sequence | the third morphism is $\pi$ through $\varphi^{-1}$, and it is $-\delta$ on cohomology and $-\theta$ when the sequence splits in each degree |
| Rotation | $(f, \iota, \pi)$ turns into $(\iota, \pi, -f[1])$ |

Mathlib and Weibel use other signs, and @sec:lexh-other-books compares them.

::: check chk:lexh-rotation
1. Let $A = 0$ in @thm:lexh-rotation. What does the theorem say?
2. Let $f\colon \mathbb{Z} \to \mathbb{Z}$ be the multiplication by $n$, in degree $0$. Write the exact sequence @eq:lexh-hom-out for $X = \mathbb{Z}$.
3. Show from @eq:lexh-hom-out that $\iota f$ is homotopic to $0$, and find the homotopy.
:::
