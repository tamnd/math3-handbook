---
title: How to use this book
---

A product of polynomials, a group of matrices and a sliding puzzle can lead to the same number. Here is a small case. The Schur polynomial $s_{21}(x_1, x_2, x_3)$ is a sum of eight monomials, in which $x_1 x_2 x_3$ occurs twice. Its square is a sum of Schur polynomials, and $s_{321}$ occurs in it with the coefficient $2$. The group $\mathrm{GL}_3(\mathbb{C})$ acts on a space $W$ of dimension $8$, and its character is that polynomial. The tensor product $W \otimes W$ has dimension $64$ and splits into irreducible parts of the dimensions $27$, $10$, $10$, $8$, $8$ and $1$. The irreducible part of dimension $8$ occurs $2$ times. Now slide the cells of two tableaux of shape $(2, 1)$ together by the rule of a sliding puzzle. A fixed tableau of shape $(3, 2, 1)$ comes from exactly $2$ pairs of tableaux. The three numbers agree for all shapes, and the Littlewood-Richardson rule computes them by a count of fillings. This rule, with a complete proof, is the milestone of the book. @fig:d6-chapter-graph shows the twelve chapters and how they depend on each other.

::: figure fig:d6-chapter-graph {fig=d6-front-chapter-graph width=0.95}
The twelve chapters of this book, with short titles. The color of a box gives its part, as the key shows. An arrow from one chapter to another says that the second uses proofs of the first. Arrows that follow from others are left out, so Chapter 7 also uses Chapter 1. The arrow from Chapter 6 to Chapter 8 is there for Section 8.8 only. The arrows from Chapters 10 and 11 to Chapter 12 are there for Section 12.5 only. Chapters 8 to 11 also use Chapters 2 to 4, Section 11.6 uses Chapter 5, and Section 12.7 uses Chapter 8. Chapter 12 has the milestone and a heavy frame.
:::

## Why read it

A character of a symmetric group, a symmetric polynomial and a table of numbers in cells look like three subjects. Results of one of them often have their shortest proof in another. The number of standard tableaux of a shape is the degree of a character. The table of all characters of $S_n$ is the matrix that writes power sums in Schur functions. The length of the longest increasing subsequence of a permutation is the length of the first row of a tableau. The number of subgroups of a finite abelian group is the value of a polynomial at a prime, and that polynomial comes from the same calculus.

The objects are finite, and you can compute with them by hand. Most rules of the book are games with cells: remove a strip along the border, insert a number in a row, slide a cell into a hole. The work is to prove that a game computes what we claim. The book gives these proofs in full.

When you finish the book, you can:

- count standard tableaux by the hook length formula, and prove it by a bijection;
- change between the classical bases of symmetric functions, and use the Hall inner product to read a coefficient;
- work with a Schur function as a sum over tableaux, as a quotient of determinants and as a determinant in the $h_k$;
- count plane partitions in a box with their volume;
- turn a problem on descents into a quasisymmetric function;
- insert a word in a tableau, and read increasing subsequences from the shape;
- multiply tableaux by sliding cells;
- pass from characters of $S_n$ to symmetric functions and back;
- compute a character value of $S_n$ by removing border strips, and with an abacus;
- decompose tensor powers and polynomial representations of $\mathrm{GL}_m(\mathbb{C})$;
- count subgroups of a finite abelian $p$-group with Hall-Littlewood polynomials;
- compute a Littlewood-Richardson coefficient in three ways, and prove that the three ways agree.

## Who this book is for

The book is for graduate students who have finished D2 Combinatorics and A8 Representations of Finite Groups. It is also for adults who learn on their own, or with friends, with a pencil and a computer.

From D1 you need integer partitions and their conjugates (Chapter 8). From D2 you need sign-reversing involutions (Chapter 1), the lemma of Lindström, Gessel and Viennot (Chapter 2), descents and the major index (Chapter 3) and Gaussian binomials (Chapter 4). You also need the generating functions of partitions (Chapter 5) and the cycle index (Chapter 10). From A8 you need characters and their inner product (Chapter 3), and induction and Frobenius reciprocity (Chapter 5). You also need the characters of $S_n$ with Young tableaux and Specht modules (Chapters 8 and 9). Chapter 10 of this book also uses tensor powers and exterior and symmetric powers from A2, and semisimple modules with their isotypic parts from A6. Chapter 11 uses the structure of finite abelian groups from A3.

