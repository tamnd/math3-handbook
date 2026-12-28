---
title: How to use this book
---

Take a deck of seven different cards. The first shuffle moves the top card to the bottom. The second shuffle is your choice, any of the $7! = 5040$ rearrangements. Now use the two shuffles again and again, in any order. How many orders of the deck can you reach?

The reachable orders form a group, so their number divides 5040. The number 5040 has 60 divisors, and 30 of them are multiples of 7. A short program goes through all 5040 choices of the second shuffle and finds only seven answers: 7, 14, 21, 42, 168, 2520 and 5040. Of the choices, 4704 lead to half of all the orders or to all of them. The number 168 comes from 294 choices, and the first four numbers together come from the other 42.

Why is 84 or 210 or 840 missing? The first shuffle moves all the cards in one cycle, and 7 is a prime. So the group cannot respect a division of the cards into smaller sets of equal size, except the division into single cards. A group with this property is called primitive, and there are few of them. Chapter 1 explains the numbers 7, 14, 21 and 42: they belong to the maps $x \mapsto ax + b$ modulo 7. Chapter 8 builds the group with 168 elements in two different ways, and Chapter 10 asks the same question for a deck of any size. The answer is the milestone of this book, the O'Nan-Scott theorem. It says that every finite primitive group is of one of five types. @fig:a15-chapter-graph shows the eleven chapters and how they depend on each other.

::: figure fig:a15-chapter-graph {fig=a15-front-chapter-graph width=0.95}
The eleven chapters of this book, with short titles. The boxes of each part share a color, and the thick frame marks Chapter 10, which has the milestone. An arrow from one chapter to another says that the second chapter uses the first. A chapter can also use a chapter from which a path of arrows leads to it, and no arrow is drawn for such a use. A chapter often needs only a few sections of an earlier one, and the reading paths below take this into account.
:::

## Why read it

A3 took finite groups apart into simple groups, and A8 studied a group through its characters. This book uses a third method. It looks at the subgroups whose order is a power of a prime, and at the subgroups that normalize them. These local subgroups are often much smaller than the group, and one can often describe them completely. The surprise is how much they say about the whole group.

One example is the theorem of Burnside in Chapter 4. Suppose that a Sylow subgroup $P \ne 1$ lies in the center of its own normalizer. Then $G$ has a normal subgroup that meets $P$ only in 1 and has the quotient $P$, so $G$ is not simple unless it has prime order. The proof writes down a homomorphism from $G$ to $P$, although nothing in the hypothesis mentions one. With such theorems a page of arithmetic shows that the only nonabelian simple group with fewer than 168 elements is $A_5$.

The finite simple groups are all known. Their classification took about a hundred authors and more than ten thousand pages. No single book can prove it, and this one does not try. It explains the statement, proves the parts that a first course can hold, and builds the largest families. It says each time when a result rests on the classification.

When you finish the book, you can:

- find the blocks of a permutation group, and decide if it is primitive, 2-transitive or the whole symmetric group;
- use commutators, the Frattini subgroup and forms over $\mathbb{F}_p$ to describe a $p$-group;
- split a group over a normal subgroup whose order is coprime to its index, and find Hall subgroups in a solvable group;
- compute a transfer, and prove with it that no group of a given order is simple;
- read from the normalizers of a few subgroups which elements of a Sylow subgroup are conjugate in the group;
- describe Frobenius groups, and prove that their kernels are nilpotent;
- compute the Fitting subgroup and the generalized Fitting subgroup, and use the fact that the second one contains its centralizer;
- prove that the groups $\mathrm{PSL}_n(q)$, $\mathrm{PSp}_{2m}(q)$ and $\mathrm{PSU}_n(q)$ are simple, with few exceptions, and compute the orders of the classical groups;
- find the type of a finite primitive group, and explain the proof of the O'Nan-Scott theorem;
- state the classification exactly, say how it was proved, and use it with care.

## Who this book is for

The book is for students in the first year of a graduate program who have finished A8 Representations of Finite Groups. Adults who study at home can use it too, since every exercise has a solution or a hint. A24 Asymptotic Group Theory and A26 Representations of Finite Groups of Lie Type start from this book.

You need these parts of earlier books.

