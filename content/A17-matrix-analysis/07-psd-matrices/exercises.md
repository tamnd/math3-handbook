---
title: Exercises
---

::: exercise exr:psdm-inertia {level=1}
Let $M = \begin{pmatrix} 1 & 2 & 0 \\ 2 & 1 & 1 \\ 0 & 1 & 2 \end{pmatrix}$, split with the corner $A = (1)$. Compute the Schur complement $S$ of $A$ and $\det M$. Use @eq:psdm-factor to find how many positive and how many negative eigenvalues $M$ has.
:::

::: exercise exr:psdm-four-pairs {level=1}
For each pair, decide if $A \preceq B$, if $B \preceq A$, or neither. When $A \preceq B$, decide also if $A^2 \preceq B^2$.

1. $A = \operatorname{diag}(1, 2)$ and $B = \operatorname{diag}(2, 3)$.
2. $A = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$ and $B = \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$.
3. $A = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ and $B = 3I$.
4. $A = \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$ and $B = 2I$.
:::

::: exercise exr:psdm-product-numbers {level=1}
Let $A = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ and $B = \begin{pmatrix} 1 & -1 \\ -1 & 2 \end{pmatrix}$. Compute $A \circ B$. Check Hadamard's inequality for $A \circ B$, Oppenheim's inequality @eq:psdm-oppenheim and @cor:psdm-oppenheim-det with these numbers.
:::

