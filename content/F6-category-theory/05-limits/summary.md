---
title: Summary
---

- A terminal object has exactly one morphism from each object, and an initial object has exactly one morphism to each object. Two terminal objects are isomorphic by exactly one isomorphism (@prop:lim-terminal-unique).
- A product of $X$ and $Y$ is an object with two projections through which every pair of morphisms factors uniquely, and a coproduct is the dual (@def:lim-product). Products are the direct products of sets, groups, rings and spaces. Coproducts are the disjoint union, the direct sum of abelian groups and the free product of groups (@ex:lim-coproducts).
- An equalizer of $f, g \colon X \to Y$ is the universal morphism $e$ with $f \circ e = g \circ e$, and a coequalizer is the dual (@def:lim-equalizer). The kernel of a homomorphism is an equalizer (@prop:lim-kernel-equalizer), and quotient sets, quotient groups and quotient spaces are coequalizers (@ex:lim-coequalizers).
- A pullback square makes the fibre product $X \times_Z Y$ universal, and a pushout square glues two objects along a third (@def:lim-pullback). Pullback squares paste (@prop:lim-pasting), and a pullback of a monomorphism is a monomorphism (@prop:lim-mono-pullback). Wedge sums, adjunction spaces and amalgamated free products are pushouts (@ex:lim-pushouts).
- A diagram is a functor $D \colon J \to \mathcal{C}$ from a small category (@def:lim-diagram). A cone over it is a family of morphisms that commutes with $D$ (@def:lim-cone), and a limit is a terminal cone (@def:lim-limit). Limits are unique up to a unique isomorphism (@thm:lim-unique). In $\mathsf{Set}$ the limit is the set of compatible families, and the colimit is a quotient of the disjoint union (@prop:lim-set). The $p$-adic integers are the limit of the rings $\mathbb{Z}/p^n$.
- Every limit is an equalizer of two morphisms between products (@thm:lim-products-equalizers). So $\mathsf{Set}$, $\mathsf{Grp}$, $\mathsf{Ab}$, $\mathsf{Mod}_R$, $\mathsf{Ring}$ and $\mathsf{Top}$ are complete, and $\mathsf{Top}$ takes the initial and final topologies (@thm:lim-top). A poset is complete exactly when it is a complete lattice (@prop:lim-complete-lattice). The category of fields has no product of $\mathbb{F}_2$ and $\mathbb{F}_3$ (@prop:lim-fields).
- A functor can preserve, reflect or create limits (@def:lim-preserves). Hom-functors preserve limits (@thm:lim-hom-preserves). The forgetful functor $\mathsf{Grp} \to \mathsf{Set}$ creates limits (@prop:lim-grp-creates) but does not preserve coproducts. The forgetful functor $\mathsf{Top} \to \mathsf{Set}$ preserves limits and colimits and creates neither. Limits in a functor category are computed at each object (@thm:lim-pointwise), and limits commute with limits (@cor:lim-commute).
- A filtered category has upper bounds for objects and for parallel morphisms (@def:lim-filtered). In a filtered colimit of sets, two elements are equal when they become equal at a later stage (@prop:lim-filtered-set). The rationals and the Prüfer group are filtered colimits. Filtered colimits of sets commute with finite limits (@thm:lim-filtered-commute), and the hypotheses are needed.
- The package `finlim` computes limits of finite diagrams of finite sets as compatible families, colimits by union-find, and checks the universal property of a cone by testing all cones of a given apex.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\langle f, g \rangle$ | the morphism into a product with the components $f$ and $g$ | @sec:lim-products |
| $[f, g]$ | the morphism out of a coproduct with the components $f$ and $g$ | @sec:lim-products |
| $X \times_Z Y$ | the fibre product of two maps $f$ from $X$ to $Z$ and $g$ from $Y$ to $Z$, the apex of a pullback square | @sec:lim-pullbacks |
| $B \sqcup_A C$ | the pushout of two maps $f$ from $A$ to $B$ and $g$ from $A$ to $C$, the gluing of $B$ and $C$ along $A$ | @sec:lim-pullbacks |
| $\lim D$ | the limit of a diagram $D$ | @sec:lim-general |
| $\operatorname{colim} D$ | the colimit of a diagram $D$ | @sec:lim-general |
