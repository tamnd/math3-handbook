---
title: How to use this book
---

Look for integers $x$, $y$, $z$, not all 0, with $7x^2 + 31y^2 = 3z^2$. There are none, and remainders modulo 3 show it. Modulo 3 the equation says $x^2 + y^2 \equiv 0$. Since a square is 0 or 1 modulo 3, both $x$ and $y$ are divisible by 3. Then 9 divides the left side, so 3 divides $z$ too. We can divide $x$, $y$ and $z$ by 3 and start again, and this never ends.

Now change one number and look at $7x^2 + 31y^2 = 19z^2$. Remainders modulo 3 give no contradiction, and no other modulus gives one. Does this mean that there is a solution? The first solution with positive numbers is $x = 13$, $y = 6$, $z = 11$, since $7 \cdot 169 + 31 \cdot 36 = 2299 = 19 \cdot 121$. A search finds it. But can we know that it exists before we search?

This book proves that we can. Take any quadratic form with rational coefficients, in any number of variables. If it has a nontrivial zero in the real numbers and in the field $\mathbb{Q}_p$ for each prime $p$, then it has one in the rational numbers. This is the theorem of Hasse and Minkowski, the milestone of this book. For each form only finitely many primes matter, so a short computation decides the question. @fig:t5-chapter-graph shows the twelve chapters of the book in five parts and how they depend on each other.

::: figure fig:t5-chapter-graph {fig=t5-front-chapter-graph width=0.95}
The twelve chapters of this book, with short titles, in frames for the five parts. The shaded Chapter 12 has the milestone. An arrow from one chapter to another says that the second chapter uses the first. A chapter also uses chapters from which a path of arrows reaches it. Only the arrows that no other path of arrows gives are drawn. Over $\mathbb{Q}_p$ the proof of the milestone needs only a few sections of Chapters 1, 2, 3 and 11, as the reading paths below show.
:::

## Why read it

The field $\mathbb{Q}_p$ collects what the powers of one prime $p$ know about an equation. It is complete, so the methods of analysis work in it: Newton's method, power series, compact sets. Its geometry is simpler than that of the real line, since a sum is never larger than its largest term. The prime ideals of a number field become one prime element, and unique factorization returns.

A local field is a field of this kind: $\mathbb{Q}_p$, a finite extension of it, or a field of power series over a finite field. Number theorists study a question first in all local fields and then ask what the answers say together. For quadratic forms they say everything. For curves of degree 3 and 4 they do not, and the book ends with an equation that shows it.

When you finish the book, you can:

- find all absolute values of a field, and approximate at several places at the same time;
- factor a polynomial over $\mathbb{Q}_p$ with Hensel's lemma and with its Newton polygon;
- describe the multiplicative group of a local field, with its logarithm and its $m$-th powers;
- decide if an extension is unramified, tame or wild, and find its ramification groups;
- compute the discriminant of a number field one prime at a time;
- add and multiply Witt vectors, and say which rings they describe;
- work with the field $\mathbb{F}_q(t)$ and its places as with $\mathbb{Q}$ and its primes;
- compute the Hilbert symbol, and decide if a quadratic form over $\mathbb{Q}$ has a rational zero;
- prove the theorem of Hasse and Minkowski, and show where its principle stops.

## Who this book is for

The book is for students in the first year of a graduate program who have finished T2 Algebraic Number Theory and G1 Topology. Adults who study at home can use it too, since every exercise has a solution or a hint. T6 Class Field Theory and A21 Representations of p-adic Groups start from it.

You need these parts of earlier books.

- From T2: the field $\mathbb{Q}_p$ and the places of a number field in Chapter 11, and how a prime factors in an extension, with the different and the Frobenius element, in Chapter 4. Chapter 12 of this book uses Dirichlet's theorem on primes in arithmetic progressions, from Section 10.6 of T2.
- From G1: compact and locally compact spaces in Chapter 5.
- From A7: integral closure in Chapter 5, completion in Chapter 8, and discrete valuation rings in Chapter 10.
- From A5: finite fields in Chapter 5, the main theorem of Galois theory in Chapter 6, cyclic extensions in Chapter 8, and infinite Galois groups in Chapter 12.
- From A2: bilinear and quadratic forms in Chapter 10. From A6: quaternion algebras in Chapter 13.
- From T1: the Legendre symbol and quadratic reciprocity in Chapters 3 and 4, and sums of squares in Chapter 6.