The four parts need different amounts of this. Chapters 1 to 4 use D2 and only the first facts on tableaux from A8. Chapters 5 to 7 use words, permutations and Chapters 1 to 4. Chapters 8 to 10 use the characters of A8 all the time. Chapters 11 and 12 use everything before them.

The book recalls the results of these volumes by their names and labels, and it does not prove them again. Take the test @sec:d6-are-you-ready first. It has fifteen questions and takes about an hour. Each answer names the section that teaches the skill.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a thing to count or to play: an election, a table with given sums, a tournament, a card game, a sliding puzzle.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each bijection is first carried out on one example, step by step. Then come definitions, theorems with full proofs, and more examples. Before each long proof the text gives its plan in a few lines.
5. Programs. The folder `examples/D6` of the source of the book has a package in the language Go for each chapter, with tests. The numbers in the examples come from these programs.
6. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
7. Notes: the history of the ideas, where they go in later mathematics, and other books.
8. A summary, with a table of the symbols of the chapter.
9. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea. Four stars (★★★★) are harder problems, most of them from papers. Every exercise has a solution at the end of its chapter.

Each chapter has one exercise in Lean, a computer program that checks every step of a proof. F1 teaches how to read Lean. The Lean library Mathlib has Young diagrams (`YoungDiagram`), semistandard tableaux (`SemistandardYoungTableau`), symmetric polynomials in finitely many variables (`MvPolynomial.IsSymmetric`) and the Vandermonde determinant (`Matrix.det_vandermonde`). On 2026-12-30 we found no Schur function, no row insertion and no Frobenius characteristic in it.

## Rules that hold in the whole book

- Diagrams are drawn in English notation. Rows go down the page, and the first row is on top. The cell $(i, j)$ is in row $i$ and column $j$.
- The entries of a semistandard tableau increase weakly along rows and strictly down columns.
- A tableau is read as a word in one of two ways. The row word reads the rows from the bottom to the top, each from left to right. The reverse reading word is the row word written backwards.
- A theorem on symmetric functions says if it holds over $\mathbb{Z}$ or over $\mathbb{Q}$, and if the number of variables matters.

A theorem that the book uses for orientation and does not prove is marked **stated**, with its source. The text says at this place that the proof is not given here. No result with a full proof in this book rests on it.

The word **open** has a date. "Open on 2026-12-30" means that no proof and no counterexample had been published by that day, as far as we know.

## How to read

Proofs are the main content of this book. Do each game by hand once before you read why it works. Take a small shape such as $(3, 2)$ or a short word such as $3\,1\,4\,2$. After you read a proof, close the book and write it again in your own words. If you study with others, let one person do a bijection and another person do its inverse, and compare.

Use the programs for larger shapes, and to test a guess before you try to prove it. Many statements of the book are false after a small change, for example with a strict sign in the place of a weak one. A program finds such an error in a second.

## Notation

Partitions are $\lambda$, $\mu$ and $\nu$, with parts $\lambda_1 \geq \lambda_2 \geq \cdots$ and missing parts $0$. The conjugate of $\lambda$ is $\lambda'$, its number of parts is $\ell(\lambda)$, its size is $|\lambda|$, and $m_i(\lambda)$ is the number of its parts equal to $i$. We write $n(\lambda) = \sum (i - 1) \lambda_i$, $z_\lambda = \prod_i i^{m_i} m_i!$ and $\varepsilon_\lambda = (-1)^{|\lambda| - \ell(\lambda)}$. The dominance order between partitions of one number is $\leq$, and containment of diagrams is $\subseteq$. The number of standard tableaux of shape $\lambda$ is $f^\lambda$, and $K_{\lambda\mu}$ is a Kostka number. The cell $c = (i, j)$ has the hook length $h(c)$ and the content $j - i$.

