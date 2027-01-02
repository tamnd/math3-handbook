---
title: How to use this book
---

The Hopf map $\eta \colon S^3 \to S^2$ sends a point $(z_1, z_2)$ of the unit sphere in $\mathbb{C}^2$ to the line $[z_1 : z_2]$. Each of its fibres is a circle, and any two fibres are linked. Homology cannot see this map: it induces $0$ on all reduced homology groups, as each map $S^3 \to S^2$ does. But $\eta$ is not homotopic to a constant map. G5 proved this with the cup product on the space $\mathbb{C}P^2$, which is $S^2$ with a $4$-cell attached by $\eta$. This book gives the map a home. The based maps $S^n \to X$ up to homotopy form a group $\pi_n(X)$, and $\eta$ is a generator of $\pi_3(S^2) \cong \mathbb{Z}$. The groups $\pi_{n+k}(S^n)$ are hard to compute. No formula gives them, and the computations of this book reach $k = 3$ for all $n$, and $k = 6$ for large $n$ at the prime $2$. @fig:g10-chapter-graph shows the eleven chapters of the book in four parts and how they depend on each other.

::: figure fig:g10-chapter-graph {fig=g10-front-chapter-graph width=0.95}
The eleven chapters of this book, with short titles, in frames for the four parts. An arrow from one chapter to another says that the second chapter uses the first. A chapter also uses every chapter from which a path of arrows reaches it, so Chapter 11 uses all chapters except Chapter 9. Only the arrows that no other path of arrows gives are drawn. The shaded Chapters 1 to 6 and 8 hold the shortest path to the milestone, Serre's theorem on the homotopy groups of spheres. A chapter often uses only a few sections of a chapter that it uses, and the reading paths below take this into account.
:::

## Why read it

G5 Algebraic Topology gave each space its homology and cohomology. These groups are easy to compute from cells, but they forget much. The homotopy groups remember more, and they are hard to compute. This book is about the tools that compute them. A fibration relates the homotopy groups of three spaces in a long exact sequence. The theorems of Whitehead and Hurewicz relate homotopy groups to homology. Eilenberg-MacLane spaces have one nonzero homotopy group, and they represent cohomology. A Postnikov tower builds each space from such pieces. The Serre spectral sequence computes the homology of a fibration from its base and its fibre. The Steenrod squares are operations on cohomology modulo $2$ that the cup product cannot see. With these tools the book proves Serre's theorem. It says that $\pi_i(S^n)$ is finite for $i > n$, except when $n$ is even and $i = 2n - 1$, where the group is $\mathbb{Z}$ plus a finite group. This theorem is the milestone of the book. The last part gives two languages of modern homotopy theory, simplicial sets with model categories and spectra, and it ends with the Adams spectral sequence.

When you finish the book, you can:

- compute homotopy groups from fibrations, coverings and the long exact sequences, for example $\pi_n(S^3) \cong \pi_n(S^2)$ for $n \ge 3$, and $\pi_i(SO(n))$ in small degrees;
- decide when a map that is an isomorphism on homotopy or homology groups is a homotopy equivalence;
- use the theorems of Hurewicz, Freudenthal, and Blakers and Massey to find the first nonzero homotopy groups of a space;
- represent cohomology by maps to Eilenberg-MacLane spaces, and decompose a space into a Postnikov tower with its k-invariants;
- run the Serre spectral sequence with products, and compute $H^*(\Omega S^n)$, $H^*(K(\mathbb{Z}, n); \mathbb{Q})$ and $H^*(K(\mathbb{Z}/2, n); \mathbb{Z}/2)$;
- compute with Steenrod squares and the Adem relations, and show that a map $S^{2n-1} \to S^n$ of Hopf invariant one needs $n$ to be a power of $2$;
- prove Serre's theorem, and compute $\pi_{n+k}(S^n)$ for $k \le 3$;
- read and write the language of simplicial sets, Kan complexes and model categories;
- compute with spectra in the stable homotopy category, and compute the stable stems through the 6-stem at the prime $2$ with the Adams spectral sequence.

## Who this book is for

The book is for graduate students who have finished G5 Algebraic Topology and A10 Homological Algebra. It is also for adults who study outside a university, with friends or in a study group. Later books on characteristic classes, surgery, algebraic K-theory, higher categories and the homotopy groups of spheres start from it. @sec:g10-where-next at the back of the book names them.

