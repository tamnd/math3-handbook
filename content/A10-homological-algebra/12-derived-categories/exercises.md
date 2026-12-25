---
title: Exercises
---

::: exercise exr:dcat-vector-spaces {level=1}
Let $k$ be a field. Which complexes of vector spaces are zero objects in $\mathsf{D}(k)$, and which of them are zero objects in $\mathsf{K}(k)$? Find $\operatorname{Hom}_{\mathsf{D}(k)}(k, k[n])$ for all $n$.
:::

::: exercise exr:dcat-order-three {level=1}
Find $\operatorname{Hom}_{\mathsf{D}(\mathsf{Ab})}(\mathbb{Z}/3, \mathbb{Z}/3[n])$ for all $n$. Write the elements for $n = 1$ as roofs, and find their cones.
:::

::: exercise exr:dcat-resolution {level=1}
Let $\varepsilon\colon P \to A$ be a projective resolution. Write the inverse of $Q(\varepsilon)$ as a roof. For which $A$ is it $Q(g)$ for a morphism of complexes $g\colon A \to P$?
:::

::: exercise exr:dcat-truncation {level=1}
Let $X$ be the complex $A \xrightarrow{f} B$ in the degrees $0$ and $1$. Write the triangle @eq:dcat-truncation of $X$ for $n = 0$. What is $X$ in $\mathsf{D}(\mathcal{A})$ if $f$ is mono, and what if $f$ is epi?
:::

::: exercise exr:dcat-semisimple {level=2}
Let every short exact sequence in the abelian category $\mathcal{A}$ split. Show that $X \cong \bigoplus_i H^i(X)[-i]$ already in $\mathsf{K}(\mathcal{A})$, and that $X \mapsto (H^i(X))_i$ is an equivalence from $\mathsf{D}^b(\mathcal{A})$ to the category of the families of objects $(A^i)_{i \in \mathbb{Z}}$ of which only finitely many are not $0$.
:::

::: exercise exr:dcat-invisible {level=2}
Find a morphism in $\mathsf{D}(k[x])$ that is not $0$ and that is $0$ on cohomology. Write it as a roof, and find its cone.
:::

::: exercise exr:dcat-k-projective-lift {level=2}
Let $P$ be a K-projective complex and let $s\colon X \to Y$ be a quasi-isomorphism. Show that for every $f\colon P \to Y$ in $\mathsf{K}(R)$ there is exactly one $g\colon P \to X$ in $\mathsf{K}(R)$ with $sg = f$. Show also that this property for all $s$ characterizes the K-projective complexes.
:::

::: exercise exr:dcat-perfect-groups {level=2}
Let $X$ be a complex of abelian groups with $H^0(X) = \mathbb{Z} \oplus \mathbb{Z}/6$, $H^3(X) = \mathbb{Z}/4$ and no other cohomology. Give a bounded complex of finitely generated free groups that is isomorphic to $X$ in $\mathsf{D}(\mathsf{Ab})$. Find $\operatorname{Hom}(X, X[n])$ for $n = 3$ and $n = 4$.
:::

::: exercise exr:dcat-projectives {level=2}
Let $\mathcal{A}$ have enough projectives. State the dual of @thm:dcat-injectives for $\mathsf{D}^-(\mathcal{A})$, and prove it from the theorem or directly.
:::

::: exercise exr:dcat-extension-sign {level=2}
Let $\xi$ be the extension $0 \to \mathbb{Z} \xrightarrow{n} \mathbb{Z} \to \mathbb{Z}/n \to 0$. Write its morphism $h\colon \mathbb{Z}/n \to \mathbb{Z}[1]$ as a left roof with a free resolution, and as a right roof with $\mathbb{Q} \to \mathbb{Q}/\mathbb{Z}$. Compare both with $c(\xi)$.
:::

::: exercise exr:dcat-not-abelian {level=3}
Show that $\mathsf{D}(\mathsf{Ab})$ is not an abelian category. (Hint: in an abelian category the morphism $2\colon \mathbb{Z} \to \mathbb{Z}$ is an epi followed by a mono. Use @prop:tria-mono-splits.)
:::

::: exercise exr:dcat-one-variable {level=3}
Let $k$ be a field and $R = k[x]$.

