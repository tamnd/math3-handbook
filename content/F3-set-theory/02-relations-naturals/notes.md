---
title: Notes
---

## History

Dedekind's essay of 1888 [@dedekind1888] built the natural numbers from sets and maps. A chain for a map $\varphi$ is a set $K$ with $\varphi[K] \subseteq K$ (§37), and the chain of a set $A$ is the intersection of the chains that contain $A$ (§44). A system that he calls *einfach unendlich* is the chain of one element under an injective map that does not take that element as a value (§71). This is a Peano system, and the definition of $\omega$ in @def:zrel-omega has the same form. Dedekind proved the theorem of definition by induction (§126), which is @thm:zrel-recursion, and he proved that any two such systems are isomorphic (§132). To get an infinite system, he used the totality of all things that can be objects of his thought (§66), an argument that the axioms of Chapter 1 replace (@exr:zrel-dedekind-chains). His cuts of the rationals, from his essay of 1872 [@dedekind1872], are the cuts of Section 2.7.

Zermelo's axiom of infinity of 1908 [@zermelo1908] asked for a set that contains the null set and contains $\{a\}$ for each of its elements $a$. So his natural numbers were $\emptyset$, $\{\emptyset\}$, $\{\{\emptyset\}\}$ and so on. The successor $x \cup \{x\}$ of this chapter is von Neumann's, and Chapter 3 gives the history of his ordinals.

Hausdorff's book of 1914 [@hausdorff1914] defined the ordered pair of $a$ and $b$ with the help of two further objects $1$ and $2$, different from each other and from $a$ and $b$. Kuratowski's paper of 1921 on order [@kuratowski1921] describes an order on a set by a family of its subsets, in the line of Hessenberg and Hartogs. He takes the ordered pair with first element $a$ to be the class of the sets $\{a, b\}$ and $\{a\}$, which is the pair of @def:zrel-kuratowski-pair. In a footnote he compares it with Hausdorff's definition, which he finds less convenient. @exr:zrel-kuratowski-order follows his idea.

## Where it goes

Chapter 3 defines ordinals as transitive sets that are well ordered by $\in$. The naturals of Section 2.4 are the finite ordinals, and $\omega$ is the first infinite one. Chapter 4 extends induction and recursion from $\omega$ to all ordinals and to all well-founded relations, with the approximations of @fig:zrel-recursion-approx. Chapter 5 defines ordinal arithmetic by transfinite recursion, with the rules of Section 2.6 as the finite case. Chapter 7 proves that the product of nonempty sets is nonempty only with the axiom of choice. Chapter 11 returns to `ZFSet.funs` and `Ordinal.toZFSet` in Lean.

## Other books

H. Enderton's *Elements of Set Theory* [@enderton1977] builds pairs, relations, functions, $\omega$ and the number systems in its chapters 3 to 5, in more detail than this chapter. P. Halmos's *Naive Set Theory* [@halmos1960] covers pairs, relations, functions and the natural numbers in short sections, in an informal style. Dedekind's essay [@dedekind1888] is short, and its English translation is free.
