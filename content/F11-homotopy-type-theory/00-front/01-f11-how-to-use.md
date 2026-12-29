---
title: How to use this book
---

Two things can be equal in more than one way. Take the type $\mathbf{2}$ with its two elements $0_{\mathbf{2}}$ and $1_{\mathbf{2}}$. It is equal to itself by the identity map, and also by the map that exchanges the two elements. In this book both maps give equalities of $\mathbf{2}$ with itself, and the two equalities are different. The table counts the equalities in five cases.

| What is equal to what | Equalities | Chapter |
| --- | --- | --- |
| The type $\mathbf{2}$ and itself | 2 | 4 |
| The type $\mathrm{Fin}(3)$ and itself | 6 | 4 |
| The point $\mathrm{base}$ of the circle $S^1$ and itself | one for each integer | 8 |
| The constant loop at a point of the sphere $S^2$ and itself, up to a path | one for each integer | 9 |
| The constant $(n-1)$-fold loop at a point of $S^n$ and itself, for $n \ge 1$, up to a path (for $n = 1$ it is the point) | one for each integer | 10 |

The first two rows come from the univalence axiom of Chapter 4: an equality of two types is an equivalence between them. The type $\mathrm{Fin}(3)$ has three elements, and it has $3 \cdot 2 \cdot 1 = 6$ equivalences with itself. The other rows are theorems about types that behave as spaces. In the third row a loop around the circle counts its turns, and the count can be any integer.

The last row is the milestone of this book. It comes from the Freudenthal suspension theorem. Hatcher proves this theorem for topological spaces [@hatcher2002, Section 4.2]. By the notes of the book of 2013, Lumsdaine gave its proof in type theory [@hottbook2013, Section 8.6], and Chapter 10 follows this proof. It uses parts of all nine chapters before it. @fig:f11-chapter-graph shows the twelve chapters and how they depend on each other.

::: figure fig:f11-chapter-graph {fig=f11-front-chapter-graph width=0.95}
The twelve chapters of this book, with short titles. The boxes of each part share a color, and the thick frame marks Chapter 10, which has the milestone. An arrow from one chapter to another says that the second chapter uses the first. A chapter can also use a chapter from which a path of arrows leads to it, and no arrow is drawn for such a use. A chapter often needs only a few sections of an earlier one, and the reading paths below take this into account.
:::

## Why read it

In the type theory of F7, an equality $x = y$ is a type, and its elements are proofs of the equality. F7 showed that two proofs of one equality need not be equal: the rules do not say so. Homotopy type theory reads the type $x = y$ as the type of paths from the point $x$ to the point $y$ in a space. A path between two paths is a homotopy, and so on at each level. With this reading, theorems about spaces become theorems about types, and the rules of type theory prove them.

Two additions make the reading strong. The univalence axiom says that equivalent types are equal. So each statement about a type holds for each equivalent type, and a group that is isomorphic to another group has the same properties. Higher inductive types build spaces such as the circle and the spheres from points and paths. Then a proof by induction on the circle computes its fundamental group. No real numbers and no continuous maps are in the proof. Each proof in this book is a term of type theory, and a computer can check it.

When you finish the book, you can:

- say what each rule of Martin-Löf type theory gives, and which equalities hold judgmentally;
- compute with paths, transport and paths over a path, and prove that the double loop space is commutative;
- prove that a map is an equivalence by its fibres, by an inverse, or on total spaces;
- use the univalence axiom, and prove function extensionality from it;
- find the truncation level of a type, and prove with it that a type is a set;
- define a space by a higher inductive type, and find the total space of a family over a pushout;
- use truncations and connected maps, and factor a map through its image;
- prove that the loop space of the circle is equivalent to $\mathbb{Z}$ by encode and decode, and find the loop space of a bouquet of circles;
- build the Hopf fibration, and use a long exact sequence of homotopy groups;
- follow the proof of the Freudenthal suspension theorem and compute $\pi_n(S^n)$;
- state and prove the structure identity principle, and say when a category is univalent;
- say which parts of the book are Lean theorems, which are not, and why.

## Who this book is for

The book is for students in a graduate program who have finished F7 Type Theory and G5 Algebraic Topology. Students of logic and of computer science can read it without G5, if they leave out the comparisons with spaces. Adults who study at home can use it too, since every exercise has a solution. F23 Univalent Foundations, a planned book, starts from this one.

You need these parts of earlier books.