From G5 you need Chapters 1 to 10. They give the fundamental group and covering spaces, and CW complexes with the homotopy extension property and cellular approximation. They give singular and cellular homology with excision, cohomology with the universal coefficient theorem, and cup products with the Künneth formula and the Hopf invariant. G5 has no higher homotopy groups, and this book starts there. From A10 you need Chapters 1, 2 and 5 for complexes, long exact sequences, Ext and Tor, and Chapters 8 and 9 for spectral sequences. This book uses the spectral sequence of a filtered complex, exact couples, convergence and the comparison theorem. It also uses the edge maps, the five-term sequence, the cases with two rows and two columns, and products. It does not prove them again.

The closure of this book also holds G1 and F6, with A6, A4, A3, A2, A1, N3, N1, F3, F1 and the school volumes. From G1 you need quotient spaces (Chapter 3), compact and Hausdorff spaces with the tube lemma (Chapter 5), and the compact-open topology with the exponential law (Sections 12.3 and 12.4). The loop space of Chapter 1 and the path spaces of Chapter 2 rest on that law. From F6 you need presheaves and the Yoneda lemma (Chapter 4), limits and colimits (Chapter 5), adjunctions (Chapter 6) and Kan extensions (Chapter 11). Chapter 4 of this book uses the Yoneda lemma, and Chapter 9 uses all four.

Take the test @sec:g10-are-you-ready first. It takes about an hour. Each answer names the section of G5, A10, F6 or G1 that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a question that the chapter answers. The first section of each chapter poses the question on a small example.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each section starts with a space on which you can compute by hand. Then it gives the definitions, the theorems with full proofs, and more examples. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Most chapters end with a computing section, with programs in the language Go. The programs are in the folder `examples/G10` of the source of the book, with tests that check their numbers against values that you can compute by hand. Chapter 1 computes the degree of a simplicial map of spheres and the linking number of two closed polygons.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib has the homotopy groups $\pi_n$ as `HomotopyGroup.Pi`, with the proof that they are groups and abelian for $n \ge 2$, and it has H-spaces. The text names the Mathlib definition where one exists, and each chapter has one exercise in Lean. F1 teaches how to read Lean, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from classic papers and books. Every exercise has a solution or a hint at the end of its chapter.

## The rules of the book

The book keeps a few rules, and it helps to know them.

- Each new group is first computed on a small example: a sphere, a projective space or an Eilenberg-MacLane space of small dimension. The next section lists the examples.
- A number that a sentence claims comes from a theorem with a label or from a program of `examples/G10`.
- Each sign and each grading is fixed once, in the tables of the section "Notation and signs" below. Each chapter tests its signs on $S^1$, $S^2$ or the Hopf map.
- A space is a topological space and a map is continuous. A based space has a base point, and based maps and based homotopies keep it. The text says which spaces must be CW complexes.
- A fibration is a Serre fibration where the text does not say Hurewicz fibration. Section 2.2 defines both.
- Before each long proof the text gives its plan in about four lines. The long proofs include the exact sequences of a pair and of a fibration, the theorems of Whitehead, Hurewicz and Brown, and homotopy excision. They also include the Serre spectral sequence with its products, the Adem relations, Serre's theorem and the third stem.
- A few theorems are "stated". This word means that the book gives the theorem with its source and does not prove it. The text says so at the place where the theorem appears, and no result with a full proof rests on a stated theorem. Examples are the Steenrod powers for odd primes and the multiplicative structure of the Adams spectral sequence.
- The word "open" always has a date, as in "open on 2027-01-01". A problem that was open on that date may be solved later, and the date tells you how old the claim is.

## The stock of examples

Proofs are the main content of this book. Read each proof with a pencil. Before you read a proof, try to find the idea yourself for a few minutes. After you read it, close the book and write the proof again in your own words.

Compute before you read a theorem. A fixed stock of spaces and maps comes back in every chapter.

