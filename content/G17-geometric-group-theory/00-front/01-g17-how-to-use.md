---
title: How to use this book
---

A machine has a few buttons, and for each button there is one that undoes it. The machine can be in infinitely many states. From each state the net of the buttons looks the same as from each other one. You cannot open the machine. You press buttons, and you count the number $b(n)$ of states that at most $n$ presses can reach.

Two examples show what can happen. A counter for steps to the east and to the north has $b(n) = 2n^2 + 2n + 1$, since the order of the steps does not matter. Take a machine with two buttons $a$ and $b$ and the two that undo them, and let two rows of presses give the same state only if undoing makes them equal. It has $b(n) = 2 \cdot 3^n - 1$.

Now you count, and you find $b(n) \le 1000\,n^{20}$ for each $n \ge 1$. You know nothing else, and no rule of the machine. What can you say about it?

You can say almost everything. The states form a group $G$, and $G$ has a subgroup $N$ of finite index that is nilpotent. So $N$ is built from finitely many abelian groups, each of them in the centre of what is left. This is Gromov's theorem on groups of polynomial growth, the milestone of this book. The count of the states is a rough fact about the size of balls. The theorem turns it into an exact statement of algebra. @fig:g17-chapter-graph shows the eleven chapters of the book in four parts and how they depend on each other.

::: figure fig:g17-chapter-graph {fig=g17-front-chapter-graph width=0.95}
The eleven chapters of this book, with short titles, in frames for the four parts. The shaded Chapters 1 to 3 hold the proof of the milestone. An arrow from one chapter to another says that the second chapter uses the first. A chapter also uses chapters from which a path of arrows reaches it. A chapter often uses only a few sections of a chapter that it uses, and the reading paths below take this into account. Only the arrows that no other path of arrows gives are drawn.
:::

## Why read it

Choose finitely many generators of a group. The length of an element is the least number of generators whose product it is, and so the group becomes a space with a distance. Another choice of generators changes the distance, but only by a bounded factor. What stays is the shape of the group from far away. This book asks what that shape says about the algebra.

The idea is useful in both directions. A group acts on a space, such as the hyperbolic plane, a tree or a Hilbert space, and the space tells you about the group. The fundamental group of a compact manifold is such a group, and it keeps the large shape of the universal cover. The same ideas give fast algorithms for words, sparse graphs in which no small set of edges cuts off a large part, and the split of a ball into pieces that form two balls.

When you finish the book, you can:

- draw a Cayley graph, compute lengths and balls, and read relations as loops;
- decide in simple cases whether two groups have the same shape from far away;
- compute the growth of a group, and prove Gromov's theorem;
- prove that a group is hyperbolic, solve its word problem by Dehn's algorithm, and find free subgroups by ping-pong;
- count the ends of a group, and split a group that has more than one end;
- find the structure of a group from its action on a tree;
- decide whether a group is amenable, by sets, by measures or by the norm of an operator;
- prove property (T) from a finite graph, and build expanders from it;
- use spaces of nonpositive curvature to find fixed points, axes and flat tori;
- compute with Dehn twists on a surface;
- read a right-angled Artin group from its graph.

## Who this book is for

The book is for students in the first year of a graduate program who know groups, the fundamental group and Hilbert spaces. It is also for adults who learn on their own. A25 Hyperbolic and Cubulated Groups, G18 Low-Dimensional Topology, G30 Lattices and Rigidity and G33 Diffeomorphism Groups start from it.

You do not need manifolds beyond surfaces, Lie groups or probability. You need these parts of earlier books.

- From A3 Groups: Chapters 2 to 4, 7, 8, 10 and 11. Free groups and presentations in Chapter 11 are used in every chapter, and nilpotent groups in Chapter 10 are used for the milestone.
- From G5 Algebraic Topology: Chapters 1 to 5 for the fundamental group, covering spaces, free products and the list of the compact surfaces. Chapters 6 and 11 give homology and the intersection form, which only Chapter 10 of this book uses much.
- From G3 Curves and Surfaces: Section 12.3 on the hyperbolic plane, and Sections 9.4 and 10.3 on the area of triangles and polygons.
- From N7 Functional Analysis: Chapter 2 on Hilbert spaces and Chapter 8 on the spectrum. You also need Sections 3.2, 3.4 and 4.6 on norms, dual spaces and the separation of convex sets. Sections 11.3, 11.5 and 11.6 give algebras of operators and functions of an operator. Chapters 3, 7 and 8 of this book use them, and the other chapters need little of N7.
- From N6 Measure: Section 1.6 on paradoxical sets, and Sections 12.4 and 12.5 on measures from functionals.
- From F3 Set Theory: ultrafilters in Section 9.2, for one section of Chapter 2.

The closure of this book also holds A1, A2, A4, F1, G1, N1, N2 and N3, and school volumes. Take the test @sec:g17-are-you-ready first. It takes about 60 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. An idea is first seen on the grid $\mathbb{Z}^2$, on the free group $F_2$ and on the integer Heisenberg group. Then come the definitions, the theorems with their proofs, and other examples. A long proof starts with its plan in words. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Each chapter gives algorithms with programs in the language Go. One of them is Dehn's algorithm. Others count the spheres of a group, reduce a word in an amalgam, or find the gap of the spectrum of a finite graph. The programs are in the folder `examples/G17` of the source of the book, with tests that check their numbers against exact values.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib has the word metric, free groups, amalgams, HNN extensions, the ends of a graph and Følner sequences. It has no quasi-isometry, no hyperbolic group and no property (T), so most theorems of this book still wait for a formal proof. Each chapter has one exercise in Lean. F1 teaches how to read Lean, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, many of them from the original papers. Every exercise has a solution or a hint at the end of its chapter.

