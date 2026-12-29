---
title: How to use this book
---

Take two copies of the complete graph $K_4$ and join them by one edge. The graph has 8 vertices and 13 edges, and the one edge between the copies is its weak link: if it breaks, the graph falls into two parts. A program does not see the picture. It sees a list of 13 pairs. How can it find the weak link?

Here is a rule that uses coins. Choose an edge at random and merge its two ends into one vertex. Keep the edges that now run between the same two vertices, and remove the edges that became loops. Do this again and again until two vertices are left, and return the edges between them. The rule never looks at the shape of the graph. Still, one run returns the weak link with probability $\frac{6571}{15015} \approx 0.4376$. Ten independent runs all miss it with probability about $0.0032$, and the program keeps the smallest answer of its runs. Chapter 1 proves that the rule works for every graph: on a graph with $n$ vertices, one run finds a smallest cut with probability at least $2/(n(n-1))$.

The idea of this book is in this example. A coin flip cannot be fooled by the input. An adversary who knows a fixed rule can choose a bad input for it, but not for a rule that is chosen at random after the input. So the analysis of a randomized algorithm asks two questions: what is the probability of an error, and how long is the running time on average. The answers come from a small stock of tools of earlier books: linearity of expectation, the inequalities of Markov and Chebyshev, the bounds of Chernoff and Hoeffding, the union bound, martingales and Markov chains.

The book uses these tools first to build fast algorithms. Then it uses them to count. The permanent of a square matrix $A = (a_{ij})$ is the sum of the products $a_{1\sigma(1)} a_{2\sigma(2)} \cdots a_{n\sigma(n)}$ over all permutations $\sigma$. It is the determinant without the signs. For a matrix of zeros and ones it counts the perfect matchings of a bipartite graph, and for the 3 by 3 matrix of ones it is $3! = 6$. Gaussian elimination computes a determinant with $O(n^3)$ operations, but it needs the signs. Valiant proved in 1979 that the computation of the exact permanent of a matrix of zeros and ones is #P-complete. So a polynomial algorithm for it would count the solutions of each problem in NP in polynomial time. The milestone of this book is the theorem of Jerrum, Sinclair and Vigoda of 2004. Take a matrix with nonnegative entries and a number $\varepsilon > 0$. Then a randomized algorithm finds the permanent within a factor $1 \pm \varepsilon$ with probability at least $\frac34$, and its time is polynomial in $n$ and $1/\varepsilon$.

The proof uses parts of Chapters 1, 2, 9, 10 and 11, and all of Chapter 12. It builds a Markov chain on the matchings of a graph, proves that the chain mixes fast, and turns samples of the chain into a count. @fig:d15-chapter-graph shows the twelve chapters and how they depend on each other.

::: figure fig:d15-chapter-graph {fig=d15-front-chapter-graph width=0.95}
The twelve chapters of this book, with short titles. The boxes of each part share a color, and the thick frame marks Chapter 12, which has the milestone. An arrow from one chapter to another says that the second chapter uses the first. A chapter can also use a chapter from which a path of arrows leads to it, and no arrow is drawn for such a use. A chapter often needs only a few sections of an earlier one, and the reading paths below take this into account.
:::

## Why read it

Coins make many algorithms simple and fast. A random pivot makes quicksort fast on every input, and a random hash function spreads any set of keys over a table. A random walk explores a graph in small memory. A random sketch of a long stream of data answers questions about the stream in a few words of memory. For counting, the coins do more: a random sample of a large set of objects tells how large the set is.

When you finish the book, you can:

- find a minimum cut by contraction, bound the number of minimum cuts, and turn a Monte Carlo algorithm into one with a smaller error;
- prove the multiplicative Chernoff bounds and use them for balls in bins, with one and with two choices;
- build a perfect hash table in linear expected time, analyse cuckoo hashing and choose the parameters of a Bloom filter;
- test the equality of strings, of matrix products and of polynomials with few random bits, and find a perfect matching in parallel with the isolation lemma;
- compute hitting, commute and cover times of walks from effective resistance, and sample a uniform spanning tree;
- estimate the second moment, the frequent items and the number of distinct items of a stream in small space;
- reduce the dimension of a set of points and find near neighbours with hashing;
- run the resampling algorithm and analyse it by entropy compression, and sample exactly by partial rejection;
- bound the mixing time of Glauber dynamics by path coupling, and sample exactly by coupling from the past;
- pass between approximate counting and almost uniform sampling for self-reducible problems;
- bound the spectral gap of a chain by canonical paths, and count the matchings of a graph approximately;
- follow the proof that the permanent of a nonnegative matrix has a fully polynomial randomized approximation scheme.

