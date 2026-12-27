---
title: How to use this book
---

The puzzle of the Tower of Hanoi with 64 discs needs $2^{64} - 1 \approx 1.8 \cdot 10^{19}$ moves, more than $5 \cdot 10^{11}$ years at one move each second. In a room of 23 people, two of them share a birthday with a probability of about $0.507$. There are $1296$ trees on six numbered vertices, but only 6 when you forget the numbers. Merge sort puts a million numbers in order in less than half a second, and insertion sort needs almost seven minutes for the same list on the same machine. Each of these facts comes from this book. The book teaches you to count finite objects, to solve the recurrences that the counts give, and to prove the first theorems on graphs, trees, matchings and colorings. It also teaches you to compute probabilities in finite spaces and to measure the cost of an algorithm. The book ends with the analysis of simple algorithms in O-notation. It proves the master theorem in its simple form, and it proves that Dijkstra's algorithm finds the shortest paths in a graph. @fig:d1-chapter-graph shows the sixteen chapters and how they depend on each other.

::: figure fig:d1-chapter-graph {fig=d1-front-chapter-graph width=0.95}
The sixteen chapters of this book with short titles, colored by part. An arrow from one chapter to another says that the second chapter uses the first directly. Chapters 1, 2, 3 and 5 fill the upper left, and Chapter 4, which only Chapter 14 uses, sits at the bottom left. Chapters 9, 10, 12, 13 and 14 run along the second row from the bottom, with Chapter 11 above them, and the two chapters of Part IV rise at the right. Chapter 16 uses all four parts.
:::

## Why read it

Most of the objects that a computer works with are finite: lists, networks, schedules, codes, files of data. Questions about them are questions of discrete mathematics. How many cases must a program check? How many steps does an algorithm take on an input of size $n$? Can a set of exams fit into five time slots? How many links of a network can fail before it falls apart? This book gives you the tools to answer such questions with a proof.

The methods are few, and they come back in every later book of the discrete shelf. A count by a bijection, a count in two ways, the pigeonhole principle and inclusion and exclusion solve most of the counting problems of Part I. A recurrence and its generating function turn a count into a formula. A graph turns a question about a network into a question about vertices and edges. The probability of a finite space and the expectation of a random variable give short proofs that an object exists. The book prepares you for D2 Combinatorics, D3 Graph Theory, D11 Olympiad Combinatorics and P1 Probability, and through P1 for D12 Algorithms.

When you finish the book, you can:

- count arrangements, selections and partitions, and prove a count by a bijection or by a double count;
- prove identities for binomial coefficients by counting and by algebra, and count lattice paths with the reflection principle;
- use the pigeonhole principle in its general and its infinite forms, and prove the Erdős-Szekeres theorem on monotone subsequences;
- count with inclusion and exclusion: derangements, surjections and Euler's function $\varphi$;
- solve linear recurrences with constant coefficients, and prove Binet's formula for the Fibonacci numbers;
- compute with formal power series, solve a recurrence with a generating function, and count binary trees, Dyck paths and integer partitions with one;
- compute the Stirling numbers of both kinds and the Bell numbers from their recurrences;
- prove the first theorems on graphs: the handshake lemma, Euler's theorem on Eulerian circuits, the test for bipartite graphs by odd cycles, and the characterizations of trees;
- run breadth-first search, depth-first search and Kruskal's algorithm, and prove what they find;
- prove Cayley's formula $n^{n-2}$ for labelled trees with the Prüfer code;
- prove the theorems of Hall and Kőnig on matchings, find a largest matching with augmenting paths, and find a stable matching with the algorithm of Gale and Shapley;
- color graphs, use Euler's formula for plane graphs, and prove the five color theorem;
- prove the small Ramsey facts, such as $R(3, 3) = 6$, and Erdős's lower bound by counting;
- compute probabilities, expectations and variances in finite spaces, and use the linearity of expectation and Chebyshev's inequality;
- state and prove the running time of a simple algorithm in O-notation.

## Who this book is for

The book is for students in the first year of university, in mathematics or in computer science, who have finished F1 Proofs. It is also for programmers who want the proofs behind the methods that they use. It is also for adults who study at their own pace, with a friend or a study group. Strong school students who prepare for a mathematical olympiad can read it too. Outside the Link sections below, the book uses no linear algebra, and from calculus it uses only three inequalities for $e^x$ and $\ln x$, named below. Everything else comes from F1 and school algebra.

