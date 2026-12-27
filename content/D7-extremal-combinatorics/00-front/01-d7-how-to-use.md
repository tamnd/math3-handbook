---
title: How to use this book
---

How many edges can a graph with 10 vertices have if it has no triangle? The answer is 25, and only one graph has so many: two groups of 5 vertices, with all edges between the groups and none inside them. Mantel proved this in 1907, and the proof takes a few lines.

Now ask for all graphs without a triangle, and not only for the largest one. On 7 labeled vertices there are $2^{21} = 2\,097\,152$ graphs, and $133\,501$ of them have no triangle. Of these, $103\,237$ are bipartite, which is about 77 in 100. For 100 vertices nobody can make such a list. The largest graph without a triangle has 2500 edges there, and each of its $2^{2500}$ subgraphs has no triangle either. Are there many more? Do most of them still look like the largest one?

This book proves the answer for large $n$. The number of triangle-free graphs on $n$ vertices is $2^{n^2/4 + o(n^2)}$. Almost all of them become bipartite after we delete few edges. The proof puts all these graphs into containers. The containers are few compared with the graphs, and each container has few triangles. The theorem that finds them holds for each forbidden graph in which two edges meet. It is the hypergraph container theorem, the milestone of this book. Balogh, Morris and Samotij found it, and so did Saxton and Thomason. @fig:d7-chapter-graph shows the twelve chapters of the book in four parts and how they depend on each other.

::: figure fig:d7-chapter-graph {fig=d7-front-chapter-graph width=0.95}
The twelve chapters of this book, with short titles, in frames for the four parts. The shaded Chapter 12 has the milestone. An arrow from one chapter to another says that the second chapter uses something of the first. A chapter can also need the chapters from which a path of arrows reaches it, and such a use has no arrow of its own. Chapters 3 and 9 need only earlier books. Some sections name an earlier result only to compare with it, and this gives no arrow. A chapter often needs only a few sections of an earlier one, and the reading paths below take this into account.
:::

## Why read it

An extremal problem asks how large an object can be if it avoids a pattern. The object can be a graph without a triangle, a family of sets in which every two sets meet, or a set of numbers without three terms in arithmetic progression. A good answer has four parts: a bound, an example that meets it, the uniqueness of the example, and the structure of all objects that come near the bound.

The problems are easy to state. The methods to solve them come from many fields. A bound can come from the dimension of a vector space, from the degree of a polynomial, from the entropy of a random set, or from a semidefinite program that a computer solves. The regularity lemma says that each large graph looks like a random graph between a bounded number of groups of vertices. Computer scientists use it to test a huge graph with a few questions. Number theorists use it to find progressions.

When you finish the book, you can:

- prove stability for a Turán problem, and use it to find the exact extremal graph;
- find the largest number of edges without a given graph $H$ up to $o(n^2)$, and say what is known if $H$ is bipartite;
- state and prove Szemerédi's regularity lemma, and use it with a counting lemma and a removal lemma;
- bound a family of finite sets by chains, by shifting and by shadows;
- turn a rule for sets into a statement on vectors or on polynomials, and read a bound from it;
- write a problem on densities as a semidefinite program, and check the certificate that it gives;
- pass from a sequence of graphs to its limit, and back by sampling;
- prove a container lemma, count the graphs without $H$, and find the largest such subgraph of a random graph.

## Who this book is for

The book is for students in the first year of a graduate program who have finished D4 The Probabilistic Method. Adults who study at home can use it too, since every exercise has a solution or a hint. D8 Additive Combinatorics, D10 Structural Graph Theory, D17 Ramsey Theory, D18 Random Graphs, D19 Designs and Decompositions, and D23 Incidence Geometry and the Polynomial Method start from it.

You need these parts of earlier books.

- From D4: the first moment and the set-pairs inequality in Chapter 1, and the crossing lemma in Section 2.5. You also need subgraphs of random graphs in Chapter 4, dependent random choice in Chapter 6, bounded differences in Chapter 7 and down-sets in Chapter 8. Chapter 7 of this book uses spread families and sunflowers from Chapter 12.
- From D3: Turán's theorem and its relatives in Chapter 8, the eigenvalues of a graph in Chapter 10, and the squares modulo a prime, the friendship theorem and the Paley graphs in Chapter 11.
- From D1: double counting in Chapter 1, and Ramsey's theorem in Chapter 14.
- From A1: dimension in Chapter 5, determinants in Chapter 7, and the spectral theorem in Chapter 12.
- From P1: expectation and its inequalities in Chapter 4, and the bounds of Chernoff and Hoeffding in Section 10.3. Chapter 11 of this book also uses the first lemma of Borel and Cantelli in Section 2.5 and the strong law of large numbers in Section 10.4.
- From N6 and P3, for Chapter 11 only: the integral in Chapters 4 to 8 of N6, conditional expectation in Chapter 9 of P3, and the convergence of martingales in Chapter 11 of P3.

You do not need the theory of finite fields, semidefinite programming or information theory. The book proves what it uses from them. Take the test @sec:d7-are-you-ready first. It takes about 60 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A question with numbers. Often it is a small case that you can check by hand, such as a graph with 10 vertices or a matrix with 7 rows, and the chapter explains the answer.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. A general statement is first seen in numbers. Then come the definitions, the theorems with full proofs, and more examples. A long proof starts with its plan in words. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Each chapter gives algorithms with programs in the language Go. Examples are the partition of the regularity lemma, a search for cap sets, the check of a flag algebra certificate and the choice of a fingerprint. The programs are in the folder `examples/D7` of the source of the book, with tests that check their numbers.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib has Turán's theorem, the regularity lemma, the triangle removal lemma, the theorem of Kruskal and Katona and the Combinatorial Nullstellensatz. It has no flag algebras, no graph limits and no container theorem, so many theorems of this book still wait for a formal proof. Each chapter has one exercise in Lean. F1 teaches how to read Lean, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, many of them from the original papers. Every exercise has a solution or a hint at the end of its chapter.

