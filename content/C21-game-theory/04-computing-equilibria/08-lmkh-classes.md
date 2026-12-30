---
title: Easy and hard cases
---

PPAD-completeness is a statement about all bimatrix games. Some classes of games are easier, and some questions about equilibria are harder. In this section the entries of the games are rational numbers, and time is measured in the number of bits of the input.

Zero-sum games are easy. For a game $(A, -A)$ the equilibria are the pairs of optimal strategies of Chapter 2, and @alg:lpsx-game finds a pair with one linear program. Linear programs with rational data can be solved in time polynomial in the number of bits, by Khachiyan's ellipsoid method (@sec:lpsx-applications). So an exact equilibrium of a zero-sum game can be found in polynomial time. Correlated equilibria, the subject of Chapter 8, are also solutions of a linear program, and they are easy for the same reason.

Pure equilibria of congestion games (@def:sgam-congestion-game) always exist, by the potential of @prop:sgam-potential-pure. The walk that lets one player at a time improve finds one, but it can be long. Fabrikant, Papadimitriou and Talwar show that a pure equilibrium can be found in polynomial time when the game is a symmetric network congestion game, and that the search is PLS-complete in general [@fabrikantpapadimitrioutalwar2004]. The class PLS holds the search problems of local optima: a solution is a point of a finite set that no neighbor improves, with costs and neighbors given by polynomial algorithms.

Questions about all equilibria are hard. Gilboa and Zemel show that finding an equilibrium of a bimatrix game with the maximum payoff sum is NP-hard [@gilboazemel1989], as von Stengel reports [@vonstengel2002, Section 5]. The same holds for other questions that amount to an examination of all equilibria, such as an equilibrium with the largest support. Such a problem always has a solution, but no fast test is known that a given equilibrium is one, so the theory of TFNP does not apply, and NP-hardness is the right measure.

Games with three players are harder in another way. There are small games with three players and rational payoffs in which all Nash equilibria are irrational [@liptonmarkakismehta2003, Section 1], so an exact equilibrium cannot be written in bits. Etessami and Yannakakis define a class FIXP of fixed point problems for such cases, show that computing a Nash equilibrium of a game with three or more players is FIXP-complete, and show that the part of FIXP given by piecewise linear functions is PPAD [@etessamiyannakakis2010]. A bimatrix game always has a rational equilibrium, since the vertices of $P$ and $Q$ are rational; a game with three players need not.

@fig:lmkh-classes shows the classes of total search problems of this chapter.

::: figure fig:lmkh-classes {fig=c21-lmkh-classes width=0.6}
The known inclusions among the classes of total search problems: FP, the problems solvable in polynomial time, lies in PPAD and in PLS, and both lie in TFNP. Bimatrix games are complete for PPAD, and congestion games for PLS. No inclusion is known to be strict.
:::

::: check chk:lmkh-classes
1. Why does the method for zero-sum games not work for a general bimatrix game?
2. Is the search for an equilibrium with the maximum payoff sum a total search problem?
:::
