---
title: How to use this book
---

Some classes of algebras are defined by identities, that is, by equations that hold for all values of the variables. The abelian groups are the groups that satisfy $x y = y x$. Other classes have no such definition. No list of identities defines the fields, nor the cyclic groups. How can you tell the two kinds apart?

The table has six classes. A group is an algebra with a product, an inverse and a unit, so its subalgebras are its subgroups. A ring has $+$, $-$, $\cdot$, $0$ and $1$, so a subring contains 1. The three middle columns ask three questions. Is a subalgebra of a member again a member? Is a homomorphic image of a member again a member? Is a product of members again a member?

| Class | Subalgebras | Images | Products | Defined by identities |
| --- | --- | --- | --- | --- |
| abelian groups | yes | yes | yes | yes: $x y = y x$ |
| groups with $x^2 = 1$ for all $x$ | yes | yes | yes | yes: $x x = 1$ |
| distributive lattices | yes | yes | yes | yes: the distributive law |
| cyclic groups | yes | yes | no: $\mathbb{Z}/2 \times \mathbb{Z}/2$ | no |
| finite groups | yes | yes | no: infinitely many factors | no |
| fields | no: $\mathbb{Z}$ in $\mathbb{Q}$ | no: the ring with one element | no: $\mathbb{Q} \times \mathbb{Q}$ | no |

In each row the last column says "yes" exactly when the three middle columns say "yes". This is the milestone of the book, the theorem that Garrett Birkhoff published in 1935. A class of algebras is defined by identities exactly when it is closed under homomorphic images, subalgebras and products. Chapter 7 proves it for algebras of every kind.

One idea runs through the book. The family of all sets that are closed under a rule forms a lattice. Two maps between two kinds of objects, each of which reverses inclusion, make two lattices mirror images of each other. The book uses this idea four times. It uses it for closed sets and closure operators in Chapter 1, and for elements and prime filters in Chapters 2 to 4. It uses it for classes of algebras and sets of identities in Chapter 7, and for operations and relations in Chapters 10 to 12. @fig:a14-chapter-graph shows the twelve chapters and how they depend on each other.

::: figure fig:a14-chapter-graph {fig=a14-front-chapter-graph width=0.95}
The twelve chapters of this book, with short titles. The boxes of each part share a color, and the thick frame marks Chapter 7, which has the milestone. An arrow from one chapter to another says that the second chapter uses the first. A chapter can also use a chapter from which a path of arrows leads to it, and no arrow is drawn for such a use. A chapter often needs only a few sections of an earlier one, and the reading paths below take this into account.
:::

## Why read it

A lattice is an ordered set in which each two elements have a least upper bound and a greatest lower bound. The subgroups of a group form a lattice, and so do the ideals of a ring, the closed sets of a space and the theories of a logic. Universal algebra studies the things that groups, rings, lattices and Boolean algebras have in common. It proves the isomorphism theorems once for all of them. Then it asks which classes of algebras an equation can describe, and which operations a set of relations allows.

The book starts with the order. Part I has lattices, closure operators and fixed points, the modular and the distributive laws, and the dualities of Stone and Priestley. These dualities turn a Boolean algebra or a distributive lattice into a space. Ordered groups and Hölder's theorem close Part I. Part II builds universal algebra up to the theorem of Birkhoff and the conditions of Mal'cev and Jónsson. Part III has clones of operations, the Galois connection between operations and relations, and Post's lattice of the clones on two elements. A22 Constraint Satisfaction starts from Part III.

When you finish the book, you can:

- move between a lattice as an ordered set and as an algebra, and find the fixed points of a monotone map;
- recognize closure operators and algebraic lattices, and build the lattice of closed sets of a polarity;
- decide whether a lattice is modular or distributive by its sublattices, and represent each distributive lattice by sets;
- go from a Boolean algebra to its Stone space and back, and from a distributive lattice to its Priestley space and back;
- prove Hölder's theorem, and say which groups admit an order;
- prove the isomorphism theorems once for all algebras, and write an algebra as a subdirect product of subdirectly irreducible algebras;
- prove Birkhoff's theorem and the completeness of equational logic, and decide whether a class is a variety;
- prove the characterizations of Mal'cev and Jónsson by terms, and use Jónsson's lemma to find the subvarieties of a variety;
- compute the clone of an algebra and its invariant relations, and pass between them;
- prove Taylor's theorem in its form with identities of height one, which A22 uses;
- prove Post's criterion for complete sets of operations, read Post's lattice, and prove that a set with three elements has continuum many clones.

## Who this book is for

The book is for students in the first or second year of a graduate program who have finished A4 Rings, F2 Logic and G1 Topology. Students of algebra, of logic and of computer science can all use it. Adults who study at home can use it too, since every exercise has a solution. A22 Constraint Satisfaction starts from this book.

You need these parts of earlier books.

