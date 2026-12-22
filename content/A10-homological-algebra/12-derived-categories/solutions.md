---
title: Solutions
---

## Check yourself

::: answer chk:dcat-opening
1. The inclusion $P \to P' = P \oplus (\mathbb{Z} \xrightarrow{1} \mathbb{Z})$ of the first summand. One composite is $1_P$. The other one differs from $1_{P'}$ by the projection to the second summand, which is contractible.
2. A morphism is a homomorphism $\mathbb{Z}/2 \to \mathbb{Q}/\mathbb{Z}$ whose composite with $2$ is $0$. There are two of them, $0$ and the inclusion. No homotopy is possible, since $I^{-1} = 0$. So there are two morphisms in $\mathsf{K}(\mathsf{Ab})$.
3. The morphism $X \to 0$ is a quasi-isomorphism, so $F(X) \cong F(0) = 0$.
:::

::: answer chk:dcat-definition
1. The cokernel $B/f(A)$, by @thm:dcat-triangulated for $0 \to A \to B \to B/f(A) \to 0$.
2. Always. The complex $\tau^{\ge n+1}X$ has cohomology only in degrees $\geq n + 1$, and $(\tau^{\le n}X)[1]$ only in degrees $\leq n - 1$.
3. An acyclic complex of vector spaces is contractible, so $\mathcal{N}$ consists of the zero objects of $\mathsf{K}(\mathcal{A})$. A quasi-isomorphism has a contractible cone, so it is already an isomorphism in $\mathsf{K}(\mathcal{A})$. So $\mathsf{K}(\mathcal{A})$ is its own localization.
:::

::: answer chk:dcat-ext
1. The group is $\operatorname{Ext}^{-1}(A, B) = 0$ if there are enough injectives or projectives. In general the proof of @thm:dcat-embedding works: replace $W$ in a roof by $\tau^{\le 0}W$. A morphism from it to $B[-1]$, which has only a term in degree $1$, is $0$.
2. The morphism $0$, because $c(\xi) = 0$ for a split extension.
3. It is $\operatorname{Ext}^1(\mathbb{Z}/6, \mathbb{Z}) \cong \mathbb{Z}/6$. The extension $0 \to \mathbb{Z} \xrightarrow{6} \mathbb{Z} \to \mathbb{Z}/6 \to 0$ belongs to a generator, since the middle group has no torsion.
:::

::: answer chk:dcat-injectives
1. Part 2. The complexes $I$ and $J$ are isomorphic in $\mathsf{D}^+(\mathcal{A})$, because both are isomorphic to the object. The functor is fully faithful, so they are isomorphic in $\mathsf{K}(\mathcal{A})$.
2. In @lem:resl-acyclic-maps. The homotopy is built degree by degree, and one begins below the lowest term of $I$.
3. No. The group $H^0(\mathbb{Q}/\mathbb{Z}) = \mathbb{Q}/\mathbb{Z}$ is not finitely generated.
:::

::: answer chk:dcat-unbounded
1. Yes. An acyclic complex $N$ of vector spaces is contractible, so every morphism $P \to N$ is homotopic to $0$.
2. Let $x = (x_n)$ be nonzero, and let $n$ be the smallest index with $x_n \neq 0$. The component of $(1 - i)(x)$ at $n$ is $x_n \neq 0$.
3. The identity is a morphism from the K-projective complex $P$ to the acyclic complex $P$. So it is homotopic to $0$.
:::

::: answer chk:dcat-hereditary
1. All of them, by @thm:dcat-hereditary.
2. By @eq:dcat-hereditary-hom it is $\operatorname{Hom}(\mathbb{Z}/2, \mathbb{Z}/2)^2 \times \operatorname{Ext}^1(\mathbb{Z}/2, \mathbb{Z}/2)$, of order $8$. The last factor is $\operatorname{Ext}^1(H^1(X), H^0(X))$.
3. Two. The class $e(X)$ is in a group of order $2$, and $X$ is determined by it up to isomorphism, because $X[1]$ is the cone of $e(X)$. The two cases are the sum and the complex of @ex:dcat-z4-complex.
:::

