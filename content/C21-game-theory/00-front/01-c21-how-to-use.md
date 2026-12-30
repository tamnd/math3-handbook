---
title: How to use this book
---

Two people each show a coin at the same time. If the two faces match, the first person wins one coin from the second, and if they differ, the second wins one coin from the first. No pair of choices is stable: after each round one of the two people wishes that she had shown the other face. But if each person tosses her coin, neither person can do better by a change of her own plan, and each wins 0 on average. Now take two traders. The first owns one unit of a good and the second one unit of another good. The first trader has the utility $x^{1/3} y^{2/3}$ for $x$ units of the first good and $y$ units of the second, and the second trader has the utility $x^{2/3} y^{1/3}$. At the prices $(1, 1)$ the first trader wants to keep $1/3$ of her good and to buy $2/3$ of the other, and the second trader wants exactly the rest of each good. So at these prices each trader can buy what she wants most, and nothing is left. Does every game have a stable choice, and does every economy have prices like these? How do you find them? This book answers these questions. @fig:c21-chapter-graph shows its twelve chapters in three parts and how they depend on each other.

::: figure fig:c21-chapter-graph {fig=c21-front-chapter-graph width=0.95}
The twelve chapters of this book, with short titles, in frames for the three parts. The shortest path to the milestone is in the shaded Chapters 3 and 12. An arrow from one chapter to another says that the second chapter uses the first. A chapter also uses chapters from which a path of arrows reaches it. The table of reading paths below names the sections, since a chapter often uses only a few sections of an earlier one. Only the arrows that no other path of arrows gives are drawn.
:::

## Why read it

A game in this book has players, strategies for each player, and a payoff for each player that depends on the strategies of all. A solution of a game is a rule that picks some outcomes. Each chapter asks three questions about a solution. What is it? Does it exist? How do you find it? The answers use the mathematics of the earlier books. Linear programs and the separation of convex sets answer the questions for games in which one player wins what the other loses. Fixed point theorems answer the second question for all finite games, and algorithms and classes of problems say how hard the third question is.

The milestone of the book is the theorem of Arrow and Debreu. It is about an exchange economy in which each trader has a continuous, convex and monotone preference and owns a positive amount of each good. Such an economy has a Walrasian equilibrium: prices and a distribution of the goods. At these prices each trader gets a best bundle that she can pay for, and the traders together use exactly the goods that they own. The proof uses Kakutani's fixed point theorem, and Chapter 3 proves this theorem from Sperner's lemma, a statement about the colors on a grid. The same chapter proves Nash's theorem: every finite game has an equilibrium in mixed strategies.

When you finish the book, you can:

- find the equilibria of a small game by dominance, by supports and by diagrams of best responses, and prove that the order in which you remove strictly dominated strategies does not matter;
- solve a zero-sum game by linear programming, prove the minimax theorem by separation and Sion's theorem by Komiya's route, and give a game without a value;
- prove Sperner's lemma and the theorems of Brouwer and Kakutani, and from them Nash's theorem and the existence of equilibria of concave games;
- run the Lemke-Howson algorithm by hand, prove that a nondegenerate bimatrix game has an odd number of equilibria, define the class PPAD, and say exactly what is known about the complexity of Nash equilibria;
- solve a game tree by backward induction, change between mixed and behavior strategies under perfect recall, and prove Rubinstein's theorem on bargaining;
- model incomplete information with types and a common prior, prove Aumann's agreement theorem, and compute the equilibrium of a first-price auction;
- prove the folk theorems of Friedman and of Fudenberg and Maskin, and the cav u theorem of Aumann and Maschler;
- prove by linear duality that correlated equilibria exist, prove that the Hedge algorithm has a regret of order $\sqrt{T \log m}$, and prove Blackwell's approachability theorem;
- compute the core, the Shapley value and the nucleolus of a coalitional game, prove the Bondareva-Shapley theorem and Nash's bargaining theorem, and prove that a cake has a division without envy;
- prove the theorems of May, of Arrow, and of Gibbard and Satterthwaite;
- prove that an evolutionarily stable strategy is an asymptotically stable rest point of the replicator equation;
- prove that a Walrasian equilibrium exists, with the lemma of Gale, Nikaido and Debreu, and prove the two welfare theorems.

## Who this book is for

The book is for students in a graduate program who have finished C4 Optimization and P3 Probability Theory. It is also for adults who learn on their own. You need no economics: Chapter 12 defines each word of economics that it uses. Mechanism design, which builds auctions, matching markets and voting rules with incentives, starts from this book. It has a volume of its own, C34, which is not yet written.

From C4 you need Chapter 1 on convex sets. Section 1.1 gives the simplex $\Delta_m$, and Section 1.4 the projection onto a closed convex set. Section 1.5 gives the separation theorem and supporting hyperplanes, Section 1.6 gives Farkas's lemma, Section 1.7 gives extreme points, and Section 1.2 gives Carathéodory's theorem. From C4 you also need quasiconvex functions in Section 2.7 and the theorem of Karush, Kuhn and Tucker under Slater's condition in Section 3.6. Section 4.3 gives the minimax inequality and von Neumann's theorem as a saddle point. Most of all you need Sections 5.6 and 5.7: the duality of linear programs with complementary slackness, matrix games, and the minimax theorem proved by duality.

