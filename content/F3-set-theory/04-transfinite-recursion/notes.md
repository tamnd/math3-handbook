---
title: Notes
---

## History

Transfinite iteration began before the transfinite numbers. In his paper of 1872 on trigonometric series [@cantor1872], Cantor defined the derived set $P'$ of a set $P$ of points, the set of its limit points, and its iterates $P^{(n)}$. In the fifth part of his series on sets of points, of 1883 [@cantor1883], he introduced the transfinite numbers by two principles of generation, the successor and the limit. The same paper names the perfect sets and states a first form of the theorem that a closed set is a perfect set and a countable set. @exr:tfr-cantor-derived follows this line.

Hausdorff's book of 1914 [@hausdorff1914] presented transfinite induction and transfinite recursion as working principles, to be used in proofs and definitions. In 1915 Friedrich Hartogs [@hartogs1915] worked in Zermelo's system of axioms without the axiom of choice. For each set he gave a well-ordered set that cannot be mapped injectively into it, and he concluded that the comparability of any two sets implies the well-ordering theorem. Kanamori reports that Hessenberg showed him how to describe well-orders by systems of final segments [@kanamori2012]. @exr:tfr-hartogs gives the proof with the tools of this chapter.

John von Neumann gave the recursion theorem its modern form in 1928 [@vonneumann1928]. He proved, with the axiom of replacement, that a function on the ordinals is fixed by a rule that gives each value from the earlier ones. His proof pieces together functions defined on the initial segments, as the approximations of @thm:tfr-recursion do. Kanamori's history of replacement [@kanamori2012] points out that the proof needs replacement at the limit stages, where the pieces must be collected into a set.

Andrzej Mostowski proved the collapse theorem as Theorem 3 of a paper of 1949 on an undecidable statement of arithmetic [@mostowski1949]. It became the standard tool for replacing a well-founded extensional model of set theory by a transitive one.

## Where it goes

Chapter 5 defines the sum, the product and the power of ordinals by recursion with three cases, as in @ex:tfr-ordinal-sum. The $\varepsilon$-numbers of Chapter 5 are the fixed points of the normal function $\alpha \mapsto \omega^\alpha$. Chapter 6 uses the ordinal $h(X)$ of @exr:tfr-hartogs to build the initial ordinals $\omega_\alpha$, by a recursion on $\alpha$. Chapter 7 names the axiom of dependent choices of @exr:tfr-descending and proves Zorn's lemma by a transfinite recursion that makes a choice at each step. Chapter 9 uses the fixed points of normal functions to build closed unbounded sets. Chapter 10 defines the stages $V_\alpha$ of @ex:tfr-stages and the rank of a set by recursion on $\in$, with the transitive closure of @prop:tfr-epsilon-well-founded.

In Lean, `WellFounded.fix` is the way to define a function by recursion that is not structural, and Lean itself proves that such definitions end by a well-founded relation.

## Other books

H. Enderton's *Elements of Set Theory* [@enderton1977] proves the transfinite recursion theorem for well-orders, with approximations, and adds many exercises. K. Kunen's *Set Theory* [@kunen2011] treats recursion on well-founded relations that are set-like, and proves the Mostowski collapse in that form. T. Jech's *Set Theory* [@jech2003] gives all the results of this chapter in a few pages, and is the standard reference.
