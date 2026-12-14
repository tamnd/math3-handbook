---
title: Summary
---

- A function $f \colon A \to B$ assigns to each element $a$ of the domain $A$ exactly one value $f(a)$ in the codomain $B$ (@def:function). Its graph $\Gamma_f$ is the set of the pairs $(a, f(a))$, a subset of $A \times B$ with one pair for each $a$ (@def:graph-of-function). Two functions with the same domain and codomain are equal when their values agree (@prop:fun-equal-functions). The range $f(A)$ is the set of values.
- The image $f(S)$ of a set is the set of the values on $S$. The preimage $f^{-1}(T)$ is the set of the elements that $f$ sends into $T$, and it exists for every function. Preimages keep unions, intersections and complements (@prop:preimage-laws). Images keep unions but not intersections.
- The composite $g \circ f$ applies $f$ first and then $g$ (@def:composition). Composition is associative but not commutative, and the identity functions $\operatorname{id}_A$ change nothing.
- A function is injective if $f(a) = f(a')$ implies $a = a'$, surjective if each element of the codomain is a value, and bijective if both hold. Composites keep each property (@prop:comp-injective, @prop:comp-surjective). The answers depend on the domain and the codomain.
- A function has an inverse $f^{-1}$, with $f^{-1} \circ f = \operatorname{id}_A$ and $f \circ f^{-1} = \operatorname{id}_B$, if and only if it is bijective (@thm:bijective-iff-inverse). The inverse is unique, its graph is the mirror image in $y = x$, and $(g \circ f)^{-1} = f^{-1} \circ g^{-1}$.
- A left inverse makes a function injective, and a right inverse makes it surjective (@prop:left-inverse-injective). Each injection on a nonempty set has a left inverse, and each surjection has a right inverse by the axiom of choice.
- A sequence $(a_n)$ is a function on $\mathbb{N}$, a list of length $n$ is a function on $\{1, \dots, n\}$, and an indexed family is a function on its index set. There are $n^m$ functions from a set of $m$ elements to a set of $n$ elements.
- In Lean the functions from `α` to `β` form the type `α → β`, and Mathlib's `Function.Injective` and `Function.Surjective` are the definitions of this chapter.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $f \colon A \to B$ | a function $f$ from the domain $A$ to the codomain $B$ | @sec:rules-and-graphs |
| $f(a)$ | the value of $f$ at $a$, or the image of a set | @sec:rules-and-graphs |
| $x \mapsto x^2$ | the function that sends $x$ to $x^2$ | @sec:rules-and-graphs |
| $\Gamma_f$ | the graph of the function $f$ | @sec:rules-and-graphs |
| $f^{-1}(T)$ | the preimage of a set $T$ under $f$ | @sec:image-preimage |
| $g \circ f$ | the composite of $g$ and $f$, first $f$ and then $g$ | @sec:composition |
| $\operatorname{id}_A$ | the identity function of a set $A$ | @sec:composition |
| $f^{-1}$ | the inverse function of a bijection $f$ | @sec:inverse-functions |
| $(a_n)$ | a sequence with the terms $a_n$ | @sec:sequences-families |