From P3 you need Helly's selection theorem in Section 5.4 for Section 2.6, and conditional expectations in Chapter 9 for Chapter 6. Sections 7.8 and 8.7 use martingales, with the optional stopping theorem in Section 10.5 and the convergence theorems of Chapter 11. Section 8.6 uses Azuma's inequality from Section 10.8.

Some facts come from the books behind these two. From P1 you need Bayes's rule in Section 2.2, Hoeffding's inequality in Section 10.3, the strong law of large numbers in Section 10.4, and Markov chains in Chapter 12. From N2 you need the theorem of Bolzano and Weierstrass in Section 2.3 and the extreme value theorem in Section 2.5. From N3 you need products of compact sets in Section 4.6, nearest points in Section 5.4, and the contraction principle in Section 8.1. N3 also states Brouwer's theorem for the ball in Section 8.7, and Chapter 3 of this book proves it. From N1 you need the existence and uniqueness of solutions of a differential equation, for Chapter 11. From D1 you need stable matchings and the algorithm of Gale and Shapley in Section 12.5, for Section 9.7. The text recalls each of these facts at the place where it uses it.

You do not need all of this at the start. Chapter 1 uses only matrix games and linear programs from C4. The shortest path to the milestone uses C4 and the compactness of N2 and N3, and no probability. Take the test @sec:c21-are-you-ready first. It takes about 60 minutes. Each answer names the section of an earlier book that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure, and a question that the chapter answers.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. The first section of a chapter is one small game with numbers. The other sections give the definitions, the theorems with full proofs, and examples. An example without one of the hypotheses shows why the theorem needs it. A long proof starts with its plan in four lines.
5. Programs. Each chapter has a small program in the language Go, and the numbers in the tables come from it. The programs compute with exact fractions when the numbers are rational. They are in the folder `examples/C21` of the source of the book, with tests that check the numbers.
6. Lean. Lean is a computer program that checks every step of a proof, and Mathlib is its library. Each chapter has one exercise in Lean. You can skip these exercises. F1 teaches how to read Lean, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary with a table of the symbols.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, and many of them come from papers. Every exercise has a solution or a hint at the end of its chapter.

A theorem that the book gives without a proof has the word "stated" with it, and its source. The text says at this place that it is not proved here, and no theorem with a full proof rests on it. When the text says that a question is open, it gives the date of this statement. It treats a claim in a preprint in the same way, with its date. A claim about an algorithm names its model: what the input is, what one step costs, and what counts as an answer.

## How to read

Proofs are the main content of this book. Read each proof with a pencil. Before you read a proof, look for the idea yourself for a few minutes. After you read it, close the book and write the proof again in your own words.

Ask of each solution of a game which information the players have and what they believe about each other. Ask of each existence theorem which hypothesis it needs: finite sets of strategies, compact and convex sets, continuous payoffs, or payoffs that are concave in the strategy of the player. When you find one, take it away and look for a game without a solution.

Payoffs are utilities, not money. The text adds the payoffs of different players only where a section says why.

Compute before you read a general theorem. These examples come back in many chapters.

- The prisoner's dilemma, with the payoffs $(3, 3)$, $(0, 5)$, $(5, 0)$ and $(1, 1)$.
- Matching pennies, the game of the coins at the start of this page.
- The battle of the sexes, with two pure equilibria and one mixed equilibrium.
- The game of chicken, with the payoffs $(6, 6)$, $(2, 7)$, $(7, 2)$ and $(0, 0)$.
- Rock, paper and scissors.
- Cournot competition between firms that choose quantities, with a linear demand.
- The hawk-dove game, with the value $V = 2$ of the prize and the cost $C = 4$ of a fight.
- A sealed-bid auction with two bidders whose values are uniform on $[0, 1]$.
- The three creditors of the Talmud, with the claims 100, 200 and 300.
- Three voters whose majorities form a cycle, as in Condorcet's paradox.
- The two traders at the start of this page, in the box of Edgeworth.

Before you read a general theorem, check it on one of them. Run the program of the chapter after you have done a small case by hand.

## Notation

The players are $N = \{1, \dots, n\}$, and $i$ and $j$ are players. Player $i$ has a finite set $S_i$ of pure strategies, $s_i$ is one of them, and $S = S_1 \times \dots \times S_n$ is the set of profiles. We write $s_{-i}$ and $S_{-i}$ for the strategies of the other players. The payoff of player $i$ is $u_i$. $\Delta(X)$ is the set of probability vectors on a finite set $X$, and $\Delta_m$ is the simplex of $\mathbb{R}^m$, as in C4. A mixed strategy is $\sigma_i \in \Delta(S_i)$, and $\mathrm{BR}_i$ is the best-response correspondence of player $i$. A correspondence from $X$ to $Y$ is written $F \colon X \rightrightarrows Y$. $\mathbf 1$ is a vector of ones.