- From F7: dependent functions and pairs in Chapter 7, inductive types and their recursors in Chapter 8, cumulative universes and the paradox of Girard in Chapter 10, and all of Chapter 11 on identity types. Chapter 1 of this book recalls the rules, and the later chapters use them from Chapter 2 on.
- From G5: homotopy and the fundamental group in Chapters 1 and 2, coverings in Chapter 4, cell complexes in Chapter 5, and simplicial homology in Section 6.3. Parts IV and V of this book compare their theorems with G5, and Chapters 8 to 10 use the pictures of G5. No proof of this book uses a theorem about topological spaces.
- From F4: terms, universes and inductive types of Lean in Chapter 2, equality and rewriting in Section 3.5, and quotients in Section 8.6. Each chapter has one exercise in Lean, and Chapter 12 uses Lean throughout.
- From A3: groups, homomorphisms, group actions with orbits and stabilizers, and free groups. Chapters 2, 4, 8, 9 and 11 use them. From A2: exact sequences, for Chapter 9.

Take the test @sec:f11-are-you-ready first. It takes about 75 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A question with small numbers, such as the ways to match a set of three points with itself, or the turns of a string around a post. You can check the facts by hand or with a few lines of a program. The chapter explains the answer.
2. Goals: what you can do after the chapter.
3. The sections. A general notion is first seen on a type that you know. Then come the definitions, the theorems with full proofs, and more examples. A long proof starts with its plan in four lines.
4. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
5. Programs. They are written in the language Go, in the folder `examples/F11` of the source of the book, with tests that check the numbers of the text. They compute with finite sets, finite groupoids and finite complexes. Such a model shows an example, and it does not prove a theorem of type theory. The text says this each time.
6. Lean. Lean is a computer program that checks every step of a proof. The equality of Lean has only one proof of each equality, so univalence contradicts Lean, as F7, Section 11.7 proves. So the Lean exercises use the parts of this book that hold in Lean too: finite types, recursion, path induction and arithmetic. Chapter 12 says which theorems of the book are theorems of Lean, and which are not.
7. Notes: the history of the ideas, where they go in later mathematics, and other books.
8. A summary, with a table of the new symbols.
9. Between 15 and 18 exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) mark a longer problem that goes in steps to a theorem beyond the text. Every exercise has a solution.

## Three kinds of statements

The book sorts its statements into three kinds.

- Most theorems have a complete proof here, or in an earlier book that the text names. Each proof says which axioms it uses. Up to Chapter 3 no proof uses an axiom. A statement of Chapters 1 to 3 that needs function extensionality has it as a named hypothesis.
- Some theorems are stated without a proof. The text marks them with the word "stated" and names the source. No proof of this book rests on such a theorem. Most of them are about models of type theory, or about spaces.
- Some questions are open. The word "open" always has a date, because this field moves fast. A result that exists only as a preprint is called a claim. The text gives its date, and no proof uses it.

Section 1.7 states the type theory of the book once: its rules, its one axiom and the schemes that make new types. All later chapters refer to it.

## How to read

Test each theorem on small types. A few of them come back in many chapters.

- The types $\mathbf{2}$, $\mathrm{Fin}(3)$ and $\mathbb{N}$.
- The group $S_3$ of the permutations of three points, and its action on the three points.
- The circle $S^1$, the figure eight, and the torus $S^1 \times S^1$.
- The spheres $S^2$ and $S^3$, and the join of two finite sets.
- The magmas and the groups with at most four elements.

Three habits help. First, keep the two kinds of equality apart. A judgmental equality $a \equiv b$ is a fact of computation, and a path $p : a = b$ is an element of a type. Each time the text says that two things are equal, it says which kind it means. Second, draw the paths. A path is an arrow from one point to another, and a homotopy is a surface between two arrows. Third, take types up to equivalence. When the text says "the type is", it gives the equivalence.

## Notation

The universes are $\mathcal{U}_0$, $\mathcal{U}_1$ and so on, and $\mathcal{U}$ is any one of them. F7 writes $\mathrm{Type}$ for a universe, and it means the same. A definition is written $a := b$, a judgmental equality $a \equiv b$, and a type of paths $x =_A y$, or $x = y$ if the type $A$ is clear. F7 writes $\mathrm{Id}_A(x, y)$ for the same type. The path of $a$ to itself is $\mathrm{refl}_a$.

The type of dependent functions is $\prod_{x : A} B(x)$, and the type of dependent pairs is $\sum_{x : A} B(x)$. In running text they are $\Pi(x : A)\, B(x)$ and $\Sigma(x : A)\, B(x)$. The projections of a pair are $\mathrm{pr}_1$ and $\mathrm{pr}_2$. The empty type is $\mathbf{0}$, the unit type $\mathbf{1}$ has the element $\star$, and $\mathbf{2}$ has the elements $0_{\mathbf{2}}$ and $1_{\mathbf{2}}$. The text writes $0$ and $1$ for them when this gives no confusion. The type $\mathrm{Fin}(n)$ has $n$ elements, with the names $0$ to $n - 1$.

