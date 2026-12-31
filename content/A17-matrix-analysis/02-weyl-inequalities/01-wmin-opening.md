---
title: One sum, two spectra
---

We fix the notation first. $H_n$ is the set of the Hermitian $n \times n$ matrices. It is a real vector space, but not a complex one, since $iA$ is not Hermitian when $A \ne 0$. A matrix $A$ in $H_n$ has real eigenvalues by @thm:cip-self-adjoint-real, and we list them with multiplicity in decreasing order:
$$ \lambda_1(A) \ge \lambda_2(A) \ge \dots \ge \lambda_n(A) . $$
By @thm:spec-complex there is an orthonormal basis $u_1, \dots, u_n$ of $\mathbb{C}^n$ with $Au_i = \lambda_i(A)u_i$. We call it an eigenbasis of $A$.

## The example

Let $A = \operatorname{diag}(2, 0)$. For an angle $\theta$, let $u = (\cos\theta, \sin\theta)$ and $B = uu^*$, the orthogonal projection onto the line through $u$. Each $B$ has the eigenvalues $1$ and $0$. Write $c = \cos\theta$ and $s = \sin\theta$. Then
$$ A + B = \begin{pmatrix} 2 + c^2 & cs \\ cs & s^2 \end{pmatrix}, \qquad \operatorname{tr}(A + B) = 3, \qquad \det(A + B) = (2 + c^2)s^2 - c^2s^2 = 2s^2 . $$
The eigenvalues are the roots of $x^2 - 3x + 2s^2$. Since $9 - 8s^2 = 5 + 4\cos 2\theta$,
$$ \lambda_{1,2}(A + B) = \frac{3 \pm \sqrt{5 + 4\cos 2\theta}}{2} . $$ {#eq:wmin-opening}
At $\theta = 0$ the eigenvalues are $3$ and $0$, and at $\theta = \pi/2$ they are $2$ and $1$. Between these angles $\cos 2\theta$ runs through $[-1, 1]$, so $\lambda_1(A + B)$ takes each value in $[2, 3]$ once. @fig:wmin-opening draws the two curves.

Are there more matrices $B$? A Hermitian $2 \times 2$ matrix with the eigenvalues $1$ and $0$ is $B = ww^*$ for a unit vector $w = (a, b)$ in $\mathbb{C}^2$, by the spectral theorem. Then $\operatorname{tr}(A + B) = 3$ and $\det(A + B) = (2 + |a|^2)|b|^2 - |a|^2|b|^2 = 2|b|^2$. So the eigenvalues depend on $|b|^2$ only, and the complex matrices give the same pairs as the real ones. The answer for this example is complete:
$$ \{(\lambda_1(A + B), \lambda_2(A + B))\} = \{(t, 3 - t) : 2 \le t \le 3\} . $$

The ends of the segment are the two bounds $\lambda_1(A) + \lambda_2(B) \le \lambda_1(A + B) \le \lambda_1(A) + \lambda_1(B)$ of @cor:man-weyl, and here both ends occur.

For $n \ge 3$ the question is harder. Section 2.3 gives inequalities that use all the eigenvalues of $B$, and Chapter 10 shows that a longer list of inequalities, the list of A. Horn, describes the possible spectra of $A + B$ completely.

## The tools

The Rayleigh quotient of A2 is $R_A(x) = \langle x, Ax \rangle / \langle x, x \rangle$ for $x \ne 0$. For a unit vector $x$ it is $x^*Ax$, and we use this form. The main tool of the chapter is the theorem of Courant and Fischer, @thm:man-courant-fischer:
$$ \lambda_k(A) = \max_{\dim S = k} \; \min_{x \in S, \, \lVert x \rVert = 1} x^*Ax = \min_{\dim S = n - k + 1} \; \max_{x \in S, \, \lVert x \rVert = 1} x^*Ax . $$ {#eq:wmin-courant-fischer}
Two small facts come back in each proof. The first counts dimensions.

::: lemma lem:wmin-meet (Subspaces that meet) {lean="none: Mathlib has the dimension of a sum and an intersection of submodules, but this chapter states the count in its own form"}
Let $S_1, \dots, S_r$ be subspaces of $\mathbb{C}^n$. Then
$$ \dim(S_1 \cap \dots \cap S_r) \ge \dim S_1 + \dots + \dim S_r - (r - 1)n . $$
In particular, if $\dim S_1 + \dim S_2 > n$, then $S_1$ and $S_2$ have a common unit vector.
:::

::: proof
For $r = 2$, @thm:dimension-of-sum gives $\dim(S_1 \cap S_2) = \dim S_1 + \dim S_2 - \dim(S_1 + S_2)$, and $\dim(S_1 + S_2) \le n$. For $r > 2$, apply the case $r = 2$ to $S_1 \cap \dots \cap S_{r - 1}$ and $S_r$, and use induction on $r$.
:::

The second fact says where the quadratic form reaches an eigenvalue. Recall @eq:man-rayleigh-average: if $x = \sum_i c_iu_i$ in an eigenbasis, then $x^*Ax = \sum_i \lambda_i(A)|c_i|^2$.

::: lemma lem:wmin-rayleigh (Equality in a Rayleigh bound) {lean="none: Mathlib has the Rayleigh quotient bounds for the extreme eigenvalues only"}
Let $A \in H_n$ with an eigenbasis $u_1, \dots, u_n$, and let $x$ be a unit vector.

1. If $x$ is in the span of $u_k, \dots, u_n$, then $x^*Ax \le \lambda_k(A)$.
2. If $x$ is in the span of $u_1, \dots, u_k$, then $x^*Ax \ge \lambda_k(A)$.

In both cases equality holds if and only if $Ax = \lambda_k(A)x$.
:::

::: proof
In the first case write $x = \sum_{i \ge k} c_iu_i$ with $\sum_{i \ge k} |c_i|^2 = 1$. Then
$$ \lambda_k(A) - x^*Ax = \sum_{i \ge k} (\lambda_k(A) - \lambda_i(A))|c_i|^2 , $$
and each term is at least $0$. The sum is $0$ if and only if $c_i = 0$ for each $i$ with $\lambda_i(A) < \lambda_k(A)$. This holds if and only if $x$ is a combination of the $u_i$ with $\lambda_i(A) = \lambda_k(A)$. Since $(A - \lambda_k(A)I)x = \sum_i (\lambda_i(A) - \lambda_k(A))c_iu_i$, this holds if and only if $Ax = \lambda_k(A)x$. The second case is the same with $i \le k$ and the signs reversed.
:::

Each proof of the chapter has this form: a count of dimensions finds a vector, and a Rayleigh bound evaluates the form at the vector.

::: check chk:wmin-opening
1. Find the eigenvalues of $A + B$ in the example for $\theta = \pi/4$. Is there an angle with $\lambda_1(A + B) = 5/2$?
2. Let $A = \operatorname{diag}(5, 1)$, and let $B$ run over the Hermitian $2 \times 2$ matrices with the eigenvalues $2$ and $0$. Which values does $\lambda_1(A + B)$ take?
3. Let $S$ and $T$ be subspaces of $\mathbb{C}^5$ of dimensions $3$ and $4$. What is the least possible dimension of $S \cap T$?
:::