In a game of two players, $A$ and $B$ are the $m \times n$ payoff matrices of the row player and of the column player. The row player has the mixed strategies $x \in \Delta_m$ and the column player $y \in \Delta_n$, with the payoffs $x^{\mathsf T} A y$ and $x^{\mathsf T} B y$. C4 uses other letters for a matrix game: $P$ for the matrix, $y$ for the row player and $x$ for the column player. Section 2.2 says this once, and each place that uses a theorem of C4 says which letters it uses. The value of a zero-sum game is $v$, or $v(A)$ for the matrix game $A$.

Some letters change their meaning between chapters, and each chapter says which meaning it uses. $n$ is also a dimension in Chapters 4 and 12. $v$ is a minmax payoff in Chapter 7 and a coalitional game in Chapter 9. $A$ is the set of alternatives in Chapter 10. $L$ is the number of goods in Chapter 12. $P$ is a polytope in Chapter 4, and the class of problems P is in roman type. $\delta$ is always a discount factor in $(0, 1)$.

The word "equilibrium" without another word means a Nash equilibrium. A point where a differential equation stands still is a "rest point". Games are finite unless a section says otherwise. A mixed profile is a product of mixed strategies. A probability on $S$ is a correlated strategy. Section 1.3 uses a probability on $S_{-i}$ as a belief of player $i$ about the others. Every player maximizes her payoff, and in a zero-sum game the row player maximizes $x^{\mathsf T} A y$. Only Chapter 8 has losses, which the learner minimizes, and the text says so at each theorem.

## The three parts

Part I, Chapters 1 to 4, is about strategic games and their equilibria. Chapter 1 defines games in strategic form, dominance and Nash equilibrium, and solves the small games. Chapter 2 is about zero-sum games: the minimax theorem by separation, Sion's theorem, games on the square, and stochastic games. Chapter 3 proves Sperner's lemma and the theorems of Brouwer, Nash and Kakutani. Chapter 4 computes equilibria of bimatrix games with the algorithm of Lemke and Howson, and explains the class PPAD.

Part II, Chapters 5 to 8, adds time and information. Chapter 5 is about game trees, backward induction, information sets and bargaining. Chapter 6 gives the players private types, with knowledge, agreement and auctions. Chapter 7 repeats a game and proves the folk theorems. Chapter 8 is about correlated equilibria, and about algorithms that learn to play with small regret.

Part III, Chapters 9 to 12, is about groups, votes and markets. Chapter 9 treats coalitions: the core, the Shapley value, the nucleolus, bargaining, matching and the division of a cake. Chapter 10 proves the theorems of Arrow and of Gibbard and Satterthwaite on voting. Chapter 11 studies populations with the replicator equation. Chapter 12 builds an exchange economy from preferences and proves the milestone.

## Reading paths

You can read the book in order. The paths below are shorter. Each of them holds every section that its sections use, with four exceptions that the next paragraph names. The first section of a chapter is a small case, and no other section uses it. The paths leave it out, but read it when you come to a new chapter.

| Path | Sections |
| --- | --- |
| The shortest path to the milestone | 3.2, 3.3, 3.5, 3.6 and 12.2 to 12.5 |
| The existence of Nash equilibria | 1.2 to 1.4 and 3.2 to 3.4 |
| Zero-sum games and learning | 1.2 to 1.4, 2.2 to 2.8, 8.2, 8.4 and 8.5 |
| Algorithmic game theory | 1.2 to 1.6, 2.2, 2.3, 3.2, 3.3, 3.8, 4.2 to 4.9 and 8.2 to 8.6 |
| Economics | 1.2 to 1.9, 2.2, 2.3, 3.2 to 3.7, 5.2 to 5.9, 6.2 to 6.9, 7.2 to 7.9 and 12.2 to 12.9 |
| Social choice and fair division | 1.2 to 1.4, 3.2, 9.2 to 9.8 and 10.2 to 10.9 |
| Biology | 1.2 to 1.9 and 11.2 to 11.9 |
| A course of one semester | 1.2 to 1.9, 2.2 to 2.5, 2.8, 3.2 to 3.7, 3.9, 5.2 to 5.4, 5.6, 6.2 to 6.5, 9.2, 9.4, 9.6, 10.2 and 10.4 |

Four sections use an earlier section for one small thing, and a path can skip that earlier section. Section 3.5 takes from Section 1.3 only the name of the best-response correspondence, so the path to the milestone does not need Chapter 1. Section 6.2 uses Section 3.4 only for the existence of equilibria of Bayesian games. Section 7.8 uses Section 2.7 only for one proposition on the value of a matrix game, so the economics path can take this proposition as given. Section 9.4 uses Section 9.3 only for a remark on convex games, so the course of one semester can skip it. All paths except the first start with Sections 1.2 to 1.4, since the words of these sections come back everywhere.