## Who this book is for

The book is for students in the first or second year of a graduate program who have finished D4 Probabilistic Method, D12 Algorithms and P4 Stochastic Processes. Students of computer science, of combinatorics and of probability can all use it. Adults who study at home can use it too, since every exercise has a solution. D20 Linear Extensions and Order Dimension and D26 Fine-Grained Complexity start from this book.

You need these parts of earlier books.

- From D12: the word RAM and the expected cost in Chapter 1, and randomized quicksort and selection in Sections 2.3 and 2.6. Sections 4.6 and 4.7 have hashing with chaining and open addressing, and Section 10.2 has the fingerprints of Rabin and Karp. Chapter 9 has the theorem of the maximum flow and the minimum cut.
- From D4: the first moment principle in Section 1.2, and the local lemma and the algorithm of Moser and Tardos in Chapter 5. Chapter 7 has the exposure martingale, and Chapter 11 has the method of conditional expectations and small sample spaces.
- From P4: the mixing time, coupling, strong stationary times, the spectral gap and conductance in Chapter 4, and harmonic functions of a chain in Section 3.2. Chapter 2 has invariant measures and the return times of a chain.
- From P1: expectation and the inequalities of Markov and Chebyshev in Chapter 4, and the bounds of Chernoff and Hoeffding in Section 10.3. Chapter 12 has Markov chains and their stationary laws, and Section 13.7 has the Metropolis rule. From P3: martingales, stopping times, optional stopping, the identities of Wald and the inequality of Azuma in Chapter 10.
- From D3: the matrix-tree theorem in Section 10.2 and the Tutte matrix in Section 10.4. From D1: matchings and the theorem of Hall in Chapter 12. From A1: determinants in Chapter 7.

You do not need complexity theory. Some sections name the classes of D14 Computational Complexity, but each word that the text uses is defined again here in one sentence, and no proof uses a class. If a proof uses one more fact from an earlier book, the text names its place. Take the test @sec:d15-are-you-ready first. It takes about 75 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A question with small numbers, such as a graph with 8 vertices or a stream of 20 letters. You can check the facts by hand or with a few lines of a program. The chapter explains the answer.
2. Goals: what you can do after the chapter.
3. The sections. Each algorithm is first run by hand on a small input. Then come the definitions, the theorems with full proofs, and more examples. A long proof starts with its plan in four lines.
4. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
5. Programs. They are written in the language Go, in the folder `examples/D15` of the source of the book, with tests that check the numbers of the text. Where an exact probability can be found, the program finds it with exact fractions. A number from a simulation is given with its seed, the number of runs and an interval.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib has simple graphs and probability laws on countable sets, but most theorems of this book about algorithms still wait for a formal proof. Each chapter has one exercise in Lean. F1 teaches how to read Lean, from Section 1.6 on.
7. Notes: the history of the ideas, where they go in later mathematics, and other books.
8. A summary.
9. Between 15 and 18 exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) mark a longer problem that goes in steps to a theorem beyond the text. Every exercise has a solution.

## Three kinds of statements

This field moves fast, and some of its theorems have long proofs. So the book sorts its statements into three kinds.

- Most theorems have a complete proof here, or in an earlier book that the text names.
- Some theorems are stated without a proof. The text marks them with the word "stated" and names the source, and it says at this place that the proof is not given here. No theorem with a full proof rests on a stated theorem.
- Some questions are open. The word "open" always has a date. A result that exists only as a preprint is called a claim. The text gives its date, and no proof uses it.

## How to read

Run each algorithm by hand before you read its proof. A small stock of inputs comes back in many chapters.

- The complete graph $K_4$, the cycle $C_6$, and two copies of $K_4$ joined by one edge.
- The path and the cycle on $n$ vertices, and the lollipop graph: a complete graph with a path attached to one of its vertices.
- The hypercube $\{0, 1\}^d$.
- The 3 by 3 matrix of ones, the complete bipartite graph $K_{3,3}$, and the cycle $C_8$ as a bipartite graph.
- A stream of 20 items over the letters a to e.

Three habits help. First, for each algorithm, say if it is a Las Vegas algorithm or a Monte Carlo algorithm before you read the proof. Each algorithm of the book says which kind it is. Second, ask where the proof uses independence. A common error is to use the same coins twice. Third, put numbers into each bound. A bound such as $2/(n(n-1))$ or $e^{-\mu \delta^2/3}$ says much more when you see it for $n = 100$ or $\mu = 50$.

## Notation

