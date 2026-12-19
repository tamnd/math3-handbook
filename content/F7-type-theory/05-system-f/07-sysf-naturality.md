---
title: "Link: naturality"
---

This section meets F6. It reads the free theorem of lists as the square of a natural transformation. The later chapters do not depend on it.

## Free theorems and natural transformations {#sec:sysf-link-f6 link=F6}

In F6, a functor $F$ acts on objects and on morphisms (@def:fnt-functor), and a natural transformation $\alpha \colon F \Rightarrow G$ is a family of morphisms $\alpha_X \colon F(X) \to G(X)$ with $G(f) \circ \alpha_X = \alpha_Y \circ F(f)$ for every $f \colon X \to Y$ (@def:fnt-natural). Finite lists give a functor $\mathrm{List} \colon \mathsf{Set} \to \mathsf{Set}$: it sends a set $S$ to the set of finite lists of elements of $S$, and a function $f$ to the function that applies $f$ to each entry. The reversal of lists, taken on every set $S$, is a family $\mathrm{rev}_S$, and the square
$$ \mathrm{List}(f) \circ \mathrm{rev}_S = \mathrm{rev}_T \circ \mathrm{List}(f) \qquad (f \colon S \to T) $$
holds, since both sides send $[s_1, \dots, s_n]$ to $[f(s_n), \dots, f(s_1)]$. So $\mathrm{rev}$ is a natural transformation from $\mathrm{List}$ to itself.

@prop:sysf-map is the same square inside System F. The type $\mathrm{List}\,B$ plays the part of $\mathrm{List}(S)$, the term $\mathrm{map}\,[B]\,[C]\,f$ the part of $\mathrm{List}(f)$, and the instances $r\,[B]$ of a term $r$ of the type $\forall X.\mathrm{List}\,X \to \mathrm{List}\,X$ the part of the components. The proposition says that the square commutes on every standard list, up to the rebuild of the result, and @fig:sysf-free-theorem draws it for $\mathrm{rev}$. The difference from sets is where the square comes from. For sets we check it for each family by hand, and many families of functions $\mathrm{List}(S) \to \mathrm{List}(S)$ are not natural: one that sorts the lists of numbers and does not change other lists fails it. In System F parametricity gives the square for every term of the type.

The square cannot be read in $\mathsf{Set}$ for the whole of System F, since by @thm:sysf-reynolds the types have no model there. The models of polymorphism in which every term of a type $\forall X.F(X) \to G(X)$ gives a natural transformation are built from other categories, and they are beyond this volume.
