---
title: Are you ready?
---

This test checks the skills that this book uses from N3 Real Analysis and F3 Set Theory. It has 15 questions. Do them with a pencil and no computer. Most people need about 50 minutes. The answers are at the back of the book, in @sec:g1-answers, and each answer names the section of N3 or F3 that teaches the skill. In the questions, $\mathbb{R}$ and $\mathbb{R}^2$ have their usual metrics.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 1 to 6 are needed from Chapter 1 on. Questions 7 to 10 are needed for Chapters 4 and 5, and questions 11 and 12 for Chapter 11. Questions 13 to 15 are needed for Chapters 5, 6, 8 and 9.

## Open and closed sets

1. Which of the sets $[0, 1)$, $(0, 1)$, $\mathbb{Z}$, $\mathbb{Q}$ and $\{1/n : n \ge 1\} \cup \{0\}$ are open in $\mathbb{R}$, and which are closed? Then prove that in a metric space, a union of open sets is open and an intersection of two open sets is open.
2. Let $A = \{(x, y) : x^2 + y^2 < 1\} \cup \{(2, 0)\}$ in $\mathbb{R}^2$. Find the closure, the interior and the boundary of $A$. Which point of $A$ is isolated?
3. Prove that a subset $F$ of a metric space is closed if and only if the limit of each convergent sequence of points of $F$ lies in $F$.
4. In the subspace $[0, 2]$ of $\mathbb{R}$, is the set $[0, 1)$ open? Is it open in $\mathbb{R}$? State how the open sets of a subspace $Y$ of a metric space $X$ come from the open sets of $X$.

## Continuity

5. Prove that a map $f \colon X \to Y$ of metric spaces is continuous if and only if $f^{-1}(V)$ is open in $X$ for each open set $V$ of $Y$. Then let $g \colon [0, 2\pi) \to \mathbb{R}^2$ with $g(t) = (\cos t, \sin t)$. Show that $g$ is a continuous bijection onto the unit circle, and that its inverse is not continuous at the point $(1, 0)$.
6. On $\mathbb{R}^2$ let $d_1(p, q) = |p_1 - q_1| + |p_2 - q_2|$ and $d_\infty(p, q) = \max(|p_1 - q_1|, |p_2 - q_2|)$. Prove that $d_\infty \le d_1 \le 2 d_\infty$, and conclude that the two metrics have the same open sets.

## Compactness and connectedness

7. Which of the sets $[0, 1] \cap \mathbb{Q}$, the unit circle of $\mathbb{R}^2$, $\{1/n : n \ge 1\} \cup \{0\}$ and $[0, \infty)$ are compact? Give an open cover of $(0, 1]$ with no finite subcover.
8. Prove that a continuous map $f \colon K \to \mathbb{R}$ on a compact metric space $K$ takes a largest value.
9. Prove that $\mathbb{R} \setminus \{0\}$ is not connected. Use the fact that $[0, 1]$ is connected to prove the intermediate value theorem for a continuous map $f \colon [0, 1] \to \mathbb{R}$.
10. Let $S = \{(x, \sin(1/x)) : 0 < x \le 1\}$ and let $T = S \cup (\{0\} \times [-1, 1])$. Is $T$ connected? Is $T$ path-connected? You may quote the results of N3.

## Completeness and the Baire theorem

11. Which of $(0, 1)$, $[0, 1]$, $\mathbb{Q}$ and $\mathbb{Z}$ are complete? Find a homeomorphism from $(0, 1)$ onto $\mathbb{R}$. What does it show about completeness?
12. State the Baire category theorem for complete metric spaces. Use it to prove that $\mathbb{Q}$ with its usual metric is not complete. (Write $\mathbb{Q}$ as a union of countably many closed sets with empty interior.)

## Ordinals, cardinals and choice

13. Which of the ordinals $5$, $\omega$, $\omega + 3$, $\omega \cdot 2$ and $\omega_1$ are successor ordinals, and which are limit ordinals? Let $\alpha_0, \alpha_1, \alpha_2, \dots$ be countable ordinals. Prove that their supremum is below $\omega_1$, and say where the proof uses the axiom of choice.
14. A family $\mathcal{A}$ of subsets of a set $X$ has the finite intersection property when each intersection of finitely many members of $\mathcal{A}$ is nonempty. State Zorn's lemma. Use it to prove that each family with the finite intersection property is contained in a maximal family with the finite intersection property.
15. Let $\mathfrak{c} = 2^{\aleph_0}$. Find the cardinal of $\mathbb{R}$, of $\mathbb{R}^2$, of the set of all subsets of $\mathbb{R}$, and of the set of continuous maps from $\mathbb{R}$ to $\mathbb{R}$. Which of them is larger than $\mathfrak{c}$?