- From A4: ideals and ring homomorphisms in Sections 1.5 and 1.6, and quotient rings and the isomorphism theorems in Chapter 2. Also maximal ideals by Zorn's lemma in Section 2.5, and the Chinese remainder theorem in Chapter 7.
- From A3: normal subgroups and quotient groups in Sections 3.3 and 3.4, and the isomorphism theorems for groups in Sections 3.5 and 3.6. Also the lattice of subgroups in Section 2.7.
- From F2: Boolean algebras in Sections 2.3 and 2.4, with filters, ultrafilters and Stone's theorem in Sections 2.5 and 2.6. First-order languages, terms, structures and substructures are in Chapter 5. Ultraproducts and Łoś's theorem are in Section 8.3.
- From G1: compact spaces and Hausdorff spaces in Sections 5.1 and 5.2, products in Section 3.2, and Tychonoff's theorem and the Cantor cube in Sections 9.1 and 9.4. Chapters 3, 4 and 10 need them, and the other chapters do not.
- From F1: relations, equivalence relations, partitions, partial orders and least upper bounds in Chapter 6.
- From F3: Zorn's lemma in Section 7.3, ordinals in Chapter 3, and transfinite recursion in Chapter 4.
- From N1: the completeness of the real numbers in Section 1.3, and the density of the rationals in Section 1.4.

You do not need category theory or model theory beyond F2. Some sections name the language of categories, but no proof needs it. If a proof uses one more fact from an earlier book, the text names its place. Take the test @sec:a14-are-you-ready first. It takes about 60 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A question with small examples, such as the subgroups of a small group or the operations on $\{0, 1\}$. You can check the facts by hand or with a few lines of a program. The chapter explains the answer.
2. Goals: what you can do after the chapter.
3. The sections. A general notion is first seen on an example that you can compute by hand. Then come the definitions, the theorems with full proofs, and more examples. A long proof starts with its plan in four lines.
4. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
5. Programs. They are written in the language Go, in the folder `examples/A14` of the source of the book, with tests that check the numbers of the text. Each chapter has one package. The package of Chapter 1 lists the closure systems on a small set, finds least fixed points, and builds the cuts of a finite ordered set.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib has lattices, complete lattices, the fixed point theorem of Knaster and Tarski, closure operators, Galois connections and the completion by cuts. In December 2026 we did not find clones or varieties of algebras in Mathlib. Mathlib defines Priestley spaces (`PriestleySpace`) but not Priestley duality. A search of Mathlib at commit fc4f59e found no Hölder theorem for ordered groups. So many theorems of this book still wait for a formal proof. Each chapter has one exercise in Lean.
7. Notes: the history of the ideas, where they go in later mathematics, and other books.
8. A summary.
9. Between 15 and 18 exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) mark a longer problem that goes in steps to a theorem beyond the text. Every exercise has a solution.

## Three kinds of statements

A few theorems of this subject need long proofs from other sources, and some questions are still open. So the book sorts its statements into three kinds.

- Most theorems have a complete proof here, or in an earlier book that the text names.
- Some theorems are stated without a proof. The text marks them with the word "stated", names the source, and says at this place that the book does not prove them. No proof of this book rests on such a theorem. Rosenberg's list of the maximal clones in Section 10.7 and the whole of Post's lattice in Section 12.5 are examples.
- Some questions are open. The word "open" always has a date. A result that exists only as a preprint is called a claim. The text gives its date, and no proof uses it.

## How to read

Test each theorem on small cases. The book uses the same examples again and again, so that you know them well.

- The chains 2, 3 and 4, where the chain $n$ has $n$ elements in one line.
- The square $2 \times 2$, the diamond $M_3$ and the pentagon $N_5$. The last two are the lattices with five elements that are not distributive.
- The divisors of 60, ordered by divisibility.
- The 15 partitions of a set with four elements.
- The 6 subgroups of the symmetric group $S_3$, and the 10 subgroups of the dihedral group of order 8.
- The Boolean algebras with at most 16 elements.
- The group $\mathbb{Z}$ and its quotients, and the lattices of congruences of all these examples.
- The clones of operations on $\{0, 1\}$.

Three habits help. First, draw the Hasse diagram of a small lattice before you read a theorem about it. The larger element is higher, and each figure names the least and the largest element. Second, test each statement on the border cases: the algebra with one element, the chain 2, a set with no operations, and a product of two copies of an algebra. Third, write out each identity with its variables. From Chapter 7 on, the sign $\approx$ marks an identity, which holds for all values of its variables. The sign $=$ says that two elements are equal.

An algebra has a nonempty universe, as a structure of F2 has, and the algebra with one element is an algebra. F2 requires $0 \neq 1$ in a Boolean algebra. From Section 3.2 on, this book also counts the Boolean algebra with one element, since each class defined by identities contains an algebra with one element. Each result of F2 that the book cites is used only for Boolean algebras with $0 \neq 1$. A lattice need not have a least or a largest element. A bounded lattice has both, and a homomorphism of bounded lattices keeps them.

## Notation

