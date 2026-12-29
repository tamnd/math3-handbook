---
title: Are you ready?
---

This test checks the skills that this book uses from F7 Type Theory, F4 Formal Mathematics, G5 Algebraic Topology, A3 Groups and A2 Advanced Linear Algebra. It has 16 questions. Do them with a pencil. Most people need about 75 minutes. The answers are at the back of the book, in @sec:f11-answers, and each answer names the section that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 1 to 5 are needed from Chapter 1 on, and Question 6 from Section 1.5 on. Questions 7 and 8 are needed for the exercises in Lean and for Chapter 12. Questions 9 to 12 are needed only for the comparisons with spaces and for Part IV. Questions 13 and 14 are needed from Section 2.8 on, Question 15 for Chapter 8, and Question 16 for Chapter 9.

## Types and terms

In Questions 1 to 6, $\mathrm{Fin}(n)$ is a type with the $n$ elements $0, 1, \ldots, n - 1$.

1. Let $f$ be a term of the type $\prod_{n : \mathbb{N}} \mathrm{Fin}(n + 1)$. What is the type of $f(3)$? Give one such $f$. Why is $f$ not a term of a type $\mathbb{N} \to \mathrm{Fin}(k)$ for one fixed $k$?
2. List the elements of the type $\sum_{n : \mathrm{Fin}(3)} \mathrm{Fin}(n + 1)$. How many are there? What are the two projections of the element $(2, 1)$, and what are their types?
3. Define the map $d : \mathbb{N} \to \mathbb{N}$ with the recursor of $\mathbb{N}$, so that $d(0) \equiv 0$ and $d(\mathrm{succ}(n)) \equiv \mathrm{succ}(\mathrm{succ}(d(n)))$. Then compute $d(2)$ step by step, and name the rule that each step uses.
4. Prove with the eliminator $J$ of the identity type that $x = y$ gives $y = x$. Give the motive, and the term for the case $\mathrm{refl}_x$. To what does your map send $\mathrm{refl}_x$?
5. Let $P : A \to \mathcal{U}$ be a family of types and let $p : a = b$ be a path in $A$. What is the type of the map $\mathrm{transport}^P(p, -)$? What is this map when $p$ is $\mathrm{refl}_a$, and why?
6. Find the smallest universe that contains the type $\mathbb{N} \to \mathcal{U}_0$, and the smallest universe that contains $\mathcal{U}_1 \times \mathbb{N}$. Why does no universe $\mathcal{U}$ have the element $\mathcal{U}$?

## Lean

7. In Lean, let `h : a = b`, with `a b : Nat`. Write a term of the type `b = a` with `Eq.rec`, and give its motive. Then write a shorter term with `▸`.
8. In Lean, let `r` be the relation on `Int` with `r m n` when `m - n` is even, and let `Q` be the quotient by `r`. How many elements does `Q` have? Which function proves `⟦1⟧ = ⟦3⟧`, and what must you give it? Which of the two maps `n ↦ n % 2` and `n ↦ n` from `Int` to `Int` gives a map out of `Q` with `Quotient.lift`?

## Spaces

9. Let $f, g : X \to \mathbb{R}^2$ be continuous maps from a space $X$. Prove that $f$ and $g$ are homotopic. Give the homotopy.
10. The fundamental group of the circle is $\mathbb{Z}$. Which integer belongs to the loop $t \mapsto e^{2\pi i \cdot 3t}$? A string goes three times around a post, then five times back, and then once forward. Which integer belongs to the loop of the string?
11. Let $p : S^1 \to S^1$ be the covering $z \mapsto z^3$. How many points has the fibre over $1$? Lift the loop $t \mapsto e^{2 \pi i t}$ to a path that starts at $1$. Where does the lift end? What is the image of the map that $p$ gives on fundamental groups?
12. Compute the simplicial homology of the boundary of a triangle: three vertices and three edges. Then add the triangle itself as a 2-simplex, and compute the homology again.

## Groups and exact sequences

13. The group $S_3$ acts on the set $\{1, 2, 3\}$. Find the orbit and the stabilizer of the point $1$. Check the orbit-stabilizer theorem on them.
14. Find the kernel of the sign homomorphism $S_3 \to \{1, -1\}$. Then find all homomorphisms from $\mathbb{Z}/3$ to $\mathbb{Z}/2$.
15. In the free group on $a$ and $b$, reduce the word $a b b^{-1} a^{-1} a b a$. Prove that $ab \ne ba$ in this group.
16. Let $i : \mathbb{R} \to \mathbb{R}^2$ be $x \mapsto (x, x)$, and let $q : \mathbb{R}^2 \to \mathbb{R}$ be $(x, y) \mapsto x - y$. Prove that the sequence $0 \to \mathbb{R} \to \mathbb{R}^2 \to \mathbb{R} \to 0$ with these maps is exact.
