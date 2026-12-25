---
title: Truncations and hearts
---

## Two halves of a triangulated category

The category $\mathcal{A}$ sits in $\mathsf{D}(\mathcal{A})$ as the complexes with cohomology in degree $0$. Can one find it if one knows only the triangulated category? One needs to know which objects lie to the left of $0$, and which ones to the right.

::: definition def:dcat-t-structure (t-structure)
A **t-structure** on a triangulated category $\mathcal{T}$ is a pair of full subcategories $\mathcal{T}^{\le 0}$ and $\mathcal{T}^{\ge 1}$, closed under isomorphisms, with these properties.

1. $\operatorname{Hom}(X, Y) = 0$ for $X$ in $\mathcal{T}^{\le 0}$ and $Y$ in $\mathcal{T}^{\ge 1}$.
2. $\mathcal{T}^{\le 0}[1] \subseteq \mathcal{T}^{\le 0}$ and $\mathcal{T}^{\ge 1}[-1] \subseteq \mathcal{T}^{\ge 1}$.
3. Each object $X$ is in a distinguished triangle $A \to X \to B \to A[1]$ with $A$ in $\mathcal{T}^{\le 0}$ and $B$ in $\mathcal{T}^{\ge 1}$.

We write $\mathcal{T}^{\ge 0} = \mathcal{T}^{\ge 1}[1]$. The **heart of a t-structure** is $\mathcal{T}^{\le 0} \cap \mathcal{T}^{\ge 0}$.
:::

::: lean def:dcat-t-structure
:::

In $\mathsf{D}(\mathcal{A})$ take the complexes with $H^i = 0$ for $i > 0$, and those with $H^i = 0$ for $i < 1$. This is the *standard t-structure* (@exr:dcat-standard). The triangle in property 3 is the truncation triangle @eq:dcat-truncation, and the heart is $\mathcal{A}$ by @thm:dcat-embedding.

::: theorem thm:dcat-heart (The heart is abelian) {lean="none: Mathlib has no the heart of a t-structure as an abelian category"}
Let $\mathcal{H}$ be the heart of a t-structure on $\mathcal{T}$. Then $\mathcal{H}$ is an abelian category. A sequence $0 \to A \to B \to C \to 0$ in $\mathcal{H}$ is exact exactly when $A \to B \to C$ are the first two morphisms of a distinguished triangle in $\mathcal{T}$.
:::

This is a theorem of Beilinson, Bernstein and Deligne [@beilinsonbernsteindeligne1982], which we do not prove. The kernel and the cokernel of $f\colon A \to B$ are found in the cone of $f$, by truncation.

## Another heart in the same category

One triangulated category can have many t-structures. We change the standard one on $\mathsf{D}(\mathsf{Ab})$ in one degree. Every abelian group $G$ has the torsion subgroup $tG$, and $G/tG$ is torsion-free. There is no nonzero homomorphism from a torsion group to a torsion-free group.

::: proposition prop:dcat-tilt (A tilted t-structure) {lean="none: the statement uses the heart of a t-structure as an abelian category, which Mathlib does not have"}
The following pair is a t-structure on $\mathsf{D}(\mathsf{Ab})$:

- $\mathcal{T}^{\le 0}$ consists of the $X$ with $H^i(X) = 0$ for $i > 0$ and with a torsion group $H^0(X)$;
- $\mathcal{T}^{\ge 1}$ consists of the $X$ with $H^i(X) = 0$ for $i < 0$ and with a torsion-free group $H^0(X)$.

Its heart consists of the $X$ with a torsion-free group $H^{-1}(X)$, a torsion group $H^0(X)$, and no other cohomology.
:::

The proof is @exr:dcat-tilt. By @thm:dcat-hereditary each object of the new heart is a sum $F[1] \oplus T$ with a torsion-free group $F$ and a torsion group $T$. @fig:dcat-t-structure shows how the cut has moved: the torsion-free groups have moved by one degree, and the torsion groups have stayed.

::: figure fig:dcat-t-structure {fig=a10-dcat-t-structure width=0.95}
Two t-structures on $\mathsf{D}(\mathsf{Ab})$. In each degree the cohomology has a torsion part $t$ and a torsion-free part $f$. The standard cut goes between two degrees. The tilted cut goes through the middle of degree $0$. The frames show the two hearts.
:::

::: example ex:dcat-tilt (Exact sequences in the new heart)
Rotate the triangle $\mathbb{Z} \xrightarrow{n} \mathbb{Z} \to \mathbb{Z}/n \to \mathbb{Z}[1]$ for $n \geq 1$. The objects $\mathbb{Z}/n$ and $\mathbb{Z}[1]$ are in the heart. So
$$ 0 \to \mathbb{Z}/n \to \mathbb{Z}[1] \xrightarrow{\ n\ } \mathbb{Z}[1] \to 0 $$ {#eq:dcat-tilt}
is exact there, up to the sign of the arrow $n$. In $\mathsf{Ab}$ multiplication by $n$ on $\mathbb{Z}$ is mono with the cokernel $\mathbb{Z}/n$. In the new heart it is epi on $\mathbb{Z}[1]$, with the kernel $\mathbb{Z}/n$. In the same way $\mathbb{Z} \to \mathbb{Q} \to \mathbb{Q}/\mathbb{Z}$ gives the exact sequence $0 \to \mathbb{Q}/\mathbb{Z} \to \mathbb{Z}[1] \to \mathbb{Q}[1] \to 0$.
:::

The same recipe works for each abelian category with a pair of classes like these, a *torsion pair* [@happelreitensmalo1996]. In geometry the perverse sheaves are the heart of a t-structure on a derived category of sheaves [@beilinsonbernsteindeligne1982].

::: check chk:dcat-t-structures
1. In the standard t-structure, for which $n$ is $X[n]$ in the heart if $X$ is in the heart and $X \neq 0$?
2. Which objects of the tilted heart are also in $\mathsf{Ab}$?
3. Show that the triangle in property 3 is unique up to isomorphism. (Hint: find $\operatorname{Hom}(A, B')$ and $\operatorname{Hom}(A, B'[-1])$ for two such triangles.)
:::
