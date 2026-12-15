---
title: Summary
---

- A process has states and moves. Its [[state-graph|state graph]] has an arrow from each state to each state one move away (@def:ivt-state-graph). We can reach a state exactly when a walk leads to it. When every move can be undone, the components are the classes of an equivalence relation.
- An invariant of a process is a quantity that no move changes (@def:ivt-invariant). If it takes different values at the start and at a target, no sequence of moves reaches the target (@prop:ivt-unreachable). An invariant never proves that we can reach a state.
- Parity is the first place to look. The sum on the board of $\lvert a - b \rvert$ moves, the upright cups, the odd degrees of a graph and the lamps in a row (@prop:ivt-lamps) all need a parity, or a pair of parities.
- Remainders and weighted sums go further. The chameleons keep their differences modulo 3, the pentagon game keeps a weighted sum modulo 5 (@prop:ivt-pentagon-unique), and the MIU puzzle keeps the count of letters I away from 0 modulo 3 (@prop:ivt-miu).
- On a board of numbers an invariant is a symmetric expression. Look for $g$ with $g(a) + g(b) = g(c)$ or $g(a) g(b) = g(c)$. The move $a + b + ab$ keeps the product of $1 + x$ (@prop:ivt-product-board), and a rotation keeps the sum of squares.
- A swap changes the number of inversions of a permutation by an odd number (@thm:ivt-swap-parity), so the parity of the number of swaps that make a permutation is fixed (@cor:ivt-swap-count).
- In the fifteen puzzle, the parity of the inversions plus the distance of the blank from its corner is an invariant, so nobody can solve the position with 14 and 15 swapped (@thm:ivt-fifteen).
- An invariant is complete when equal values mean the same component. To prove it, give moves: a sweep for the lamps (@prop:ivt-lamps-complete), a breadth-first search for the 8-puzzle (@alg:ivt-bfs-states), and a falling quantity for the stones of USAMO 2015 (@ex:ivt-stones).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{inv}(p)$ | the number of inversions of a permutation $p$ | @sec:ivt-permutations |