- The spheres $S^n$, with one $0$-cell and one $n$-cell. Chapter 1 shows that $\pi_i(S^n)$ is trivial for $i < n$ and that the degree maps $\pi_n(S^n)$ onto $\mathbb{Z}$.
- The projective spaces $\mathbb{R}P^n$, $\mathbb{C}P^n$ and $\mathbb{H}P^n$, and the lens spaces. The covering $S^n \to \mathbb{R}P^n$ gives $\pi_i(\mathbb{R}P^n) \cong \pi_i(S^n)$ for $i \ge 2$, by Chapter 1.
- The Hopf maps $S^3 \to S^2$, $S^7 \to S^4$ and $S^{15} \to S^8$, with the circles, the $3$-spheres and the $7$-spheres as their fibres. Chapter 2 makes them fibrations.
- The wedge $S^1 \vee S^n$. Its universal cover is a line with a sphere at each integer. So by Chapters 1 and 3, $\pi_n(S^1 \vee S^n)$ is not finitely generated for $n \ge 2$.
- The groups $SO(n)$, $U(n)$ and $SU(2)$. The group $SU(2)$ is the sphere $S^3$, and the group $SO(3)$ is $\mathbb{R}P^3$.
- The loop spaces $\Omega S^n$. Chapter 1 shows that $\pi_i(\Omega X) \cong \pi_{i+1}(X)$, and Chapter 6 computes the homology of $\Omega S^n$.
- The Eilenberg-MacLane spaces $K(\mathbb{Z}, n)$ and $K(\mathbb{Z}/2, n)$, with one nonzero homotopy group. The circle is a $K(\mathbb{Z}, 1)$, and $\mathbb{C}P^\infty$ is a $K(\mathbb{Z}, 2)$.

Before you read a general theorem, check it on one of them. Then ask what the general proof must do that the example does not show. The text does the same.

Run the program of a chapter after you have done a small case by hand. The octahedron as a triangulation of $S^2$ and the map that negates one coordinate give the degree $-1$. Two fibres of the Hopf map, as closed polygons in $\mathbb{R}^3$, give the linking number $\pm 1$.

## Notation and signs

This table fixes the letters of the book. The text says which meaning it uses where a letter has two.

| Letter | Meaning | Note |
| --- | --- | --- |
| $X, Y, Z, W$ | spaces; in Chapters 10 and 11 also spectra | the text says which |
| $A, B, C$ | subspaces of a pair or a triad | $B$ is also the base of a fibration |
| $x_0, y_0, *$ | base points | $*$ is also a space with one point |
| $I^n, \partial I^n, J^{n-1}$ | the cube, its boundary, and the closure of $\partial I^n$ minus the face $I^{n-1} \times 0$ | as in Hatcher [@hatcher2002, Section 4.1] |
| $\pi_n(X, x_0), \pi_n(X, A, x_0)$ | homotopy groups, relative homotopy groups | $\pi_n(X)$ when the base point does not matter |
| $[X, Y], [X, Y]_*$ | free and based homotopy classes of maps | |
| $\Sigma X, \Omega X, PX$ | reduced suspension, loop space, space of the paths that start at $x_0$ | $SX$ is the unreduced suspension of G5 |
| $X \wedge Y, X \vee Y, X_+$ | smash product, wedge sum, $X$ with a disjoint base point | |
| $E, B, F, p$ | total space, base, fibre and projection of a fibration | $F_b = p^{-1}(b)$ |
| $C_f, M_f$ | mapping cone and mapping cylinder | $M_f$ as in @def:htpy-mapping-cylinder |
| $K(G, n), \iota_n$ | Eilenberg-MacLane space, and its fundamental class in $H^n(K(G, n); G)$ | |
| $M(G, n)$ | Moore space | |
| $X_n, X\langle n \rangle$ | $n$-th stage of a Postnikov tower, $n$-connected cover | |
| $E_r^{p,q}, E^r_{p,q}, d_r$ | pages of cohomological and homological spectral sequences | next table |
| $\mathcal{C}$ | a Serre class of abelian groups | |
| $Sq^i, \mathcal{A}$ | Steenrod squares, the Steenrod algebra modulo $2$ | |
| $\eta, \nu, \sigma$ | the classes of the Hopf maps $S^3 \to S^2$, $S^7 \to S^4$ and $S^{15} \to S^8$, and their stable images | |
| $\pi_k^s$ | the $k$-th stable stem, $\pi_{n+k}(S^n)$ for $n > k + 1$ | |
| $\Delta[n], \partial\Delta[n], \Lambda^n_k$ | standard simplicial $n$-simplex, its boundary, its $k$-th horn | $\Delta^n$ is the topological simplex |
| $\Sigma^\infty X, S, HG$ | suspension spectrum, sphere spectrum, Eilenberg-MacLane spectrum | |

