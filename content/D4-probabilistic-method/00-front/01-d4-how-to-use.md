---
title: How to use this book
---

Can you set up a tournament in which every two players are both beaten by some third player? Six players are too few, and a computer finds this by checking all 32 768 tournaments on 6 players. Seven players are enough: let player $i$ beat the players $i + 1$, $i + 2$ and $i + 4$ modulo 7. Schütte asked the same question with $k$ players in place of two, and Erdős answered it without building a single tournament. Decide each game by a fair coin. A given set of $k$ players has no common winner with probability $(1 - 2^{-k})^{n-k}$. If $\binom{n}{k}$ times this number is less than 1, then some tournament on $n$ players has the property. For $k = 2$ the argument needs 21 players, not 7, but it works for every $k$. This book makes such arguments into a method. @fig:d4-chapter-graph shows the twelve chapters of the book and how they depend on each other.

::: figure fig:d4-chapter-graph {fig=d4-front-chapter-graph width=0.95}
The twelve chapters of this book in four parts, with short titles. The boxes of each part share a color. An arrow from one chapter to another says that the second chapter uses the first. A chapter also uses every chapter from which a path of arrows reaches it. The dashed arrow says that Chapter 12 uses only Sections 8.1 and 8.2 of Chapter 8. Sections 12.6 and 12.7 use only Chapter 1.
:::

## Why read it

To show that an object with some property exists, choose an object at random and prove that it has the property with positive probability. This is the probabilistic method. Often it is the only known way to prove that the object exists. Erdős used it in 1947 to show that the Ramsey number $R(k, k)$ grows exponentially, and no explicit construction has reached his bound since. The method also gives exact answers about random objects. Take a random graph on $n$ vertices in which each pair is an edge with probability $p = (\ln n + c)/n$. As $n$ grows, the probability that the graph is connected tends to $e^{-e^{-c}}$. This is 0.993 for $c = 5$ and less than $10^{-60}$ for $c = -5$. Many random arguments are also algorithms, and some of them become deterministic algorithms. The book ends with the theorem of Park and Pham (2022), which proved the conjecture of Kahn and Kalai. For every increasing property, the threshold is at most a logarithmic factor above the expectation threshold, the lower bound that a first moment gives.

When you finish the book, you can:

- prove that an object exists by computing a mean, and improve the bound by deleting the bad parts of a random object;
- bound the probability that a count is zero by its second moment, and find the threshold of a small subgraph in $G(n, p)$;
- use the Lovász local lemma for rare events with few dependencies, and find the object by the algorithm of Moser and Tardos;
- embed a sparse bipartite graph in a dense graph by dependent random choice;
- prove that a function of many independent choices is concentrated, by martingales or by Talagrand's inequality;
- prove that increasing events are positively correlated, and bound the probability that no event of a family occurs by Janson's inequality;
- compute the clique number and the chromatic number of $G(n, 1/2)$ to first order;
- color a family of sets with low discrepancy, and turn a random construction into a deterministic algorithm;
- read the full proof of the theorem of Park and Pham, and use it to find thresholds up to a logarithm.

## Who this book is for

The book is for students in the third year of university who have finished D3 Graph Theory and P3 Probability Theory. It is also for adults who learn on their own. You may study with friends or a class, run the programs together and compare the results. D7 Extremal Combinatorics, D9 Boolean Functions, D14 Computational Complexity and D15 Randomized Algorithms start from this book.

From D1 you need Chapters 14 and 15. They give Ramsey's theorem and Erdős's lower bound for $R(k, k)$, finite probability spaces, linearity of expectation, and the bounds of Markov and Chebyshev for finite spaces. D1, Section 15.7 took the first steps of the probabilistic method: the first moment principle, a cut with half of the edges, and a graph with no large clique and no large independent set. Chapter 1 of this book starts where that section stops. The asymptotic notation comes from D1, Chapter 16.

From D3 you need Chapters 5, 7, 8 and 9: colorings, list colorings, the theorems of Turán, Caro and Wei, and Kővári, Sós and Turán, and tournaments with their kings and score sequences. D3, Section 5.4 proved Erdős's theorem on graphs with large girth and large chromatic number by a random graph. Chapter 2 of this book takes that proof up again as the deletion method. If you followed the extremal path of D3, through D3, Section 1.7 and Chapters 5, 8 and 10, this book is its next step.

