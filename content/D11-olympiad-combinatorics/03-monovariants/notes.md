---
title: Notes
---

## History

The pentagon was Problem 3 of the 27th International Mathematical Olympiad, held in Warsaw in 1986 [@imo1986]. It is one of the best known problems on monovariants. Many solutions have been published since, and the two monovariants of this chapter, the sum of squares of Section 2 and the sum over arcs of @exr:mono-ngon, are the two most common.

J. H. Conway devised the soldiers puzzle and its proof with the golden ratio in 1961. The puzzle first appeared in print in the first edition of Winning Ways in 1982, and the second edition has it in the chapter on peg solitaire [@berlekamp2004, Chapter 23]. The weight $x^d$ is an example of what peg solitaire players call a pagoda function: a weight on the board that no jump can raise.

The coin problems are recent. The Bank of Bath was Problem 5 at the 60th olympiad, in Bath in 2019 [@imo2019], and the Bank of Oslo was Problem 1 at the 63rd olympiad, in Oslo in 2022 [@imo2022]. Each host country gave its name to the bank.

Bulgarian solitaire first appeared in the Russian magazine Kvant in 1980. H. Eriksson gave it its name. J. Brandt found all its cycles for every number of cards, and proved that for $n = 1 + 2 + \dots + k$ the only cycle is the fixed partition $k, k - 1, \dots, 1$ [@brandt1982]. M. Gardner made the game widely known in his column in Scientific American in August 1983. He asked for the largest number of moves before the fixed partition is reached, and the answer, $k^2 - k$, was proved in the next few years.

## Where it goes

The extremal principle of Chapter 4 is a monovariant argument read backwards. Instead of running a process until a quantity stops falling, we take a state where the quantity is already least, and show that a move would lower it further. Many of the proofs of Chapter 4 can be told either way. The games of Chapter 12 use monovariants to prove that a game ends, which is the first step before we can say who wins.

In computer science, a monovariant that proves a loop ends is called a variant or a ranking function, and proving that a program stops is a large part of program verification. The lexicographic order of Section 4 is the standard tool for programs with nested loops. Lists of a fixed length are the first step towards the ordinal numbers of set theory. Ordinals prove that some processes stop even when no list of natural numbers does.

In physics, a quantity that a system can only lower is an energy or an entropy, and the potentials of Section 3 borrow the word. Graph theory uses the same idea in chip firing, where chips move along the edges of a graph and a weight on the vertices proves that the firing stops.

## Other books

[@engel1998] has many monovariant problems in its first chapter, on the invariance principle. [@zeitz2017] treats monovariants together with invariants, at the level of this chapter. [@berlekamp2004] tells the whole story of Conway's soldiers, with the armies for the rows 1 to 4.