Some theorems are stated without proof, because their proofs need other tools or a book of their own. The lower bounds of Gowers for the regularity lemma and the curve of Razborov for triangles are two of them. The text marks each of them and says where to find its proof, and no proof of this book uses them.

Extremal combinatorics moves fast, and some answers are younger than this book. A result that exists only as a preprint is called a claim here. The text gives its date and a link, and it says that no referee has checked it. No theorem of this book is such a claim, and no proof uses one.

## How to read

Compute small cases first. Draw the graphs on 5 vertices, or write down the subsets of a set of four elements. Many proofs in this book started from such a list. Ask three questions of each bound.

First, which example meets it? If there is one, look at each step of the proof and see why it is an equality there. If there is none, find the step that loses something.

Second, what do the objects near the bound look like? If they all look like the best example, the problem is stable, and stability often gives the exact answer.

Third, how large must $n$ be? "For all large $n$" can mean $n \ge 10$. After the regularity lemma it can mean a tower of twos that no computer can write down. The text says which case it is.

A few objects come back in many chapters. Test each new theorem on them.

- The complete bipartite graph with two equal sides, and its relative with $r$ sides, the Turán graph.
- The pentagon and its blow-ups. A blow-up replaces each vertex by a group of vertices without edges inside.
- The random graph $G(n, p)$ and the Paley graph, which looks random and is not.
- The subsets of $\{1, \ldots, n\}$, seen as the vertices of a cube.
- The Fano plane: seven points and seven triples, with each pair of points in exactly one triple.

## Notation

$G$ is the graph that we study, with $n$ vertices and $m$ edges, and $H$ is the graph that is forbidden. $v(H)$ and $e(H)$ are the numbers of its vertices and edges. "$H$-free" means without a subgraph isomorphic to $H$, and this subgraph need not be induced. $\operatorname{ex}(n, H)$ is the largest number of edges of an $H$-free graph on $n$ vertices. $T_r(n)$ is the Turán graph with $r$ parts, and $t_r(n)$ is the number of its edges. $\pi(H)$ is the Turán density. These letters are those of D3.

A hypergraph is $\mathcal{H}$, and it is $k$-uniform if each edge has $k$ vertices. $[n]$ is the set $\{1, \ldots, n\}$, and $\binom{[n]}{k}$ is the family of its subsets of size $k$. A family $\mathcal{F}$ is a set of finite sets, so no set occurs two times in it.

$d(A, B)$ is the density of the edges between two sets of vertices, and $d(v)$ is the degree of a vertex. $\delta(G)$ is the smallest degree of $G$. A small number $\delta$ without an argument is a parameter that belongs to $\varepsilon$. $W$ is a graphon, and $t(H, W)$ is the density of $H$ in it.

$\log$ is the natural logarithm, and $\log_2$ has the base 2. $f = o(g)$ says that $f/g$ goes to 0 for $n \to \infty$. $f = O(g)$ says that $|f| \le C g$ for a constant $C$.

A reference such as "D3, Section 8.2" points to a section of D3.

## The four parts

Part I, Chapters 1 to 3, is about Turán problems for graphs. Chapter 1 studies the graphs near the bound of Turán's theorem. Chapter 2 finds the first term of $\operatorname{ex}(n, H)$ for every graph $H$ that is not bipartite. Chapter 3 is about bipartite graphs $H$, where the order of growth is often unknown.

Part II, Chapters 4 and 5, has Szemerédi's regularity lemma and its uses. Chapter 4 splits the vertices of a graph into groups with nearly random edges between them. Chapter 5 counts subgraphs in such a partition. It proves that a graph with few triangles can lose them all by the deletion of few edges, and it derives Roth's theorem.

Part III, Chapters 6 to 9, is about families of sets. Chapter 6 has the classical theorems of Sperner, of Erdős, Ko and Rado, and of Kruskal and Katona. Chapter 7 looks for sunflowers and studies families that are closed under unions. Chapters 8 and 9 bound a family by the dimension of a space of vectors or of polynomials.

Part IV, Chapters 10 to 12, works with all large graphs at the same time. Chapter 10 finds inequalities between densities, with the help of a computer. Chapter 11 builds a space in which a sequence of graphs has a limit. Chapter 12 proves the container theorem and uses it to count.

## Reading paths

You can read the book in order. The paths below are shorter. Each path holds every section that its sections use, and the program of @fig:d7-chapter-graph checks this section by section. A few sections name an earlier result only to compare with it, and a path can leave that result out.

- The shortest path to the milestone: Sections 1.1 to 1.5 and 2.1 to 2.4, and Chapter 12 without Section 12.8.
- The path to D8 Additive Combinatorics: Sections 1.1 to 1.5, 2.1 to 2.4 and 2.6, and Chapters 4 and 5. Then come Sections 9.1 to 9.7, 12.1 to 12.5 and 12.8.
- The path to D23 Incidence Geometry and the Polynomial Method: Section 6.1, and Chapters 3, 8 and 9.
- Dense graphs: Chapters 1, 2, 4, 5, 10 and 11. Section 10.7 also uses one exercise of Chapter 6, and this exercise needs Section 6.7.
- Set systems: Chapters 6 to 9.
- A course of one semester in two halves. The first half is Sections 1.1 to 1.5, 2.1 to 2.4, 3.1 to 3.4, 4.1 to 4.4 and 5.1 to 5.5. Then come Sections 6.1 to 6.7, 8.1 to 8.5, 9.1, 9.4, 9.5 and 12.1 to 12.6. It ends with the milestone and its first uses.
