---
title: True statements that Peano arithmetic cannot prove
---

Take the number 4 and write it as $2^2$. Put 3 in the place of each 2, and subtract 1. This gives $3^3 - 1 = 26$. Write 26 with powers of 3, put 4 in the place of each 3, and subtract 1. This gives 41. Then come 60, 83, 109, 139, and the numbers go on rising for longer than any computer can follow. Does this sequence ever reach 0? It does, and so does the sequence from each other start. The proof uses ordinals, and it is half a page long.

In 1982 Kirby and Paris showed that Peano arithmetic cannot prove this fact. The statement says nothing about proofs, programs or theories. It speaks about numbers and their powers, and a school class can play with it. Chapter 4 gave us a true sentence without a proof in $\mathsf{PA}$, the sentence that says that $\mathsf{PA}$ is consistent. In this chapter the sentences come from other parts of mathematics: numbers, trees and colourings. @fig:indp-opening shows the first of them at work.

::: figure fig:indp-opening {fig=f13-indp-opening width=0.95}
The first nine terms of the Goodstein sequence from 4. On the left are the numbers, which rise from term to term. On the right are the ordinals of the same terms, each on its own step, and they fall from term to term.
:::

All unprovability results of this chapter have the same reason. Each statement says that for each start there is a number, such as the length of a process or the end of an interval. This number, as a function of the start, grows faster than each function that $\mathsf{PA}$ proves total. That such functions exist is the result of Chapter 5. Here we find them inside statements that look harmless. @sec:indp-cichon computes the length of a Goodstein sequence exactly, and @sec:indp-goodstein draws the conclusion. @sec:indp-hydra and @sec:indp-hydra-unprovable do the same for a battle between Hercules and a tree. @sec:indp-ramsey and @sec:indp-paris-harrington treat the first example that was found, a statement on colourings by Paris and Harrington. In @sec:indp-outlook we ask how far the method goes.

## Goals

After this chapter you can:

- compute the terms of a Goodstein sequence with their ordinals, and say in which base it ends;
- prove that this base is a value of the Hardy hierarchy, and conclude that $\mathsf{PA}$ does not prove that all Goodstein sequences end;
- keep "for each start there is a proof" apart from "there is one proof for all starts";
- give each hydra an ordinal, and show that Hercules wins with each strategy;
- compare the length of a battle with a function that is too fast for $\mathsf{PA}$;
- prove the infinite theorem of Ramsey, and the principle of Paris and Harrington from it;
- colour the terms of a Goodstein sequence such that no relatively large set has one colour, and explain why $\mathsf{PA}$ then cannot prove the principle.

## Prerequisites

From F3 you need hereditary bases (@eq:oar-bump, @lem:oar-hereditary) and Goodstein sequences (@def:oar-goodstein, @thm:oar-goodstein). From Chapter 3 you need codes (@def:onot-code), the natural sum (@def:onot-natural-sum), the norm (@def:onot-norm), fundamental sequences (@def:onot-fundamental-sequence) and transfinite induction for formulas (@def:onot-ti-schema). From Chapter 4 you need @thm:gent-lower. From Chapter 5 you need the two hierarchies (@def:ptot-fast-growing, @def:ptot-hardy, @thm:ptot-hardy), the search programs of @lem:ptot-search and the result @cor:ptot-epsilon.

If you want one full example of an unprovable statement, read Sections 6.1 to 6.3. The sections on the hydra and the sections on colourings can be read in either order after that.
