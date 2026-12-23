---
title: Schemes in Lean, and where this goes
---

## In Mathlib

The library Mathlib [@mathlib2026] defines a scheme as a locally ringed space that is locally the spectrum of a ring, as in Chapter 3. The functor $h_X$ is `CategoryTheory.yoneda.obj X`. The *Zariski topology* on the category of schemes is a list of the families that count as covers, `AlgebraicGeometry.Scheme.zariskiTopology`. An instance with the name `subcanonical_zariskiTopology` is @prop:fop-sheaf, and @thm:fop-representable is `AlgebraicGeometry.Scheme.LocalRepresentability.isRepresentable`. A group scheme is a group object `CategoryTheory.GrpObj` in the category of $S$-schemes. For affine schemes this is a Hopf algebra. The functor of the Grassmannian is there as `Module.Grassmannian.functor`, with quotients in the place of subspaces. The file still lists the theorem that a scheme represents it as open work.

Mathematicians have formalized much newer objects too. In 2020 Buzzard, Commelin and Massot defined perfectoid spaces in Lean [@buzzardcommelinmassot2020]. In December 2020 Scholze asked for a formal proof of a theorem on liquid vector spaces [@scholze2022]. A group around Commelin finished it in 2022 [@leanliquid2022]. This *Liquid Tensor Experiment* needed condensed sets, and they are now in Mathlib as `Condensed`.

## Four roads

Where can you go from here? @fig:fop-map shows four volumes.

::: figure fig:fop-map {fig=g13-fop-map width=0.95}
Four roads from this volume. Each box says which part of G13 the road starts from.
:::

*Cohomology of Schemes (G14).* For a closed subscheme $Z \subseteq X$ not every section of $\mathcal{O}_Z(n)$ is the restriction of a section on $X$. Cohomology groups measure what is missing. With them the theorems that this volume only stated get proofs, for example the constancy of the Hilbert polynomial.

*Étale Cohomology (G19).* The sheaf condition of @def:fop-sheaf uses covers by open subsets. We can take étale maps as covers, or faithfully flat quasi-compact ones. The functor of a scheme is still a sheaf for them, and the main step is the descent of Chapter 11. This finer topology gives cohomology groups that count points over finite fields.

*Stacks and Moduli (G23).* Curves of genus $g$ have no fine moduli space. A stack sends $T$ to a category of families and not only to a set.

*Condensed Mathematics (X6).* Here the test objects are not rings. They are profinite sets, the limits of finite sets, such as the $p$-adic integers. A *condensed set* is a functor on them that is a sheaf for covers by finitely many maps that are together onto. So a topological space $X$ becomes the functor $T \mapsto \{\text{continuous maps } T \to X\}$. You have seen all the ideas: test objects, covers, sheaves and the Yoneda lemma.

::: check chk:fop-next
1. Which statement of this chapter says that the Zariski topology is "subcanonical", that is, that each functor $h_X$ is a sheaf?
2. In Mathlib a point of the Grassmannian is a quotient. Which quotient of $A^n$ belongs to a direct summand $W$ of rank $r$, and what is its rank?
3. Let $T$ be a profinite set with infinitely many points. Why is a map $T \to \mathbb{R}$ more than a family of real numbers?
:::