::: exercise exr:psdm-parallel-numbers {level=1}
Let $A = \operatorname{diag}(2, 3)$ and $B = \operatorname{diag}(2, 6)$. Compute $A : B$, $A \mathbin{\#} B$ and $(A + B)/2$, and check the inequalities @eq:psdm-means for these matrices. Which of the three means agree in the first entry, and why?
:::

::: exercise exr:psdm-commuting-squares {level=2}
Let $0 \preceq A \preceq B$ with $AB = BA$. Prove that $A^r \preceq B^r$ for every $r > 0$. Then explain why the pair @eq:psdm-pair does not commute, without a computation of $AB$.
:::

::: exercise exr:psdm-log-det {level=2}
Let $A, B \in M_n$ be positive definite, and let $0 \le t \le 1$. Prove that
$$ \log\det\bigl(tA + (1 - t)B\bigr) \ge t\log\det A + (1 - t)\log\det B . $$
Use the eigenvalues $\mu_1, \dots, \mu_n$ of $B^{-1/2}AB^{-1/2}$ and the concavity of the logarithm. Then give a second proof from @thm:psdm-minkowski.
:::

::: exercise exr:psdm-block-inverse {level=2}
Let the matrix $M$ of @eq:psdm-block be positive definite, and let $S$ be the Schur complement of $A$.

1. Use @eq:psdm-factor to prove that the lower right block of $M^{-1}$ of size $q$ is $S^{-1}$.
2. Deduce that this block is at least $C^{-1}$ in the Loewner order.
3. Check part 1 for the matrix of @ex:psdm-elimination.
:::

::: exercise exr:psdm-hilbert-four {level=2}
Use @eq:psdm-cauchy-det to prove that the Hilbert matrix $[1/(i + j - 1)]$ of size $4$ has the determinant $1/6048000$.
:::

::: exercise exr:psdm-cp-rules {level=2}
Let $\Psi, \Phi : M_n \to M_n$ be linear maps.

1. If $\Psi$ and $\Phi$ are completely positive, prove that $\Psi + \Phi$ and the composition $X \mapsto \Phi(\Psi(X))$ are completely positive.
2. Let $C \in M_n$, and let $\Psi_C(X) = C \circ X$. Compute the Choi matrix of $\Psi_C$. Prove that the following are equivalent: $C \succeq 0$; $\Psi_C$ is positive; $\Psi_C$ is completely positive.
:::

::: exercise exr:psdm-commuting-blocks {level=2}
Let $A, C \in H_n$ and $B \in M_n$, and let the four matrices $A$, $B$, $B^*$ and $C$ commute with each other.

1. Prove that $\begin{pmatrix} A & B \\ B^* & C \end{pmatrix} \succeq 0$ if and only if $A \succeq 0$, $C \succeq 0$ and $AC - B^*B \succeq 0$.
2. Let $A = \operatorname{diag}(1, 4)$, $C = \operatorname{diag}(4, 1)$ and $B = \begin{pmatrix} 0 & 2 \\ 2 & 0 \end{pmatrix}$. Show that $AC - B^*B = 0$, but the block matrix is not positive semidefinite. Which hypothesis of part 1 fails?
:::

::: exercise exr:psdm-square-roots {level=2}
Find all matrices $X \in M_2$ with $X^2 = \operatorname{diag}(1, 4)$. Which of them are Hermitian, and which one is positive semidefinite? Then show that $X^2 = I$ has infinitely many Hermitian solutions in $M_2$.
:::

::: exercise exr:psdm-lean-schur {level=2 lean=true}
Prove in Lean, with Mathlib, that the Schur product of two positive semidefinite complex matrices is positive semidefinite. Mathlib has this theorem as `Matrix.PosSemidef.hadamard`, so do not use that name. Follow @rem:psdm-schur-kronecker: the Kronecker product is positive semidefinite, and $A \circ B$ is its principal submatrix on the pairs $(i, i)$.
:::

::: exercise exr:psdm-gcd {level=3}
Let $G = [\gcd(i, j)]_{i, j = 1}^n$, and let $\varphi$ be Euler's function (@def:euler-phi).

1. Prove Gauss's identity $\sum_{d \mid m} \varphi(d) = m$ for every $m \ge 1$.
2. Let $E$ be the $n \times n$ matrix with $e_{id} = 1$ when $d$ divides $i$ and $e_{id} = 0$ otherwise. Prove that $G = E\,\operatorname{diag}(\varphi(1), \dots, \varphi(n))\,E^{\mathsf T}$.
3. Deduce that $G$ is positive definite with $\det G = \varphi(1)\varphi(2) \cdots \varphi(n)$, and compute $\det G$ for $n = 8$.
:::

::: exercise exr:psdm-koteljanskii {level=3}
Let $M \in M_n$ be positive definite, and let $S, T \subseteq \{1, \dots, n\}$. Prove Koteljanskii's inequality
$$ \det M[S \cup T] \, \det M[S \cap T] \le \det M[S] \, \det M[T] , $$
where the determinant of the empty matrix is $1$. Show that the case $S \cap T = \varnothing$ is part 1 of @thm:psdm-fischer.
:::

::: exercise exr:psdm-fiedler {level=3}
Let $A \in M_n$ be positive definite.

1. Prove Fiedler's inequality $A \circ A^{-1} \succeq I$. Start from the Schur product of $\begin{pmatrix} A & I \\ I & A^{-1} \end{pmatrix}$ and $\begin{pmatrix} A^{-1} & I \\ I & A \end{pmatrix}$.
2. Prove that $A \circ (A^{-1})^{\mathsf T} \succeq I$. Write $x^*\bigl(A \circ (A^{-1})^{\mathsf T}\bigr)x$ as $\lVert A^{1/2}D_xA^{-1/2} \rVert_F^2$, and use Schur's inequality from Chapter 1 (@thm:usim-schur-inequality).
3. Show that $1$ is an eigenvalue of $A \circ (A^{-1})^{\mathsf T}$.
:::

::: exercise exr:psdm-reduction {level=3}
For a real number $c$ let $\Psi_c : M_2 \to M_2$ be the map $\Psi_c(X) = (\operatorname{tr} X)I - cX$.

1. Prove that $\Psi_c$ is positive if and only if $c \le 1$.
2. Compute the Choi matrix of $\Psi_c$ and its eigenvalues. Prove that $\Psi_c$ is completely positive if and only if $c \le \tfrac12$.
3. For $\tfrac12 < c \le 1$, find a positive semidefinite matrix in $M_4$ whose image under $[X_{ij}] \mapsto [\Psi_c(X_{ij})]$ is not positive semidefinite.
:::

::: exercise exr:psdm-riccati {level=3}
Let $A, B \in M_n$ be positive definite, and put $G = A \mathbin{\#} B$.

1. Prove that $G$ is the only positive definite solution $X$ of $XA^{-1}X = B$. This is a Riccati equation, that is, a quadratic equation for an unknown matrix.
2. Deduce that $(A \mathbin{\#} B)^{-1} = A^{-1} \mathbin{\#} B^{-1}$.
3. Deduce part 2 of @thm:psdm-geometric-mean a second time from part 1.
:::

::: exercise exr:psdm-distance-powers {level=4 source=beltonguillotkhareputinar2019}
Let $p_1, \dots, p_n \in \mathbb{R}^k$ and $0 < r \le 2$. Prove that the matrix $[\lvert p_i - p_j \rvert^r]$ is conditionally negative definite. For $0 < r < 2$ use the formula
$$ s^r = \frac{1}{c_r}\int_0^\infty \bigl(1 - e^{-us^2}\bigr)u^{-1 - r/2} \, du , \qquad c_r = \int_0^\infty \bigl(1 - e^{-v}\bigr)v^{-1 - r/2} \, dv , $$
for $s \ge 0$, and @thm:psdm-schoenberg. Deduce that the numbers $\lvert p_i - p_j \rvert^{r/2}$ are the distances of $n$ points in $\mathbb{R}^{n - 1}$. Find such points for $0, 1, 2 \in \mathbb{R}$ and $r = 1$.
:::

## Talk about it

- Explain to a friend, with @fig:psdm-opening, how $A \preceq B$ can hold while $A^2 \preceq B^2$ fails. Which picture of the order, the cone or the ellipses, makes this easier to see?
- The block theorem of Section 7.2 proves the rule for the inverse, the norm bound for Schur products, the largest-matrix form of the geometric mean and Kadison's inequality. Pick two of these proofs and explain what the block matrix does in each.
- Small project: with `examples/A17/psd`, test random $2 \times 2$ and $3 \times 3$ matrices with small integer entries. Count how often $0 \preceq A \preceq B$ gives $A^2 \preceq B^2$. Then test the maps $\Psi_c$ of @exr:psdm-reduction on the Choi matrix for several values of $c$.
