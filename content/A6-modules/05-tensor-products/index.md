---
title: Tensor products of modules
---

A2 built the tensor product of two vector spaces, the space in which bilinear maps become linear. This chapter builds it for modules over a ring. Over a ring the answer can be much smaller than the count of A2 suggests: $\mathbb{Z}/4 \otimes \mathbb{Z}/6$ has two elements, and $\mathbb{Q} \otimes \mathbb{Z}/n$ has one. The chapter first finds the right maps to factor, the balanced maps, which take a right module and a left module. It then builds $M \otimes_R N$ as a quotient of a free abelian group and proves its universal property. It computes tensor products over $\mathbb{Z}$, including those of two finite abelian groups from their invariant factors. It shows that tensoring keeps exactness at the right end of a sequence but not at the left. It moves modules to a bigger ring by extension of scalars, and it multiplies two algebras. The last sections find the tensor product of two fields as a product of fields, or as a ring with nilpotents, from the factors of one polynomial. The Go package of the chapter computes the tensor products of finite abelian groups and the factors of the tensor product of two number fields, and its tests check the main computations of the chapter. @fig:tnsm-opening shows the universal property, in general and for $\mathbb{Z}/4 \otimes \mathbb{Z}/6$.

::: figure fig:tnsm-opening {fig=a6-tnsm-opening width=0.95}
The universal property of the tensor product. (a) A balanced map $\beta$ from $M \times N$ to an abelian group $A$ factors through the map $\otimes$ by exactly one homomorphism $\tilde\beta$, the dashed arrow. (b) The case $\mathbb{Z}/4 \times \mathbb{Z}/6$ over $\mathbb{Z}$: the map $(a, b) \mapsto ab \bmod 2$ is the most general one, and $\tilde\beta$ is an isomorphism from $\mathbb{Z}/4 \otimes \mathbb{Z}/6$ onto $\mathbb{Z}/2$.
:::
## Goals

After this chapter you can:

- decide whether a map is balanced, and use balanced maps to show that a tensor is not $0$;
- build $M \otimes_R N$ from generators and relations, and state and use its universal property;
- compute $\mathbb{Z}/m \otimes \mathbb{Z}/n$, $\mathbb{Q} \otimes A$, $R/I \otimes_R M$ and the tensor product of two finitely generated abelian groups;
- tensor an exact sequence, and say where exactness can fail;
- change the ring of a module or a matrix by extension of scalars;
- multiply in the tensor product of two algebras, and find $M_m(k) \otimes M_n(k)$ and $\mathbb{C} \otimes_{\mathbb{R}} \mathbb{C}$;
- write the tensor product of two fields of the form $k[x]/(f)$ as a product of rings, by hand and with the program of the chapter.

## Prerequisites

From A2, Chapter 11 you need the [[tensor-product|tensor product]] of vector spaces and its universal property (@def:tp-tensor-product, @thm:tp-universal, @thm:tp-basis), the [[kronecker-product|Kronecker product]] and its rules (@def:tp-kronecker, @prop:tp-kronecker-rules, @prop:tp-kronecker-eigen) and the complexification (@def:tp-complexification). From A2, Chapter 7 you need the [[companion-matrix|companion matrix]] (@def:rcf-companion, @thm:rcf-cyclic-companion), and from A2, Chapter 2 exact sequences (@def:quo-exact-sequence). From A4 you need [[quotient-ring|quotient rings]] and adjoined roots (@prop:rquo-irreducible-maximal), the Chinese remainder theorem for rings (@thm:rcrt-crt, @prop:rcrt-idempotent-split), Gauss's lemma (@thm:pring-gauss-lemma), [[free-module|free modules]], direct sums and presentations (@def:modh-free, @def:modh-direct-sum, @def:modh-presentation) and the [[smith-normal-form|Smith normal form]] with the structure of finite abelian groups (@cor:snf-abelian-groups, @thm:snf-elementary). From A3, Chapter 8 you need the free abelian group on a set (@def:fab-free-abelian). From Chapter 1 you need [[right-module|right modules]] and [[bimodule|bimodules]] (@def:lmod-right-module, @def:lmod-bimodule).
