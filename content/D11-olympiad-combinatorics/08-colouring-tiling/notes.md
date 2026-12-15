---
title: Notes
---

## History

The mutilated chessboard of @ex:tile-mutilated is older than its solution by colours. The philosopher M. Black posed it in 1946 in a book on reasoning, and M. Gardner and S. W. Golomb later made it widely known. R. E. Gomory found the proof of @thm:tile-gomory by one closed path. R. Honsberger published it in 1973, in a book of short proofs for the general reader [@honsberger1973].

Golomb gave the name polyomino in 1954, in a paper that used colourings to decide which boards the small polyominoes tile [@golomb1954]. The induction on quarters of @thm:tile-tromino comes from this paper. His later book collects four decades of results on polyominoes [@golomb1994]. D. W. Walkup proved in 1965 that T-tetrominoes tile the $m \times n$ board exactly when 4 divides both $m$ and $n$ [@walkup1965]. The condition of @prop:tile-t-tetromino is the colouring half of his theorem.

N. G. de Bruijn studied in 1969 which bricks fill a box, and he introduced the complex colouring of @sec:tile-weights for this purpose [@debruijn1969]. The integer side theorem of @thm:tile-integer-side became famous through S. Wagon, who collected fourteen proofs of it in 1987 [@wagon1987]. The proof by half units and the proof by the integral of @exr:tile-integer-side-complex are two of them.

The two olympiad problems of the chapter come from two International Mathematical Olympiads. Problem 3 of the 34th olympiad, held in Istanbul in 1993, is the solitaire of @prop:tile-solitaire [@imo1993]. Problem 3 of the 45th olympiad, held in Athens in 2004, is the problem of the hooks of @exr:tile-hooks [@imo2004]. In both problems a colouring gives the necessary condition, and most of the work goes into the construction.

Knight's tours are among the oldest problems about boards, and Euler wrote on them in 1759. A. J. Schwenk found in 1991 exactly which rectangular boards have a closed knight's tour [@schwenk1991]. A board with at most as many rows as columns has one unless both sides are odd, it has 1, 2 or 4 rows, or it is one of the boards $3 \times 4$, $3 \times 6$ and $3 \times 8$. The case of four rows is @prop:tile-knight.

P. W. Kasteleyn [@kasteleyn1961] and, independently, H. N. V. Temperley and M. E. Fisher [@temperley1961] found the formula @eq:tile-kasteleyn in 1961. They wanted the number of ways to place molecules of two atoms, the dimers, on a crystal surface. Kasteleyn wrote the number of perfect matchings of a planar graph as a Pfaffian, a square root of a determinant, and this method still counts the tilings of most regions.

## Where it goes

A domino tiling of a board is a [[perfect-matching|perfect matching]] of its grid graph. D1 Chapter 12 proves Hall's theorem, which decides when a bipartite graph has a perfect matching, and the colouring condition of @prop:tile-balance is the simplest case of Hall's condition. D3 Chapter 2 proves Tutte's theorem for matchings in all graphs. D3 Chapter 10 writes graph counts as determinants, the method behind @eq:tile-kasteleyn.

The program of @sec:tile-counting is an example of the transfer matrix method of D2 Chapter 6. The table of profiles goes from one column to the next by a fixed matrix, so the counts $T(m, n)$ for a fixed $m$ satisfy a linear recurrence in $n$, and their generating function is rational. The recurrences for two, three and four rows in this chapter are three cases of this fact.

Colourings that use more than numbers lead to the tiling groups of J. H. Conway and J. C. Lagarias, and to the height functions of W. P. Thurston. They decide some tiling questions that no colouring settles. Domino tilings of large regions also have a theory of their own. On a board shaped like a diamond, the tilings chosen at random are fixed near the corners and random inside a circle, a fact found in the 1990s.

## Other books

[@engel1998] has a chapter of colouring proofs with many olympiad problems, and a chapter on games and invariants. [@golomb1994] is the standard book on polyominoes, from small puzzles to the theorems on which boards each shape tiles. [@honsberger1973] gives Gomory's proof and several other short proofs about boards in the style of this chapter. [@wagon1987] is a short and readable survey, and its fourteen proofs show how many different colourings one problem allows.
