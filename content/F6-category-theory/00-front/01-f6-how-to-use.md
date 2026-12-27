---
title: How to use this book
---

A3 proved that a map from the generators of a free group to a group $G$ extends to exactly one homomorphism into $G$. A4 proved that a ring homomorphism from $R$ to $S$ and a choice of an element of $S$ give exactly one ring homomorphism from $R[x]$ to $S$. G1 proved that two continuous maps into $X$ and into $Y$ give exactly one continuous map into the product $X \times Y$. Each of these was proved on its own, in its own book. They are the same statement, and this book proves it once. Category theory is the language in which "the same statement" has a precise meaning. A category has objects and arrows between them. Groups and homomorphisms form one, rings and ring homomorphisms another, spaces and continuous maps a third, and the elements of a partially ordered set with its order relation a fourth. A statement about arrows that holds in every category holds in all four. @fig:f6-chapter-graph shows the five parts of the book and how they depend on each other.

::: figure fig:f6-chapter-graph {fig=f6-front-chapter-graph width=0.95}
The thirteen chapters of this book in five parts, with short titles. Every part uses Part I, so Part I is drawn as a band under the others. An arrow from one part to another says that a chapter of the second part uses a chapter of the first. Parts III, IV and V each use Part II, and they do not use each other, so after Part II you can read them in any order.
:::

## Why read it

The same constructions return in algebra, topology and logic: products, quotients, free objects, duals, kernels, the gluing of pieces. Category theory names each of them once, by the property that makes it unique, and proves the facts about it once. The free group on a set, the abelianization of a group, the free module on a set and the Stone-Čech compactification of a space are all left adjoints. So they all preserve colimits, and one theorem replaces four proofs. The Yoneda lemma says that an object is known when you know the maps into it, and it is the reason why a universal property fixes an object up to exactly one isomorphism. Category theory is also the language of the books that come after this one. Homological algebra (A10), schemes (G13), topos theory (F10) and monoidal categories (F14) are written in it, and so is much of research mathematics. The Lean library Mathlib has a large library of category theory, with the categories of groups, rings, modules and spaces, and Chapter 13 reads it.

When you finish the book, you can:

- recognize a category, a functor and a natural transformation in algebra, topology and order, and check the axioms on a finite example;
- decide which morphisms are monomorphisms, epimorphisms and isomorphisms in Set, Grp, Ring, Top and in a poset, and use duality to halve the work;
- prove that a functor is an equivalence by proving it full and faithful and onto the objects up to isomorphism, and compute a skeleton;
- state and prove the Yoneda lemma, and use it to prove that an object with a universal property is unique up to a unique isomorphism;
- compute limits and colimits in Set, Grp, Top and in a poset, build every limit from products and equalizers, and read the products, subspaces, quotients and gluings of G1 as limits and colimits;
- find the adjoints of a functor, prove that right adjoints preserve limits, and read the free group, the abelianization, the Stone-Čech compactification and the exponential law as adjunctions;
- prove Freyd's general adjoint functor theorem and use it to get free groups and the Stone-Čech compactification without a construction;
- compute the algebras of the list, power set and ultrafilter monads, and decide by Beck's theorem whether a functor is monadic;
- do diagram chases in an abelian category: prove the five lemma and the snake lemma, and test functors for left and right exactness;
- give the monoidal structures on Set, on vector spaces and on the endofunctors of a category, and decide whether a category is cartesian closed;
- compute a Kan extension by the pointwise formula, and write a presheaf as a colimit of representable presheaves;
- check the sheaf condition, compute stalks, sheafify a presheaf, and pass between sheaves and étalé spaces;
- read and write the basic definitions of category theory in Mathlib.

## Who this book is for

The book is for students in the third year of university who have finished A4 Rings and G1 Topology. It is also for adults who learn on their own and want the language that the books after the third year are written in. It is the book of category theory of the series. A10 Homological Algebra, G13 Schemes, F10 Topos Theory, F14 Monoidal Categories and F15 History of Modern Mathematics start from it.

