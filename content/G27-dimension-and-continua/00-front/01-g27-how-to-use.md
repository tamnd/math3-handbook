---
title: How to use this book
---

In 1890 Peano built a continuous map of the interval $I = [0, 1]$ onto the square $I^2$. So the number of coordinates that you need to name a point is not a property of a space: a curve can pass through every point of a square. Dimension must come from the space itself. You can read it from the open covers of the space, from the boundaries of small neighbourhoods, or from the maps of the space into spheres. The first half of this book shows that these three readings agree for separable metric spaces, and that $\mathbb{R}^n$ has dimension $n$. Its milestone is the theorem of Menger and Nöbeling: each compact metric space of dimension at most $n$ embeds in $\mathbb{R}^{2n+1}$. The second half studies compact spaces where the readings say little. These are continua that cannot be split into two smaller continua, and the Hilbert cube, which has no finite dimension. @fig:g27-chapter-graph shows the twelve chapters of the book in four parts and how they depend on each other.

::: figure fig:g27-chapter-graph {fig=g27-front-chapter-graph width=0.95}
The twelve chapters of this book, with short titles, in frames for the four parts. The shaded Chapters 1, 2, 4, 5, 6 and 7 make a course of one semester. An arrow from one chapter to another says that the second chapter uses the first. A chapter also uses every chapter from which a path of arrows reaches it, so Chapter 7 uses Chapters 1 to 6. Only the arrows that no other path of arrows gives are drawn. A chapter often uses only a few sections of a chapter that it uses, and the reading paths below take this into account.
:::

## Why read it

G1 Topology and G5 Algebraic Topology tell you how to show that two spaces differ. Dimension theory asks a finer question: how many numbers does a point of a space need? Peano's curve shows that the naive answer is wrong, and Chapter 1 of this book builds such curves and finds all the spaces that a curve can fill. The book then defines three dimensions of a space and proves that they agree on separable metric spaces. With them you can prove that $\mathbb{R}^m$ and $\mathbb{R}^n$ differ for $m \neq n$ without homology, and you can embed each compact space of dimension $n$ in a Euclidean space. The last part studies continua. Some of them cannot be split into two proper subcontinua, and the pseudo-arc looks the same at each of its points and in each of its pieces. The book ends with the Hilbert cube, which is characterized by a short list of properties.

When you finish the book, you can:

- build the Hilbert curve and a map of the Cantor set onto each compact metric space, and decide whether a continuum is a continuous image of $I$;
- prove the invariance of domain a second way, from Sperner's lemma;
- prove that metric spaces are paracompact, and build the canonical map of a space into the nerve of a cover;
- build the Stone-Čech compactification $\beta X$ from z-ultrafilters, and show that $\beta \mathbb{N}$ has $2^{\mathfrak{c}}$ points;
- compute the covering dimension and the two inductive dimensions of small examples, and prove that the three agree on separable metric spaces;
- prove that $\mathbb{R}^n$ and the cube $I^n$ have dimension $n$, and that the Hilbert cube is not a countable union of finite-dimensional subsets;
- embed each compact metric space of dimension $n$ in $\mathbb{R}^{2n+1}$, and prove that the edges of the 4-simplex do not embed in the plane;
- compute the Čech cohomology of a compact pair from nerves, and use it to define a dimension of a space with coefficients in a group;
- decide whether a space is an absolute retract, and extend maps by Dugundji's theorem;
- prove that an indecomposable continuum has uncountably many composants, and build the pseudo-arc;
- prove Effros's theorem for compact homogeneous spaces, and that a homogeneous continuum with an open arc is a circle;
- prove Bing's shrinking criterion, and follow the proof of Toruńczyk's characterization of the Hilbert cube.

## Who this book is for

The book is for graduate students who have finished G5 Algebraic Topology, and for adults who study outside a university, on their own or in a group. It is the book of the series on the dimension of topological spaces and on continua.

From G5 you need homotopy and the fundamental group (Chapters 1 to 3), and simplicial complexes with their barycentric subdivision (Sections 6.3 and 7.3). You need the homology of spheres and the Mayer-Vietoris sequence (Sections 7.4 and 7.5). You also need degree (Section 8.2), cohomology with the universal coefficient theorem (Sections 9.4 and 9.5), and Brouwer's theorem and the invariance of domain (Sections 7.4 and 7.6). From G1 you need the pasting lemma, quotient maps and locally connected spaces (Chapters 2 to 4), and compact Hausdorff spaces (Chapter 5). Then come Urysohn's lemma and Tietze's theorem (Chapter 7), and Tychonoff's theorem with the Stone-Čech compactification (Chapter 9). You also need paracompact spaces and the metrization theorems (Chapter 10), and complete metric spaces, Polish spaces and the Baire theorem (Chapter 11). From N3 you need the extension of uniformly continuous maps (Section 3.6), and the Lebesgue number, the Hilbert cube and the Cantor set (Sections 4.4, 4.5 and 4.7). You also need connected metric spaces (Chapter 6), uniform limits (Sections 7.2 and 7.3), Banach's fixed point theorem (Section 8.1) and the Baire category theorem (Section 9.2). Chapter 1 also uses Lipschitz approximation (Section 14.4). From F3 you need Zorn's lemma (Section 7.3), which Chapters 1, 2, 3, 6 and 10 use, and the cardinal numbers.

