---
title: Notes
---

## History

In 1913 E. Zermelo asked what it means for a player of chess to be in a winning position, and how many moves such a win can take [@zermelo1913]. Later writers stated his result as the claim that one player can force a win or both can force at least a draw, the idea behind @thm:cgt-zermelo. U. Schwalbe and P. Walker compare these statements with his paper, and they note that he did not use backward induction [@schwalbe2001]. C. L. Bouton solved Nim and named it in 1901 [@bouton1901]. Six years later W. A. Wythoff solved the game with two heaps that carries his name, and his answer used the golden ratio [@wythoff1907]. R. P. Sprague in 1935 [@sprague1935] and P. M. Grundy in 1939 [@grundy1939] found @thm:cgt-sprague-grundy independently of each other. In 1956 R. K. Guy and C. A. B. Smith computed the values of Kayles and many other games of the same type, and they proved the period 12 of Kayles [@guy1956].

P. Hein invented Hex in 1942, and from December 1942 he wrote about it in the Danish newspaper Politiken under the name Polygon [@hayward2019]. J. Nash found the game again at Princeton in 1948. M. Gardner credits Nash with the proof that the first player of Hex has a winning strategy, which is the strategy-stealing proof of @prop:cgt-hex-first [@lagarias1999]. D. Gale described Chomp in 1974 [@gale1974], and in 1979 he proved the Hex theorem and showed that it is equivalent to the fixed-point theorem of Brouwer in the plane [@gale1979].

Three named problems come from the Putnam competition. The heap of @prop:cgt-prime-heap is Problem A2 of 2006 [@putnam2006], the polyhedron of @prop:cgt-polyhedron is Problem B2 of 2002 [@putnam2002], and the pegs of @prop:cgt-pegs are Problem B2 of 2020 [@putnam2020].

## Where it goes

All the games of this chapter are impartial: both players have the same moves. In a partisan game, such as chess or Go, the players have different moves. J. H. Conway built a theory of partisan games in the 1970s, where each game has a value that may be a number, a nimber like the values of this chapter, or neither. This theory is the subject of [@berlekamp2001].

C21, Game Theory, studies games of another kind, where the players choose at the same time and with hidden information. Its existence theorems use the fixed-point theorem of Brouwer, the theorem that Gale linked to Hex.

This is the last chapter of D11. The methods of the earlier chapters return here. The P-positions form an invariant set as in Chapter 2, the proofs that games end are monovariants as in Chapter 3, and a winning strategy is a construction as in Chapter 11.

## Other books

[@berlekamp2001] is the classic book on combinatorial games, with Nim, Kayles, Wythoff's game and many more in its first volume. [@engel1998] has a chapter on games with many short problems of the kind in @exr:cgt-take-three and @exr:cgt-dominoes.