1. Show that every object of $\mathsf{D}^b(R)$ with finitely generated cohomology is a finite direct sum of shifted cyclic modules $R/(f)[n]$.
2. Find $\operatorname{Hom}(R/(x^a), R/(x^b)[n])$ for $a, b \geq 1$ and all $n$.
3. Find the cones of all morphisms $k \to R/(x^2)[1]$, where $x$ acts on $k$ as $0$.
:::

::: exercise exr:dcat-standard {level=3}
Prove that the standard pair is a t-structure on $\mathsf{D}(\mathcal{A})$. (Hint: for property 1 take a roof $X \leftarrow W \to Y$ and use truncations of $W$ and $Y$.)
:::

::: exercise exr:dcat-tilt {level=3}
Prove @prop:dcat-tilt. (Hint: for property 3 take the subcomplex $A \subseteq X$ with $A^i = X^i$ for $i < 0$, with the preimage of $tH^0(X)$ in $Z^0(X)$ as $A^0$, and with $A^i = 0$ for $i > 0$.)
:::

::: exercise exr:dcat-reconstruction {level=4 source=bondalorlov2001}
When does a derived category determine the space? Let $\mathcal{T}$ be a $k$-linear triangulated category with finite dimensional groups of morphisms. A *Serre functor* is an equivalence $S$ of $\mathcal{T}$ with natural isomorphisms $\operatorname{Hom}(A, B) \cong \operatorname{Hom}(B, SA)^\ast$.

1. Show that a Serre functor is unique up to isomorphism, and that it commutes with every $k$-linear equivalence up to isomorphism.
2. Let $\mathcal{T}$ be the category of the complexes over $k[x]$ whose total cohomology has finite dimension. The shift by $1$ is a Serre functor on it. Show that the objects $P$ for which $\operatorname{Hom}(P, P)$ is a field are the shifts of the modules $k[x]/(p)$ with $p$ irreducible.
3. Project. Bondal and Orlov prove that a smooth projective variety whose canonical or anticanonical class is ample can be reconstructed from its derived category of coherent sheaves. Read how they find the points with the Serre functor. Why does the method fail for an elliptic curve?
:::

::: exercise exr:dcat-generators {level=4 source=bondalvandenbergh2003}
How many cones does one need? Let $\mathcal{T}$ be a triangulated category. For an object $G$ let $\langle G \rangle_1$ consist of the direct summands of finite sums of shifts of $G$. Let $\langle G \rangle_{n+1}$ consist of the direct summands of the objects $X$ in distinguished triangles $A \to X \to B \to A[1]$ with $A \in \langle G \rangle_n$ and $B \in \langle G \rangle_1$. The object $G$ is a *strong generator* if $\langle G \rangle_n = \mathcal{T}$ for some $n$.

1. Show that $R$ generates $\mathsf{D}(R)$ in the sense of @def:tria-compact.
2. Let $R$ be hereditary and left Noetherian. Show that $\langle R \rangle_2 = \mathsf{D}^b(\mathsf{mod}_R)$.
3. Project. Bondal and Van den Bergh show that the bounded derived category of coherent sheaves on a smooth variety has a strong generator. Read what they conclude for cohomological functors. Compare with @thm:tria-brown.
:::

::: exercise exr:dcat-two-terms {level=2 compute=true}
Consider the complexes $P^0 \to P^1$ of free modules over $\mathbb{Z}/4$, in the degrees $0$ and $1$, with ranks at most $2$. Find their isomorphism classes in $\mathsf{D}(\mathbb{Z}/4)$ with a program that brings each matrix to a normal form. How many classes are there? How many have $P^0$ and $P^1$ both of rank $2$?
:::

::: exercise exr:dcat-lean-localization {level=1 lean=true}
Mathlib has the derived category of an abelian category `C` as `DerivedCategory C`, with the functor `DerivedCategory.Q` from complexes. Prove that it sends a quasi-isomorphism to an isomorphism.

```lean
import Mathlib

open CategoryTheory

universe w v u

example {C : Type u} [Category.{v} C] [Abelian C] [HasDerivedCategory.{w} C]
    {K L : CochainComplex C ℤ} (f : K ⟶ L) [QuasiIso f] :
    IsIso (DerivedCategory.Q.map f) := by
  sorry
```
:::

::: lean exr:dcat-lean-localization
:::
