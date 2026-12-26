---
title: Are you ready?
---

This test checks the skills that this book uses from C4 Optimization, D3 Graph Theory, D1 Discrete Mathematics, D12 Algorithms, A1 Linear Algebra and P1 Probability. It has 15 questions. Do them with a pencil and no computer. Most people need about 60 minutes. The answers are at the back of the book, in @sec:c7-answers, and each answer names the section that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 7, 12 and 13 are needed for Chapter 1, and Questions 1, 2, 3 and 4 for Chapter 2. Question 10 is needed for Chapter 3, Question 11 for Chapter 4, and Questions 6 and 8 for Chapter 5. Question 9 is needed for Chapter 8, Question 15 for Chapters 4 and 10, and Questions 5 and 14 for Chapter 11.

## Linear programs and convexity

1. Maximize $2x + 3y$ under the conditions $x + y \le 4$, $x + 3y \le 6$, $x \ge 0$ and $y \ge 0$. Write the dual program, and prove with one of its solutions that your answer is the best.
2. Find all extreme points of the set given by $x \ge 0$, $y \ge 0$, $x + 2y \ge 2$ and $2x + y \ge 2$. Is this set a polytope? Where is $x + y$ smallest?
3. Show that no pair of numbers satisfies $x + y \le 2$, $-x + 2y \le -1$ and $-y \le -1$ at the same time. Find multipliers for the three inequalities that prove it in one line, and name the lemma that says that such multipliers always exist.
4. Add the condition $x \le 5$ to the program of Question 1. Without a new computation, say what the best solution is and what value the variable of this condition has in the dual program. Which rule do you use?
5. For which $t$ is the matrix $\begin{pmatrix} 1 & t \\ t & 1 \end{pmatrix}$ positive semidefinite? Consider the semidefinite program that minimizes $t$ over these matrices. Its dual asks for numbers $y_1$ and $y_2$ with the largest sum such that $\begin{pmatrix} -y_1 & 1/2 \\ 1/2 & -y_2 \end{pmatrix}$ is positive semidefinite. Find a solution of the dual that proves your smallest $t$.

## Graphs

6. Take three triangles without common vertices and one more vertex $v$. Join $v$ to one vertex of each triangle. How many edges does a largest matching of this graph with ten vertices have? Which set of vertices proves it?
7. In a bipartite graph both sides have $n$ vertices, and each vertex has three edges. Prove that the graph has a perfect matching. How many vertices does a smallest vertex cover have?
8. A connected graph has exactly four vertices of odd degree. Can you walk through each edge exactly once in one walk? Show that two walks without a common edge are enough to use each edge once.

## Algorithms

9. A path has three edges $a$, $b$ and $c$ in this order, with the weights 2, 3 and 2. Which matching does the greedy algorithm find if it always takes the heaviest edge that still fits? Which one is best? Show with these edges that the matchings of a graph are in general not the independent sets of a matroid.
10. A digraph has the arcs $s \to a$ with cost 4, $s \to b$ with 2, $b \to a$ with $-1$, $a \to t$ with 3 and $b \to t$ with 6. Find the distances from $s$ to $a$ and to $t$. What happens to distances if there is a cycle with a negative sum, and which algorithm notices it?
11. A network has the arcs $s \to a$ with capacity 3, $s \to b$ with 2, $a \to b$ with 1, $a \to t$ with 1 and $b \to t$ with 3. Find a flow of largest value from $s$ to $t$, and a cut that proves it.
12. What does it mean that a problem is NP-complete? Give a certificate for the sentence "this graph has a vertex cover with at most $k$ vertices". Is there always a short certificate if the sentence is false?
13. Three things have the weights 2, 3 and 4 and the values 3, 4 and 6. Which of them do you put in a bag that holds the weight 6? The dynamic program for $n$ things and the limit $W$ takes about $nW$ steps. Why is this not polynomial in the length of the input?

## Matrices and chance

14. Show that the matrix $\begin{pmatrix} 2 & -1 & -1 \\ -1 & 2 & -1 \\ -1 & -1 & 2 \end{pmatrix}$ is positive semidefinite, and find its eigenvalues. Find three vectors in the plane whose inner products are the entries of the matrix.
15. Each vertex of a graph with $m$ edges goes to the left or to the right by the toss of a fair coin. How many edges have their ends on two different sides, on average? Why does this show that some division of the vertices splits at least $m/2$ edges?
