---
title: Ten numbers
---

Order the numbers $1, 2, \dots, 10$ by divisibility: $x \le y$ when $x$ divides $y$. Two numbers are comparable when one of them divides the other. Then $2$ and $6$ are comparable, but $4$ and $6$ are not. This section asks two questions about this poset and answers both with a reason that you can check by hand.

The first question: into how few chains can we split the ten numbers? A chain is a set of numbers in which each number divides each larger one. @fig:dlw-ten gives five chains:

$$ \{1, 2, 4, 8\}, \quad \{3, 6\}, \quad \{5, 10\}, \quad \{7\}, \quad \{9\} . $$ {#eq:dlw-five-chains}

Four chains are not sufficient. The five numbers $6, 7, 8, 9, 10$ are pairwise incomparable: no one of them divides another, since twice the smallest one is $12$. A chain holds at most one of these five numbers, so each cover by chains needs at least five chains.

The second question: into how few antichains can we split the numbers? An antichain is a set of pairwise incomparable numbers. Four antichains are sufficient:

$$ \{1\}, \quad \{2, 3, 5, 7\}, \quad \{4, 6, 9, 10\}, \quad \{8\} . $$ {#eq:dlw-four-antichains}

Three antichains are not sufficient. The numbers $1, 2, 4, 8$ form a chain, and an antichain holds at most one of them.

In both answers, a cover is matched by a set that proves that no smaller cover exists. For the chains, the proof is an antichain of the same size. For the antichains, it is a chain of the same size. Is there always such a reason? For each finite poset, is the least number of chains equal to the size of a largest antichain? Is the least number of antichains equal to the size of a longest chain?

The answer to both questions is yes. The second statement is the theorem of Mirsky, and its proof takes one paragraph. The first statement is the theorem of Dilworth, and it needs more work. The two statements look alike, but the proof of the second does not turn over into a proof of the first.

All posets in this chapter are finite, unless a statement says otherwise. Exercises at the end of the chapter test the statements on infinite posets.

@sec:dlw-width defines the width and the height, and proves the easy half of both theorems. @sec:dlw-mirsky proves the theorem of Mirsky, and @sec:dlw-dilworth proves the theorem of Dilworth. @sec:dlw-sequences applies them to sequences and to intervals. @sec:dlw-matchings connects chain covers with matchings and gives an algorithm. @sec:dlw-maximum studies the set of all largest antichains, and @sec:dlw-families goes on to unions of several antichains and to perfect graphs.

::: check chk:dlw-opening

1. Split the numbers 1 to 10 into five chains in a way that is different from @eq:dlw-five-chains.
2. Find a set of five pairwise incomparable numbers among 1 to 10 that is not $\{6, 7, 8, 9, 10\}$.
3. Show that the numbers 1 to 12 under divisibility need at least six chains and at least four antichains in a cover.
:::