You do not need cohomology, the Haar measure or schemes. Take the test @sec:t5-are-you-ready first. It takes about 60 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A question with numbers. Often it is a computation in $\mathbb{Q}_2$, $\mathbb{Q}_3$ or $\mathbb{Q}_5$ that has a surprise in it, and the chapter explains the surprise.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. A general statement is first seen in numbers. Then come the definitions, the theorems with full proofs, and more examples. A long proof starts with its plan in words. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Each chapter gives algorithms with programs in the language Go. Examples are the lift of a factorization, the Newton polygon, the sum of Witt vectors and the decision for a quadratic form. The programs are in the folder `examples/T5` of the source of the book, with tests that check their numbers.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib has the extension of absolute values, Krasner's lemma, the different and the ring of Witt vectors. It has no ramification groups above inertia, no Hilbert symbol and no theorem of Hasse and Minkowski, so many theorems of this book still wait for a formal proof. Each chapter has one exercise in Lean. A box with the name "In Lean" gives the Lean name of the statement above it and the statement as Lean reads it, and you can skip it. F1 teaches how to read Lean, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, many of them from the original papers. Every exercise has a solution or a hint at the end of its chapter.

Some theorems are stated without proof, because their proofs need other tools or a book of their own. The theorem of Hasse and Arf and the theorem of Ax and Kochen are two of them. The text marks each of them and says where to find its proof, and no proof of this book uses them. Chapters 2 and 12 end with a section whose title starts with "Link". It shows where the chapter meets a book that you do not need here: N6 Measure, and T4 Elliptic Curves. No later section of this book uses a Link section.

## How to read

Compute. A statement about all local fields says something about $\mathbb{Q}_2$, and there you can test it with a pencil. Ask three questions of each theorem.

First, what does it say for $\mathbb{Q}_p$ with $p$ odd, and what for $p = 2$? The prime 2 is often the hard case, and the examples of this book go there first.

Second, does it hold for $\mathbb{F}_q((t))$ too? This field has the characteristic $p$, and no carries occur when we add. Many proofs are the same as for $\mathbb{Q}_p$. Where they are not, the text says which step fails, and Chapter 10 shows what happens there.

Third, what is the precision? A computer stores finitely many digits. A good theorem says how many digits of the input decide the answer. Hensel's lemma and Krasner's lemma are of this kind.

A few fields come back in many chapters. Test each new theorem on them.

- The seven quadratic extensions of $\mathbb{Q}_2$. One of them is unramified, and the other six are wild.
- The fields $\mathbb{Q}_p(\zeta)$ for a root of unity $\zeta$ of order $p$, $p^2$, $p^3$ and so on.
- The splitting fields of $x^3 - 2$ and $x^3 - 3$ over $\mathbb{Q}_3$. Their Galois group is not abelian.
- The field $\mathbb{F}_2((t))$ and its infinitely many quadratic extensions.

## Notation

$K$ is the base field. In Chapters 1 to 3 it has an absolute value $|x|$. From Chapter 4 on, $K$ is complete with a discrete valuation unless a section says otherwise, and $L$ is an extension of $K$. We write $v_K$ for the valuation of $K$ with the values $\mathbb{Z}$ and $\infty$. The ring of integers is $\mathcal{O}_K$, and its maximal ideal is $\mathfrak{m}_K$. T2 writes $\mathcal{O}_K$ for the integers of a number field. A chapter that needs both rings says which one it means.