The milestone has a full proof. Some other theorems are stated without proof, because their proofs need a book of their own. Examples are the theorem of Nielsen and Thurston on surfaces in Chapter 10 and the theorem of Agol in Chapter 11. The text marks each of them and says where to find its proof. When a later result rests on a stated theorem, the text says that too.

## How to read

Read with a pencil and draw. Most ideas of this book are pictures of a graph with lengths, and a proof is often a path in such a picture.

For each property of a group, ask three questions.

First, does it depend on the generators? The length of an element does. The degree of the growth does not.

Second, can you see it from far away? Two groups that are quasi-isometric look the same from far away. Each chapter says which of its properties two such groups share.

Third, what does it say about a subgroup of finite index? Such a subgroup has the same shape as the whole group. So many theorems of this book find a good subgroup of finite index and not a good group.

A few groups come back in many chapters. Test each new theorem on them.

- The grid $\mathbb{Z}^2$, which is flat.
- The free group $F_2$, whose Cayley graph is a tree.
- The integer Heisenberg group $H(\mathbb{Z})$, the group of the integer matrices of size 3 with ones on the diagonal and zeros below it. Its balls grow as $n^4$, although it has only three coordinates.
- The lamplighter group $L_2 = \mathbb{Z}/2 \wr \mathbb{Z}$. Think of a man who walks along a street and switches lamps.
- The group $BS(1, 2) = \langle a, t \mid tat^{-1} = a^2 \rangle$, in which the element $a^{2^n}$ has a length of about $2n$.
- The fundamental group of the closed oriented surface of genus 2, which looks like the hyperbolic plane from far away.

## Notation

$G$ is a group and $S$ a finite set of generators. $|g|$ is the word length of $g$, and $d(g, h) = |g^{-1}h|$ is the word metric. $\mathrm{Cay}(G, S)$ is the Cayley graph, with an edge from $x$ to $xs$ for each $s$ in $S$. $B(n)$ is the ball of radius $n$ around 1, and $b(n)$ is the number of its elements. $F_n$ is the free group of rank $n$, and $a$ and $b$ are the generators of $F_2$.

Three conventions hold in the whole book. Groups act from the left. A path in the Cayley graph that starts at $g$ and reads the word $w$ ends at $gw$. The commutator is $[x, y] = xyx^{-1}y^{-1}$, as in A3. Books differ in all three.

A quasi-isometry has two constants $L \ge 1$ and $C \ge 0$. $\delta$ is the constant of a hyperbolic space, and $\partial X$ is its boundary. For a set $A$ of vertices, $\partial A$ is the set of the edges that leave $A$. $A *_C B$ is an amalgamated product. The averaging operator, also written $A$, sends a function $f$ on $G$ to the function whose value at $x$ is the mean of the numbers $f(xs)$ for $s$ in $S$. $S_g$ is the closed oriented surface of genus $g$, and $T_a$ is the Dehn twist about a curve $a$. A reference such as "G5, Section 4.6" points to a section of G5.

## The four parts

Part I, Chapters 1 to 3, turns a group into a space. Chapter 1 defines the word metric and studies relations as loops. Chapter 2 says when two spaces have the same shape from far away, and it proves that a group has the shape of each good space on which it acts. Chapter 3 counts the elements of balls and proves the milestone.

Part II, Chapters 4 to 6, is about groups that are like trees. In Chapter 4 the triangles of a group are slim, as in the hyperbolic plane. Chapter 5 counts the ways to go to infinity, and it finds a tree on which a group with many ends acts. Chapter 6 reads the structure of a group from its action on a tree.

Part III, Chapters 7 and 8, uses analysis on groups. Chapter 7 studies amenable groups, in which some finite sets have a small boundary for their size. Chapter 8 studies property (T), which is at the other end: an infinite group with this property is never amenable. Its finite quotients are expanders.

Part IV, Chapters 9 to 11, is about nonpositive curvature and surfaces. Chapter 9 defines nonpositive curvature by triangles, without any derivative. Chapter 10 studies the maps of a surface to itself up to isotopy. Chapter 11 glues cubes, and it finds groups whose subgroups you can read from a finite graph.

## Reading paths

You can read the book in order. The paths below are shorter. Each path holds the sections that its definitions and proofs use, and the program of @fig:g17-chapter-graph checks this section by section. A few examples and remarks cite other sections, and you can skip them.

- The milestone: Sections 1.1 to 1.4, 1.6, 1.7, 2.1, 2.2 and 3.1 to 3.8.
- The path to A25 Hyperbolic and Cubulated Groups: Chapters 1, 2, 4, 5, 6, 9 and 11.
- The path to G18 Low-Dimensional Topology: Chapters 1, 2, 4, 5, 6 and 10.
- The path to G30 Lattices and Rigidity: Chapters 1 to 3, Sections 5.1 to 5.7 and 6.1 to 6.8, and Chapters 7 to 9.
- The path to G33 Diffeomorphism Groups: Chapters 1 and 2, Sections 4.1 to 4.6 and 6.1 to 6.6, and Chapter 10.
- Groups on trees: Chapters 1, 2, 5 and 6.
- Analysis on groups: Sections 1.1 to 1.4, 1.6 to 1.8, 2.1, 2.2, 3.1 to 3.5 and 3.9, and Chapter 7. Then Sections 6.1 to 6.6 and 6.8, and Chapter 8.
- A course of one semester: Chapter 1, and Sections 2.1 to 2.6, 3.1 to 3.4 and 3.9. Then Sections 4.1 to 4.6, 5.1 to 5.4, 6.1 to 6.6 and 7.1 to 7.5.
