---
title: Permutation groups, primitivity and multiple transitivity
---

Take twelve cards and two shuffles. The first shuffle turns the whole deck round, so that the top card becomes the last one. For the second one, cut the deck into two halves of six cards, turn the lower half round, and interleave the halves, with the old top card on top again. @fig:prim-opening shows both. Use the two shuffles again and again, in any order. Can you reach every order of the deck?

::: figure fig:prim-opening {fig=a15-prim-opening width=0.95}
The two shuffles of twelve cards. The places are numbered from 0, the top of the deck, to 11. An arrow goes from the place of a card before the shuffle to its place after the shuffle. Left: the first shuffle turns the deck round. Right: the second shuffle keeps the card in place 0. The upper half goes to the even places, with solid arrows. The lower half goes to the odd places in the opposite order, with dashed arrows.
:::

You cannot. There are $12! = 479001600$ orders of twelve cards, and the two shuffles reach 95040 of them, one in 5040. But the reachable orders are not few in every sense. Choose any five cards and any five places for them. There is a sequence of the two shuffles that brings the five cards to these places, and it leaves no choice for the other seven cards.

Why does a group stop at 95040 and not at $12!$? Which numbers are possible at all? The chapter answers with one idea: look for the ways of dividing the points into parts that the group respects. A group that respects no division is called primitive, and primitive groups are rare. Sections 1.1 and 1.2 set up the language and describe the transitive actions and the regular ones. Section 1.3 defines blocks and primitive groups, and Section 1.4 finds the blocks by a fast algorithm. Section 1.5 sees the same thing in graphs. Section 1.6 studies the smallest normal subgroups of a primitive group. Section 1.7 treats groups that move any few points to any others. Section 1.8 proves the theorems of Jordan: one short cycle is enough to force a primitive group to contain every even permutation. Section 1.9 turns this into a test for a computer.

## Goals

After this chapter you can:

- translate between a transitive action and a subgroup, and find all permutations that commute with a transitive group;
- list the blocks of a transitive group from the subgroups above a point stabilizer, and find them by hand from generators;
- decide with blocks, subgroups or orbital graphs if a group is primitive;
- describe the minimal normal subgroups of a primitive group, and prove that a solvable primitive group has prime power degree;
- prove that a primitive group with a transposition is $S_n$ and that one with a 3-cycle contains $A_n$;
- recognize $A_n$ and $S_n$ from a few random elements, and say how sure the answer is.

## Prerequisites

From A3 you need group actions: orbits, the [[stabilizer]] of a point and @thm:act-orbit-stabilizer, the action on cosets (@prop:act-coset-action), and centralizers and normalizers. You also need the Sylow theorems, the facts on 3-cycles and transpositions from Chapter 6 of A3, the stabilizer chain (@def:alt-stabilizer-chain), and semidirect and wreath products (@def:sdp-semidirect, @def:sdp-wreath). From A8 you need the rank of a permutation action (@def:indr-rank) and doubly transitive actions (@def:indr-doubly-transitive). The field with $q$ elements comes from A4, Chapter 6.