The model of computation is the word RAM of D12 with one more operation. In unit time the machine can flip a fair coin, or draw a uniform number from $\{1, \dots, k\}$ for a given $k$. Section 1.2 says this once, and each chapter repeats it in one sentence. "With high probability" means with probability at least $1 - 1/n$, where $n$ is the size of the input, unless the sentence says another bound. Each theorem says its bound in full.

A Las Vegas algorithm is always correct, and its running time is random. A Monte Carlo algorithm has a bounded running time, and it can be wrong. Chapter 1 defines both words with care.

The letters $\mathbb{P}$, $\mathbb{E}$ and $\operatorname{Var}$ are probability, expectation and variance, as in P1. In a graph, $n$ is the number of vertices and $m$ the number of edges. In Chapter 2, $m$ balls go into $n$ bins, and each statement there names its $m$ and $n$ again. An $(\varepsilon, \delta)$ estimate is within a factor $1 \pm \varepsilon$ of the true value with probability at least $1 - \delta$. The letter $\mu$ is the mean of a sum in a Chernoff bound, and $H_n = 1 + \frac12 + \dots + \frac1n$ is the harmonic number.

For a Markov chain, $P$ is the transition matrix and $\pi$ the stationary law, as in P4. The hitting time from $u$ to $v$ is $H(u, v)$, the commute time is $C(u, v)$, and the effective resistance is $R(u, v)$. The mixing time is $t_{\mathrm{mix}}(\varepsilon)$, the relaxation time is $t_{\mathrm{rel}}$, and $\gamma$ is the spectral gap of the lazy chain. The conductance is $\Phi$, which P4 writes $\Phi_*$, and $\mathcal{E}(f, f)$ is the Dirichlet form. A canonical path from $x$ to $y$ is $\gamma_{xy}$, and $\rho$ is the congestion. The permanent is $\operatorname{per}(A)$, and $\mathcal{M}$ is the set of perfect matchings.

The logarithm $\ln$ is the natural one, and $\log_2$ is the logarithm to base 2. The text writes $\log$ without a base only inside $O(\cdot)$, where the base does not matter. A reference such as "D12, Section 9.4" points to a section of D12.

## The four parts

Part I, Chapters 1 to 4, has the basic designs. Chapter 1 defines the two kinds of randomized algorithm and finds a minimum cut by contraction. Chapter 2 throws balls into bins, proves the Chernoff bounds that the rest of the book uses, and shows that two random choices are much better than one. Chapter 3 builds hash tables: universal, perfect and cuckoo hashing, and Bloom filters. Chapter 4 tests if two objects are equal with a short random fingerprint, and finds perfect matchings with polynomials.

Part II, Chapters 5 to 7, has walks and data. Chapter 5 computes the hitting and cover times of random walks from an electrical network, and samples a uniform spanning tree. Chapter 6 reads a long stream once and keeps a small sketch of it. Chapter 7 maps points into few dimensions and finds near neighbours.

Part III, Chapters 8 and 9, samples. Chapter 8 analyses the resampling algorithm of the local lemma by entropy compression, and samples exactly by partial rejection. Chapter 9 builds Markov chains for colourings and for models of physics, bounds their mixing times by path coupling, and samples exactly by coupling from the past.

Part IV, Chapters 10 to 12, counts. Chapter 10 shows that approximate counting and almost uniform sampling are the same problem for many families of objects. Chapter 11 bounds the mixing time of a chain by canonical paths and counts the matchings of a graph. Chapter 12 proves the milestone.

## Reading paths

You can read the book in order. The paths below are shorter. Each path holds every section that the proofs of its sections use, and the program of @fig:d15-chapter-graph checks this section by section. The paths leave out the first section of each chapter, which has the opening question. Read it too: it needs nothing, and it says why the chapter exists.

- The shortest path to the milestone: Sections 1.2, 1.3, 2.2, 2.3, 9.2 and 10.2 to 10.4. Then come Sections 11.2 to 11.4, 11.6 and 12.2 to 12.7.
- Hashing and data: Chapters 1 to 3, then Chapters 6 and 7.
- Walks and the local lemma: Sections 1.2 and 1.3, then Chapters 5 and 8.
- Sampling and counting: Sections 1.2, 1.3, 2.2 and 2.3, then Chapters 9 to 12.
- A course of one semester: Sections 1.2 to 1.5, 2.2 to 2.4, 2.6, 2.7, 3.2, 3.3, 3.6, 4.2 to 4.4 and 4.6. Then come Sections 5.2 to 5.5, 6.2 to 6.4, 7.2, 7.5, 9.2 to 9.4, 9.7 and 10.2 to 10.5.
