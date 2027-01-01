---
title: Normal matrices in the Frobenius norm
---

The theorem of Bauer and Fike bounds the move of each eigenvalue of $A + E$ separately. Two eigenvalues of $A + E$ can lie near the same eigenvalue of $A$, so the theorem does not give a pairing of the two lists. For two normal matrices, A. J. Hoffman and H. W. Wielandt found a pairing that is good for all eigenvalues together, in the Frobenius norm $\lVert Z \rVert_F = (\sum_{i, j} |z_{ij}|^2)^{1/2}$. Recall that $\lVert Z \rVert_F^2 = \operatorname{tr} Z^*Z$. For unitary $U$ and $V$,
$$ \lVert UZV \rVert_F^2 = \operatorname{tr}(V^*Z^*U^*UZV) = \operatorname{tr}(V^*(Z^*Z)V) = \operatorname{tr} Z^*Z = \lVert Z \rVert_F^2 , $$
since similar matrices have the same trace.

A real matrix with entries $\ge 0$ is doubly stochastic when each row and each column has the sum $1$. Unitary matrices give such matrices. If $W$ is unitary, then its rows and its columns are unit vectors, so the matrix $(|w_{ij}|^2)$ is doubly stochastic. A doubly stochastic matrix of this form is called unistochastic in Chapter 4.

