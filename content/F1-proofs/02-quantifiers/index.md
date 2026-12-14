---
title: Quantifiers
---

A hotel has one hundred rooms, and each door opens with a card. The manager says this: for each door there is a card that opens it. The cleaner says this: there is a card that opens each door. The two sentences use the same words in a different order, but they do not say the same thing. The manager speaks of one hundred cards, one for each door, which may all be different. The cleaner speaks of one card, the master card, that opens all the doors. @fig:quant-opening draws the two hotels. If the cleaner is right, then the manager is right too. The converse fails: a hotel can have a card for each door and no master card.

::: figure fig:quant-opening {fig=f1-quantifiers-opening width=0.9}
Cards and doors. An arrow from a card to a door means that the card opens the door. (a) Each door has its own card: for each door there is a card. (b) One master card opens each door: there is a card for all doors.
:::

The words "for each" and "there is" are the quantifiers. They tell you for how many objects a sentence holds: for all of them, or for at least one. Chapter 1 worked with whole statements, such as "it rains". It left aside sentences with a letter, such as "$x > 3$". This chapter brings the letters in. A sentence with a letter becomes a statement when you put a value in place of the letter, or when you put a quantifier in front of it.

Almost every definition in mathematics has quantifiers, and often two or three in a row. "The number $n$ is even" means "there is an integer $k$ with $n = 2k$". "The sequence $a_n$ tends to 0" has three quantifiers in a row, and N1 builds the whole of calculus on sentences of this kind. To read such a definition, to negate it and to prove it, you must handle the quantifiers with the same care as the connectives of Chapter 1. This chapter shows you how. At the end you write quantifiers in Lean, where a proof of "for all" is a function and a proof of "there is" is a pair.

## Goals

After this chapter you can:

- find the truth set of a predicate on a given domain;
- read and write statements with "for all" and "there exists", in words and in symbols;
- negate a statement with quantifiers by the swap rule, and say the negation in plain words;
- decide the truth of a statement with two or three nested quantifiers, and see why their order matters;
- read the definition of a limit as a game between two players;
- prove that exactly one object has a property, in two steps: existence and uniqueness;
- read and write short Lean proofs of statements with $\forall$ and $\exists$.

## Prerequisites

You need Chapter 1: statements, the connectives, truth tables, De Morgan's laws and the contrapositive. From school you need the whole numbers, the integers, the fractions and the number line. In this book $\mathbb{N}$ is the set of the natural numbers $0, 1, 2, 3, \dots$, with 0 included, as in Lean. The integers are $\mathbb{Z}$, the rational numbers (fractions) are $\mathbb{Q}$, and the real numbers (the points of the number line) are $\mathbb{R}$.
