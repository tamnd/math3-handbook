---
title: Are you ready?
---

This test checks the skills that this book uses from F6 Category Theory, A8 Representations of Finite Groups, A6 Modules, A2 Advanced Linear Algebra and A3 Groups. It has 15 questions. Do them with a pencil and no computer. Most people need about 60 minutes. The answers are at the back of the book, in @sec:f14-answers, and each answer names the section that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 1, 2, 4, 5 and 7 are needed for Chapter 1, and Question 15 for Chapter 5. Questions 13 and 14 are needed for Chapter 6, and Question 3 for Chapter 7. Questions 6 and 12 are needed for Chapter 8. Questions 8 to 10 are needed for Chapter 9, and Question 11 for Chapter 12.

## Categories

1. A group $G$ is a category $\mathsf{B}G$ with one object. What is a functor from $\mathsf{B}G$ to the category of vector spaces over a field $K$? What is a natural transformation between two such functors? When is it an isomorphism?
2. For each abelian group $A$ let $\eta_A \colon A \to A$ be a homomorphism, such that the family is natural in $A$. Show that there is an integer $n$ with $\eta_A(x) = n x$ for all $A$ and all $x \in A$.
3. Let $X$ be a set with 2 elements and $Y$ a set with 3 elements. How many natural transformations are there from the functor $\operatorname{Hom}(X, -)$ to the functor $\operatorname{Hom}(Y, -)$ on sets? Is one of them an isomorphism?
4. The functor that sends a set $X$ to the vector space $K X$ with basis $X$ is left adjoint to the forgetful functor $U$. Describe the unit and the counit. Write the two triangle identities, and check each of them on elements.
5. In a monoidal category there are two routes of associators from $((A \otimes B) \otimes C) \otimes D$ to $A \otimes (B \otimes (C \otimes D))$. Which objects does each route visit? How many associators does each route use? What does the pentagon say?
6. A group $G$ acts on a set $X$ from the right and on a set $Y$ from the left. Describe the coend of the functor $(\ast, \ast) \mapsto X \times Y$ on $\mathsf{B}G$ as a quotient of $X \times Y$. How many elements does it have if $G$ has two elements and both $X$ and $Y$ are $\{1, 2\}$ with the swap?

## Representations

7. Let $V$ and $W$ be representations of a group $G$ over a field $K$. How does $g \in G$ act on $V \otimes W$, on the dual space $V^*$ and on $\operatorname{Hom}(V, W)$? Why does the inverse of $g$ occur in the action on $V^*$? Which elements of $\operatorname{Hom}(V, W)$ does $G$ fix?
8. The irreducible characters of $S_3$ over $\mathbb{C}$ have on the classes of $1$, $(1\,2)$ and $(1\,2\,3)$ the values $(1, 1, 1)$, $(1, -1, 1)$ and $(2, 0, -1)$. Let $V$ be the representation of dimension 2. Decompose $V \otimes V$ and $V \otimes V \otimes V$.
9. The group $\{1, g\}$ of order 2 acts on $K^2$ by $g \mapsto \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$, where $K$ has characteristic 2. Find all invariant subspaces. Why does this not contradict Maschke's theorem? Which step of its proof fails?
10. Let $\chi$ be the irreducible character of degree 2 of the group $D_4$ of order 8. It is $2$ at $1$, $-2$ at the half turn, and $0$ elsewhere. The group $Q_8$ has a character with the same values, with $-1$ in place of the half turn. Compute $\frac18 \sum_g \chi(g^2)$ for both groups. What do the two numbers say?
11. List the partitions of 4. Find the degree of the irreducible representation of $S_4$ for each of them by the hook length formula, and check the sum of the squares. What is the restriction to $S_3$ of the representation that belongs to $(3, 1)$?

## Modules and tensor products

12. Compute $\mathbb{Z}/4 \otimes_{\mathbb{Z}} \mathbb{Z}/6$. Then tensor the injective map $\mathbb{Z} \to \mathbb{Z}$, $x \mapsto 2 x$, with $\mathbb{Z}/2$. Is the result injective? What kind of exactness does the functor $- \otimes_{\mathbb{Z}} \mathbb{Z}/2$ have?
13. Let $K$ be a field and $A = K[x]/(x^2)$. Find all submodules of the $A$-module $A$, and its length. Is $A$ a semisimple ring? Is the module $K = A/(x)$ projective?
14. Let $V$ be the space $K^2$ with the standard basis $\mathbf{e}_1, \mathbf{e}_2$ and the dual basis $\mathbf{e}^1, \mathbf{e}^2$. Which linear map $V \to V$ belongs to the element $\mathbf{e}_1 \otimes \mathbf{e}^1 + \mathbf{e}_2 \otimes \mathbf{e}^2$ of $V \otimes V^*$? Why does this element not depend on the basis? Let $f$ have the matrix $\begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$. Write $f$ as an element of $V \otimes V^*$ and compute its trace by contraction. What is the trace of $f \otimes f$?

## Generators and relations

15. A group has the generators $s$, $t$ and the relations $s^2 = 1$, $t^2 = 1$ and $s t s = t s t$. Show that it has at most 6 elements and that it is isomorphic to $S_3$. Now drop the relations $s^2 = 1$ and $t^2 = 1$. Show that the new group is infinite.
