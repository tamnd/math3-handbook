---
title: "Correlated equilibrium and no-regret learning"
---

Two drivers meet at a crossing, and each can stop or go on. A traffic light helps them. It draws one of a few profiles at random and shows each driver only her own instruction, "stop" or "go". If each driver gains nothing from a disobedience, whatever instruction she sees, the light is a correlated equilibrium of the game. Such lights can do better than every Nash equilibrium, and the set of all of them is a polytope that a linear program describes. The second subject of this chapter is a question about time. A player plays the same game many times and adapts her play to what she has seen. Can she do almost as well as the best fixed strategy in hindsight, whatever the other players do? She can, and when all players do this, the empirical distribution of their play comes close to the set of coarse correlated equilibria. With a stronger form of the same guarantee it comes close to the correlated equilibria. @fig:creq-opening shows the correlated equilibria of the first example of the chapter.

::: figure fig:creq-opening {fig=c21-creq-opening width=0.9}
The correlated equilibria of the game of chicken, with the profiles $SS$, $SG$, $GS$ and $GG$ at the corners of the tetrahedron of all probabilities on the four profiles. The shaded solid is the set of correlated equilibria, a polytope with five vertices. The dots mark the two pure equilibria and the mixed equilibrium, and the square marks the correlated equilibrium $\frac12 SS + \frac14 SG + \frac14 GS$, which gives each driver $\frac{21}{4}$.
:::

The chapter has three parts. Sections 8.1 to 8.3 define correlated equilibria and coarse correlated equilibria, show that they form polytopes, and prove with the minimax theorem that correlated equilibria exist, without a fixed point theorem. Sections 8.4 to 8.6 are about learning from losses. The Hedge algorithm has a regret of order $\sqrt{T \log m}$ after $T$ rounds with $m$ actions, and this rate cannot be improved. Two such learners who play a zero-sum game give a new proof of the minimax theorem. Learners with small external regret reach coarse correlated equilibria, and a reduction of Blum and Mansour turns them into learners with small swap regret, who reach correlated equilibria. Sections 8.7 and 8.8 give Blackwell's theorem on games with vector payoffs, derive from it the regret matching of Hart and Mas-Colell, and state what is known about dynamics that converge to Nash equilibria.

## Goals

After this chapter you can:

- decide whether a probability on the profiles of a finite game is a correlated equilibrium or a coarse correlated equilibrium, and find the best correlated equilibria of a small game with a linear program;
- prove that every finite game has a correlated equilibrium, with the minimax theorem and stationary distributions of stochastic matrices;
- prove the regret bound of the Hedge algorithm, and show with random losses that the order $\sqrt{T}$ cannot be improved;
- prove the minimax theorem again from two learners with small regret, and prove that small external regret gives coarse correlated equilibria;
- build an algorithm with small swap regret from algorithms with small external regret, and prove that small swap regret gives correlated equilibria;
- prove Blackwell's approachability theorem for convex sets, and derive the regret matching procedure with its bound.

## Prerequisites

From Chapter 1 you need games in strategic form, mixed strategies and their payoffs, and Nash equilibria (@def:sgam-strategic-game, @def:sgam-mixed-extension, @prop:sgam-multilinear, @def:sgam-nash-equilibrium). From Chapter 2 you need the minimax theorem and pure replies (@thm:zsum-minimax, @eq:zsum-pure-reply), and Sections 8.4 and 8.5 compare fictitious play (@def:zsum-fictitious-play). From Chapter 3 you need Nash's theorem (@thm:nfix-nash). From C4 you need polyhedra and polytopes (@def:cvxs-polyhedron, @prop:cvxs-minkowski-weyl-bounded) and the projection onto a closed convex set (@thm:cvxs-projection). From P1 you need expectations, Hoeffding's lemma (@lem:lln-hoeffding-lemma) and stationary distributions (@def:stationary-distribution). From P3 you need conditional expectations, martingales and the Azuma-Hoeffding inequality (@thm:cexp-properties, @def:mart-martingale, @prop:mart-azuma). From N2 you need compact sets in $\mathbb{R}^d$ (@thm:heine-borel, @thm:bolzano-weierstrass-rn).

Only this chapter has losses. A learner minimizes her loss, and each theorem about a learner says so. The players of a game still maximize their payoffs, and Sections 8.5 and 8.7 say how a payoff becomes a loss. The logarithm $\ln$ is natural, $T$ is the number of rounds, and $t$ is a round. The norm $\lVert z \rVert$ is the Euclidean norm, and $u \cdot v$ is the dot product of two vectors.
