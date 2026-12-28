---
title: How to use this book
---

The map $(s : t) \mapsto (s^4 : s^3 t : s t^3 : t^4)$ puts the projective line into $\mathbb{P}^3$ as a curve $C$ of degree 4. A linear form of $\mathbb{P}^3$ becomes a form of degree 4 in $s$ and $t$ on $C$. There are five monomials of degree 4, and the linear forms give four of them. The form $s^2 t^2$ is missing. It is a good section of $\mathcal{O}(1)$ on the curve, and no linear form of the space restricts to it. Now try quadratic forms. They give all nine monomials of degree 8 in $s$ and $t$, and one relation, $x_0 x_3 = x_1 x_2$. So the gap closes in degree 2.

What does the one missing dimension measure? Let $\mathcal{I}$ be the sheaf of the functions on $\mathbb{P}^3$ that are zero on $C$. The sequence $0 \to \mathcal{I}(1) \to \mathcal{O}(1) \to \mathcal{O}_C(1) \to 0$ is an exact sequence of sheaves, but on global sections the last map is not onto. Homological algebra continues the sequence with a new group:
$$ 0 \to k^4 \to k^5 \to H^1(\mathbb{P}^3, \mathcal{I}(1)) \to 0 . $$
The first map sends the linear forms to the sections on $C$, and the new group has dimension 1. This is the cohomology of the sheaf $\mathcal{I}(1)$. It holds what is lost between a sheaf and its sections. You can compute it, and then you know the gap before you look for it.

Here is a second case. Let $C$ be a smooth plane curve of degree 4. The table has the dimension $h^0$ of the space of sections of $\mathcal{O}_C(m)$ and the dimension $h^1$ of the new group.

| $m$ | $-1$ | $0$ | $1$ | $2$ |
| --- | --- | --- | --- | --- |
| $h^0(\mathcal{O}_C(m))$ | 0 | 1 | 3 | 6 |
| $h^1(\mathcal{O}_C(m))$ | 6 | 3 | 1 | 0 |

Read the second row from right to left, and you get the first row. This is no accident. The spaces $H^1(C, \mathcal{O}_C(m))$ and $H^0(C, \mathcal{O}_C(1 - m))$ are dual to each other. The rule holds on every smooth projective curve, with the sheaf of differentials in the place of $\mathcal{O}_C(1)$. This is Serre duality. Its form for a projective Cohen-Macaulay scheme, with all components of the same dimension, is the milestone of the book, with the Riemann-Roch theorems for curves and for surfaces as its first uses. @fig:g14-chapter-graph shows the way to it and what follows.

::: figure fig:g14-chapter-graph {fig=g14-front-chapter-graph width=0.95}
The thirteen chapters of this book, with short titles, in frames for the four parts. The shaded Chapters 1 to 7 have sections on the shortest path to the milestone. An arrow from one chapter to another says that the second chapter uses the first. A chapter can also use chapters from which a path of arrows reaches it. Only the arrows that no other path of arrows gives are drawn. Often only a few sections of the earlier chapter are needed. For example, Chapter 9 uses only Section 6.2 of Chapter 6 and Section 7.2 of Chapter 7.
:::

## Why read it

G13 Schemes stopped many times at one question: does a section of a quotient come from a section of the sheaf? This book answers it with numbers. You write an exact sequence, compute one group on projective space, and read the answer.

The method is strong enough for questions that do not speak of sheaves. Take a smooth projective curve of genus $g$ over a field with $q$ elements that stays connected over each larger field. How many points with coordinates in this field can it have? The answer is at most $q + 1 + 2g\sqrt{q}$, and the proof in Section 7.8 is a computation with curves on a surface. So such a curve of genus 1 over $\mathbb{F}_5$ has at most 10 points. How many lines lie on a smooth cubic surface over an algebraically closed field? G7 Algebraic Varieties counted 27 with a long argument, and Chapter 13 gets this number from a formula for the zeros of a section.

The groups also describe families. When an equation depends on a parameter, a dimension can jump at special values, and Chapter 8 says in which direction. The same groups are the tangent spaces of spaces whose points are curves or bundles.

There are two warnings too. Two planes in $\mathbb{P}^4$ that meet in one point do not have the duality of the table, so the word Cohen-Macaulay in the milestone is needed. In characteristic $p$ a closed form can have no integral for a reason that has nothing to do with loops. Chapters 10 and 11 study this defect, and then use it to prove a theorem in characteristic 0.

