---
title: Are you ready?
---

This test checks the skills that this book uses from F5 Computability, D12 Algorithms, D4 Probabilistic Method, P1 Probability and A1 Linear Algebra. It has 15 questions. Do them with a pencil and no computer. Most people need about 60 minutes. The answers are at the back of the book, in @sec:d14-answers, and each answer names the section that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 1, 2, 3 and 6 are needed for Chapter 1, and Questions 7 to 10 for Chapter 2. Questions 4 and 5 are needed for Chapter 4. Questions 11, 13, 14 and 15 are needed for Chapter 5, and Question 12 for Chapter 7.

## Machines and computable sets

1. Describe a machine with two tapes that decides if a word of length $n$ is a palindrome, in a number of steps of the order $n$. A machine with one tape compares the first and the last symbol, erases them and goes on. About how many steps does it need on $0^n$? What does the general simulation of several tapes on one tape cost?
2. Let $K$ be the set of all $e$ such that the program with number $e$ halts on the input $e$. Prove that no program decides $K$. Is $K$ computably enumerable? Is its complement?
3. Give a many-one reduction from $K$ to the set $Z$ of all $e$ such that the program with number $e$ halts on the input 0. What does it say about $Z$? What would a reduction from $Z$ to $K$ say?
4. Write "the program with number $e$ halts on each input" with quantifiers in front of a decidable relation. In which class $\Sigma_n$ or $\Pi_n$ does this place the set of these $e$? Do the same for "the program with number $e$ halts on only finitely many inputs".
5. A program with the oracle $A$ halts on the input $x$. Show that there is a number $m$ with this property: the program gives the same answer with each oracle $B$ that agrees with $A$ on all numbers below $m$. How do you decide the complement of $A$ with the oracle $A$? Does the complement of $A$ always have a many-one reduction to $A$?

## Problems and reductions

6. To test if a number $t$ is prime, a program divides it by $2, 3, \ldots, \lfloor \sqrt{t} \rfloor$. Let $t$ be given in binary with $n$ bits. Is the number of divisions bounded by a polynomial in $n$? Why does the answer change if $t$ is given in unary?
7. What is a certificate for "this graph has a Hamiltonian cycle"? What does the verifier check, and in what time? Why does this give no certificate for "this graph has no Hamiltonian cycle"?
8. Take the formula $(x \vee y \vee z) \wedge (\neg x \vee \neg y \vee z)$ and draw the graph that the reduction from 3-SAT to independent set makes. How many vertices and edges does it have? How large must the independent set be? Give such a set, and give the assignment that it describes.
9. Let $B$ be a problem in NP with $\text{3-SAT} \le_p B$. What do you know about $B$? What follows if $B$ is in P? What do you know if you have only $B \le_p \text{3-SAT}$?
10. In the proof of the theorem of Cook and Levin a machine runs for $T$ steps, and a formula describes the run. What does one variable of the formula say? About how many variables are there? Why is it enough to compare three cells of one row with one cell of the next row?

## Chance

11. A formula has $m$ clauses, each with three literals on three different variables. Show that some assignment satisfies at least $\frac78 m$ clauses. How do you find one without coins? Give a formula with 8 clauses for which no assignment satisfies more than 7.
12. Let $a$ and $b$ be independent fair bits, and let $c = a \oplus b$ be their sum modulo 2. Show that any two of $a$, $b$, $c$ are independent and that the three are not. How many pairwise independent fair bits can you make in this way from 10 independent fair bits?
13. An algorithm gives the right answer with probability at least $\frac23$ in each run, and the runs are independent. You run it $k$ times, with $k$ odd, and take the majority. Use Hoeffding's inequality to show that the answer is wrong with probability at most $e^{-k/18}$. What is this for $k = 101$? For which $k$ is it at most $2^{-100}$?
14. A program needs $T$ steps in the mean. Show that it needs $3T$ steps or more with probability at most $\frac13$. A test succeeds with probability $p$, and you repeat it until it succeeds. How many tests do you need in the mean?

## Eigenvalues

15. Find the eigenvalues of the adjacency matrix $A$ of the complete graph $K_4$. Show that $\lvert \mathbf{f}^{\mathsf T} A \mathbf{f} \rvert \le \lVert \mathbf{f} \rVert^2$ for each vector $\mathbf{f}$ whose entries have the sum 0. How many closed walks of length 3 start at a given vertex?