$L$ and $M$ are lattices, and $K$ is always a class of algebras. The join and the meet of two elements are $a \vee b$ and $a \wedge b$, as in F2 for Boolean algebras. The join and the meet of a set $S$ are $\bigvee S$ and $\bigwedge S$. The least and the largest element are 0 and 1, when they exist. The chain with $n$ elements is written $n$, without bold, and the text says "the chain 3" at its first use in a section. The diamond and the pentagon are $M_3$ and $N_5$. Burris and Sankappanavar write $M_5$ for the diamond, and Section 2.2 says so again. The principal down-set and up-set of $a$ are $\mathord{\downarrow} a$ and $\mathord{\uparrow} a$. The interval $[a, b]$ is the set of the $x$ with $a \le x \le b$.

A closure operator is $C$ or $\operatorname{cl}$. G1 writes the closure of a set in a space with a bar, and Section 1.6 says that it is one closure operator among many. The subalgebra generated by a set $X$ is $\operatorname{Sg}(X)$. The lattice of congruences of an algebra $A$ is $\operatorname{Con} A$, and $\operatorname{Cg}(a, b)$ is the congruence generated by one pair. The least and the largest congruence are $\Delta_A$ and $\nabla_A$. The quotient is $A/\theta$, and $a/\theta$ is the class of $a$. F1 writes $[a]$ for the same class, and Section 6.4 says so.

The relational product $\theta \circ \varphi$ is first $\theta$, then $\varphi$: a pair $(a, c)$ is in it when $a \mathrel{\theta} b$ and $b \mathrel{\varphi} c$ for some $b$. A3 composes maps in the other order, and Chapter 8 says so once. The class operators are $H$, $S$, $P$ and $P_u$ for images, subalgebras, products and ultraproducts. The variety generated by $K$ is $V(K)$. The term algebra over a set $X$ of variables is $T(X)$, and $F_K(X)$ is the free algebra of $K$ over $X$. An identity is $s \approx t$. The identities of $K$ are $\operatorname{Id} K$, and the models of a set $\Sigma$ of identities are $\operatorname{Mod} \Sigma$. The term operation of a term $t$ on $A$ is $t^A$.

The clone of an algebra $A$ is $\operatorname{Clo}(A)$, and its part of arity $n$ is $\operatorname{Clo}_n(A)$. The clone of all operations on a set $A$ is $O_A$, and the clone of the projections is $P_A$. The polymorphisms of a set $\Gamma$ of relations are $\operatorname{Pol} \Gamma$, and the invariant relations of a set $F$ of operations are $\operatorname{Inv} F$. In this book $\operatorname{Pol}$ never means polynomials. The Stone space of a Boolean algebra $A$ is $S(A)$, and the Priestley space of a distributive lattice $L$ is $X(L)$. The positive cone of an ordered group $G$ is $G^+$.

A reference such as "A4, Section 2.2" points to a section of A4.

## The three parts

Part I, Chapters 1 to 5, has lattices and order. Chapter 1 gives the two definitions of a lattice, proves the fixed point theorem of Knaster and Tarski, and builds lattices from closure operators and polarities. Chapter 2 proves the criteria of Dedekind and Birkhoff for modular and distributive lattices, and represents each distributive lattice by sets. Chapter 3 proves Stone's duality between Boolean algebras and compact Hausdorff spaces with a base of clopen sets. Chapter 4 extends it to distributive lattices with Priestley's duality. Chapter 5 orders groups and proves Hölder's theorem: each Archimedean ordered group is isomorphic, as an ordered group, to a subgroup of the real numbers.

Part II, Chapters 6 to 9, has universal algebra. Chapter 6 proves the isomorphism theorems for all algebras and Birkhoff's theorem on subdirect products. Chapter 7 builds free algebras and proves the milestone, with the completeness of equational logic. Chapter 8 proves Mal'cev's theorem on varieties whose congruences permute. Chapter 9 proves Jónsson's lemma and the theorem of Baker and Pixley.

Part III, Chapters 10 to 12, has clones and relations. Chapter 10 defines clones and polymorphisms and proves Taylor's theorem. Chapter 11 works on a finite set. It proves that the maps Pol and Inv match the clones with the sets of relations that are closed under definitions by primitive positive formulas. Chapter 12 proves Post's criterion and draws Post's lattice of the clones on $\{0, 1\}$.

## Reading paths

You can read the book in order. The paths below are shorter. Each path holds every section that the proofs of its sections use, and the program of @fig:a14-chapter-graph checks this section by section. The paths leave out the first section of each chapter, which has the opening question. Read it too: it needs nothing, and it says why the chapter exists.

- The shortest path to the milestone: Sections 1.2 to 1.4, 1.6 to 1.8, 6.2 to 6.5 and 7.2 to 7.6.
- Lattices and duality: Chapters 1 to 4.
- Ordered groups: Sections 1.2 to 1.4 and 2.2 to 2.5, and Chapter 5.
- The way to A22: Sections 1.2 to 1.4, 1.6 to 1.8, 2.2, 6.2 to 6.6, 7.2 to 7.6 and 7.8. Then come Sections 8.2, 8.3, 8.5, 9.2, 9.7, 10.2 to 10.6 and 11.2 to 11.6.
- A course of one semester: Chapters 1, 2, 6 and 7, then Sections 8.2, 8.3, 8.5, 9.2 to 9.4 and 10.2 to 10.6. Chapter 12 can be read at the end without a lecture.
