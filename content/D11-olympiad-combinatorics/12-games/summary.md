---
title: Summary
---

- A finite impartial game under normal play has a winner with a strategy. The P-positions are the positions from which the player who moved last wins. They form the set from which no move stays in the set and into which every other position has a move (@thm:cgt-zermelo). A subtraction game is solved by labelling the heaps in order, and the heap game of Putnam 2006 has infinitely many P-positions by a run of composite numbers (@prop:cgt-prime-heap).
- A pairing strategy answers each move by its partner, and so it keeps a class of good positions. It wins the coins on a round table (@prop:cgt-round-table) and the pegs of Putnam 2020 (@prop:cgt-pegs). A move that makes two threats at once wins the polyhedron game of Putnam 2002 (@prop:cgt-polyhedron).
- Strategy stealing shows that the second player cannot have a winning strategy when an extra move never hurts. The first player wins Chomp (@thm:cgt-chomp) and Hex (@prop:cgt-hex-first), and the first player does not lose tic-tac-toe on any board (@prop:cgt-tic-tac-toe), all without a known strategy.
- Nim is a P-position exactly when the nim-sum of the heaps is 0, and the winning move reduces a heap $a_i$ to $a_i \oplus s$ (@thm:cgt-bouton).
- The Grundy value of a position is the mex of the values of its options, and it is 0 exactly at the P-positions (@lem:cgt-grundy-zero). The value of a sum of games is the nim-sum of the values of the parts (@thm:cgt-sprague-grundy). So every position of a finite impartial game behaves in sums like one heap of Nim.
- The values of a subtraction game are eventually periodic (@lem:cgt-subtraction-period). The values of Kayles have the period 12 from 71 on. The P-positions of Wythoff's game are the pairs $(\lfloor k \phi \rfloor, \lfloor k \phi^2 \rfloor)$ and their mirror images (@prop:cgt-wythoff).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $a \oplus b$ | the nim-sum of $a$ and $b$: their binary digits added without carry | @sec:cgt-nim |
| $\operatorname{mex} S$ | the least natural number not in the finite set $S$ | @sec:cgt-sprague-grundy |
| $\mathcal{G}(x)$ | the Grundy value of the position $x$ | @sec:cgt-sprague-grundy |
| $\phi$ | the golden ratio $(1 + \sqrt{5})/2$ | @sec:cgt-computing |