For paths, $p \bullet q$ is the composite of $p$ and $q$, and $p^{-1}$ is the inverse of $p$. A map $f$ takes a path $p$ to $\mathrm{ap}_f(p)$, and $\mathrm{transport}^P(p, -)$ moves an element of $P(x)$ along $p$ to $P(y)$. A homotopy of two maps is $f \sim g$, and an equivalence of two types is $A \simeq B$. The univalence axiom has the map $\mathrm{ua}$ from equivalences to paths. The loop space of a pointed type is $\Omega A$.

The circle $S^1$ has the point $\mathrm{base}$ and the path $\mathrm{loop}$. The suspension $\Sigma A$ has the points $\mathrm{N}$ and $\mathrm{S}$ and the paths $\mathrm{merid}(a)$. The pushout of a span is $B \sqcup^A C$. The join is $A * B$, and the wedge is $A \vee B$. The spheres are $S^n$, with $S^0 := \mathbf{2}$. The truncations are $\|A\|$ and $\|A\|_n$, with the elements $|a|_n$, and $\pi_n(A)$ is the $n$-th homotopy group.

The levels of types start at $-2$: a contractible type has level $-2$, a proposition level $-1$ and a set level $0$. F7, Section 11.6 counts from $0$, and Section 5.5 gives the shift. A reference such as "F7, Section 11.2" points to a section of F7.

## The five parts

Part I, Chapters 1 to 3, has the type theory and its paths. Chapter 1 recalls Martin-Löf type theory, and states the rules and the axiom of the whole book. Chapter 2 composes paths and moves elements along them, and finds the groupoid laws. Chapter 3 defines equivalences, and proves that they are the maps with contractible fibres.

Part II, Chapters 4 and 5, adds univalence. Chapter 4 states the axiom, and proves function extensionality from it. Chapter 5 sorts types into levels: contractible types, propositions, sets, groupoids and so on. It proves the theorem of Hedberg: a type with decidable equality is a set.

Part III, Chapters 6 and 7, builds spaces from types. Chapter 6 defines the circle, suspensions and pushouts as higher inductive types, and finds the families over them. Chapter 7 makes a type into a proposition, a set or an $n$-type, and factors each map through its image.

Part IV, Chapters 8 to 10, computes homotopy groups. Chapter 8 proves that the loops of the circle are the integers. Chapter 9 classifies coverings, and builds the Hopf fibration with $\pi_3(S^2) \cong \pi_3(S^3)$. Chapter 10 proves the Freudenthal suspension theorem and $\pi_n(S^n) \cong \mathbb{Z}$ for all $n \ge 1$.

Part V, Chapters 11 and 12, uses univalence for mathematics and for Lean. Chapter 11 proves that isomorphic structures are equal, and studies univalent categories. Chapter 12 compares the book with Lean and its library Mathlib.

## Reading paths

You can read the book in order. The paths below are shorter. Each path holds every section that the proofs of its sections use, and the program of @fig:f11-chapter-graph checks this section by section. The paths leave out the first section of each chapter, which has the opening question. Read it too: it needs nothing, and it says why the chapter exists.

- The shortest path to the milestone: Sections 1.2 to 1.6, 1.8, 2.2 to 2.7, 3.2 to 3.8 and 4.2 to 4.6. Then come Sections 5.2 to 5.7, 6.2 to 6.8, 7.2 to 7.5, 7.8 and 8.2 to 8.4. Last come Sections 9.4 to 9.8 and 10.2 to 10.7.
- The circle: Sections 1.2 to 1.6, 1.8, 2.2 to 2.7, 3.2 to 3.8 and 4.2 to 4.6. Then come Sections 5.2 to 5.7, 6.2, 6.3, 6.6, 6.7, 7.2 to 7.4 and 8.2 to 8.5.
- Logic and sets: Chapters 1 to 5, Sections 6.2, 6.3 and 6.6, and Sections 7.2 to 7.7.
- Categories and structures: Chapters 1 to 5, Sections 6.2, 6.3, 7.2 and 7.3, and Chapter 11.
- A course of one semester: Sections 1.2 to 1.8, 2.2 to 2.7, 3.2 to 3.8 and 4.2 to 4.6. Then come Sections 5.2 to 5.7, 6.2 to 6.7, 7.2 to 7.5, 8.2 to 8.5, 9.4 and 9.5. Chapter 12 can be reading at home.
