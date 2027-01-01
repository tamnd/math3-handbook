---
title: Any two matrices
---

The theorem of Bauer and Fike needs a diagonalizable matrix $A$, and its bound grows with $\kappa(X)$. For the nilpotent matrix $N$ of the opening example there is no $X$ at all. A change of size $\varepsilon = 10^{-10}$ moved its eigenvalues by $\varepsilon^{1/10} = 0.1$. So for $n \times n$ matrices in general, a bound with the rate $\lVert A - B \rVert$ cannot hold, and the best that we can hope for is the rate $\lVert A - B \rVert^{1/n}$. This section proves a bound with this rate for any two matrices. The tool is a bound for determinants.

## Hadamard's inequality

::: lemma lem:pert-hadamard (Hadamard's inequality) {lean="none: Mathlib has Hadamard's inequality only for positive semidefinite matrices, not this form for the columns"}
Let $M \in M_n$ have the columns $m_1, \dots, m_n$. Then
$$ |\det M| \le \lVert m_1 \rVert \, \lVert m_2 \rVert \cdots \lVert m_n \rVert . $$ {#eq:pert-hadamard}
:::

::: proof
If the columns are linearly dependent, then $\det M = 0$, and the inequality holds. Otherwise apply Gram-Schmidt (@alg:cip-gram-schmidt) to $m_1, \dots, m_n$. It gives $M = QR$, where $Q$ has orthonormal columns and $R$ is upper triangular with the diagonal entries $r_{jj} = \lVert w_j \rVert > 0$. The matrix $Q$ is unitary, so $|\det Q|^2 = \det(Q^*Q) = 1$. The determinant of a triangular matrix is the product of its diagonal entries. So
$$ |\det M| = |\det Q| \, |\det R| = r_{11}r_{22} \cdots r_{nn} . $$
In step 6 of the algorithm, $m_j = w_j + \sum_{k < j} r_{kj}q_k$, and $w_j$ is orthogonal to $q_1, \dots, q_{j-1}$. By Pythagoras,
$$ \lVert m_j \rVert^2 = \lVert w_j \rVert^2 + \sum_{k < j} |r_{kj}|^2 \ge r_{jj}^2 . $$
Multiply these bounds for $j = 1, \dots, n$.
:::

The proof shows when equality holds. If no column is $0$, then equality holds exactly when all the $r_{kj}$ with $k < j$ are $0$, that is, when the columns are orthogonal. For example, $M = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ has $\det M = 1$, and the product of the lengths of its columns is $\sqrt2$.

## The theorem of Elsner

As in the rest of the chapter, $\lVert \cdot \rVert$ is the operator norm for the Euclidean lengths.

::: theorem thm:pert-elsner (Elsner's bound) {lean="none: Mathlib has no bound of this form for the eigenvalues of two matrices"}
Let $A, B \in M_n$, and let $\alpha_1, \dots, \alpha_n$ be the eigenvalues of $A$. Then each eigenvalue $\mu$ of $B$ satisfies
$$ \min_{1 \le i \le n} |\alpha_i - \mu| \le \bigl(\lVert A \rVert + \lVert B \rVert\bigr)^{1 - 1/n} \, \lVert A - B \rVert^{1/n} . $$ {#eq:pert-elsner}
:::

::: proof
Let $v$ be a unit vector with $Bv = \mu v$. Then $|\mu| = \lVert Bv \rVert \le \lVert B \rVert$. Complete $v$ to an orthonormal basis $v = u_1, u_2, \dots, u_n$ of $\mathbb{C}^n$. For example, apply Gram-Schmidt to the list $v, e_1, \dots, e_n$ after we remove each vector that lies in the span of the vectors before it. The first vector stays $v$, since $\lVert v \rVert = 1$. Let $U$ be the unitary matrix with the columns $u_1, \dots, u_n$.

The characteristic polynomial of $A - \mu I$ is $\det(zI - A + \mu I)$, so its roots are the numbers $\alpha_i - \mu$. By @thm:trace-det-eigenvalues and $|\det U| = 1$,
$$ \prod_{i=1}^n |\alpha_i - \mu| = |\det(A - \mu I)| = |\det\bigl((A - \mu I)U\bigr)| . $$
The first column of $(A - \mu I)U$ is $(A - \mu I)v = Av - Bv = (A - B)v$, with the length at most $\lVert A - B \rVert$. The other columns are $(A - \mu I)u_j$, with the length at most $\lVert A - \mu I \rVert \le \lVert A \rVert + |\mu| \le \lVert A \rVert + \lVert B \rVert$. By @lem:pert-hadamard,
$$ \Bigl(\min_i |\alpha_i - \mu|\Bigr)^n \le \prod_{i=1}^n |\alpha_i - \mu| \le \lVert A - B \rVert \, \bigl(\lVert A \rVert + \lVert B \rVert\bigr)^{n-1} . $$
Take the $n$-th root.
:::

The bound is symmetric in $A$ and $B$, so each eigenvalue of $A$ is also this close to an eigenvalue of $B$. For $n = 1$ it says $|a - b| \le |a - b|$. The exponent $1/n$ cannot be made larger: @exr:pert-exponent uses the matrix $N + \varepsilon E$ of the opening example to show this. The theorem does not say that the pairs of close eigenvalues form a matching. Two eigenvalues of $B$ may be close to the same eigenvalue of $A$, and a third eigenvalue of $A$ may have no eigenvalue of $B$ near it. To get a bound for the matching distance, we move from $A$ to $B$ along a segment and use the continuity of Section 6.2.

## A bound for the matching distance

::: corollary cor:pert-matching (A bound for the matching distance) {lean="none: Mathlib has no matching distance on the eigenvalues of a matrix"}
Let $A, B \in M_n$ and $M = \max(\lVert A \rVert, \lVert B \rVert)$. Then
$$ d\bigl(\Lambda(A), \Lambda(B)\bigr) \le (2n - 1) \, (2M)^{1 - 1/n} \, \lVert A - B \rVert^{1/n} . $$ {#eq:pert-matching-bound}
:::

::: proof
If $A = B$, both sides are $0$. Let $A \ne B$, so $M > 0$. Put
$$ r = (2M)^{1 - 1/n} \, \lVert A - B \rVert^{1/n} > 0 , \qquad A(t) = (1 - t)A + tB \quad (0 \le t \le 1) . $$

*Step 1: all the eigenvalues stay in discs.* For each $t$ we have $\lVert A(t) \rVert \le (1 - t)\lVert A \rVert + t\lVert B \rVert \le M$ and $\lVert A(t) - A \rVert = t\lVert A - B \rVert \le \lVert A - B \rVert$. So @thm:pert-elsner, applied to $A$ and $A(t)$, puts each eigenvalue of $A(t)$ in one of the closed discs
$$ D_i = \{ z \in \mathbb{C} : |z - \alpha_i| \le r \} \qquad (i = 1, \dots, n) . $$

*Step 2: groups of discs.* Call two indices $i$ and $j$ linked if the discs $D_i$ and $D_j$ meet, that is, if $|\alpha_i - \alpha_j| \le 2r$. Call $i$ and $j$ connected if there is a chain $i = k_0, k_1, \dots, k_s = j$ in which each index is linked to the next one. This divides $\{1, \dots, n\}$ into groups. For a group $G$ let $U_G$ be the union of the discs $D_i$ with $i \in G$. If $G$ and $H$ are different groups, $x \in D_i$ with $i \in G$ and $y \in D_j$ with $j \in H$, then $i$ and $j$ are not linked, so
$$ |x - y| \ge |\alpha_i - \alpha_j| - |x - \alpha_i| - |y - \alpha_j| \ge |\alpha_i - \alpha_j| - 2r > 0 . $$
Let $\eta > 0$ be the smallest of the numbers $|\alpha_i - \alpha_j| - 2r$ over all pairs $i$, $j$ in different groups. If there is only one group, let $\eta = 1$. Then two points of different sets $U_G$ and $U_H$ have a distance at least $\eta$. In particular the sets $U_G$ do not meet.

*Step 3: each group keeps its number of eigenvalues.* For a group $G$ let $N_G(t)$ be the number of entries of the list $\Lambda(A(t))$ that lie in $U_G$. Fix $t_0 \in [0, 1]$. The map $t \mapsto A(t)$ is continuous, so part 3 of @cor:pert-continuity gives a $\rho > 0$ with $d(\Lambda(A(t)), \Lambda(A(t_0))) < \eta$ for $|t - t_0| < \rho$. For such $t$, choose a pairing that has all its pairs shorter than $\eta$. By Step 1 both entries of each pair lie in sets $U_H$, and they are closer than $\eta$, so they lie in the same set. So the pairing pairs the entries of $\Lambda(A(t))$ in $U_G$ with the entries of $\Lambda(A(t_0))$ in $U_G$, one to one. This gives $N_G(t) = N_G(t_0)$.

So $N_G$ is constant near each point. Then it is continuous on $[0, 1]$, and its values are integers. Suppose that $N_G(0) \ne N_G(1)$. The number $y = \min(N_G(0), N_G(1)) + \frac12$ lies between them, and @thm:intermediate-value gives a $t$ with $N_G(t) = y$. This is not an integer, a contradiction. So $N_G(1) = N_G(0)$. The eigenvalues of $A(0) = A$ in $U_G$ are the $\alpha_i$ with $i \in G$, since each other $\alpha_j$ lies in another set $U_H$. So $N_G(0)$ is the number $m$ of indices in $G$, and $B$ has exactly $m$ eigenvalues in $U_G$, counted with their multiplicities.

*Step 4: the matching.* In each group $G$, pair the $m$ numbers $\alpha_i$ with $i \in G$ with the $m$ eigenvalues of $B$ in $U_G$, in any order. The sets $U_G$ are disjoint, and each holds as many eigenvalues of $B$ as its group has indices. So each eigenvalue of $B$ is used exactly once, and together these pairings pair $\Lambda(A)$ with $\Lambda(B)$. Let $\alpha_i$ be paired with $\beta$, where $i \in G$ and $\beta \in D_j$ with $j \in G$. A shortest chain from $i$ to $j$ uses each index at most once, so it has at most $m - 1$ links. Each link changes the center by at most $2r$. So
$$ |\alpha_i - \beta| \le |\alpha_i - \alpha_j| + |\alpha_j - \beta| \le 2(m - 1)r + r = (2m - 1)r \le (2n - 1)r . $$
So $d(\Lambda(A), \Lambda(B)) \le (2n - 1)r$.
:::

The proof uses the continuity of Section 6.2 in an essential way. It follows each group of eigenvalues along the segment from $A$ to $B$, although no single eigenvalue need be a continuous function of $t$. @fig:pert-matching shows the groups for a $5 \times 5$ matrix.

::: example ex:pert-matching-groups (Three equal eigenvalues and two others)
Let $A$ be the block diagonal matrix with the blocks $J = \begin{pmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{pmatrix}$ and $\operatorname{diag}(1.1, 1.1 + 0.6i)$. Its eigenvalues are $0, 0, 0, 1.1, 1.1 + 0.6i$, and $\lVert A \rVert = |1.1 + 0.6i| \approx 1.253$, since $\lVert J \rVert = 1$. Let $B = A + E$ with $\lVert E \rVert = 10^{-3}$, where $E$ has the entry $10^{-3}$ in the place $(3, 1)$ and zeros elsewhere. The block $J$ changes to a matrix with the characteristic polynomial $z^3 - 10^{-3}$, so $B$ has the eigenvalues $0.1$, $0.1\omega$ and $0.1\omega^2$ with $\omega = e^{2\pi i/3}$, and $1.1$ and $1.1 + 0.6i$. Our program gives $\lVert B \rVert \approx 1.253$ and $r \approx 0.524$. The disc around $0$ meets neither the disc around $1.1$ nor the disc around $1.1 + 0.6i$, since $1.1 > 2r$ and $|1.1 + 0.6i| \approx 1.253 > 2r$. The discs around $1.1$ and $1.1 + 0.6i$ meet. So there are two groups: the three equal centers $0$, and the two centers $1.1$ and $1.1 + 0.6i$. The best matching pairs $0$ with the three numbers $0.1\omega^k$, so $d(\Lambda(A), \Lambda(B)) = 0.1$. The corollary gives the bound $9r \approx 4.7$.
:::

::: figure fig:pert-matching {fig=a17-pert-matching width=0.95}
The matrices of @ex:pert-matching-groups. The black dots are the eigenvalues of $A$, with $0$ three times, and the shaded discs have the radius $r \approx 0.524$ of the proof. The blue rings are the eigenvalues of $B$, and the short segments join the pairs of the best matching. The discs form two groups, and each group holds as many eigenvalues of $B$ as of $A$: three in the group of $0$, two in the other group.
:::

The factor $2n - 1$ in @eq:pert-matching-bound is not the best one. A finer argument along the same segment gives
$$ d\bigl(\Lambda(A), \Lambda(B)\bigr) \le 2^{2 - 1/n} \bigl(\lVert A \rVert + \lVert B \rVert\bigr)^{1 - 1/n} \, \lVert A - B \rVert^{1/n} , $$
with a factor less than $4$ for all $n$ [@muellerhermesszehr2015, Section 2.1]. The best factor was not known in 2015, and the best value known then was $16/(3\sqrt 3) \approx 3.08$, due to Krause [@muellerhermesszehr2015, Section 1]. We do not prove the finer bound, and no proof in this book uses it.

::: check chk:pert-elsner
1. Find the determinant of $M = \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$ and the bound of @lem:pert-hadamard for it.
2. For $A = 0$ and any $B$, what does @thm:pert-elsner say? Compare it with $|\mu| \le \lVert B \rVert$.
3. In the proof of @cor:pert-matching, why can two different groups not share an eigenvalue of $A(t)$?
:::