You need F1 for the language of proofs and for these chapters of it:

- F1, Chapter 4: sets, unions, intersections and complements, the Cartesian product and the power set. Chapter 1 counts them.
- F1, Chapter 5: functions, above all bijections and their inverses, sequences as functions on $[n]$, and the floor $\lfloor x \rfloor$.
- F1, Chapter 6: relations, equivalence relations and the partitions of a set. Chapters 1, 8, 9 and 10 use them.
- F1, Chapter 7: proofs by induction and by strong induction, recursive definitions, the Fibonacci numbers, the factorial, and the binomial coefficients with Pascal's rule and the binomial theorem. Almost every chapter uses them.
- F1, Chapter 8: division with remainder and the greatest common divisor, for Chapters 4 and 5.
- F1, Chapter 9: primes, congruences and Euler's function, for Sections 3.6 and 5.5.
- F1, Chapter 10: finite and infinite sets and the pigeonhole principle, for Chapters 4 and 9.

From school algebra you need polynomials, their roots and the quadratic formula for Chapter 6, and the division of polynomials for Chapter 7. Section 7.3 recalls partial fractions. Section 15.6 uses the inequality $1 - x \le e^{-x}$. Section 16.3 uses the natural logarithm and two inequalities for it, and the text says where.

Take the test @sec:d1-are-you-ready first. It takes about 40 minutes. Each answer names the section of F1 that teaches the skill, so a wrong answer tells you what to read before you start.

D2 Combinatorics, D3 Graph Theory, D11 Olympiad Combinatorics and P1 Probability start from this book. D2 uses Chapters 1 to 9, 11 and 16. D3 uses Chapters 9 to 13 and the probability of Chapter 15. D11 uses Chapters 1 to 15, and one section uses Chapter 16. P1 starts from the finite probability spaces of Chapter 15, and its chapter on Markov chains uses the walks of Chapters 9 and 10 and the recurrences of Chapter 6. D12 Algorithms continues from Chapter 16.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of F1 that the chapter uses.
4. The sections. Each section starts with a small case that you can count or draw by hand, and then gives definitions, theorems with full proofs, and more examples. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Many sections give an algorithm, with a program in the language Go. The programs are in the folder `examples/D1` of the source of the book, with tests that check them. They list permutations and subsets, compute binomial coefficients, Stirling numbers and the number of partitions, and test a list of degrees. They also run the searches of Chapter 10, build minimum spanning trees and Prüfer codes, find matchings and stable matchings, and color graphs. Others simulate birthdays and coupons, sort lists, and run Dijkstra's algorithm.
6. Boxes with the name "In Lean". Most theorems of the book are also proved in Lean, a computer program that checks every step of a proof. The box gives the name of the theorem in Lean and its statement as Lean reads it. You can skip these boxes. F1 teaches how to read them, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from research papers and classic books. Exercises marked (Compute) ask you to run a program of the chapter, change it, or write one. Exercises marked (Lean) ask you to state or prove a small fact in Lean. Every exercise has a solution or a hint at the end of its chapter. Many chapters end their exercises with "Talk about it": questions to discuss with a friend or a group.

Some sections have the mark of another book, as "Link: N1". These Link sections use calculus from N1 Calculus or matrices from A1 Linear Algebra, which this book does not need. There are four of them. The end of Section 5.3 shows that the proportion of derangements tends to $1/e$. Section 7.7 reads a formal power series as a function with a radius of convergence. The end of Section 9.7 counts walks with the powers of the adjacency matrix, and Section 11.7 counts spanning trees with a determinant. You can skip a Link section, and no section without the mark depends on it.

The book states a few theorems without a full proof, because their proofs are long: Tutte's theorem on perfect matchings, Brooks's theorem, Vizing's theorem, the matrix-tree theorem and Kuratowski's theorem. Each statement comes with examples and with the part of the proof that is short. D3 Graph Theory proves all five. The four color theorem is stated with its history, and Chapter 13 proves the five color theorem.

## How to study

Count the small cases by hand. Before you read the proof of a formula, list the objects for $n = 3$ or $n = 4$ and compare the list with the formula. The lists are short, and they often show why the proof works. Before you read a theorem about graphs, draw two or three graphs and test the statement on them. Most figures of the book are such lists and drawings.

Before you read a proof, try to find the idea yourself for a few minutes. After you read it, close the book and write the proof again in your own words. Many proofs in this book are bijections or counts in two ways, and they are easier to remember once you have explained them to someone else. If you study with others, take turns: one person explains a proof at the board, and the others ask why each step holds.

