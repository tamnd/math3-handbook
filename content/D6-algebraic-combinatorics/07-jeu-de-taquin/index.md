---
title: "Jeu de taquin and the plactic monoid"
---

In the fifteen puzzle, fifteen numbered squares sit in a box with room for sixteen. One place is empty, and a square next to it can slide into it. Schützenberger used the French name of this puzzle, jeu de taquin, for a game on skew tableaux. We take out one cell of the inner shape and get an empty place. Then a neighbor entry slides into it, the empty place moves on, and a rule picks the neighbor so that the rows and columns stay in order. We repeat this until the inner shape is empty. The result is a tableau, and it does not depend on the order of the moves. This fact makes Knuth classes of words into a monoid with a tableau for each element, and it gives an associative product of tableaux. @fig:jdtq-puzzle shows one slide.

::: figure fig:jdtq-puzzle {fig=d6-jdtq-puzzle width=0.97}
One slide into the inner cell $(1, 1)$ of the skew tableau $\cdot\,1\,3\,4 \mid 2\,2\,5 \mid 3\,6$. The empty cell is shaded. At each move the smaller of its right and lower neighbors slides into it: first $1$ from the right, then $2$ from below, then $5$ from the right. The empty cell is now a corner of the outer shape, and it leaves the diagram. The result is the tableau $1\,2\,3\,4 \mid 2\,5 \mid 3\,6$.
:::

## Goals

After this chapter you can:

- do forward and reverse slides on a skew tableau, and rectify it in any order;
- find the Knuth class of a word from its insertion tableau, and the insertion tableau from the class;
- multiply tableaux by insertion, by slides and by reading words;
- multiply sums of tableaux in the plactic monoid, and relate them to Schur polynomials;
- compute the evacuation of a tableau by words and by slides.

## Prerequisites

From Chapter 1 you need [[skew-tableau|skew tableaux]] (@def:ptab-skew-diagram, @def:ptab-skew-tableau), corners and addable cells (@sec:ptab-lattice) and the strips of a tableau (@lem:ptab-strips). From Chapter 4 you need [[schur-function|Schur functions]] in $m$ variables (@def:schf-schur, @lem:schf-first-column) and the Schur basis with the [[kostka-number|Kostka numbers]] (@prop:schf-basis). From Chapter 2 you need the truncation $\pi_m$ (@prop:symf-truncation). From Chapter 6 you need row insertion (@def:rskc-row-insertion, @prop:rskc-insertion), the row bumping lemma (@lem:rskc-row-bumping), the tableaux $P$ and $Q$ of a word (@def:rskc-pq, @thm:rskc-rsk). You also need small letters (@lem:rskc-restrict), the symmetry of the correspondence (@thm:rskc-symmetry), Knuth equivalence (@def:rskc-knuth, @prop:rskc-knuth-word) and Greene's theorem (@thm:rskc-greene).