A uniformizer of $K$ is $\pi$, and a uniformizer of $L$ is $\Pi$. The residue fields are $k$ and $\ell$, and $q$ is the number of elements of $k$ when $k$ is finite. The ramification index is $e$ and the residue degree is $f$. The units of $\mathcal{O}_K$ are $U_K$, and $U_K^{(n)}$ is the group of the units that are 1 modulo $\pi^n$.

"Local field" means a complete field with a discrete valuation and a finite residue field. Many books count $\mathbb{R}$ and $\mathbb{C}$ among the local fields. This book calls them the archimedean local fields, and names them when a statement holds for them too.

For a Galois extension with the group $G$, the ramification groups are $G_i$ in the lower numbering and $G^v$ in the upper numbering. The numbering is that of Serre's *Local Fields*: $G_0$ is the inertia group. The different is $\mathfrak{D}_{L/K}$ and the discriminant is $\mathfrak{d}_{L/K}$, as in T2.

$\langle a_1, \ldots, a_n \rangle$ is the quadratic form $a_1x_1^2 + \cdots + a_nx_n^2$. The Hilbert symbol is $(a, b)$, and $(a, b)_v$ is the symbol at the place $v$ of $\mathbb{Q}$, where $v$ is a prime or $\infty$. The Hasse invariant is the product of the symbols $(a_i, a_j)$ over $i < j$. Some books take $i \le j$ and can get another sign, so check the convention before you compare.

A reference such as "T2, Section 11.4" points to a section of T2.

## The five parts

Part I, Chapters 1 to 4, studies one complete field. Chapter 1 finds the absolute values of a field and proves that inequivalent ones are independent. Chapter 2 completes a field and says which fields are local fields. Chapter 3 lifts solutions and factorizations from the residue field. Chapter 4 describes the units and lists all local fields.

Part II, Chapters 5 and 6, goes to finite extensions. Chapter 5 extends the absolute value and reads the sizes of the roots of a polynomial from its Newton polygon. Chapter 6 splits an extension in an unramified part, a tame part and a wild part.

Part III, Chapters 7 and 8, measures the wild part. Chapter 7 has the ramification groups and Herbrand's theorem. Chapter 8 finds the different from them, and so the discriminant of a number field.

Part IV, Chapters 9 and 10, compares the characteristics 0 and $p$. Chapter 9 builds a ring of characteristic 0 from a field of characteristic $p$, by Witt's formulas for the carries. Chapter 10 does the arithmetic of $\mathbb{F}_q(t)$.

Part V, Chapters 11 and 12, is about quadratic forms. Chapter 11 classifies them over a local field with the Hilbert symbol. Chapter 12 joins all places in the proof of the milestone. Then it shows which numbers are sums of three squares, and it gives an equation of degree 4 for which the principle is false.

## Reading paths

You can read the book in order. The paths below are shorter. Each path holds every section that its sections use, and the program of @fig:t5-chapter-graph checks this section by section.

- The shortest path to the milestone: Sections 1.1 to 1.5, 2.1 to 2.4, 2.6, 3.4, 11.1 to 11.7 and 12.1 to 12.6. This path reads Chapter 11 for $\mathbb{Q}_p$ only, with the direct proof of Section 11.5 in place of Section 7.8.
- The path to T6 Class Field Theory: Chapters 1 to 8, and Sections 9.1 to 9.4, 9.8, 10.1 to 10.3 and 11.1 to 11.8.
- The path to T14 p-adic Hodge Theory: Chapters 1 to 9, and Sections 10.7 and 10.8. T14 also needs T6 and T12.
- The path to A21 Representations of p-adic Groups: Chapters 1 to 6.
- Function fields: Chapters 1 to 8 and Chapter 10.
- A course of one semester in two halves. The first half is Sections 1.1 to 1.8, 2.1 to 2.8, 3.1 to 3.6, 4.1 to 4.8 and 5.1 to 5.7. Then come Sections 6.1 to 6.5, 11.1 to 11.7 and 12.1 to 12.4. It also reads Chapter 11 for $\mathbb{Q}_p$ only, and it ends with the milestone.
