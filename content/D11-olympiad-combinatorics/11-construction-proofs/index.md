---
title: Constructions and algorithms as proofs
---

Put $n$ rooks on an $n \times n$ board, one in each row and one in each column. Some square block of the board holds no rook. How large can we make the empty block in every case? Problem 2 of the olympiad of 2014 asks for the largest $k$ such that each such board has an empty $k \times k$ square. @fig:cons-opening shows the two halves of the answer, $k = \lfloor \sqrt{n - 1} \rfloor$. On the left, a count finds an empty $3 \times 3$ square on a board with 10 rooks. On the right, 9 rooks are placed so that every $3 \times 3$ square holds one.

::: figure fig:cons-opening {fig=d11-cons-opening}
Left: 10 rooks on a $10 \times 10$ board. The three shaded rows hold the rook of the first column. The other nine columns split into three blocks of three, and the other two rooks of these rows miss one block, so the dark $3 \times 3$ square is empty. Right: 9 rooks with the rook of row $3i + j$ in column $3j + i$. Every $3 \times 3$ square holds a rook, and the largest empty square, shaded, is $2 \times 2$.
:::

Many olympiad problems ask for the largest or the smallest value of something, or ask whether an object exists. A full answer then has two parts. The first part is a proof that no object does better than the answer. The second part is an object that reaches the answer. This chapter is about the second part. An object is built by a rule: by induction from a smaller object, by the best choice at each step, or by a procedure that we prove ends.

Section 1 shows how the bound and the example fit together, with kings on a chessboard and the rooks of 2014. Section 2 builds objects by induction: the Gray code, which lists all binary words so that neighbours differ in one place, and the de Bruijn sequences, which we get from an Eulerian circuit. Section 3 makes greedy choices, with Egyptian fractions and coins. Section 4 proves existence by algorithms: the six boxes of the olympiad of 2010 and the cards of the olympiad of 2000. Section 5 finds sharp examples for the Japanese triangle of 2023 and the stones of 2018.

## Goals

After this chapter you can:

- split an extremal problem into a bound and an example, and check that the two meet;
- build objects by induction, and list binary words as a Gray code or a de Bruijn sequence;
- use a greedy rule, prove that it works, or find a case where it fails;
- write a procedure that builds an object, and prove that it ends with the object that you want;
- find sharp examples for olympiad problems where the answer is a formula in $n$.

## Prerequisites

You need [[proof-by-induction|induction]] and [[strong-induction|strong induction]], the [[pigeonhole-principle|pigeonhole principle]], and the monovariants of Chapter 3, with the lexicographic order of @def:mono-lex. From D1 you need the [[hypercube-graph|hypercube]] $Q_d$ of @def:graph-hypercube, [[eulerian-circuit|Eulerian circuits]] with Euler's theorem (@thm:euler-trail) and Hierholzer's algorithm (@alg:hierholzer), and the [[greedy-coloring|greedy colouring]] of @alg:greedy-coloring. Section 2 uses graphs with arrows, and we give the definitions there.
