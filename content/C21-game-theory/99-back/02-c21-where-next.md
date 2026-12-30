---
title: Where to go next
---

You can now find the equilibria of a small game, solve a zero-sum game by linear programming, and prove that every finite game has an equilibrium. You can follow a game tree, a repeated game and a game with private types. You can divide the worth of a coalition, test a voting rule against Arrow's conditions, and prove that prices exist that clear all markets. These skills open several roads. One of the volumes below starts from this book. The others start elsewhere, and this book makes a part of them easier. None of them is in the list of books that this one uses, so the text names them in words.

## Mechanism Design

This book takes the rules of a game as given. Mechanism design chooses the rules, so that players who follow their own interest reach an outcome that the designer wants. C34 starts from Chapters 6, 9 and 10 of this book. Section 6.4 proves that a bid equal to the value is a weakly dominant strategy in a second-price auction. Section 9.7 proves that the stable matchings of a marriage market form its core, and Chapter 10 proves the theorems of Arrow and of Gibbard and Satterthwaite. C34 recalls these results. Then it goes on to the mechanism of Vickrey, Clarke and Groves, the revelation principle, Myerson's optimal auction and auctions of several items. It also treats matching markets, the price of anarchy that the example of Braess in Section 1.6 introduces, and the design of information. Section 4.6 helps with its chapter on the limits of computation. C34 needs this book and C7 Combinatorial Optimization. It is planned and not yet written.

## Convex Analysis

Chapter 2 proves the minimax theorem for matrices by separation, and Sion's theorem for compact convex sets in $\mathbb{R}^d$ by Komiya's route. C17 proves minimax theorems in spaces of infinite dimension, with semicontinuous functions and weak topologies, as a case of the duality of Fenchel and Rockafellar in its Chapter 4. Section 2.6 of this book, on games on the square with mixed strategies that are measures, is a first step in this direction. C17 needs C4 and N7 Functional Analysis, and not this book.

## Computational Complexity

Section 4.6 defines the class PPAD by the problem of the end of a line, with one paragraph on search problems given by circuits. It states the theorems on the complexity of Nash equilibria with their sources. D14 puts these problems into the theory of total search problems, where a solution always exists and the question is how fast you can find one. Its Section 2.8 defines the class TFNP, and shows why the problems in it are probably not NP-hard. Section 3.8 of this book, which walks through the cells of Sperner's lemma, is an example of this kind of argument.

## Combinatorial games

Chapter 5 proves Zermelo's theorem for finite games with perfect information by backward induction, and Section 3.8 states Gale's theorem that the game of Hex has no draw and links it to Brouwer's theorem. D11 Olympiad Combinatorics treats games such as Nim, in which two players move in turn and the last player who can move wins, in its Chapter 12. It uses pairing strategies, strategy stealing and the values of Sprague and Grundy, which this book does not use.

## Infinite games

The trees of Chapter 5 are finite. When the players move infinitely often, each choosing a natural number, it is a question whether one of them has a winning strategy. Chapter 11 of F9 Forcing proves the theorem of Gale and Stewart for such games, and studies which sets of infinite sequences give determined games. Backward induction in Chapter 5 is the finite case of these arguments.

## Regret in coding and in statistics

Chapter 8 measures an online learner by its regret against the best fixed choice, and proves that the Hedge algorithm has a regret of order $\sqrt{T \log m}$. P5 Information Theory uses another regret in its Chapter 6: the extra length of a universal code over the best code for a known source. P7 Mathematical Statistics treats a statistical problem as a zero-sum game against nature in its Chapter 2, and its minimax rule is an optimal strategy of the statistician. The minimax theorem of Chapter 2 of this book helps with both.

## Boolean functions and voting

Chapter 10 proves Arrow's theorem for any finite set of at least three alternatives, through a voter whose ballot can move an alternative from the bottom of the social ranking to the top. D9 Boolean Functions gives another proof for three alternatives in its Section 4.5, by Fourier analysis on the cube $\{-1, 1\}^n$. The proof starts from Kalai's formula for the probability of a Condorcet cycle in Section 4.4 of D9. For many voters this probability tends to Guilbaud's number, which Section 10.8 of this book states.

## Topology of fixed points

Chapter 3 proves Sperner's lemma on a grid of cells and Brouwer's theorem for compact convex sets, without homology. G4 Manifolds proves Brouwer's theorem with the degree modulo 2 of a smooth map, in its Section 4.7. G27 Dimension and Continua plans Sperner's lemma and the lemma of Knaster, Kuratowski and Mazurkiewicz in its first chapter, with a second proof of the invariance of domain from them. G5 Algebraic Topology gives the proof by homology. Reading Chapter 3 first makes these proofs easier to follow.

## Differential equations

Chapter 11 proves the stability of an evolutionarily stable strategy for the replicator equation with an explicit function that decreases along the solutions. N4 Ordinary Differential Equations treats stability in general, with the functions of Lyapunov in its Chapter 10, the invariance principle of LaSalle, and the stability of linear systems. The replicator equation of rock, paper and scissors in Section 11.6 is a good example to test the theorems of N4.

## Other books

Each of these books covers a part of the ground of this one, or goes further.

- M. J. Osborne and A. Rubinstein, *A Course in Game Theory*, is a short and exact course on strategic, extensive and coalitional games, with careful definitions and notes on the sources.
- M. Maschler, E. Solan and S. Zamir, *Game Theory*, is a long textbook that covers most chapters of this book, with many exercises.
- B. von Stengel, *Game Theory Basics*, treats the geometry of bimatrix games and the algorithm of Lemke and Howson of Chapter 4 in detail.
- A. Mas-Colell, M. D. Whinston and J. R. Green, *Microeconomic Theory*, is a standard textbook of economics, with the general equilibrium of Chapter 12.
- N. Nisan, T. Roughgarden, É. Tardos and V. V. Vazirani, editors, *Algorithmic Game Theory*, collects surveys on computation in games and on mechanisms.
- N. Cesa-Bianchi and G. Lugosi, *Prediction, Learning, and Games*, is about the prediction with experts and the regret of Chapter 8.
- J. Hofbauer and K. Sigmund, *Evolutionary Games and Population Dynamics*, is about the replicator equation of Chapter 11.
- J.-F. Mertens, S. Sorin and S. Zamir, *Repeated Games*, is about repeated games and incomplete information, the subject of Chapter 7.

Look again at your notes on each existence theorem in this book. Which fixed point theorem, or which separation of convex sets, does its proof use?