::: theorem thm:pert-hoffman-wielandt (Hoffman and Wielandt) {lean="none: Mathlib has the spectral theorem and doubly stochastic matrices, but not this inequality"}
Let $A, B \in M_n$ be normal, with the eigenvalues $\alpha_1, \dots, \alpha_n$ and $\beta_1, \dots, \beta_n$. There is a permutation $\pi$ of $\{1, \dots, n\}$ with
$$ \sum_{i = 1}^n |\alpha_i - \beta_{\pi(i)}|^2 \le \lVert A - B \rVert_F^2 . $$ {#eq:pert-hoffman-wielandt}
:::

::: proof
By the complex spectral theorem (@thm:spec-complex) there are unitary matrices $U$ and $V$ with $A = U\Lambda U^*$ and $B = VMV^*$, where $\Lambda = \operatorname{diag}(\alpha_1, \dots, \alpha_n)$ and $M = \operatorname{diag}(\beta_1, \dots, \beta_n)$. Put $W = U^*V$, a unitary matrix. Then
$$ U^*(A - B)V = \Lambda U^*V - U^*VM = \Lambda W - WM . $$
The entry $(i, j)$ of $\Lambda W - WM$ is $\alpha_iw_{ij} - w_{ij}\beta_j = (\alpha_i - \beta_j)w_{ij}$. By the unitary invariance of the Frobenius norm,
$$ \lVert A - B \rVert_F^2 = \lVert \Lambda W - WM \rVert_F^2 = \sum_{i, j} |\alpha_i - \beta_j|^2 \, |w_{ij}|^2 . $$
The matrix $S = (|w_{ij}|^2)$ is doubly stochastic. Put $c_{ij} = |\alpha_i - \beta_j|^2$. By @cor:majz-linear, the sum $\sum_{i, j} c_{ij}d_{ij}$ over the doubly stochastic matrices $D$ takes its smallest value at a permutation matrix $P$. Let $\pi$ be its permutation, so $P$ has the entry $1$ at $(i, \pi(i))$ for each $i$ and $0$ elsewhere. Then
$$ \lVert A - B \rVert_F^2 = \sum_{i, j} c_{ij}s_{ij} \ge \sum_{i, j} c_{ij}p_{ij} = \sum_i |\alpha_i - \beta_{\pi(i)}|^2 . $$
:::

We call @thm:pert-hoffman-wielandt the **Hoffman-Wielandt theorem**. For $n = 1$ it says $|a - b| \le |a - b|$. For $A = B$ it gives a pairing with no error, since $\lVert A - B \rVert_F = 0$. Each single term of the sum is at most the whole sum, and the Frobenius norm is at most $\sqrt n$ times the operator norm, since $\lVert Z \rVert_F^2 = \sum_i \sigma_i(Z)^2 \le n\sigma_1(Z)^2$. So
$$ d(\Lambda(A), \Lambda(B)) \le \lVert A - B \rVert_F \le \sqrt n \, \lVert A - B \rVert $$ {#eq:pert-hw-matching}
for normal $A$ and $B$. For Hermitian matrices the pairing in decreasing order is a good one. @exr:pert-hw-lidskii proves this from Lidskii's theorem.

The theorem fails for matrices that are not normal. @exr:pert-hw-not-normal gives two $2 \times 2$ matrices with $\lVert A - B \rVert_F^2 = t^2$ but $\sum_i |\alpha_i - \beta_{\pi(i)}|^2 = 2t$ for each $\pi$.

## The operator norm

Is there a bound $d(\Lambda(A), \Lambda(B)) \le c\lVert A - B \rVert$ for normal matrices with a constant $c$ that does not depend on $n$? The factor $\sqrt n$ of @eq:pert-hw-matching grows with $n$. For Hermitian matrices @eq:pert-hermitian-matching gives $c = 1$. For normal matrices the answer is yes, but the proof needs harmonic analysis, and we only state the result.

::: theorem thm:pert-normal-operator-norm (A bound that does not depend on the size) {lean="none: stated without proof"}
There is a constant $c$ such that for every $n$ and all normal $A, B \in M_n$
$$ d(\Lambda(A), \Lambda(B)) \le c \, \lVert A - B \rVert . $$
The constant $c = 2.904$ works.
:::

We do not prove @thm:pert-normal-operator-norm, and no proof in this book uses it. Q. Tang [@tang2026, Section 1] gives the history: R. Bhatia, C. Davis and A. McIntosh proved that a constant of this kind exists. Later work of Bhatia, Davis and P. Koosis reduced the best constant to an extremal problem for Fourier transforms. With results of L. Hörmander and B. Bernhardsson this gives a constant below $2.9038872828$. The same source states that L. Mirsky asked whether $c = 1$ works, and that J. A. Holbrook found a counterexample of size $3$ with the help of a computer. The source cites an explicit example due to G. Krause in Bhatia's book. The next example gives matrices with the same two numbers.

::: example ex:pert-krause (The constant 1 is not enough)
Put $\omega = \sqrt 3\,i$ and
$$ \lambda_1 = 1 , \qquad \lambda_2 = \frac{4 + 5\omega}{13} , \qquad \lambda_3 = \frac{-1 + 2\omega}{13} . $$
Let $A = \operatorname{diag}(\lambda_1, \lambda_2, \lambda_3)$, let $v = (\sqrt{5/8}, \sqrt{1/4}, \sqrt{1/8})^{\mathsf T}$, a unit vector, and let $U = I - 2vv^*$. Then $U$ is unitary and Hermitian, and $B = -U^*AU$ is normal with the eigenvalues $-\lambda_1, -\lambda_2, -\lambda_3$. The text after the example proves that
$$ d(\Lambda(A), \Lambda(B))^2 = \frac{28}{13} , \qquad \lVert A - B \rVert^2 = \frac{27}{13} . $$
So $d(\Lambda(A), \Lambda(B)) > \lVert A - B \rVert$, and $c \ge \sqrt{28/27}$ for $n = 3$.
:::

The first number in @ex:pert-krause can be found by hand. From $|\lambda_2|^2 = 7/13$, $|\lambda_3|^2 = 1/13$ and the six numbers $|\lambda_i + \lambda_j|$, one checks that each pairing of the list $\lambda$ with the list $-\lambda$ has a pair of length at least $\sqrt{28/13}$. The squares $|\lambda_i + \lambda_j|^2$ are $4$, $28/13$ and $4/13$ for $i = j = 1, 2, 3$, and $28/13$, $12/13$ and $12/13$ for $\{i, j\} = \{1, 2\}, \{1, 3\}, \{2, 3\}$. For example, $\lambda_1 + \lambda_2 = (17 + 5\omega)/13$, so $|\lambda_1 + \lambda_2|^2 = (289 + 75)/169 = 28/13$. A pairing with all squares below $28/13$ must pair $\lambda_1$ with $-\lambda_3$, since the squares for $-\lambda_1$ and $-\lambda_2$ are $4$ and $28/13$. For the same reason it must pair $\lambda_2$ with $-\lambda_3$, and this is not possible. The pairing of $\lambda_1, \lambda_2, \lambda_3$ with $-\lambda_2, -\lambda_1, -\lambda_3$ has the largest square $28/13$.

The second number can be found by hand too. Put $C = A - B = A + UAU$. Since $U^2 = I$, we have $UC = CU$, and $vv^* = (I - U)/2$ commutes with $C$ too. So $C$ maps the line of $v$ into itself and the plane of the vectors orthogonal to $v$ into itself, and $\lVert C \rVert$ is the larger one of the norms of these two parts. Since $Uv = -v$ and $Uy = y$ for each $y$ orthogonal to $v$,
$$ v^*Cv = 2v^*Av , \qquad z^*Cy = 2z^*Ay \quad \text{for } y, z \text{ orthogonal to } v . $$
Take $v$ and an orthonormal basis of the plane as the columns of a unitary matrix $W$. Then $W^*AW$ has the entry $a = v^*Av$ in its corner. Let $T$ be the $2 \times 2$ block of its last two rows and columns. So $\lVert C \rVert = 2\max(|a|, \lVert T \rVert)$. The first part is
$$ a = \frac58 + \frac{4 + 5\omega}{52} + \frac{-1 + 2\omega}{104} = \frac{18 + 3\omega}{26} , \qquad |a|^2 = \frac{324 + 27}{676} = \frac{27}{52} . $$
For $T$ we find the trace and the determinant of $T^*T$. The first column of $W^*AW$ has the length $\lVert Av \rVert$, and the first row has the length $\lVert A^*v \rVert = \lVert Av \rVert$, since $A$ is normal. Here $\lVert Av \rVert^2 = \frac58 + \frac14 \cdot \frac7{13} + \frac18 \cdot \frac1{13} = \frac{10}{13}$ and $\lVert A \rVert_F^2 = 1 + \frac7{13} + \frac1{13} = \frac{21}{13}$. So
$$ \operatorname{tr} T^*T = \lVert T \rVert_F^2 = \lVert A \rVert_F^2 - 2\lVert Av \rVert^2 + |a|^2 = \frac{21}{13} - \frac{20}{13} + \frac{27}{52} = \frac{31}{52} . $$
By Cramer's rule, the corner entry of $(W^*AW)^{-1} = W^*A^{-1}W$ is $\det T/\det A$, so $\det T = (\det A) \, v^*A^{-1}v$. With $1/\lambda_2 = (4 - 5\omega)/7$ and $1/\lambda_3 = -1 - 2\omega$,
$$ v^*A^{-1}v = \frac58 + \frac{4 - 5\omega}{28} + \frac{-1 - 2\omega}{8} = \frac{9 - 6\omega}{14} , \qquad |\det T|^2 = \frac{7}{169} \cdot \frac{81 + 108}{196} = \frac{27}{676} . $$
So the two eigenvalues of $T^*T$ have the sum $\frac{31}{52}$ and the product $\frac{27}{676} = \frac{27}{52} \cdot \frac{4}{52}$. They are $\frac{27}{52}$ and $\frac{4}{52}$, so $\lVert T \rVert^2 = \frac{27}{52} = |a|^2$, and $\lVert A - B \rVert^2 = 4 \cdot \frac{27}{52} = \frac{27}{13}$.

::: check chk:pert-hoffman-wielandt
1. Let $A = \operatorname{diag}(1, i)$ and $B = \operatorname{diag}(i, 1)$. Check @eq:pert-hoffman-wielandt with the best $\pi$ and with the identity.
2. Why are the rows and the columns of a unitary matrix unit vectors?
3. Find a $2 \times 2$ unitary matrix $W$ for which $(|w_{ij}|^2)$ has all entries $1/2$.
:::
