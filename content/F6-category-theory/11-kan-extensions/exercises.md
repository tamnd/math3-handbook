---
title: Exercises
---

::: exercise exr:kan-restriction-functor {level=1}
Let $K \colon \mathcal{C} \to \mathcal{D}$ be a functor. Show that $K^\ast(S) = S \circ K$ and $K^\ast(\beta) = \beta K$ define a functor $K^\ast \colon [\mathcal{D}, \mathcal{E}] \to [\mathcal{C}, \mathcal{E}]$, with the whiskering of @def:fnt-horizontal. Deduce that the restriction of $G$-sets to a subgroup $H$ is a functor.
:::

::: exercise exr:kan-colimit-point {level=1}
Let $\mathcal{C}$ be the discrete category on three objects, and let $F \colon \mathcal{C} \to \mathsf{Set}$ take sets with $2$, $3$ and $4$ elements. Compute $\operatorname{Lan}_{!} F$ and $\operatorname{Ran}_{!} F$ along $! \colon \mathcal{C} \to \mathsf{1}$, with their sizes, and give the unit and the counit.
:::

::: exercise exr:kan-trivial-induced {level=1}
Let $H$ act on $X$ by the trivial action. Show that $G \times_H X \cong G/H \times X$, with $G$ acting on the cosets only. For $H = \{e, (1\,2)\}$ in $S_3$ and $|X| = 3$, count the elements and the orbits.
:::

::: exercise exr:kan-comma-identity {level=1}
Show that $(d, 1_d)$ is a terminal object of $(1_{\mathcal{D}} \downarrow d)$, and that $(d, 1_d)$ is an initial object of $(d \downarrow 1_{\mathcal{D}})$. Deduce that $\operatorname{Lan}_{1} F \cong F \cong \operatorname{Ran}_{1} F$ for each $F \colon \mathcal{D} \to \mathcal{E}$, by @eq:kan-pointwise.
:::

::: exercise exr:kan-induced-orbits {level=2}
Let $H \le G$ and let $X$ be an $H$-set. Show that $[g, x] \mapsto H x$ gives a bijection from the $G$-orbits of $G \times_H X$ to the $H$-orbits of $X$. Show that the stabilizer of $[e, x]$ in $G$ is the stabilizer of $x$ in $H$. Deduce that $G \times_H X$ is the disjoint union of the $G$-sets $G/H_x$, one for each $H$-orbit $H x$, and deduce the first count of @prop:kan-counts.
:::

::: exercise exr:kan-coinduced {level=2}
Let $H = \{e, (1\,2)\}$ in $S_3$, and let $X = \{0, 1\}$ with $(1\,2)$ acting as the swap. List the elements of $\operatorname{Hom}_H(S_3, X)$, and find the orbits of $S_3$ on them with their sizes.
:::

::: exercise exr:kan-discrete-inclusion {level=2}
Let $K$ be the inclusion of the discrete category $\{0, 1\}$ in $\mathsf{2}$, and let $F(0) = A$ and $F(1) = B$. Compute $\operatorname{Lan}_K F$ and $\operatorname{Ran}_K F$ by @eq:kan-pointwise, with their values on the morphism $0 \to 1$. Give the sizes for $|A| = 2$ and $|B| = 3$.
:::

::: exercise exr:kan-discrete-presheaf {level=2}
Let $\mathcal{C}$ be a discrete category. Show that $\operatorname{el}(P)$ is discrete for each presheaf $P$ on $\mathcal{C}$. Deduce from @thm:kan-density that $P$ is a coproduct of representable presheaves, and say how many copies of $\mathsf{y}(c)$ it uses.
:::

::: exercise exr:kan-end-nat-compute {level=2}
Let $F, G \colon \mathsf{2} \to \mathsf{Set}$ with $F(0) = \{0, 1\}$, $F(1) = \{0\}$, $G(0) = G(1) = \{0, 1\}$, and $G(u)$ the identity. Compute the end of @eq:kan-end-nat as a subset of $\prod_c \operatorname{Hom}(F(c), G(c))$. How many families are in the product, and how many are in the end?
:::

::: exercise exr:kan-adjoint-pointwise {level=3}
Let $\mathcal{C}$ be small, $\mathcal{D}$ locally small and $\mathcal{E}$ cocomplete. Use @thm:kan-pointwise to build a functor $\operatorname{Lan}_K \colon [\mathcal{C}, \mathcal{E}] \to [\mathcal{D}, \mathcal{E}]$. Show that it is left adjoint to $K^\ast$, and so prove this case of @thm:kan-adjoint directly.
:::