From P1 you need the union bound, the inequalities of Markov, Chebyshev, Jensen and Cauchy-Schwarz, and the Poisson limit of the binomial law. You also need the bounds of Chernoff and Hoeffding of P1, Section 10.3, and the coupling of P1, Chapter 12. From P3 you need pairwise independence and the lemmas of Borel and Cantelli of P3, Chapter 3, and the bounds on rare events of P3, Chapter 8. You also need the martingales of P3, Chapter 10, with the inequality of Azuma and Hoeffding of P3, Section 10.8. That section also proved that the chromatic number of a random graph stays close to its mean, and Chapter 7 of this book starts from there.

D11 Olympiad Combinatorics counted in two ways in its Chapter 6, and Chapter 1 of this book continues these counts with a random choice. You do not need D11 to read this book. Chapter 10 uses the eigenvalues of A1 for its lower bound. The closure of this book also holds A1, F1, F3, G1, N1 to N3, N6 and the school volumes. Take the test @sec:d4-are-you-ready first. It takes about 45 minutes. Each answer names the section of D1, D3, P1 or P3 that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and an opening question about a small finite object, such as a tournament on 7 players or a family of 7 sets of size 3. The Go program of the chapter answers the small case exactly. The random argument then answers the large case, and the text compares the two answers.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each section gives definitions, theorems with full proofs, and examples. A long proof starts with its plan in numbered steps, and the proof follows the plan.
5. Programs. Each chapter has a package in the language Go, in the folder `examples/D4` of the source of the book, with tests that check it. Each chapter also has ten figures, each drawn by a program.
6. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
7. Notes: the history of the ideas, where they go in later mathematics, and other books.
8. A summary.
9. Eighteen exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from classic papers. One exercise asks you to compute with the program of the chapter, and one asks you to write a proof in Lean. Every exercise has a solution or a hint.

A few theorems are stated without proof, because their proofs need more than this book can hold. Spencer's constant 6 in Chapter 10, the limit $2\sqrt{n}$ for the longest increasing subsequence in Chapter 7, and the inequality of van den Berg and Kesten in Chapter 8 are among them. The text marks each of them, says where to find its proof, and checks it on examples.

Boxes with the name "In Lean" stand after many statements of this book. Such a box gives the name of the statement in Lean and the statement as Lean reads it, and you can skip it. Lean is a computer program that checks every step of a proof, and F1 teaches how to read it, from Section 1.6 on. The library of the series has a module for each chapter of this book. The Lean library Mathlib defines the random graph $G(V, p)$. It has the inequalities of Harris and Kleitman, the four functions theorem, the inequalities of FKG and Holley, and the inequalities of Hoeffding and Azuma. It has no tournaments, no property B, no local lemma, no inequality of Janson or Talagrand, no thresholds and no discrepancy, so the definitions for these topics are in the library of the series.

## How to read

Proofs are the main content of this book. Read each proof with a pencil. Before you read a proof, try to find the random object yourself for a few minutes. Then ask which bound decides the question: a mean, a variance, the local lemma, a martingale or a correlation inequality. After you read the proof, close the book and write it again in your own words.

The book keeps three rules.

- Each chapter opens with a question about a small finite object, and a program answers the small case exactly.
- Each bound is checked by a program. The program prints the bound and the quantity that it bounds. An example is the probability that $G(n, p)$ has no triangle, against the bounds of Harris and Janson. A program that samples fixes its seed, and the text gives the seed and the number of samples.
- Each chapter has ten figures, each drawn by a program, and a Go package in `examples/D4` whose numbers you can compute again.

You can check some numbers of the book now. No tournament on 6 players has the property that every 2 players are beaten by a third, and the tournament on 7 players above has it. The smallest possible largest elements of sets of $k$ positive integers with distinct subset sums are 1, 2, 4, 7, 13 and 24, for $k = 1$ to 6. The giant component of $G(n, 2/n)$ holds a fraction $\beta$ of the vertices, where $1 - \beta = e^{-2\beta}$, so $\beta = 0.7968$ to four places.

Run the program of a chapter after you have done a small case by hand. Then compare the bound of the theorem with the exact answer of the program. The gap between them often shows where a better proof could start.

## Notation