Take the test @sec:g27-are-you-ready first. It takes about an hour. Each answer names the section of G5, G1 or N3 that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a question that the chapter answers.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each new idea starts with the smallest example from the stock below. Then the section gives the definitions, the theorems with full proofs, and more examples. A long proof starts with its plan in a few numbered steps, and the proof follows the plan. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Each chapter has programs in the language Go, in the folder `examples/G27` of the source of the book. A number that a sentence claims is in a table, and a program computes the table. The package `curves` of Chapter 1 computes the Hilbert curve, checks its Hölder bound, and counts the doors of Sperner's lemma.
6. Lean. Lean is a computer program that checks every step of a proof, and Mathlib is its library. A box with the name "In Lean" gives the Lean name of a statement, or says that Mathlib has none yet. Each chapter has one exercise in Lean. F1 teaches how to read Lean.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, with the sources, where they go in later mathematics, and other books.
9. A summary, with the symbols of the chapter.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, each from a source that the solution names. Every exercise has a solution or a hint at the end of its chapter.

The last section of most chapters has the title "What comes next". It says where the ideas of the chapter go, and no later proof uses it.

## Two words with a fixed meaning

Some theorems are too long for this book, or need tools from books outside its closure. Such a theorem is marked **stated**, with its source, and the text says at that place that it is not proved here. No theorem with a full proof rests on a stated one, with four exceptions, which the text marks in a box. They are Hopf's degree theorem and the homotopy invariance of Čech cohomology in Chapter 8, and the Z-set unknotting theorem and the theorem on fine homotopy equivalences in Chapter 12.

The word **open**, for a problem, always comes with a date, as in "open on 2026-12-29". Problems in this field get solved, and the date tells you when the text was last checked against the literature.

## How to read

Read each proof with a pencil. Before you read a proof, try to find the idea yourself for a few minutes. After you read it, close the book and write the proof again in your own words.

Compute before you read a theorem. A fixed stock of examples comes back in every chapter.

- The interval $I$, the circle $S^1$ and the square $I^2$. Chapter 1 maps $I$ onto $I^2$, and Chapter 6 proves that $I^2$ has dimension 2.
- The Cantor set $C$. Each compact metric space is a continuous image of $C$ (Chapter 1), and $C$ has dimension 0 (Chapters 4 and 5).
- The topologist's sine curve. It is a continuum that is not locally connected, so it is not an image of $I$ (Chapter 1).
- The Hawaiian earring $W$, the union of the circles of radius $1/n$ through one point of the plane. It is an image of $I$, but it is not an absolute neighbourhood retract (Chapter 9).
- The buckethandle and the dyadic solenoid. Each is a continuum that is not the union of two proper subcontinua (Chapter 10), and the solenoid looks the same at each of its points (Chapter 11).
- The pseudo-arc $P$. Each of its subcontinua has this property again, and $P$ is homogeneous (Chapters 10 and 11).
- The Menger curve, a compact set of dimension 1 in $\mathbb{R}^3$ that contains a copy of each compact metric space of dimension at most 1 (Chapter 7).
- The Hilbert cube $Q$. It is not a countable union of finite-dimensional subsets (Chapter 6), and Toruńczyk's theorem characterizes it (Chapter 12).
- The Sorgenfrey line. It is paracompact, and its square is not normal (Chapter 2).
- $\beta \mathbb{N}$, the Stone-Čech compactification of the natural numbers, with $2^{\mathfrak{c}}$ points (Chapter 3).
- The half-line $H = [0, \infty)$ and its remainder $H^* = \beta H \setminus H$, a compact connected space that is not metrizable (Chapter 3).

Before you read a general theorem, check it on one of them. Then ask what the general proof must do that the example does not show. The text does the same.

Draw the spaces. Most of them live in the plane or are limits of sets in the plane, and a picture of the first two or three stages often shows the whole proof. Run the program of the chapter after you have done a small case by hand.

## Notation

$I$ is the interval $[0, 1]$, and $I^n$, $D^n$ and $S^n$ are the cube, the disc and the sphere, with $D^n$ and $S^n$ as in G5. $Q = I^{\mathbb{N}}$ is the Hilbert cube with the metric of N3, and $s = \mathbb{R}^{\mathbb{N}}$ has the product topology. $C$ is the Cantor set, $\mathcal{N} = \mathbb{N}^{\mathbb{N}}$ is the Baire space of G1, $W$ is the Hawaiian earring and $P$ is the pseudo-arc. $H$ is the half-line $[0, \infty)$, and $\beta X$ is the Stone-Čech compactification of $X$, with the remainder $X^* = \beta X \setminus X$.