::: exercise exr:kan-ran-pointwise {level=3}
State the pointwise formula for $\operatorname{Ran}_K F$ in detail, with the cone $\rho^d$ over $(d \downarrow K)$ and the counit. Prove it by dualizing the proof of @thm:kan-pointwise step by step, and check each composite.
:::

::: exercise exr:kan-density-covariant {level=3}
Let $\mathcal{C}$ be small, and let $F \colon \mathcal{C} \to \mathsf{Set}$ be a functor. Show that $F$ is a colimit of the functors $\operatorname{Hom}(c, -)$ over $\operatorname{el}(F)^{\mathrm{op}}$, with the cocone given by the covariant Yoneda lemma (@cor:yon-covariant).
:::

::: exercise exr:kan-yoneda-unique {level=3}
Let $\mathcal{C}$ be small and $\mathcal{E}$ locally small and cocomplete. Prove part 2 of @thm:kan-yoneda-extension by the description of the cocones from @eq:kan-realization to $e$. Then show that $F \mapsto \operatorname{Lan}_{\mathsf{y}} F$ and $L \mapsto L \circ \mathsf{y}$ give an equivalence between $[\mathcal{C}, \mathcal{E}]$ and the category of the functors $[\mathcal{C}^{\mathrm{op}}, \mathsf{Set}] \to \mathcal{E}$ that preserve colimits.
:::

::: exercise exr:kan-prove-adjoints {level=3}
Complete the proof of @thm:kan-adjoints. Show that $\beta_Y = S(\varepsilon_Y) \circ \alpha_{G(Y)}$ is natural in $Y$, that $\beta F \circ A \eta = \alpha$, and that each $\beta'$ with $\beta' F \circ A \eta = \alpha$ equals $\beta$.
:::

::: exercise exr:kan-realization {level=4 source=kan1958}
Kan's paper introduced the extensions that now carry his name. Using @thm:kan-yoneda-extension, describe the realization of a simplicial set as a colimit of standard simplices over its category of elements. Show that the realization of the simplicial set $\mathsf{y}([n])$ is the standard $n$-simplex, and that the realization is left adjoint to the singular complex.
:::

::: exercise exr:kan-nerve {level=4 source=riehl2016}
Let $F$ send $[n]$ to the chain $\{0 < 1 < \dots < n\}$ as a category. Show that the functor $R$ of @thm:kan-yoneda-extension is the nerve, and that it is fully faithful. In outline, describe $\operatorname{Lan}_{\mathsf{y}} F$ of a simplicial set: the category generated by its $1$-simplices, with one relation for each $2$-simplex.
:::

::: exercise exr:kan-compute {level=2 compute=true}
With the package `kan`, let $\mathcal{C}$ be the parallel pair $u, v \colon 0 \to 1$ and $\mathcal{D}$ the category with the added cone point $2$ of @sec:kan-compute. For random maps $F(u), F(v) \colon F(0) \to F(1)$, compute $\operatorname{Lan}_K F$ and $\operatorname{Ran}_K F$. Check that Lan at $2$ agrees with `finlim.Coequalizer`, and explain why Ran at $2$ has one element.
:::

::: exercise exr:kan-lean {level=2 lean=true}
In Mathlib, `L.lan` is the left Kan extension along `L` as a functor, and `(Functor.whiskeringLeft C D H).obj L` is the restriction $L^\ast$. The adjunction of @thm:kan-adjoint is `Functor.lanAdjunction`. Prove that it exists in this form.

```lean
import Mathlib.CategoryTheory.Functor.KanExtension.Adjunction
open CategoryTheory

example {C D H : Type*} [Category C] [Category D] [Category H] (L : C ⥤ D)
    [∀ F : C ⥤ H, L.HasLeftKanExtension F] :
    Nonempty (L.lan ⊣ (Functor.whiskeringLeft C D H).obj L) := by
  sorry
```
:::

::: lean exr:kan-lean
:::

## Talk about it

- The word "extension" suggests that $\operatorname{Lan}_K F$ agrees with $F$ along $K$. Discuss when it does, and find a small example where $\eta$ is not an isomorphism.
- Pick a notion from another volume, such as the free group on a set, and try to write it as a Kan extension.
- A small project: with the package `kan`, compute the induced and the coinduced $G$-sets for the subgroups of $S_4$, and compare the sizes with @prop:kan-counts.