$\Lambda$ is the ring of symmetric functions over $\mathbb{Z}$, and $\Lambda_{\mathbb{Q}}$ is the ring over $\mathbb{Q}$. Its five classical bases are $m_\lambda$, $e_\lambda$, $h_\lambda$, $p_\lambda$ and $s_\lambda$, where the $p_\lambda$ are a basis over $\mathbb{Q}$ only. $\langle \cdot, \cdot \rangle$ is the Hall inner product, and $\omega$ is the involution of $\Lambda$ with $\omega(e_n) = h_n$. $\chi^\lambda$ is the irreducible character of $S_n$ for $\lambda$, and $S^\lambda$ is the Specht module. $\operatorname{ch}$ is the Frobenius characteristic. $W_\lambda$ is the irreducible polynomial representation of $\mathrm{GL}_m(\mathbb{C})$ for $\lambda$. $c^\nu_{\lambda\mu}$ is a Littlewood-Richardson coefficient. A reference such as "A8, Section 9.5" points to a section of A8. The first use of a letter in a chapter says its meaning again.

## The four parts

Part I, Symmetric functions, has Chapters 1 to 4. Chapter 1 is about partitions, tableaux and the hook length formula. Chapters 2 and 3 build the ring of symmetric functions, its bases and its inner product. Chapter 4 defines Schur functions by tableaux and proves that they are quotients of determinants.

Part II, Words and tableaux, has Chapters 5 to 7. It writes Schur functions by descents and proves the correspondence of Robinson, Schensted and Knuth with its symmetry. It ends with the sliding game of Schützenberger and the product of tableaux.

Part III, Characters, has Chapters 8 to 10. The Frobenius characteristic turns characters of all $S_n$ into symmetric functions. The Murnaghan-Nakayama rule computes their values. Schur-Weyl duality carries the results to $\mathrm{GL}_m(\mathbb{C})$.

Part IV, Products, has Chapters 11 and 12. Chapter 11 puts a parameter $t$ into the Schur functions and counts subgroups of finite abelian $p$-groups. Chapter 12 proves the Littlewood-Richardson rule and the agreement of its three meanings.

## Reading paths

You can read the book in order. The paths below are shorter.

- The shortest path to the milestone. Part I: Sections 1.2, 1.3, 2.2 to 2.6, 3.2 to 3.4 and 4.2 to 4.6. Part II: Sections 5.2, 5.3, 5.5, 6.2 to 6.5, 6.7 and 7.2 to 7.6. Part IV: Sections 12.2 to 12.4.
- A course of one semester. Part I: Sections 1.2 to 1.6, 2.2 to 2.7, 3.2 to 3.4, 3.6 and 4.2 to 4.8. Part II: Sections 5.2, 5.3, 5.5, 6.2 to 6.5, 6.7 and 7.2 to 7.6. Part III: Sections 8.2 to 8.6, 9.2 and 9.3. Part IV: Sections 12.2 to 12.4.
- Characters of $S_n$. Part I: Sections 1.2, 1.3, 2.2 to 2.8, 3.2 to 3.4, 3.6, 4.2 to 4.6 and 4.8. Part II: Sections 5.2, 5.3, 5.5 and 6.2 to 6.5. Part III: Sections 8.2 to 8.8 and 9.2 to 9.8.
- Representations of $\mathrm{GL}_m(\mathbb{C})$. Part I: Sections 1.2, 1.3, 2.2 to 2.8, 3.2 to 3.4, 3.6, 4.2 to 4.6 and 4.8. Part III: Sections 8.2 to 8.6 and 10.2 to 10.9.
- Words and tableaux. Part I: Sections 1.2 to 1.4, 2.2 to 2.7, 3.2 to 3.4 and 4.2 to 4.7. Part II: Sections 5.2, 5.3, 5.5, 6.2 to 6.8 and 7.2 to 7.7. Part IV: Sections 12.2 to 12.4 and 12.8.
- Counting. Part I: Sections 1.2, 1.3, 1.5 to 1.7, 2.2 to 2.7, 3.2, 3.3, 4.2 to 4.4, 4.8 and 4.9. Part II: Sections 5.2, 5.3, 5.5 and 5.6.
- Groups of prime power order. Part I: Sections 1.2, 1.3, 2.2 to 2.7, 3.2 to 3.4, 3.6, 4.2 to 4.6 and 4.8. Part II: Sections 5.2, 5.3, 5.5 and 5.6. Part III: Sections 8.2 to 8.4 and 8.6. Part IV: Sections 11.2 to 11.8.
