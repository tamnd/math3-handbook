---
title: Notes
---

## History

Sion's paper of 1958 starts from the theorem of von Neumann of 1928 for bilinear functions on two simplices [@sion1958]. It reports that J. Ville, in a chapter of 1938 in the treatise of probability of E. Borel and his collaborators, and A. Wald, in a paper of 1945, extended the theorem to sets in certain spaces of infinite dimension, still with linear functions. It names Shiffman as the first to treat concave-convex functions, and Kneser, Fan and Berge, who used the separation of convex sets. Sion's own proof uses the theorem of Knaster, Kuratowski and Mazurkiewicz, and his example of Remark 3.6 is the one of @sec:zsum-sion. Karlin and Peres note that von Neumann's original proof used a fixed point theorem and that Weyl gave a proof by a separating hyperplane in 1950 [@karlinperes2017, Notes to Chapter 2]. The book of von Neumann and Morgenstern, first published in 1944, made the theorem the base of a theory of games [@vonneumannmorgenstern2007].

The proof of @thm:zsum-sion is the elementary proof of Komiya from 1988, with the roles of the players exchanged [@komiya1988]. Komiya says that his method comes from Theorem 2 of a paper of Terkelsen of 1972. The proof of @thm:zsum-minimax by the set $K$ follows Karlin and Peres [@karlinperes2017, Section 2.6], and @thm:zsum-square-minimax is their Theorem 2.7.1, which their notes credit to Glicksberg (1952) [@karlinperes2017]. Our proof by grids is our own form of it. In the paper of Shapley of 1953, the game stops after each stage with a positive probability, in place of a discount [@shapley1953a]. A stop probability $1 - \delta$ gives the discounted game. Shapley states the bound of @prop:zsum-value-lipschitz as easily shown. He proves that his operator is a contraction whose unique fixed point gives the values, and proves that stationary strategies made of optimal strategies of the stage games are optimal. The proofs of @sec:zsum-stochastic are written for the discounted game. Fictitious play goes back to a report of G. W. Brown of 1949, and its convergence to Robinson in 1951 [@robinson1951], as Daskalakis and Pan report [@daskalakispan2014].

## Where it goes

Chapter 3 proves that every finite game has an equilibrium, with fixed points in place of separation. Chapter 4 computes equilibria of bimatrix games with polytopes like the sets $X^*$ and $Y^*$ of @prop:zsum-equalizer. Chapter 7 uses @prop:zsum-value-lipschitz for repeated games with incomplete information, and Chapter 8 proves the minimax theorem again by learning with small regret. The volume C17 treats minimax theorems in infinite dimensions.

## Other books

Karlin and Peres give a lively course with many examples of zero-sum games, with hide and seek games in their Chapter 3 [@karlinperes2017]. Their notes to Chapter 2 also list other minimax theorems, among them Sion's.