The book does not start from zero. Many of its examples are theorems that you already know, and the book recalls them by their labels and does not prove them again. You need the following.

- From A3 Groups: Chapter 3 on homomorphisms, quotient groups and the abelianization, Chapter 4 on group actions, Chapter 8 on free abelian groups, and Chapter 11 on free groups.
- From A4 Rings: Chapters 1 and 2 on ideals and quotient rings, Chapter 3 on fields of fractions, Chapter 5 on polynomial rings, and Chapter 8 on modules, free modules and split exact sequences.
- From A2 Advanced Linear Algebra: Chapter 2 on quotient spaces and exact sequences, Chapter 3 on the dual space, the dual map and the double dual, and Chapter 11 on the tensor product.
- From G1 Topology: Chapters 1 to 3 on spaces, continuous maps, subspaces, products and quotients, and Chapter 5 on compact spaces. You also need Chapters 8 and 9 on ultrafilters, Tychonoff's theorem and the Stone-Čech compactification, and Chapter 12 on the exponential law.
- From F3 Set Theory: Chapter 1 on classes and the fact that there is no set of all sets, and Chapters 6, 7, 9 and 11 on cardinals, Zorn's lemma, ultrafilters and universes in Lean.

Take the test @sec:f6-are-you-ready first. It takes about 45 minutes. Each answer names the section of A2, A3, A4, G1 or F3 that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each section starts with examples that you know from earlier books, and then gives definitions, theorems with full proofs, and more examples. A long proof starts with its plan in numbered steps. A proof that is a diagram chase is written as a list of numbered steps, and each step names the arrow or the square that it uses. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Some sections give an algorithm, with a program in the language Go. The programs are in the folder `examples/F6` of the source of the book, with tests that check them. They build finite categories and check their axioms, list the functors and the natural transformations between small categories, and compute limits and colimits of finite diagrams. They also find adjoints between finite posets, compute Kan extensions by the pointwise formula, and check the sheaf condition on finite spaces.
6. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
7. Notes: the history of the ideas, where they go in later mathematics, and other books.
8. A summary.
9. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from classic papers and books. Every exercise has a solution or a hint at the end of its chapter.

Boxes with the name "In Lean" stand after many statements of this book. Such a box gives the name of the statement in Lean and the statement as Lean reads it, and you can skip it. Many theorems of Chapters 1 to 12 are also proved in the Lean library Mathlib. Lean is a computer program that checks every step of a proof, and each chapter has one exercise in Lean. F1 teaches how to read Lean, from Section 1.6 on, and Chapter 13 of this book teaches how Mathlib writes categories, functors, limits and adjunctions. A few theorems of the book are stated and not proved, and the chapter says so each time. They are Mac Lane's coherence theorem, the Freyd-Mitchell embedding theorem, and the theorem of Gaifman and Hales on free complete Boolean algebras.

## How to read

Proofs are the main content of this book. Read each proof with a pencil. Before you read a proof, try to find the idea yourself for a few minutes. After you read it, close the book and write the proof again in your own words.

Category theory is abstract, and three rules help you keep it concrete.

- Find three instances of each new definition before you read the theorems about it. The book gives them, and at least two of the three come from different parts of mathematics. The parts are finite sets, groups and rings, vector spaces, topological spaces, and orders and monoids seen as small categories. Five families of examples come back in every chapter. They are Set and its part FinSet, Grp and Ab, the vector spaces $\mathrm{Vect}_K$ and the modules $R$-Mod, Top, and the categories made from one poset or one monoid. When a chapter states a theorem, test it on one of them.
- Draw the diagram. Each definition and each theorem of the book comes with a commutative diagram in a figure. Copy it, then fill it with the sets and the maps of a small example and check that the two paths around each square give the same map. The figures of the book are programs in the folder `figs/F6` that draw the diagram and check that it commutes on a finite example.
- Run the program of the chapter. The Go programs compute with categories that are small enough to check by hand, such as the divisors of 12 ordered by divisibility, with 6 objects and 18 morphisms. Do the small cases by hand first, and then compare.

