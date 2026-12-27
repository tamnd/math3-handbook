---
title: Provably total functions and the fast-growing hierarchy
---

A program computes $2^x$ for each number $x$. Does it stop for each $x$? Yes, and Peano arithmetic can prove it. Another program computes the function of Ackermann. It stops too, and $\mathsf{PA}$ can prove this as well, but the proof needs more. Is there a program that stops for each input although $\mathsf{PA}$ has no proof of this? And if there is one, what is the first thing that such a program can do and that $\mathsf{PA}$ cannot follow?

The answer of this chapter is about growth. There is a list of functions $F_0, F_1, F_2, \dots, F_\omega, F_{\omega + 1}, \dots$, one for each ordinal below $\varepsilon_0$, and each one grows faster than all functions before it. $\mathsf{PA}$ proves that each of them is total. If $\mathsf{PA}$ proves that a program stops for each input, then the running time of the program is below one of these functions. So the function that diagonalizes over the list is out of reach. @fig:ptot-opening shows four functions near the beginning of the list.

::: figure fig:ptot-opening {fig=f13-ptot-opening width=0.95}
Four functions that a program computes. The marks on the vertical axis are the towers 1, 2, 4, 16, 65536 and so on, where each number is 2 to the power of the one before, with 0 at the bottom. On this scale the tower function is a straight line. The double and the power of 2 rise more and more slowly, and the function of Ackermann leaves the picture after the argument 4.
:::

@sec:ptot-definition says what "provably total" means, and shows that some total computable function is not provably total. The next two sections build the hierarchy $F_\alpha$ and take it apart into single steps. In @sec:ptot-lower $\mathsf{PA}$ proves that each $F_\alpha$ is total. The other direction has two parts. @sec:ptot-controlled asks how long a sequence of ordinals can go down if its members may not become long too fast. @sec:ptot-classification takes a proof in $\mathsf{PA}$ that a program stops, turns it into an infinite derivation with the names of Chapter 4, and finds in it such a sequence. @sec:ptot-reflection asks what it means to trust a proof, and @sec:ptot-computing computes.

## Goals

After this chapter you can:

- say what it means that a function is provably total in a theory, and keep the function and the program apart;
- show by a diagonal argument that no c.e. theory which proves only true totality statements reaches all total computable functions;
- compute with the fast-growing hierarchy and the Hardy hierarchy, and compare two functions of a hierarchy with an exact number from which the comparison holds;
- prove in $\mathsf{PA}$ that $F_\alpha$ is total for a given $\alpha$ below $\varepsilon_0$;
- bound the length of a descending sequence of codes whose norms are controlled;
- follow a path of false formulas through an infinite derivation to a witness, and read a time bound from it;
- explain why $\mathsf{PA}$ does not prove that $F_{\varepsilon_0}$ is total, and what trust in the proofs of $\mathsf{PA}$ has to do with it.

## Prerequisites

From F5 you need primitive recursion with the function of Ackermann (@thm:prec-ackermann-dominates), Kleene's T predicate (@def:murec-t-predicate) and the normal form (@thm:murec-normal-form). From Chapter 1 you need the theory $\mathsf{PRA}$ (@def:hilp-pra), theories that contain it (@def:hilp-contains-pra) and the second incompleteness theorem (@thm:hilp-second). From Chapter 3 you need codes (@def:onot-code), the norm (@def:onot-norm), fundamental sequences and walks (@def:onot-fundamental-sequence, @lem:onot-norm-step), and transfinite induction for formulas (@def:onot-ti-schema). From Chapter 4 you need @thm:gent-lower for @sec:ptot-lower, and names (@def:gent-names and @thm:gent-names) for @sec:ptot-classification.

For the statement of the main result, read Sections 5.1 to 5.3 and then the beginning of Section 5.7. Sections 5.1 and 5.2 need nothing from Chapters 3 and 4.