When you finish the book, you can:

- write the exact sequence that belongs to a question on sections, and name the group that decides it;
- compute the cohomology of a sheaf from an affine cover with two or three pieces;
- say with the groups $H^1$ when a scheme is affine;
- write the table of the groups $H^i(\mathbb{P}^n, \mathcal{O}(m))$, and get from it the table of a complete intersection;
- split a vector bundle on the line;
- say how large a twist must be before a gap closes;
- use Serre duality, and say why it needs the word Cohen-Macaulay;
- compute the genus of a singular curve, of a cover and of a curve on a surface;
- embed curves of low genus, and find their equations;
- multiply curves on a surface, blow up a point, and prove the bound for points over a finite field;
- say how cohomology moves in a family, and compute the tangent spaces of moduli problems;
- find the limit of a family of subschemes, and test flatness with Hilbert polynomials;
- compute the cohomology of algebraic differential forms;
- compute in Chow rings, and count the lines on a cubic surface with them.

## Who this book is for

The book is for graduate students, and for adults who learn on their own. You know schemes, quasi-coherent sheaves and differentials, and you know derived functors and spectral sequences. You have not yet used a cohomology group of a sheaf on a scheme.

You need these parts of earlier books.

- From G13 Schemes: Chapters 1 to 11, which are the path to this book that G13 names. Read also Sections 12.4 on Grassmannians, 12.5 on tangent spaces and 12.7 on families as functors. The chapters that you will open most often are Chapter 8 on quasi-coherent sheaves, Chapter 9 on line bundles, Chapter 10 on differentials and Chapter 11 on flat morphisms.
- From A10 Homological Algebra: Sections 1.2, 1.3, 1.6, 1.8, 2.4 and 2.7 on complexes, cones and limits, and 3.3 to 3.5 on resolutions and injective objects. The main parts are Sections 4.2 to 4.8 on derived functors and the cohomology of sheaves, and 5.2 to 5.6 on Tor, Ext and the Koszul complex. Read also Sections 5.8 and 5.9 on syzygies and the Künneth formula, 8.2 to 8.5 on spectral sequences, and 10.2, 10.3 and 10.7 on their first uses. Sections 9.2 to 9.4 are on double complexes, and Section 12.2 is on the derived category.
- From A7 Commutative Algebra: Sections 3.6 on Artinian rings, 4.4 on associated primes, 6.6 and 7.2 to 7.6 on dimension, and 8.2 to 8.7 on completion. Sections 9.2 to 9.7 are on Hilbert functions. Read also Sections 10.3 and 10.4 on discrete valuation rings and Dedekind domains, 11.3 to 11.8 on regular local rings, and 12.2 to 12.8 on flatness. Sections 13.4 and 13.7 are on initial ideals.
- From A6 Modules: Sections 7.2 on Baer's criterion, 8.3 and 8.4 on exterior powers and determinants, 9.3 and 9.4 on length, and 12.3 on Nakayama's lemma.
- From A5 Galois Theory: Sections 1.5 on the norm of a field extension and 4.3 on perfect fields.
- From G7 Algebraic Varieties: Section 5.6 on Bertini's theorem, and Sections 7.2, 7.4 and 7.7 on intersection numbers, Bézout's theorem and the degree. Sections 8.3 and 8.6 to 8.9 are on divisors, the Riemann-Roch theorem and coverings. Read also Sections 9.4 to 9.6 and 9.8 on blow-ups and the genus of a singular curve, and Sections 11.3, 11.4 and 11.6 on cubic surfaces and their lines.

Sheaves, stalks and sheafification are in F6 Category Theory, Sections 12.3 to 12.6. The parts of G7 are needed from Chapter 5 on. If you want only affine schemes and Čech cohomology, or the theory of families, you can start without them.

The closure of this book also holds A1 to A5, F1, F3, G1, N1 and N3. You do not need manifolds, algebraic topology or complex geometry. Take the test @sec:g14-are-you-ready first. It takes about 75 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a question that the chapter answers, on a line, a curve or a surface with small numbers.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. They have the definitions, the theorems with full proofs, and worked examples. You see each theorem first on a case that you can compute by hand. A long proof starts with its plan. A box with the name "Pitfall" names an error that is easy to make.
5. Programs. They compute the tables of the text, such as the dimensions for a complete intersection or the number of points of a curve. They are written in the language Go, in the folder `examples/G14` of the source of the book, with tests that check the numbers.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib has schemes, sheaves of modules on them, the cohomology of a sheaf as a derived functor, and flasque sheaves. We found no computation of the cohomology of projective space in it, no Serre duality and no Riemann-Roch theorem. So most theorems of this book still wait for a proof in Mathlib. Each chapter has one exercise in Lean. A box with the name "In Lean" gives a statement as Lean reads it, and you can skip it. F1 teaches how to read Lean, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from the original papers. Every exercise has a solution or a hint at the end of its chapter.

