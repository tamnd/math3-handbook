---
title: Are you ready?
---

This test checks the skills that this book uses from A7 Commutative Algebra, F6 Category Theory and G7 Algebraic Varieties, and from A6 in their closure. It has 15 questions. Do them with a pencil and no computer. Most people need about 45 minutes. The answers are at the back of the book, in @sec:g13-answers, and each answer names the section that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 1, 12 and 13 are needed from Chapter 1 on, Questions 2, 3 and 9 from Chapter 2 on, and Questions 10 and 11 from Chapter 4 on. Question 6 is needed for Chapter 5, and Questions 5 and 14 for Chapters 6 and 7. Questions 4 and 7 are needed for Chapter 8, Question 8 for Chapter 9, Question 15 for Chapter 10, and Question 7 again for Chapter 11.

In all questions $k$ is a field, and all rings are commutative.

## Commutative rings

1. Find all prime ideals and all nilpotent elements of $\mathbb{Z}/12$. Then do the same for $k[x]/(x^2)$.
2. Describe the ring $\mathbb{Z}[i]/(p)$ for $p = 2$, $p = 3$ and $p = 5$. How many prime ideals does it have in each case?
3. Describe the localization $\mathbb{Z}[1/6]$ of $\mathbb{Z}$ at the element 6, and its prime ideals. Next, let $f$ and $g$ generate the unit ideal of a ring $A$, and let $m$ be an element of an $A$-module $M$. Assume that $m$ goes to $0$ in $M_f$ and in $M_g$. Show that $m = 0$.
4. Let $A$ be a local ring with maximal ideal $\mathfrak{m}$, and let $M$ be a finitely generated $A$-module. The classes of $m_1, \dots, m_r$ generate $M/\mathfrak{m}M$. Show that $m_1, \dots, m_r$ generate $M$. Why does the module $\mathbb{Q}$ over $\mathbb{Z}_{(p)}$ not contradict this?
5. Let $R$ be the ring of the fractions with an odd denominator. Show that for each $x \neq 0$ in $\mathbb{Q}$, at least one of $x$ and $1/x$ lies in $R$. Find an integer $n$ such that the three entries of $2^n(3/4, 5/6, 1)$ lie in $R$ and at least one of them is a unit of $R$.
6. Find the integral closure of $\mathbb{Z}[\sqrt{5}]$ in its field of fractions.
7. Multiplication by 2 is an injective map $\mathbb{Z} \to \mathbb{Z}$. Is it still injective after you take the tensor product with $\mathbb{Z}/2$? And with $\mathbb{Q}$? Which of the $\mathbb{Z}$-modules $\mathbb{Q}$, $\mathbb{Z}/2$ and $\mathbb{Z}[x]/(2x)$ are flat?
8. Let $I$ be the ideal $(2, 1 + \sqrt{-5})$ of $\mathbb{Z}[\sqrt{-5}]$. Show that $I^2 = (2)$ and that $I$ is not a principal ideal.

## Tensor products, categories and sheaves

9. Compute $\mathbb{Z}/4 \otimes_{\mathbb{Z}} \mathbb{Z}/6$, $k[x] \otimes_k k[y]$ and $\mathbb{C} \otimes_{\mathbb{R}} \mathbb{C}$.
10. What is the pullback of two maps of sets $X \to Z$ and $Y \to Z$? What is the pullback in the opposite category of the category of commutative rings?
11. Let $F$ be the functor that sends a ring $A$ to the set of the pairs $(a, b)$ in $A^2$ with $ab = 1$. Which ring represents $F$? What are the natural transformations from $F$ to the functor that sends a ring to its set of elements?
12. For an open set $U$ of $\mathbb{R}$, let $P(U)$ be the set of the bounded continuous functions $U \to \mathbb{R}$. Is the presheaf $P$ a sheaf? What is its sheafification? How do the stalks of the two compare?
13. Let $f$ be the map from a space $X$ to a point. Describe $f_\ast\mathcal{F}$ for a sheaf $\mathcal{F}$ on $X$, and $f^{-1}G$ for a set $G$, seen as a sheaf on the point.

## Varieties

14. Let $k$ be algebraically closed, and let $C$ be the curve $xy = 1$ in $\mathbb{A}^2$. Show that the projection $(x, y) \mapsto y$ sends $C$ onto a set that is not closed in $\mathbb{A}^1$. Now put $\mathbb{A}^2$ into $\mathbb{P}^1 \times \mathbb{A}^1$, with $x$ a coordinate on $\mathbb{P}^1$. Which point does the closure of $C$ add, and what is the image of the closure?
15. Let $k$ be algebraically closed. Find the singular points of the plane curve $y^2 = x^3 - x$. Treat the case of characteristic 2 separately.
