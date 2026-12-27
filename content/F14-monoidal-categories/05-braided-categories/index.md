---
title: Braided and symmetric monoidal categories and the braid group
---

Exchange the two factors of a tensor product, $v \otimes w \mapsto w \otimes v$, and then exchange them again. You are back where you started. Now take two strings that hang side by side from a bar. Lay the left one over the right one, and do this once more with the string that is now on the left. Each lower end is back at its place. Are the strings again two parallel strings?

::: figure fig:brcr-double-swap {fig=f14-brcr-double-swap width=0.95}
Three pictures with two strands, read from top to bottom. Left: a crossing, in which the strand from the upper left lies over the other one. Middle: the inverse crossing, in which the strand from the upper left lies below. Right: the crossing of the first picture, done twice. Each strand ends where it started, but the two strands go round each other.
:::

They are not, as the right part of @fig:brcr-double-swap shows. A braiding is a rule that moves an object past another one. If two moves always cancel, the braiding is a symmetry, and a picture needs to say only which strand ends where. If they do not cancel, the picture must also say which strand lies in front. Then it is a *braid*, and the braids with $n$ strands form a group.

The main result of this chapter is a coherence theorem. It says when two formulas that move the same factors around give the same morphism. For a braiding we compare two braids, and for a symmetry we compare two permutations.

## Goals

After this chapter you can:

- find all braidings on graded vector spaces, and decide which of them are symmetries;
- compute with braids as words, and tell two braids apart by permutations, by $2 \times 2$ matrices and by the action on a free group;
- prove that the symmetric group is given by neighbour exchanges and three kinds of relations;
- decide if two composites of braidings are equal in each braided or in each symmetric monoidal category;
- work with commutative monoids in a symmetric category, with signs and without them;
- decide if a tensor product is a categorical product by asking for a natural copy map;
- build the Drinfeld center of a monoidal category and describe it for graded spaces.

## Prerequisites

You need the definition of a [[braided-monoidal-category|braided]] and of a [[symmetric-monoidal-category|symmetric]] monoidal category (@def:mcc-braided) and the sign rule (@prop:mcc-graded-symmetric) from F6. From this volume you need graded spaces (@def:mnct-graded, @prop:mnct-z2), the coherence theorem (@thm:mlch-coherence) and comonoids (@def:hpfm-comonoid). From A3 we use [[group-presentation|group presentations]] (@def:pres-presentation) and [[free-group|free groups]]. The last two sections use stochastic matrices (@def:stochastic-matrix) and representations of finite groups (@thm:rgal-modules).