The book states some theorems without proof, because their proofs need tools that it does not have. Sections 5.9, 10.6 and 13.5 are mostly about such theorems. Two examples are Serre's comparison of algebraic and analytic sheaves, and the theorem of Grothendieck, Riemann and Roch. The text marks each of them with the word "stated", names its source, and says that there is no proof here. No result with a full proof rests on a stated theorem.

When the text says that a question is open, it gives a date. A preprint that no referee has read is named with its date, and no proof of the book uses it.

## How to read

A statement with a group $H^i$ often hides a simple count. Ask three questions.

1. Which exact sequence stands behind it? Write the sequence with its twists. Then mark the groups that you know to be zero.
2. What does it say for the sheaves $\mathcal{O}(m)$ on $\mathbb{P}^1$? There every group has a basis of monomials, so you can check each step by hand.
3. Which hypothesis makes it true? The words "finite", "projective", "proper" and "flat" stand in a theorem because the proof uses them. The text has an example that fails without them.

Keep a table for each example that you meet, with one row for each $i$ and one column for each twist. Many proofs of this book fill such a table from its corners.

Some schemes come back in many chapters. Test each new theorem on them.

- The projective line and the projective plane, where all groups of $\mathcal{O}(m)$ are known.
- The plane without the origin. It is not affine, and its group $H^1(\mathcal{O})$ has infinite dimension.
- Plane curves, and the curves $y^2 = f(x)$, smooth or with a node or a cusp.
- The twisted cubic, which has no gap, and the curve of degree 4 at the start of this page, which has one.
- An elliptic curve, where a line bundle of degree 0 has a nonzero section only if it is trivial.
- The quadric $\mathbb{P}^1 \times \mathbb{P}^1$, with lines in two directions.
- The plane blown up at a point. It has a curve that meets itself in $-1$ points.
- Two planes in $\mathbb{P}^4$ with one common point, where duality fails.

## Notation

The letters are those of G13 and A10. $k$ is a field, and $A$ is a commutative ring. The text says when $k$ must be perfect or algebraically closed, and when $A$ must be Noetherian. $X$ and $Y$ are schemes, and $S$ and $T$ are base schemes. $X_s$ is the fibre over a point $s$, and $\kappa(x)$ is the residue field at $x$. In Chapters 3 to 5 the letter $S$ is also the graded ring $A[x_0, \ldots, x_n]$, and the text says so. A curve is a projective scheme over a field with all components of dimension 1.

$\mathcal{F}$ and $\mathcal{G}$ are sheaves of modules, $\mathcal{E}$ is locally free of finite rank with the dual $\mathcal{E}^\vee$, and $\mathcal{L}$ and $\mathcal{M}$ are invertible. The twist is $\mathcal{F}(m) = \mathcal{F} \otimes \mathcal{O}(m)$. As in G13, the points of $\mathbb{P}(\mathcal{E})$ are the quotients of $\mathcal{E}$ of rank 1.

$H^i(X, \mathcal{F})$ is the cohomology of a sheaf, and $h^i(X, \mathcal{F})$ is its dimension over $k$. The text writes $h^i$ only when the dimension is finite. The alternating sum of these numbers is the Euler characteristic $\chi(X, \mathcal{F})$. $\check{H}^i(\mathfrak{U}, \mathcal{F})$ is the Čech cohomology of a cover $\mathfrak{U}$, and $R^i f_\ast \mathcal{F}$ is a higher direct image. The groups $\operatorname{Ext}^i$ have a sheaf version $\mathcal{E}xt^i$.

$\Omega^p_{X/k}$ is the sheaf of $p$-forms. $\omega_X$ is the canonical sheaf of a smooth $X$, and $K_X$ is a canonical divisor. $\omega_X^\circ$ is the dualizing sheaf of a projective scheme. The genus of a smooth curve is $g$, and the arithmetic genus of a curve is $p_a$. For divisors on a surface, $D.E$ is the intersection number. In Chapters 12 and 13 the field is $K$, because $k$ is there the dimension of a cycle. A reference such as "A7, Section 1.5" points to a section of A7.

