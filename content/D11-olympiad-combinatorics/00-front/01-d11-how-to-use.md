---
title: How to use this book
---

Five numbers sit at the corners of a pentagon, and their sum is positive. While some number $y$ is negative, you may replace it by $-y$ and add $y$ to each of its two neighbours. Must this process stop? This is Problem 3 of the International Mathematical Olympiad of 1986. No formula from D1 answers it, and no theorem of D1 has it as a special case. It needs an idea: a quantity that each move makes smaller, and that cannot get smaller for ever. This book teaches the ideas that solve most problems of this kind, and it gives you several hundred problems on which to practise them. @fig:d11-chapter-graph shows the four parts of the book and how they depend on each other.

::: figure fig:d11-chapter-graph {fig=d11-front-chapter-graph width=0.95}
The twelve chapters of this book in four parts. An arrow from one part to another says that a chapter of the second part uses a chapter of the first. All parts start from Part I. Part III also uses the pigeonhole arguments and the double counts of Part II. Part IV needs only Part I.
:::

## Why read it

D1 taught the tools of discrete mathematics: counting, the pigeonhole principle, recurrences, graphs and colourings. In D1, a chapter teaches a tool and the exercises use that tool. In a competition, or in research, a problem does not say which tool it needs. You must find the tool, and often you must first find a question that the tool can answer. This book is about that step. Each chapter teaches one method, such as an invariant, an extremal object or a colouring of a board, and shows it at work on problems from olympiads around the world.

When you finish the book, you can:

- attack a new problem: try small cases, make a table, guess an answer and prove the guess;
- find an invariant that shows that a position cannot be reached, and a monovariant that shows that a process stops;
- choose an extremal object and argue from it, and run an infinite descent;
- choose the boxes of a pigeonhole argument and the two ways of a double count;
- prove an identity by a bijection or by an involution;
- colour a board so that a tiling or a sequence of moves becomes impossible;
- model a problem as a graph and use degrees, paths, matchings and Ramsey arguments;
- argue with convex hulls, rotating lines, lattice points and triangulations;
- prove that an answer is the best one, by a bound and an example that meets it;
- solve impartial games with the Sprague-Grundy theorem, and use pairing and strategy stealing.

## Who this book is for

The book is for two kinds of reader. The first is a student in the first year of university who has finished D1 Discrete Mathematics and wants to solve problems, not only to follow proofs. The second is a strong school student who prepares for a national olympiad or for the International Mathematical Olympiad. The second reader needs no university mathematics: F1 Proofs and D1 use only school algebra, and the section "Reading paths" below gives the chapters of F1 and D1 that this book uses.

The book is written for self-learners who also work with friends, in a club, a circle or a training camp. Problems are best learned in a group. One person finds a first idea, another finds the error in it, and a third finds the fix. Each chapter ends with problems to discuss, and the solutions are written so that you can explain them to another person.

You need F1 and the parts of D1 that the reading paths name. Take the test @sec:d11-are-you-ready first. It takes about 45 minutes. Each answer names the section of F1 or D1 that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of F1 and D1 that the chapter uses.
4. The sections. A section starts with a worked problem. Then it names the method, states it as a theorem where it can, and gives more problems in rising order. The solution of a worked problem first shows the search: what we tried, why it failed, and where the idea came from. Then it gives the proof, complete and written as you would write it in a competition.
5. Algorithms. Some sections give a program in the language Go, which computes small cases, checks a guess, or plays a game. The programs are in the folder `examples/D11` of the source of the book, with tests that check them.
6. Boxes with the name "In Lean". Some theorems of the book are also proved in Lean, a computer program that checks every step of a proof. You can skip these boxes. F1 teaches how to read them, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas and of the problems, and where the methods go in later mathematics.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a method. Two stars (★★) need a choice of method. Three stars (★★★) need an idea, and many are problems from national olympiads. Four stars (★★★★) are hard problems, most of them from the International Mathematical Olympiad or from the papers where a method began, and each names its source. Every exercise has a hint or a solution at the end of its chapter.

## How to work on a problem

Do not read a solution before you have worked on the problem. A good plan for a problem of two or three stars is this.

1. Work on it for at least 20 minutes. Try small cases, draw a figure, and write down what you find, also when it does not lead anywhere.
2. If you study with friends, compare what each of you tried before you read anything. Two failed attempts often contain a working one between them.
3. Read the hint, if there is one, and work for another 20 minutes.
4. Read the solution. Then close the book and write the solution in your own words.
5. Ask what the idea was, and where else it could work. The notes of each chapter help with this question.

A problem that you solve after an hour teaches you more than ten problems whose solutions you read.

## Problems and their sources

Most problems in this book come from competitions. A problem from a competition names the competition, the year and the number of the problem, as "IMO 1986, Problem 3", and the bibliography gives a place where the original statement is printed. We sometimes change the words of a statement, but never its mathematics. All solutions in this book are our own. A problem without a source is a problem of this book, or a standard exercise with no known first source.

## Notation

The book uses the notation of F1 and D1. The set $\{1, 2, \dots, n\}$ is $[n]$, and $\binom{n}{k}$ is a binomial coefficient. A graph has the vertex set $V$ and the edge set $E$, and $\deg(v)$ is the degree of the vertex $v$. A reference such as "D1, Section 4.2" points to a section of D1. Chapter 12 brings in the notation of games: the nim-sum $a \oplus b$, the least excluded number $\operatorname{mex}$, and the Grundy value $\mathcal{G}(x)$ of a position $x$.

## The four parts

Part I, Chapters 1 to 4, gives the ways to think: how to start on a problem, invariants, monovariants and the extremal principle. Part II, Chapters 5 to 7, gives the counting arguments: the pigeonhole principle at full strength, double counting with incidence matrices, and bijections. Part III, Chapters 8 to 10, applies these ideas to three kinds of structure: boards and their colourings, graphs, and finite sets of points in the plane. Part IV, Chapters 11 and 12, is about building and playing: constructions that show that a bound is sharp, and games, with the Sprague-Grundy theorem as the main result of the book.

## Reading paths

- A strong school student. Read F1 Chapters 1 to 3 (logic and proof), 7 (induction), 8 and 9 (the integers and congruences) and 10 (finite and countable sets, with the pigeonhole principle). Then read D1 Chapters 1 to 6 (counting, binomial coefficients, the pigeonhole principle, inclusion and exclusion, recurrences) and 9 to 15 (graphs, trees, matchings, colourings, Ramsey theory and finite probability). Then read this book in order. None of these chapters needs calculus or linear algebra.
- A student who has finished D1. Read this book in order. You can read Chapter 1 quickly, but do its exercises.
- A training camp of one week. Read Chapters 2, 3, 4, 8 and 12, one on each day, and use the exercises with two and three stars as the problem sets.
- After this book. T1 Elementary Number Theory gives the number theory of the olympiads, and G24 Olympiad Geometry gives the geometry. D2 Combinatorics and D3 Graph Theory continue Parts II and III at the level of the second year, and D4 Probabilistic Method continues the counting arguments of Chapter 6.