The second table fixes the signs and the gradings.

| Choice | Value |
| --- | --- |
| Group law in $\pi_n$ | $(f + g)(s_1, \ldots, s_n)$ uses $f$ for $s_1 \le \tfrac12$ and $g$ for $s_1 \ge \tfrac12$ |
| Relative classes | maps $(I^n, \partial I^n, J^{n-1}) \to (X, A, x_0)$; the boundary $\pi_n(X, A) \to \pi_{n-1}(A)$ restricts to $I^{n-1} \times 0$ |
| Suspension | $\Sigma X$ is a quotient of $I \times X$, with the new coordinate first; $E \colon \pi_i(X) \to \pi_{i+1}(\Sigma X)$ sends the class of $f$ to the class of $(t, s) \mapsto t \wedge f(s)$ |
| Spheres | $S^{n+1} = \Sigma S^n$ by this rule, and the degree gives $\pi_n(S^n) \cong \mathbb{Z}$ with $\iota_n = [\mathrm{id}] \mapsto 1$ |
| Loops | $[\Sigma X, Y]_* \cong [X, \Omega Y]_*$ sends $f$ to the map $x \mapsto (t \mapsto f(t \wedge x))$ |
| Connecting map of a fibration | $\pi_n(B) \cong \pi_n(E, F) \to \pi_{n-1}(F)$; Section 2.8 compares it with the map $\Omega B \to F$ that lifts a loop and takes its end point |
| Cohomological spectral sequences | $d_r \colon E_r^{p,q} \to E_r^{p+r, q-r+1}$, as in @def:spsq-spectral-sequence, with the decreasing filtration of @def:dbcx-filtered |
| Homological spectral sequences | $d^r \colon E^r_{p,q} \to E^r_{p-r, q+r-1}$, with an increasing filtration |
| Products in the Serre spectral sequence | on $E_2$ the product is $(-1)^{qs}$ times the cup product of $H^p(B; H^q(F))$ and $H^s(B; H^t(F))$, as in Hatcher [@hatcherss, Section 1.2] |
| Adams grading | $d_r \colon E_r^{s,t} \to E_r^{s+r, t+r-1}$, and the stem is $t - s$ |

Products of spaces appear in three cases only:

- a product with a compact space such as $I$, $I^n$, $S^n$ or a finite CW complex;
- a product of two CW complexes with countably many cells;
- a smash product with a finite CW complex.

In these cases the product of two CW complexes is a CW complex with the product cells. The exponential law of G1 applies when the factor that moves is locally compact Hausdorff, as in the first case. Compactly generated spaces appear only in Chapter 9.

A reference such as "G5, Section 8.2" points to a section of G5. A numbered statement of an earlier book is cited with its label, and the name of the book stands before it where the book is not clear.

## The four parts

Part I, Chapters 1 to 3, is about homotopy groups and fibrations. Chapter 1 defines the groups $\pi_n$ with maps of cubes, moves the base point, and computes the groups of products and coverings. It builds the relative groups with the exact sequence of a pair, the loop space and the reduced suspension, H-spaces and the Whitehead product. Chapter 2 defines Serre and Hurewicz fibrations, proves the long exact sequence of a fibration, and applies it to the Hopf bundles and to the groups $SO(n)$ and $U(n)$. It makes each map a fibration, and it builds the Puppe sequences of cofibrations and fibrations. Chapter 3 proves Whitehead's theorem, CW approximation, homotopy excision, Freudenthal's suspension theorem, and the absolute and relative Hurewicz theorems, and it builds Moore spaces.

Part II, Chapters 4 and 5, is about spaces built from their homotopy groups. Chapter 4 builds the Eilenberg-MacLane spaces $K(G, n)$ and proves that they are unique up to homotopy. It shows that they represent cohomology, and it proves Brown's representability theorem. Chapter 5 builds Postnikov towers with their k-invariants, Whitehead towers and Moore-Postnikov towers, and it uses them for obstruction theory.