::: answer chk:dcat-t-structures
1. Only for $n = 0$, since $H^{-n}(X[n]) = H^0(X) \neq 0$.
2. The torsion groups. These are the objects of the heart with $H^{-1}(X) = 0$.
3. Let $A \to X \to B$ and $A' \to X \to B'$ be two such triangles. The groups $\operatorname{Hom}(A, B')$ and $\operatorname{Hom}(A, B'[-1])$ are $0$. So $\operatorname{Hom}(A, A') \to \operatorname{Hom}(A, X)$ is bijective by @prop:tria-long-exact, and there is exactly one morphism $A \to A'$ over $1_X$. The same holds with $A$ and $A'$ exchanged, so $A \cong A'$ over $X$. Then $B \cong B'$ by @prop:tria-five.
:::

::: answer chk:dcat-perfect
1. No. It has infinitely many nonzero cohomology groups. By @thm:dcat-perfect it is also not compact.
2. Those for which $\bigoplus_i H^i(X)$ has finite dimension.
3. Take $X$ as a bounded complex of projective modules. The group is $H^n\operatorname{Hom}^\bullet(X, Y)$, and $\operatorname{Hom}(X^{-n}, Y)$ is nonzero for only finitely many $n$.
:::

## Exercises

::: solution exr:dcat-vector-spaces
In both categories the zero objects are the acyclic complexes. In $\mathsf{D}(k)$ this is @prop:dcat-roofs, and in $\mathsf{K}(k)$ it holds since an acyclic complex of vector spaces is contractible. The group $\operatorname{Hom}(k, k[n]) = \operatorname{Ext}_k^n(k, k)$ is $k$ for $n = 0$ and $0$ otherwise.
:::

::: solution exr:dcat-order-three
It is $\operatorname{Ext}^n(\mathbb{Z}/3, \mathbb{Z}/3)$, so it has order $3$ for $n = 0$ and $n = 1$, and it is $0$ otherwise. Let $P$ be $\mathbb{Z} \xrightarrow{3} \mathbb{Z}$ in the degrees $-1$ and $0$. For $n = 1$ the elements are the roofs $\mathbb{Z}/3 \leftarrow P \to \mathbb{Z}/3[1]$, where the second arrow is $x \mapsto cx$ in degree $-1$ with $c \in \mathbb{Z}/3$. For $c = 0$ the cone is $(\mathbb{Z}/3 \oplus \mathbb{Z}/3)[1]$. For $c = \pm 1$ the roof is the morphism of an extension that does not split, so the middle group is $\mathbb{Z}/9$. The cone is $\mathbb{Z}/9[1]$.
:::

::: solution exr:dcat-resolution
The inverse is $Q(1_P)Q(\varepsilon)^{-1}$, the roof $A \xleftarrow{\varepsilon} P \xrightarrow{1} P$. If it is $Q(g)$, then $\varepsilon g = 1_A$ by @thm:dcat-embedding, where $g\colon A \to P^0$. So $A$ is a direct summand of $P^0$ and is projective. Conversely, if $A$ is projective, then $P^0 \to A$ has a section $g$, and $Q(\varepsilon)Q(g) = 1$. So the condition is that $A$ is projective.
:::

::: solution exr:dcat-truncation
Here $\tau^{\le 0}X = \ker f$ in degree $0$, and $\tau^{\ge 1}X = \operatorname{coker} f$ in degree $1$. The triangle is
$$ \ker f \to X \to (\operatorname{coker} f)[-1] \to (\ker f)[1] . $$
If $f$ is mono, then $X \cong (\operatorname{coker} f)[-1]$. If $f$ is epi, then $X \cong \ker f$.
:::

::: solution exr:dcat-semisimple
The sequences $0 \to Z^i \to X^i \to B^{i+1} \to 0$ and $0 \to B^i \to Z^i \to H^i \to 0$ split. So $X^i \cong B^i \oplus H^i \oplus B^{i+1}$, and $d$ is the identity from the last summand of $X^i$ to the first one of $X^{i+1}$. So $X$ is the direct sum of $\bigoplus_i H^i[-i]$ and of the complexes $B^{i+1} \xrightarrow{1} B^{i+1}$, whose sum is contractible. This is the first statement. In particular each acyclic complex is contractible, so $\mathsf{D}(\mathcal{A}) = \mathsf{K}(\mathcal{A})$. Between complexes with zero differentials there are no homotopies except $0$. So the morphisms $\bigoplus A^i[-i] \to \bigoplus B^i[-i]$ are the families of morphisms $A^i \to B^i$.
:::

::: solution exr:dcat-invisible
Let $x$ act on $k$ as $0$, let $K$ be the complex $k[x] \xrightarrow{x} k[x]$ in the degrees $-1$ and $0$, and let $\varepsilon\colon K \to k$ be the resolution. The roof $k \xleftarrow{\varepsilon} K \xrightarrow{g} k[1]$, where $g$ is the projection $k[x] \to k$ in degree $-1$, is a generator of $\operatorname{Ext}^1(k, k) = k$. So it is not $0$. On cohomology it is $0$, because $k$ and $k[1]$ have their cohomology in different degrees. It is up to sign the class of the extension $k[x]/(x^2)$, so its cone is $k[x]/(x^2)[1]$.
:::

::: solution exr:dcat-k-projective-lift
In the square with the maps $\operatorname{Hom}_{\mathsf{K}(R)}(P, X) \to \operatorname{Hom}_{\mathsf{K}(R)}(P, Y)$ and $\operatorname{Hom}_{\mathsf{D}(R)}(P, X) \to \operatorname{Hom}_{\mathsf{D}(R)}(P, Y)$ the vertical maps are bijective by @prop:dcat-hom. The lower map is bijective since $Q(s)$ is an isomorphism. So the upper one is bijective. Conversely let $P$ have the property, and let $N$ be acyclic. The morphism $N \to 0$ is a quasi-isomorphism, so $\operatorname{Hom}_{\mathsf{K}(R)}(P, N) = 0$. The same holds for all $N[n]$, so $\operatorname{Hom}^\bullet(P, N)$ is acyclic.
:::

::: solution exr:dcat-perfect-groups
By @thm:dcat-hereditary, $X \cong \mathbb{Z} \oplus \mathbb{Z}/6 \oplus \mathbb{Z}/4[-3]$. Resolve each summand. The complex has $\mathbb{Z}$ in degree $-1$, $\mathbb{Z}^2$ in degree $0$, $\mathbb{Z}$ in degree $2$ and $\mathbb{Z}$ in degree $3$. The differentials are $1 \mapsto (0, 6)$ and $1 \mapsto 4$.

Now use @eq:dcat-hereditary-hom for $X$ and $X[n]$. For $n = 3$ only $\operatorname{Hom}(H^0(X), H^3(X)) = \operatorname{Hom}(\mathbb{Z} \oplus \mathbb{Z}/6, \mathbb{Z}/4) \cong \mathbb{Z}/4 \oplus \mathbb{Z}/2$ is there. For $n = 4$ only $\operatorname{Ext}^1(H^0(X), H^3(X)) = \operatorname{Ext}^1(\mathbb{Z}/6, \mathbb{Z}/4) \cong \mathbb{Z}/2$ is there.
:::

::: solution exr:dcat-projectives
Let $\mathsf{K}^-(\operatorname{Proj}\mathcal{A})$ be the category of the complexes of projective objects that are bounded above. For $P$ in it and every $X$ the map $\operatorname{Hom}_{\mathsf{K}(\mathcal{A})}(P, X) \to \operatorname{Hom}_{\mathsf{D}(\mathcal{A})}(P, X)$ is bijective, and $\mathsf{K}^-(\operatorname{Proj}\mathcal{A}) \to \mathsf{D}^-(\mathcal{A})$ is an equivalence of triangulated categories. The first statement is @prop:dcat-hom with part 2 of @cor:resl-complex-projective. For the second one let $H^i(X) = 0$ for $i > m$. Then $\tau^{\le m}X \to X$ is a quasi-isomorphism, and by part 1 of the corollary there is a quasi-isomorphism $P \to \tau^{\le m}X$. One can also apply @thm:dcat-injectives to $\mathcal{A}^{\mathrm{op}}$.
:::

::: solution exr:dcat-extension-sign
Let $P$ be $\mathbb{Z} \xrightarrow{n} \mathbb{Z}$ in the degrees $-1$ and $0$. In the proof of @thm:dcat-ext we have $\lambda = 1$, and $ik = \lambda d$ says $nk = n$, so $k = 1$. The left roof is $\mathbb{Z}/n \xleftarrow{\varepsilon} P \xrightarrow{k} \mathbb{Z}[1]$ with $k = 1$ in degree $-1$.

Let $I$ be $\mathbb{Q} \to \mathbb{Q}/\mathbb{Z}$. The map $\mu\colon \mathbb{Z} \to \mathbb{Q}$ with $\mu i = \eta$ is $\mu(e) = e/n$. So $g\colon \mathbb{Z}/n \to \mathbb{Q}/\mathbb{Z}$ is $g(1) = 1/n$, and the right roof is $\mathbb{Z}/n \xrightarrow{g} I[1] \leftarrow \mathbb{Z}[1]$. In both notations $c(\xi) = -h$. It is the class of $-k$, and also the class of $-g$.
:::

::: solution exr:dcat-not-abelian
Suppose that it is abelian. Then $2\colon \mathbb{Z} \to \mathbb{Z}$ is the composite of an epi $p\colon \mathbb{Z} \to J$ and a mono $j\colon J \to \mathbb{Z}$. In a triangulated category $j$ has a left inverse $r$ by @prop:tria-mono-splits. The dual argument gives a right inverse $s$ of $p$. So $jr$ is an idempotent of $\operatorname{End}(\mathbb{Z}) = \mathbb{Z}$, and it is $0$ or $1$. If it is $0$, then $j = jrj = 0$ and $2 = 0$, which is false. So $jr = 1$ and $j$ is an isomorphism. In the same way $sp = 1$ and $p$ is an isomorphism. Then $2 = jp$ is an isomorphism of $\mathbb{Z}$, which is false.
:::

::: solution exr:dcat-one-variable
1. The ring $R$ is a principal ideal domain. By @thm:dcat-hereditary the object is $\bigoplus_i H^i[-i]$, and each finitely generated module is a finite direct sum of cyclic modules. The free summands are $R/(f)$ with $f = 0$.
2. With the resolution $R \xrightarrow{x^a} R$ of the first module we get the kernel and the cokernel of $x^a$ on $R/(x^b)$. Both have dimension $\min(a, b)$. So the dimension is $\min(a, b)$ for $n = 0$ and $n = 1$, and the group is $0$ for all other $n$.
3. For the morphism $0$ the cone is $k[1] \oplus R/(x^2)[1]$. A nonzero morphism belongs to an extension $0 \to R/(x^2) \to E \to k \to 0$ that does not split. The module $E$ is generated by a preimage $u$ of $1 \in k$, since $xu$ generates $R/(x^2)$. Otherwise one could change $u$ such that $xu = 0$. So $E \cong R/(x^3)$, and the cone is $R/(x^3)[1]$.
:::

::: solution exr:dcat-standard
*Property 1.* Let $X$ be in the first class and $Y$ in the second one. We may replace $Y$ by $\tau^{\ge 1}Y$, so $Y^i = 0$ for $i < 1$. Let $X \leftarrow W \to Y$ be a roof. Then $H^i(W) = 0$ for $i > 0$, so $\tau^{\le 0}W \to W$ is a quasi-isomorphism, and we may replace $W$ by $\tau^{\le 0}W$. Now $W$ and $Y$ have no common degree with nonzero terms, so $W \to Y$ is $0$.

*Property 2.* We have $H^i(X[1]) = H^{i+1}(X)$ and $H^i(Y[-1]) = H^{i-1}(Y)$, so $X[1]$ has no cohomology above degree $-1$, and $Y[-1]$ has none below degree $2$. Both stay in their classes.

*Property 3.* This is the triangle @eq:dcat-truncation for $n = 0$.
:::

::: solution exr:dcat-tilt
*Property 1.* Let $X$ and $Y$ be in the two classes. As in the last solution, let $Y^i = 0$ for $i < 0$, and let the roof be $X \leftarrow W \to Y$ with $W^i = 0$ for $i > 0$. A morphism $W \to Y$ has only the component $W^0 \to Y^0$. It is $0$ on $B^0(W)$ and has values in $Z^0(Y) = H^0(Y)$. So it is given by a homomorphism from $H^0(W) \cong H^0(X)$ to $H^0(Y)$. The first group is a torsion group and the second one is torsion-free, so the homomorphism is $0$.

*Property 2.* If $X$ is in $\mathcal{T}^{\le 0}$, then $H^i(X[1]) = 0$ for $i > -1$. If $Y$ is in $\mathcal{T}^{\ge 1}$, then $H^i(Y[-1]) = 0$ for $i < 1$. In both cases the group in degree $0$ is $0$.

*Property 3.* The $A^i$ of the hint form a subcomplex, because $A^0$ contains $B^0(X)$. We have $H^i(A) = H^i(X)$ for $i < 0$, $H^0(A) = tH^0(X)$ and $H^i(A) = 0$ for $i > 0$. So $A$ is in $\mathcal{T}^{\le 0}$. In the long exact sequence of $0 \to A \to X \to X/A \to 0$ the map $H^i(A) \to H^i(X)$ is an isomorphism for $i < 0$ and mono for $i = 0$. So $H^i(X/A) = 0$ for $i < 0$, and $H^0(X/A) = H^0(X)/tH^0(X)$ is torsion-free. So $X/A$ is in $\mathcal{T}^{\ge 1}$.

*The heart.* An object $X = Y[1]$ with $Y$ in $\mathcal{T}^{\ge 1}$ has $H^i(X) = 0$ for $i < -1$ and a torsion-free $H^{-1}(X)$. With the conditions of $\mathcal{T}^{\le 0}$ this is the description in the proposition.
:::

::: solution exr:dcat-reconstruction
1. For two Serre functors $S$ and $S'$ we have $\operatorname{Hom}(B, SA) \cong \operatorname{Hom}(A, B)^\ast \cong \operatorname{Hom}(B, S'A)$, natural in $B$ and $A$. By the Yoneda lemma $S \cong S'$. Let $\Phi\colon \mathcal{T} \to \mathcal{T}'$ be a $k$-linear equivalence. Then $\operatorname{Hom}(\Phi B, \Phi SA) \cong \operatorname{Hom}(A, B)^\ast \cong \operatorname{Hom}(\Phi A, \Phi B)^\ast \cong \operatorname{Hom}(\Phi B, S'\Phi A)$, and every object is isomorphic to some $\Phi B$. So $\Phi S \cong S'\Phi$.
2. If $\operatorname{Hom}(P, P)$ is a field, then $P$ has no idempotents except $0$ and $1$, so it is not a direct sum of two nonzero objects. By @exr:dcat-one-variable, $P$ is a sum of shifts of modules $k[x]/(f)$. By the Chinese remainder theorem each of them is a sum of modules $k[x]/(p^m)$. So $P \cong k[x]/(p^m)[n]$ with $p$ irreducible and $m \geq 1$. Its endomorphism ring is $k[x]/(p^m)$, and this is a field exactly when $m = 1$.
3. This part is a project. A point $x$ of a variety of dimension $n$ gives a skyscraper sheaf $P$ with $SP \cong P[n]$, with $\operatorname{Hom}(P, P[i]) = 0$ for $i < 0$, and with a field $\operatorname{Hom}(P, P)$. These conditions use only $S$ and the shift. If the canonical or the anticanonical class is ample, no other objects satisfy them, up to shift. On an elliptic curve the canonical class is trivial, so $S$ is the shift by $1$. Then each line bundle satisfies the conditions too.
:::

::: solution exr:dcat-generators
1. We have $\operatorname{Hom}(R, X[n]) = H^n(X)$. If all of these groups are $0$, then $X$ is acyclic, so $X \cong 0$.
2. A finitely generated projective module is a direct summand of some $R^n$. So a finite sum of shifts of such modules is in $\langle R \rangle_1$. Let $X$ be in $\mathsf{D}^b(\mathsf{mod}_R)$. By @thm:dcat-hereditary it is a finite sum of modules $M[i]$ with $M$ finitely generated. Each $M$ has a resolution $0 \to P_1 \to P_0 \to M \to 0$ with finitely generated projective modules. It gives the triangle $P_0 \to M \to P_1[1] \to P_0[1]$. The sum of the shifts of these triangles shows that $X$ is in $\langle R \rangle_2$. Conversely, the bounded complexes with finitely generated cohomology contain $R$ and are closed under all the operations.
3. This part is a project. The conclusion is a theorem of the type of Brown: on a smooth and proper variety every contravariant cohomological functor of finite type from the bounded derived category to vector spaces is representable. Here no infinite direct sums are used. The strong generator takes their place, since every object is reached in a bounded number of steps.
:::

::: solution exr:dcat-two-terms
Over $\mathbb{Z}/4$ row and column operations bring each matrix to a diagonal form with the entries $1$, $2$ and $0$. A diagonal entry $1$ gives a contractible summand. So $X$ is the sum of $s$ copies of $\mathbb{Z}/4 \xrightarrow{2} \mathbb{Z}/4$, of $k$ copies of $\mathbb{Z}/4$ and of $l$ copies of $\mathbb{Z}/4[-1]$. The conditions are $s + k \leq 2$ and $s + l \leq 2$. The numbers are determined by the orders of $H^0(X)$ and $H^1(X)$ and of $2H^0(X)$. There are $9$ classes with $s = 0$, $4$ with $s = 1$ and $1$ with $s = 2$. So there are $14$.

If both ranks are $2$, the ranks of the contractible part agree, so $k = l$. This leaves $s + k \leq 2$, which gives $6$ classes. The test in `examples/A10/dcat` runs through all $256$ matrices of size $2 \times 2$ and finds the same $6$ classes.
:::

::: solution exr:dcat-lean-localization
Mathlib has the statement in both directions as `DerivedCategory.isIso_Q_map_iff_quasiIso`.

```lean
import Mathlib

open CategoryTheory

universe w v u

example {C : Type u} [Category.{v} C] [Abelian C] [HasDerivedCategory.{w} C]
    {K L : CochainComplex C ℤ} (f : K ⟶ L) [QuasiIso f] :
    IsIso (DerivedCategory.Q.map f) := by
  rw [DerivedCategory.isIso_Q_map_iff_quasiIso]
  infer_instance
```
:::