- From A3: actions and orbits in Chapter 4, the Sylow theorems in Chapter 5, and permutations with the simplicity of $A_n$ in Chapter 6. You also need semidirect and wreath products in Chapter 7, finite abelian groups in Chapter 8, composition series in Chapter 9, and solvable and nilpotent groups in Chapter 10. Chapter 2 uses the groups of order $p^3$ from Chapter 12 of A3. Chapters 2, 3 and 4 use free groups and presentations from Chapter 11 of A3.
- From A8: Maschke's theorem in Section 2.2, characters and their orthogonality in Chapter 3, kernels in Section 4.3, induced characters and permutation characters in Chapter 5, and double cosets in Section 6.1. Section 7.5 has Burnside's theorem on the orders $p^a q^b$, and Section 7.6 has the theorem of Frobenius. Chapter 6 of this book uses the character tables of Sections 4.2 and 4.5 of A8, and Chapter 8 the double cosets of Section 6.6 of A8. Chapter 11 uses the count of square roots from Section 10.4 of A8 and recalls the blocks of Section 11.7 of A8.
- From A6: Schur's lemma and semisimple modules in Chapter 10.
- From A4: the characteristic and the Frobenius map in Chapter 3, and the finite fields of Section 6.4. Section 5.7 of this book uses a field that contains a root of a given polynomial, from Section 2.6 of A4.
- From A2: bilinear, quadratic and alternating forms in Chapter 10, and exterior powers in Chapter 12. Section 5.7 of this book uses common eigenvectors from Section 4.6 of A2.

You do not need Galois theory, group cohomology, algebraic groups or projective geometry. Some sections name them, and no proof uses them. Take the test @sec:a15-are-you-ready first. It takes about 60 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A question about one small group, such as the simple group of order 168 or the symmetries of a square. You can check the facts by hand or with a few lines of a program. The chapter explains the answer.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. A general notion is first seen on a group that you know. Then come the definitions, the theorems with full proofs, and more examples. A long proof starts with its plan in words.
5. A last section on computing. Its algorithms work with permutations or matrices. They are written in the language Go, in the folder `examples/A15` of the source of the book, with tests that check the numbers of the text.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib has primitive actions, the transfer with Burnside's theorem, the Frattini subgroup, and a proof that $\mathrm{PSL}_2$ is simple over each field with at least four elements. It has no Hall subgroups, no Fitting subgroup and no O'Nan-Scott theorem, so many theorems of this book still wait for a formal proof there. Each chapter has one exercise in Lean. F1 teaches how to read Lean, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Eighteen exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. The exercise with four stars (★★★★) is a small project with the program of the chapter. Every exercise has a solution or a hint.

## Three kinds of statements

In most books of mathematics every theorem has a proof in the book or in an earlier one. This subject does not allow it, and the book sorts its statements into three kinds.

- Most theorems have a complete proof here.
- Some theorems are stated without a proof. The text marks them with the word "stated" and names the source. The classification of the finite simple groups and the odd order theorem of Feit and Thompson are the most important ones.
- Some theorems assume a result that is only stated here. The assumption stands in the theorem, in words. An example is the sentence of the O'Nan-Scott theorem that begins with "Assume Schreier's conjecture".

No proof uses a stated theorem in silence. So the statement of a theorem already tells you if it rests on the classification. A result that exists only as a preprint is called a claim. The text gives its date, and no proof uses it.

## How to read

Test each theorem on small groups. A few of them come back in many chapters.

- $S_4$, with its normal subgroup $V_4$ and its three Sylow 2-subgroups.
- $A_5$ of order 60 and its double cover $\mathrm{SL}_2(5)$.
- The group $\mathrm{GL}_3(2)$ of order 168, which acts on the seven points and on the seven lines of the smallest projective plane.
- $S_6$, the only symmetric group with an automorphism that is not a conjugation.
- The affine group of all maps $x \mapsto ax + b$ over a finite field.
- The group of the two shuffles of twelve cards that opens Chapter 1. It has 95040 elements, and only Chapter 11 tells its name.

Three habits help. First, compute the order, and write it with its prime factors. The order often decides which theorem can apply. Second, draw the subgroups that a proof uses as a diagram, with the larger ones above. Many proofs of this book go step by step along the lines of such a diagram. Third, look for the place where a hypothesis is used. If the orders of two groups must be coprime, find an example where they are not and the theorem fails.

Many arguments take a counterexample of the smallest order. Then all smaller groups obey the theorem, and the proof looks for a normal subgroup to divide by. When you read such a proof, write the properties of the counterexample in a list. The proof ends when two lines of the list contradict each other.

## Notation

All groups in this book are finite, unless the text says something else. A group acts on the left, and $gx$ is the image of the point $x$ under $g$. The stabilizer of $x$ is $G_x$. The commutator is $[a, b] = aba^{-1}b^{-1}$, as in A3. $H \le G$ says that $H$ is a subgroup, and $N \trianglelefteq G$ says that $N$ is normal. The index of $H$ is $|G : H|$.

Many books on finite groups write actions on the right. There $x^g$ is the image of $x$, and also the conjugate $g^{-1}xg$, and the commutator is $a^{-1}b^{-1}ab$. To translate a formula of such a book, keep the elements and read each product backwards. Then $g^{-1}xg$ becomes $gxg^{-1}$, and the commutator $[a, b]$ of that book becomes our $[b, a]$.

