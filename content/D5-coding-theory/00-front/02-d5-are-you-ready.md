---
title: Are you ready?
---

This test checks the skills that this book uses from A1 Linear Algebra, A2 Advanced Linear Algebra, A4 Rings, A5 Galois Theory, D1 Discrete Mathematics and D2 Combinatorics. It has 15 questions. Do them with a pencil and no computer. Most people need about 45 minutes. The answers are at the back of the book, in @sec:d5-answers, and each answer names the section that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Question 12 is needed for Chapter 1, and questions 1 to 4 and 14 for Chapter 2. Questions 8 to 11 and 15 are needed for Chapter 5, and questions 5 to 7 for Chapter 6. Euclid's algorithm of question 6 comes back in Chapter 8. Question 13 is needed for Chapters 11 and 12.

In a word such as 1101001, each digit is an entry of a vector over $\mathbb{F}_2$, and all sums are modulo 2.

## Linear algebra over the field with two elements

1. Find the rank over $\mathbb{F}_2$ of the $3 \times 7$ matrix with the rows 1101001, 0110101 and 1011100.
2. Find the dimension of the null space of the matrix of question 1. How many vectors does the null space have?
3. Find the dot product of 1101001 and 0111011 in $\mathbb{F}_2^7$.
4. A subspace $U$ of $\mathbb{F}_2^7$ has dimension 3. How many linear functionals on $\mathbb{F}_2^7$ are zero on all of $U$?

## Polynomials over the field with two elements

5. Divide $x^7 - 1$ by $x^3 + x + 1$ over $\mathbb{F}_2$. Give the quotient and the remainder.
6. Find the greatest common divisor of $a = x^4 + x^3 + x^2 + 1$ and $b = x^3 + 1$ over $\mathbb{F}_2$ by Euclid's algorithm. Write it as $sa + tb$ with polynomials $s$ and $t$.
7. Use the Chinese remainder theorem to write $\mathbb{F}_2[x]/(x^3 - 1)$ as a product of two fields. How many elements $e$ of this ring satisfy $e^2 = e$, and how many are units?
8. Show that $x^3 + x + 1$ is irreducible over $\mathbb{F}_2$. The polynomial $x^4 + x^2 + 1$ has no root in $\mathbb{F}_2$ either. Is it irreducible?

## Finite fields

9. What is the order of a generator $g$ of the multiplicative group $\mathbb{F}_{16}^\times$? How many generators does this group have, and what is the order of $g^6$?
10. Which subfields does $\mathbb{F}_{64}$ have?
11. Build $\mathbb{F}_9$ as $\mathbb{F}_3(i)$ with $i^2 = -1$. Find the image of $a + bi$, with $a, b \in \mathbb{F}_3$, under the Frobenius map $x \mapsto x^3$. Which elements does the map fix?

## Graphs and counting

12. The vertices of the cube graph $Q_3$ are the words of length 3 over $\{0, 1\}$, and two words are adjacent when they differ in one position. Find the distance from 000 to 110. How many shortest paths join them, and what is the largest distance between two vertices?
13. In a bipartite graph, each of the 12 left vertices has degree 3 and each right vertex has degree 4. How many edges does the graph have, and how many right vertices?
14. How many subspaces of dimension 2 does $\mathbb{F}_2^4$ have?
15. How many irreducible polynomials of degree 4 are there over $\mathbb{F}_2$? List them.