A computer helps to test a formula on many values of $n$ and to run an algorithm on a large input. The Go programs of the book compute the first terms of most sequences in it. Do the small cases by hand first, and then use a program to check your answer.

## Notation

The book uses the notation of F1. For an integer $n \ge 0$, $[n] = \{1, 2, \dots, n\}$, and $\lvert A \rvert$ is the size of a finite set $A$. The set of the $k$-subsets of $A$ is $\binom{A}{k}$, and the falling factorial is $n^{\underline{k}} = n (n - 1) \cdots (n - k + 1)$. The Stirling numbers of the second and the first kind are $S(n, k)$ and $c(n, k)$, and the book uses only the unsigned numbers $c(n, k)$. The Fibonacci numbers are $F_n$, the derangement numbers $D_n$, the Bell numbers $B_n$, and $p(n)$ is the number of partitions of the integer $n$. The coefficient of $x^n$ in a formal power series $A(x)$ is $[x^n] A(x)$.

A graph is $G = (V, E)$, and $uv$ is the edge with the ends $u$ and $v$. The degree of a vertex is $\deg(v)$, its set of neighbours is $N(v)$, and $\delta(G)$ and $\Delta(G)$ are the smallest and the largest degree. The chromatic number is $\chi(G)$ and the chromatic index is $\chi'(G)$. The complete graph, the path and the cycle are $K_n$, $P_n$ and $C_n$. In Chapters 7 and 11, $C_n$ is also the Catalan number; the text always says which one it means.

A probability is $\mathbb{P}(A)$, an expectation is $\mathbb{E}[X]$, and a variance is $\operatorname{Var}(X)$. Chapter 16 writes $f(n) = O(g(n))$, $\Omega(g(n))$ and $\Theta(g(n))$ for the growth of a cost. The logarithm to the base 2 is $\log_2$, and $\ln$ is the natural logarithm. Inside $O$ and $\Theta$ the book writes $\log n$ with no base, since two bases give the same growth up to a constant factor. A reference such as "F1, Section 7.6" points to a section of F1.

## The four parts

Part I, Chapters 1 to 5, is about counting. It starts from the sum rule and the product rule, counts arrangements and selections, and proves identities for binomial coefficients. Then it uses the pigeonhole principle to prove that an object exists, and inclusion and exclusion to count the objects that avoid a list of properties. Part II, Chapters 6 to 8, turns counts into formulas. It solves linear recurrences, then uses generating functions to solve recurrences and to count trees and partitions, and it ends with the Stirling and Bell numbers. Part III, Chapters 9 to 14, is about graphs. It defines graphs, walks and connected graphs, and studies trees, matchings, colorings and plane graphs. It ends with the first results of Ramsey theory. Part IV, Chapters 15 and 16, adds chance and cost. Chapter 15 builds probability on finite sets and uses it to prove that graphs with a given property exist. Chapter 16 measures the cost of algorithms, proves the master theorem in its simple form, and proves that Dijkstra's algorithm is correct.

## Reading paths

You can read the book in order. The paths below are shorter, and most of them lead to a later book.

- A first course of one semester: Chapters 1 to 6, 9, 10 and 12, Chapter 11 without Section 11.5, and Sections 13.1 to 13.3. Section 11.5 uses the Catalan numbers of Chapter 7.
- The counting path, toward D2 Combinatorics: Chapters 1 to 8, then Chapters 9 to 11 for trees and Cayley's formula, and Sections 16.1 to 16.3 for O-notation.
- The graph path, toward D3 Graph Theory: Chapters 1, 2 and 9 to 13, without Section 11.5. Then add Chapters 3, 4 and 14 for Ramsey theory, and Chapter 15 for the probabilistic method of its last section.
- The computer science path, toward D12 Algorithms: Chapters 1 to 3, 5 and 6, Sections 7.1 and 7.4, Chapters 9 to 12, Sections 15.1 to 15.6 and Chapter 16. Run the Go programs too.
- The probability path, toward P1 Probability: Chapters 1 to 3, 5 and 6, and Sections 15.1 to 15.6. Add Chapters 9 and 10 for the walks on graphs that P1 uses in its chapter on Markov chains.
- The olympiad path, toward D11 Olympiad Combinatorics: Chapters 1 to 15, with many exercises of three and four stars.