## The four parts

Part I, Chapters 1 to 3, computes. Chapter 1 has the cohomology of sheaves of modules, and proves that it is zero above the dimension of a Noetherian space. Chapter 2 proves that a quasi-coherent sheaf on an affine scheme has no cohomology of positive degree. So on a separated scheme an affine cover is enough to compute the groups of such a sheaf. Chapter 3 does this for projective space, and all later computations start from its table.

Part II, Chapters 4 and 5, has the two great theorems. In Chapter 4 the groups of a coherent sheaf on a projective scheme have finite dimension, and a large twist removes the higher ones. Chapter 5 proves Serre duality and finds out which schemes have it.

Part III, Chapters 6 to 9, uses them. Chapter 6 proves the theorem of Riemann and Roch for smooth curves and for singular ones, and follows a curve into the space of its differentials. Chapter 7 multiplies curves on a surface. It proves the second Riemann-Roch theorem and the bound of Weil. Chapter 8 lets a scheme move in a family, and Chapter 9 studies the one thing that must not move, the Hilbert polynomial.

Part IV, Chapters 10 to 13, has two subjects. Chapters 10 and 11 make a cohomology from algebraic differential forms, and prove with characteristic $p$ that a spectral sequence in characteristic 0 stops at its first page. Chapters 12 and 13 replace numbers of points by classes of cycles. In this language the zeros of a section of a vector bundle have a class, even if their number is not finite.

## Reading paths

You can read the book in order. The paths below are shorter. Each path holds every section that the definitions and proofs of its sections use, and the program of @fig:g14-chapter-graph checks this section by section. All sections can use the letters of Section 1.2. Some sections also name a result from outside the path to compare with it. No proof needs it. The first section of each chapter is its opening question, and it is short, so read it as well.

- The milestone: Sections 1.2 to 1.7, 2.2 to 2.8, 3.2 to 3.4, 4.2 and 4.4 to 4.6. Then read Sections 5.2 to 5.7, 6.2, 6.3, 7.2 and 7.3.
- Affine schemes and Čech cohomology: Sections 1.2 to 1.4, 1.7 and 2.2 to 2.7.
- Curves: Sections 1.2 to 1.7, 2.2 to 2.8, 3.2 to 3.4, 4.2 and 4.4 to 4.6. Then read Sections 5.2 to 5.8 and 6.2 to 6.7.
- Surfaces and the bound of Weil: Sections 1.2 to 1.7, 2.2 to 2.8, 3.2 to 3.4, 4.2 and 4.4 to 4.6. Then read Sections 5.2 to 5.7, 6.2 to 6.4 and 7.2 to 7.8.
- Families: Sections 1.2 to 1.7, 2.2 to 2.8, 3.2 to 3.4, 3.7, 4.2, 4.3, 4.5, 4.6 and 8.2 to 8.8.
- First-order deformations: Sections 1.2 to 1.7, 2.2 to 2.7, 3.2, 3.4 and 8.6.
- Hilbert polynomials and the bound of Mumford: Sections 1.2 to 1.7, 2.2 to 2.8, 3.2 to 3.5, 3.7 and 4.2 to 4.7. Then read Sections 5.5, 6.2, 7.2, 8.2, 8.3 and 9.2 to 9.7.
- Algebraic de Rham cohomology: Sections 1.2 to 1.7, 2.2 to 2.8, 3.2 to 3.5 and 4.2 to 4.6. Go on with Sections 5.2 to 5.8 and 8.2. Then read Sections 10.2 to 10.6 and 11.2 to 11.4.
- Chow groups: Sections 1.2 to 1.7, 2.2 to 2.8, 3.2 to 3.5, 3.7 and 4.2 to 4.7. Then read Sections 5.5, 6.2, 7.2, 8.2, 8.3, 8.6 to 8.8, 9.2, 9.3, 12.2 to 12.5 and 13.2 to 13.4.
- A course of one semester: Sections 1.2 to 1.7, 2.2 to 2.8, 3.2 to 3.4 and 4.2 to 4.6. Then read Sections 5.2 to 5.7, 6.2 to 6.4, 6.6, 7.2 and 7.3.