## Notation

Categories are written $\mathcal{C}$, $\mathcal{D}$ and $\mathcal{E}$, objects $X$, $Y$ and $Z$, and functors $F$, $G$ and $H$. $\operatorname{Hom}(X, Y)$, or $\mathcal{C}(X, Y)$ when the category matters, is the set of morphisms from $X$ to $Y$. The composite of $f \colon X \to Y$ and $g \colon Y \to Z$ is $g \circ f$. Lean writes the same composite as $f \gg g$, in the order of the arrows, and Chapter 13 uses that form. $1_X$ is the identity morphism of $X$. $\mathcal{C}^{\mathrm{op}}$ is the opposite category, and $[\mathcal{C}, \mathcal{D}]$ is the category of functors from $\mathcal{C}$ to $\mathcal{D}$ with the natural transformations as morphisms. A natural transformation is written $\alpha \colon F \Rightarrow G$, with components $\alpha_X$.

$F \dashv G$ says that $F$ is left adjoint to $G$, and $\eta$ and $\varepsilon$ are the unit and the counit of the adjunction. $\lim$ and $\operatorname{colim}$ are the limit and the colimit of a diagram. $X \times Y$ is a product, $X \sqcup Y$ a coproduct, and $X \oplus Y$ a biproduct in an additive category. $\operatorname{Lan}_K F$ and $\operatorname{Ran}_K F$ are the left and the right Kan extension of $F$ along $K$. $\int F$ is the category of elements of a presheaf $F$. For a presheaf $F$ on a space, $F_x$ is its stalk at a point $x$, and for a continuous map $f$, $f_*$ and $f^{-1}$ are the direct and the inverse image of sheaves. The names of categories are in roman type: Set, FinSet, Grp, Ab, Ring, CRing, $\mathrm{Vect}_K$, $R$-Mod, Top, Haus and Pos. A reference such as "A3, Theorem 11.2" points to a statement of A3.

## The five parts

Part I, Chapters 1 to 4, gives the language. It starts with the categories made from groups, rings, spaces and orders, with monomorphisms, epimorphisms and duality. It goes on to functors, natural transformations, equivalences of categories and the Yoneda lemma. Part II, Chapters 5 to 7, is the core of the theory: limits and colimits, adjunctions, and the theorem that right adjoints preserve limits. It ends with Freyd's general adjoint functor theorem in Chapter 7, the main theorem of the book. Part III, Chapters 8 to 10, gives three kinds of structure on a category. They are monads and their algebras, with Beck's theorem; additive and abelian categories, with the five lemma and the snake lemma; and monoidal and cartesian closed categories. Part IV, Chapters 11 and 12, gives Kan extensions and the density theorem, and the presheaves and sheaves on a topological space. Part V, Chapter 13, reads the definitions of the book in Mathlib.

## Reading paths

You can read the book in order. The paths below are shorter, and each one leads to a group of later books. @fig:f6-chapter-graph shows which parts each part uses. Each path below contains the chapters of the earlier parts that its later chapters use.

- The core, for every reader: Chapters 1, 2, 4, 5 and 6.
- The path to homological algebra (A10): the core, then Chapters 3, 9, 11 and 12.
- The path to schemes (G13): the core, then Chapters 10 and 12.
- The path to topos theory and logic (F10): the core, then Chapters 7, 8, 10 and 12.
- The path to monoidal categories (F14): the core, then Chapters 8, 10 and 11.
- The path to formal mathematics (F7 and F24): Chapters 1, 2, 4, 5, 6 and 13.
- A course of one semester: Chapters 1 to 7 and 9.