The book uses the notation of D1 for graphs and of P1 and P3 for probability. $\mathbb{P}$ is a probability and $\mathbb{E}$ is an expectation. $\ln$ is the natural logarithm and $\log_2$ is the logarithm to base 2. Inside $O$ the base does not matter, and the book writes $\log$. The asymptotic signs $O$, $o$, $\Theta$ and $\sim$ are those of D1, Chapter 16.

$G(n, p)$ is the random graph on the vertices $1, \dots, n$ in which each pair is an edge with probability $p$, independently of the other pairs. $G(n, m)$ is a graph chosen uniformly from the graphs on these vertices with $m$ edges. An event holds with high probability, written whp, when its probability tends to 1 as $n$ tends to infinity. For a finite set $X$, $2^X$ is the family of its subsets, and $\mu_p$ is the product measure on $2^X$. Under $\mu_p$, a random subset holds each element with probability $p$, independently of the other elements.

$\omega(G)$, $\alpha(G)$ and $\chi(G)$ are the clique number, the independence number and the chromatic number of a graph $G$, and $\operatorname{ch}(G)$ is its choice number. $\Delta(G)$ is the maximum degree. In Chapters 3 and 9 the events $A_i$ come from a random subset, and $\mu$ is the sum of their probabilities. There $\Delta$ is the sum of $\mathbb{P}(A_i \cap A_j)$ over the ordered pairs $i \ne j$ of dependent events. The context always tells which $\Delta$ it is. $\operatorname{disc}$ and $\operatorname{herdisc}$ are the discrepancy and the hereditary discrepancy of a family of sets. For an increasing family $\mathcal{F}$, $p_c(\mathcal{F})$ is its critical probability and $q(\mathcal{F})$ is its expectation threshold. $\ell(\mathcal{F})$ is the size of a largest minimal element of $\mathcal{F}$.

A reference such as "P3, Proposition 10.21" points to a result of P3. Here it is the inequality of Azuma and Hoeffding.

## The four parts

Part I, Chapters 1 to 3, is the method of expectations. Chapter 1 proves that an object exists from a mean: tournaments, property B of hypergraphs, list colorings and sum-free sets. Chapter 2 deletes the bad parts of a random object, for Ramsey numbers, independent sets, dominating sets, the crossing lemma and codes. Chapter 3 uses the variance to show that a count is positive, with the threshold of $K_4$ and the two values of the clique number of $G(n, 1/2)$. Part II, Chapters 4 to 6, is about random graphs and rare dependencies. Chapter 4 builds $G(n, p)$ and proves its first thresholds: small subgraphs, connectivity and the giant component. Chapter 5 proves the Lovász local lemma and the algorithm of Moser and Tardos. Chapter 6 uses dependent random choice for Turán and Ramsey numbers of bipartite graphs.

Part III, Chapters 7 to 9, treats concentration and correlation. Chapter 7 uses exposure martingales and Talagrand's inequality to show that a function of many independent choices is close to its mean. Chapter 8 proves the inequalities of Harris and FKG and the four functions theorem. Chapter 9 proves Janson's inequality and finds the chromatic number of $G(n, 1/2)$. Part IV, Chapters 10 to 12, gives discrepancy, algorithms and thresholds. Chapter 10 proves Spencer's theorem that $n$ sets on $n$ points have discrepancy $O(\sqrt{n})$. Chapter 11 removes the random bits from proofs by conditional expectations and small sample spaces. Chapter 12 proves the theorem of Park and Pham, with its uses for Hamilton cycles, perfect matchings of hypergraphs and spanning trees of bounded degree, and ends with sunflowers.

## Reading paths

You can read the book in order. The paths below are shorter, and each one leads to a group of later books. The program of @fig:d4-chapter-graph checks that each path holds every chapter that its chapters use.

- The core, for every reader: Chapters 1 to 4.
- The path to the milestone: Chapters 1, 3 and 4, Sections 8.1 and 8.2, and Chapter 12.
- The path to random graphs (D18): Chapters 1 to 4, 7, 8 and 9.
- The path to extremal combinatorics (D7): Chapters 1, 2, 3, 4, 6, 7 and 12, and Sections 8.1 and 8.2.
- The path to algorithms (D14 and D15): Chapters 1, 5, 10 and 11.
- A course of one semester: Chapters 1 to 5, 7, 8 and 9.