$\mathcal{U}$ and $\mathcal{V}$ are open covers. The order $\operatorname{ord} \mathcal{U}$ is the largest $n$ such that some $n + 1$ members of $\mathcal{U}$ meet. Some books shift the order by one, and Chapter 4 says where. $N(\mathcal{U})$ is the nerve of a cover, $\operatorname{St}(x, \mathcal{U})$ and $\operatorname{St}(A, \mathcal{U})$ are stars, and $\operatorname{mesh} \mathcal{U}$ is the largest diameter of a member. $\dim$, $\operatorname{ind}$ and $\operatorname{Ind}$ are the covering dimension and the small and the large inductive dimension, with $\dim \varnothing = \operatorname{ind} \varnothing = \operatorname{Ind} \varnothing = -1$. $\dim_G$ is the dimension with coefficients in an abelian group $G$, and $\check{H}^n(X, A; G)$ is the Čech cohomology of a compact pair. $N^{2n+1}_n$ and $M^{2n+1}_n$ are the universal spaces of Nöbeling and Menger, as in Engelking's book of 1978, and $\Pi_p$ is the Pontryagin surface for the prime $p$.

$C(X, Y)$ is the space of continuous maps from a compact metric space $X$ to a metric space $Y$, with the sup metric $d_\infty$. $\operatorname{Aut}(X)$ is the group of homeomorphisms of a compact metric space $X$. $\mathcal{D} = (D_1, \dots, D_m)$ is a chain with links $D_i$, in Chapter 10.

A compactum is a compact metric space. A continuum is a nonempty compact connected metric space, and it is nondegenerate if it has more than one point. A map is a continuous function, and an $\varepsilon$-map is a map $f$ with $\operatorname{diam} f^{-1}(y) < \varepsilon$ for each $y$. A polyhedron is the space $|K|$ of a simplicial complex $K$, and $K$ is finite except in Sections 2.6 and 9.3. A reference such as "G5, Section 7.4" points to a section of G5.

## The four parts

Part I, Chapters 1 to 3, is about curves, compact spaces and covers. Chapter 1 builds the curves of Peano and Hilbert, and it maps the Cantor set onto each compact metric space. Then it proves the Hahn-Mazurkiewicz theorem: a Hausdorff space is an image of $I$ exactly when it is a compact, connected, locally connected metric space. It then proves Sperner's lemma, and from it Brouwer's theorem and the invariance of domain. Chapter 2 proves the theorems of Stone and Michael on paracompact spaces, and builds the canonical map of a space into the nerve of a cover. Chapter 3 builds $\beta X$ from z-ultrafilters and counts the points of $\beta \mathbb{N}$.

Part II, Chapters 4 to 7, is about dimension. Chapter 4 defines the covering dimension by the order of covers, and relates it to maps into spheres. Chapter 5 defines the two inductive dimensions and proves that the three dimensions agree on separable metric spaces. Chapter 6 proves that $\mathbb{R}^n$ has dimension $n$, with Lebesgue's covering theorem. Chapter 7 proves the Menger-Nöbeling theorem, the milestone of the book, and builds the universal spaces.

Part III, Chapters 8 and 9, is about cohomology and retracts. Chapter 8 defines the Čech cohomology of compact pairs and the dimension with coefficients in a group, and proves Alexandroff's theorem. Chapter 9 studies absolute retracts and absolute neighbourhood retracts, with Dugundji's extension theorem and Borsuk's homotopy extension theorem.

Part IV, Chapters 10 to 12, is about continua and the Hilbert cube. Chapter 10 builds continua as inverse limits, studies indecomposable continua, and builds the pseudo-arc. Chapter 11 proves Effros's theorem and studies the continua that look the same at each point. Chapter 12 studies the Hilbert cube, its Z-sets and Bing's shrinking criterion, and gives Toruńczyk's characterization.

## Reading paths

You can read the book in order. The paths below are shorter. Each path holds every section that its sections use, and the program of @fig:g27-chapter-graph checks this.

- The path to the milestone: Sections 2.2, 2.6, 4.2, 4.3, 4.5, 4.7, 5.2 to 5.6, 6.2, 6.3 and 7.2 to 7.4.
- Dimension theory: Section 1.6, Sections 2.2 to 2.6 and 3.2 to 3.4, and then Chapters 4 to 8.
- Continua: Chapter 1, Sections 10.2 to 10.8, and Sections 11.2 to 11.7.
- Infinite-dimensional topology: Sections 2.2, 2.6, 4.2, 5.2 to 5.4, 6.2, 6.8 and 9.2 to 9.7, and Chapter 12.
- A course of one semester: Chapters 1, 2, 4, 5, 6 and 7, without Sections 1.8, 2.8, 4.4, 5.8, 6.7 and 7.8.