Part III, Chapters 6 to 8, is about spectral sequences and operations. Chapter 6 builds the Serre spectral sequence with local coefficients and products, computes the homology of loop spaces of spheres, and proves the theorems of Serre on classes of groups. Chapter 7 defines the Steenrod squares, proves the Adem relations, and computes the cohomology of $K(\mathbb{Z}/2, n)$. It shows that Hopf invariant one needs a power of $2$. Chapter 8 proves Serre's theorem and computes the first three stems. It ends with the James construction of $\Omega \Sigma X$.

Part IV, Chapters 9 to 11, is about combinatorial and stable homotopy theory. Chapter 9 defines simplicial sets, realization and the singular set, Kan complexes and model categories, and it gives the model structures on spaces and on simplicial sets. Chapter 10 builds spectra and the stable homotopy category, with its cofibre sequences and the homology theories that spectra give. Chapter 11 builds the Adams spectral sequence from Ext over the Steenrod algebra, and it computes the stable stems $0$ to $6$ at the prime $2$.

## Reading paths

You can read the book in order. The paths below are shorter. Each path holds every section that its sections use. Each path also includes the opening section $x.1$ of each chapter that it enters, and the list does not repeat these openings. The computing section at the end of a chapter is never needed, but it helps.

- The shortest path to the milestone, Serre's theorem. Part I: Sections 1.2 to 1.6, 2.2 to 2.7 and 3.2 to 3.6. Part II: Sections 4.2 to 4.5, 5.2 and 5.5. Part III: Sections 6.2 to 6.4, 6.6 to 6.8, 8.2 and 8.3.
- The third stem $\pi_{n+3}(S^n)$. Part I: Sections 1.2 to 1.6, 1.8, 2.2 to 2.8 and 3.2 to 3.6. Part II: Sections 4.2 to 4.5, 4.7, 5.2 and 5.5. Part III: Sections 6.2 to 6.4, 6.6, 6.7, 7.2 to 7.4, 7.6, 7.7, 8.2 and 8.4 to 8.7.
- The James construction and $\Omega \Sigma X$. Part I: Sections 1.2, 1.3, 1.5 to 1.8, 2.2, 2.3, 2.5, 2.6 and 3.2 to 3.7. Part III: Sections 6.2, 6.3 and 8.8.
- Postnikov towers and obstructions. Part I: Sections 1.2 to 1.6, 2.2 to 2.5, 2.7, 2.8 and 3.2 to 3.7. Part II: Sections 4.2 to 4.5, 5.2 to 5.4, 5.6 and 5.8.
- Steenrod squares and the cohomology of $K(\mathbb{Z}/2, n)$. Part I: Sections 1.2 to 1.6, 1.8, 2.2 to 2.7 and 3.2 to 3.6. Part II: Sections 4.2 to 4.5 and 4.7. Part III: Sections 6.2 to 6.4, 6.6, 7.2 to 7.4, 7.6 and 7.7.
- Simplicial sets and model categories. Part I: Sections 1.2, 1.3, 1.5, 2.2, 3.2 and 3.3. Part IV: Sections 9.2 to 9.8.
- Spectra and the stable homotopy category. Part I: Sections 1.2 to 1.6, 1.8, 2.2 to 2.7 and 3.2 to 3.6. Part II: Sections 4.2 to 4.5 and 4.7. Part III: Sections 6.2 to 6.4, 6.6, 7.2 to 7.4 and 7.7. Part IV: Sections 10.2 to 10.4 and 10.6 to 10.8.
- The Adams spectral sequence and the stems $0$ to $6$. Part I: Sections 1.2 to 1.6, 1.8, 2.2 to 2.8 and 3.2 to 3.6. Part II: Sections 4.2 to 4.5, 4.7, 5.2 and 5.5. Part III: Sections 6.2 to 6.4, 6.6 to 6.8, 7.2 to 7.7 and 8.2 to 8.7. Part IV: Sections 10.2 to 10.7 and 11.2 to 11.7.
- A course of one semester. Part I: Sections 1.2 to 1.8, 2.2 to 2.8 and 3.2 to 3.8. Part II: Sections 4.2 to 4.8 and 5.2 to 5.5.