The letters $p$ and $q$ are primes. In Chapters 8, 9 and 11, $q$ is a power of the prime $p$. A set of primes is $\pi$, and $\pi'$ is the set of all other primes. $O_p(G)$ is the largest normal $p$-subgroup, and $O_{p'}(G)$ is the largest normal subgroup whose order is prime to $p$. $\Phi(G)$ is the Frattini subgroup, $F(G)$ the Fitting subgroup, $E(G)$ the layer, and $F^*(G) = E(G)F(G)$ the generalized Fitting subgroup. $\operatorname{Soc}(G)$ is the socle. In Chapter 10, $T$ is a nonabelian simple group, and $T^k$ is a product of $k$ copies of it.

$D_n$ is the dihedral group with $2n$ elements, as in A3. For $Q_{2^n}$ and $SD_{2^n}$ the index is the order. The field with $q$ elements is $\mathbb{F}_q$, and $\mathrm{GL}_n(q)$ stands for $\mathrm{GL}_n(\mathbb{F}_q)$. The entries of the unitary group $\mathrm{GU}_n(q)$ lie in $\mathbb{F}_{q^2}$. A reference such as "A3, Section 5.3" points to a section of A3.

## The five parts

Part I, Chapters 1 and 2, has the two languages of the book. Chapter 1 studies permutation groups through their blocks, and proves the theorems of Jordan. One of them says that a primitive group with a 3-cycle contains the whole alternating group. Chapter 2 treats groups of prime power order, which are far too many for a list. It describes those with a large cyclic subgroup and the extraspecial groups.

Part II, Chapters 3 to 5, has the local methods. Chapter 3 splits a group over a normal subgroup whose order is coprime to its index, and extends the Sylow theorems to sets of primes in solvable groups. Chapter 4 builds the transfer and proves Burnside's theorem. Chapter 5 asks when two elements of a Sylow subgroup are conjugate in the group. Alperin's theorem answers this with the normalizers of a few subgroups.

Part III, Chapters 6 and 7, is about normal subgroups. Chapter 6 proves the theorem of Thompson that a Frobenius kernel is nilpotent. Chapter 7 builds the generalized Fitting subgroup, which controls the rest of the group.

Part IV, Chapters 8 and 9, builds simple groups from matrices. Chapter 8 treats the groups $\mathrm{PSL}_n(q)$, and Chapter 9 the groups that keep an alternating, Hermitian or quadratic form.

Part V, Chapters 10 and 11, puts the parts together. Chapter 10 proves the O'Nan-Scott theorem. Chapter 11 states the classification, constructs the Mathieu groups, and proves the theorem of Brauer and Fowler, which made the classification a plan.

## Reading paths

You can read the book in order. The paths below are shorter. Each path holds every section that its sections use, and the program of @fig:a15-chapter-graph checks this section by section.

- The shortest path to the milestone: Sections 1.1 to 1.4, 1.6 and 2.1 to 2.3. Then come Sections 3.1 to 3.4, 3.8, 4.1 to 4.4 and 4.8. Last come Sections 7.1 to 7.5, 7.7 and 10.1 to 10.8.
- Local methods: Sections 1.1 to 1.3, 1.6, 1.7 and 2.1 to 2.5. Then come Sections 3.1 to 3.4, 3.8, 4.1 to 4.5 and 4.8. Last come Sections 5.1 to 5.8, 6.1 to 6.6, 6.8 and 7.1 to 7.6.
- Solvable groups: Sections 1.1 to 1.3, 1.6, 1.7 and 2.1 to 2.5, and Chapter 3. Then come Sections 4.1, 4.2, 4.4, 4.5, 6.1, 6.2, 6.5, 7.1 to 7.3 and 7.6.
- Linear and classical groups: Sections 1.1 to 1.3, 1.6, 1.7, 2.1 to 2.3, 3.1 and 3.8. Then come Sections 4.1 to 4.4, 4.7, 4.8, 7.1 to 7.5 and 7.7. Last come Chapters 8 and 9, and Sections 11.1 and 11.2.
- The path to A24 Asymptotic Group Theory: Chapter 1, and Sections 2.1 to 2.3, 2.7, 2.9, 3.1 to 3.4 and 3.8. Then come Sections 4.1 to 4.4, 4.7, 4.8, 7.1 to 7.5, 7.7 and 8.1 to 8.7. Last come Sections 9.1 to 9.4, 9.8, 10.1 to 10.9, 11.1, 11.2, 11.7 and 11.8.
- The path to A26 Representations of Finite Groups of Lie Type: Sections 1.1 to 1.3, 1.6, 1.7, 2.1, 2.2 and 2.4. Then come Sections 4.1 to 4.4 and 4.6 to 4.8. Then come Sections 5.1 to 5.6, 5.8, 6.1 to 6.3, 6.8 and 8.1 to 8.7. Last come Sections 9.1 to 9.8, 11.1, 11.2 and 11.8.
- A course of one semester: Sections 1.1 to 1.7, 2.1 to 2.5, 3.1 to 3.3, 3.5 and 3.8. Then come Sections 4.1 to 4.4, 4.7, 4.8, 5.1 to 5.4, 7.1 to 7.5 and 8.1 to 8.4.
