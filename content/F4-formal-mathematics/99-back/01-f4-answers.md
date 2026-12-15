---
title: Answers to the test
---

## Are you ready?

These are the answers to @sec:f4-are-you-ready at the start of the book. After each answer, the brackets name the section of F1 or A1 that teaches the skill. If you missed a question, read that section, and then do the question again.

1. Yes. The statement $\neg q \to \neg p$ is the contrapositive of $p \to q$, and the two are logically equivalent. So whenever $p \to q$ is true, $\neg q \to \neg p$ is true, and the implication between them is true in all four rows of the truth table. (F1, Sections 1.4 and 1.5.)
2. There is an $\varepsilon > 0$ such that for every $N$ there is an $n \ge N$ with $|a_n| \ge \varepsilon$. (F1, Section 2.3.)
3. Let $n$ be odd, so $n = 2k + 1$ for an integer $k$. Then $n^2 = 4k^2 + 4k + 1 = 2(2k^2 + 2k) + 1$, and $2k^2 + 2k$ is an integer, so $n^2$ is odd. (F1, Section 3.2.)
4. For $n = 1$ both sides are 1. Suppose that $1 + 3 + \dots + (2n - 1) = n^2$ for some $n \ge 1$. Add the next odd number $2(n + 1) - 1 = 2n + 1$ to both sides. The right side becomes $n^2 + 2n + 1 = (n + 1)^2$, which is the claim for $n + 1$. By induction, the claim holds for every $n \ge 1$. (F1, Section 7.2.)
5. $1! = 1 \cdot 0! = 1$, $2! = 2 \cdot 1! = 2$, $3! = 3 \cdot 2! = 6$ and $4! = 4 \cdot 3! = 24$. The recursion theorem says that a start value and a rule for the next value give exactly one function on the natural numbers. (F1, Sections 7.5 and 11.1.)
6. Let $x \in A \cap (B \cup C)$. Then $x \in A$, and $x \in B$ or $x \in C$. In the first case $x \in A \cap B$, and in the second case $x \in A \cap C$, so $x$ is in the union of the two. For the other inclusion, let $x \in (A \cap B) \cup (A \cap C)$. In both cases $x \in A$, and $x$ is in $B$ or in $C$, so $x \in A \cap (B \cup C)$. The two sets have the same elements, so they are equal. (F1, Sections 4.2 and 4.4.)
7. The image is $f([-1, 2]) = [0, 4]$, since $x^2$ takes all values from 0 (at $x = 0$) to 4 (at $x = 2$) on the interval. The preimage is $f^{-1}([1, 4]) = [-2, -1] \cup [1, 2]$. The function is not injective, since $f(-1) = f(1)$. (F1, Sections 5.2 and 5.4.)
8. Let $f : A \to B$ and $g : B \to C$ be injective, and suppose that $g(f(x)) = g(f(y))$. Since $g$ is injective, $f(x) = f(y)$. Since $f$ is injective, $x = y$. So $g \circ f$ is injective. (F1, Sections 5.3 and 5.4.)
9. Reflexive: 3 divides $a - a = 0$. Symmetric: if $a - b = 3k$, then $b - a = 3(-k)$. Transitive: if $a - b = 3k$ and $b - c = 3l$, then $a - c = 3(k + l)$. The three classes are the multiples of 3, the integers of the form $3k + 1$ and the integers of the form $3k + 2$. (F1, Sections 6.2 and 6.3, and Section 9.4.)
10. The goal at the start is $p \land q$. The tactic `constructor` splits it into two goals, $p$ and $q$, because a proof of $p \land q$ is a proof of $p$ together with a proof of $q$. The line `· exact hp` closes the first goal with the hypothesis `hp : p`, and the line `· exact hq` closes the second goal with `hq : q`. (F1, Section 12.4.)
11. The file compiles, with a warning that the declaration uses `sorry`. The command `#print axioms` lists the axiom `sorryAx`, which proves every statement, also the false ones. So the theorem is not proved. (F1, Section 12.6.)
12. The vector $(0, 0, 0)$ is in the set. If $x + y + z = 0$ and $x' + y' + z' = 0$, then the sum of the coordinates of the sum is $0 + 0 = 0$, and for a scalar $c$ the sum of the coordinates of $c(x, y, z)$ is $c \cdot 0 = 0$. So the set is a subspace. The variables $y$ and $z$ are free, and $x = -y - z$, so $(-1, 1, 0)$ and $(-1, 0, 1)$ form a basis, and the dimension is 2. (A1, Sections 4.3, 5.3 and 5.4.)
13. The kernel of $T$ is the set of $v \in V$ with $T(v) = 0$, and the image is the set of all $T(v)$ for $v \in V$. Since $T(0) = 0$, the kernel contains 0. If $T(u) = 0$ and $T(v) = 0$, then $T(u + v) = T(u) + T(v) = 0$ and $T(cu) = cT(u) = 0$. So the kernel is a subspace. (A1, Section 6.2.)
14. For a linear map $T : V \to W$ with $V$ of finite dimension, $\dim V = \dim \ker T + \dim \operatorname{im} T$. Here $T(1, 0, 0, 0) = (1, 0)$ and $T(0, 0, 1, 0) = (0, 1)$, so the image is $\mathbb{R}^2$, of dimension 2. The kernel then has dimension $4 - 2 = 2$, and the vectors $(1, -1, 0, 0)$ and $(0, 0, 1, -1)$ form a basis of it. (A1, Section 6.3.)
15. The columns are $T(1, 0) = (1, 3)$ and $T(0, 1) = (2, 0)$, so the matrix is $A = \begin{bmatrix} 1 & 2 \\ 3 & 0 \end{bmatrix}$. The matrix of $T \circ T$ is $A^2 = \begin{bmatrix} 7 & 2 \\ 3 & 6 \end{bmatrix}$. (A1, Section 6.4.)
