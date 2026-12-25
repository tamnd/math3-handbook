---
title: A first look at descriptive set theory and determinacy
---

Two players write five bits in turn: first player I, then player II, then I again, and so on. Player I wins if the number of ones is divisible by $3$. Can I force a win? And what changes if the game never ends?

::: figure fig:dsdt-opening {fig=f9-dsdt-opening width=0.98}
The game with five bits, for the good moves of player I. An edge to the left writes $0$, and an edge to the right writes $1$. The dashed edges are the free moves of II. At each end the number of ones is $3$, so I wins.
:::

Cohen's method changes sets of real numbers. But it does not change all of them in the same way. Some sets of reals have a definition with few quantifiers, and these behave well. They are measurable, the uncountable ones have perfect subsets, and forcing does not change the answers to simple questions about them. This chapter sorts the sets of reals by the complexity of their definitions. Then it asks how far the good behavior goes. The answer brings two lines of this book together: the constructible universe, which is the bad case, and the large cardinals, which are the good case. Infinite games connect the two.

Section 11.1 plays the finite game and states the question for infinite games. Section 11.2 defines the classes: Borel, analytic and projective sets. Section 11.3 describes analytic sets by trees, and proves the theorems of Lusin and Suslin and the perfect set theorem. Section 11.4 shows with one proof that analytic sets are measurable and have the property of Baire. Section 11.5 shows which statements have the same truth value in all the models of this book. Section 11.6 finds a simple set of reals in $\mathbf{L}$ that is not measurable. Section 11.7 defines strategies, and proves that open games are determined. Section 11.8 uses games to prove theorems about sets of reals. Section 11.9 proves with a measurable cardinal that analytic games are determined, and draws the map of the subject.

## Goals

After this chapter you can:

- find the place of a set of reals in the hierarchies from its definition;
- write an analytic set as the projection of the branches of a tree, and use the tree in proofs;
- prove that analytic sets are measurable, have the property of Baire and have the perfect set property;
- say which statements forcing cannot change, and give one that it can change;
- find a set of reals in $\mathbf{L}$ that is simple and not measurable;
- decide open games by ranks, and compute the winner of a finite game with a program;
- explain what the axiom of determinacy gives, and what it costs;
- prove with a measurable cardinal that analytic games are determined.

## Prerequisites

From G1 you need Polish spaces (@def:cplt-polish) and the space $\mathcal{N}$ (@def:cplt-baire-sequence-space). From N3 you need meagre sets (@def:baire-meagre) and sets of measure zero (@def:leb-measure-zero). From F3 you need well-founded relations and the Mostowski collapse (@thm:tfr-mostowski). From this book you need absoluteness (@prop:absm-well-founded), the stages $L_\alpha$ (@thm:cstr-recognition) and the order of $\mathbf{L}$ (@prop:gchl-order-absolute). Section 11.9 needs normal ultrafilters and Rowbottom's theorem (@thm:msbl-rowbottom), and no other part of Chapter 10.
