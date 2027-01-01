---
title: Traces of convex functions
---

Let $A \in H_n$. The trace of $A^2 = AA^*$ is $\sum_{i, j} |a_{ij}|^2$, and this is at least $\sum_i a_{ii}^2$. So for $f(t) = t^2$ we get $\sum_i f(a_{ii}) \le \operatorname{tr} f(A)$, with equality only when $A$ is diagonal. This section proves the same inequality for each convex function $f$, and it shows that $A \mapsto \operatorname{tr} f(A)$ is convex.

## Functions of a Hermitian matrix

In A2, after the spectral theorem (@thm:spec-complex), a function $f$ on the eigenvalues of $A$ gives the matrix $f(A) = \sum_\mu f(\mu)P_\mu$. Here $\mu$ runs over the distinct eigenvalues, and $P_\mu$ is the orthogonal projection onto the eigenspace of $\mu$. Let $A = U\operatorname{diag}(\lambda_1, \dots, \lambda_n)U^*$ with $U$ unitary and columns $u_1, \dots, u_n$. The columns $u_i$ with $\lambda_i = \mu$ are an orthonormal basis of the eigenspace of $\mu$. So $P_\mu$ is the sum of the matrices $u_iu_i^*$ for these $i$. Thus
$$ f(A) = \sum_{i = 1}^n f(\lambda_i)u_iu_i^* = U \operatorname{diag}(f(\lambda_1), \dots, f(\lambda_n)) U^* $$
for each such $U$. The matrix $f(A)$ is Hermitian when $f$ is real, its eigenvalues are the numbers $f(\lambda_i)$, and
$$ \operatorname{tr} f(A) = \sum_{i = 1}^n f(\lambda_i(A)) . $$
For a unitary $V$ we have $f(VAV^*) = Vf(A)V^*$, since $VAV^* = (VU)\operatorname{diag}(\lambda)(VU)^*$. For $f(t) = t^2$ the new $f(A)$ is the old $A^2$. For $f(t) = e^t$ it is the exponential $e^A$ of @def:matrix-exponential, since $(UDU^*)^m = UD^mU^*$ in each term of the series.

Let $I \subseteq \mathbb{R}$ be an interval. It can be open, closed or half open, and it can be unbounded. Write $H_n(I)$ for the set of the matrices $A \in H_n$ whose eigenvalues all lie in $I$. For $I = [0, \infty)$ this is the set of the positive semidefinite matrices.

::: theorem thm:shor-trace-convex (Traces of convex functions) {lean="none: Mathlib has the trace as the sum of the eigenvalues, but not this inequality"}
Let $I$ be an interval and let $f : I \to \mathbb{R}$ be convex.

1. For $A \in H_n(I)$ the diagonal entries lie in $I$, and $\sum_{i = 1}^n f(a_{ii}) \le \operatorname{tr} f(A)$.
2. The set $H_n(I)$ is convex, and for $A, B \in H_n(I)$ and $0 \le t \le 1$
$$ \operatorname{tr} f(tA + (1 - t)B) \le t\operatorname{tr} f(A) + (1 - t)\operatorname{tr} f(B) . $$
3. If $f$ is also nondecreasing, and $A, B \in H_n(I)$ with $A \preceq B$, then $\operatorname{tr} f(A) \le \operatorname{tr} f(B)$.
:::

::: proof
Part 1. Each $a_{ii} = e_i^*Ae_i$ lies between $\lambda_n(A)$ and $\lambda_1(A)$ by @lem:wmin-rayleigh, and these two numbers lie in $I$. So $a_{ii} \in I$. By @thm:shor-schur the diagonal $d$ of $A$ satisfies $d \prec \lambda(A)$. Both lists lie in $I^n$, so @cor:majz-convex-interval gives $\sum_i f(d_i) \le \sum_i f(\lambda_i(A)) = \operatorname{tr} f(A)$.

Part 2. Put $C = tA + (1 - t)B$. Part 2 of @cor:wmin-fan-sum with $k = 1$ gives $\lambda_1(C) \le t\lambda_1(A) + (1 - t)\lambda_1(B)$, and the same corollary for $-A$ and $-B$ gives $\lambda_n(C) \ge t\lambda_n(A) + (1 - t)\lambda_n(B)$. The two bounds are weighted means of numbers in $I$, so they lie in $I$. Thus all eigenvalues of $C$ lie in $I$, and $C \in H_n(I)$.

Choose a unitary $U$ with $U^*CU = \operatorname{diag}(\lambda(C))$. The matrices $A' = U^*AU$ and $B' = U^*BU$ lie in $H_n(I)$, and $tA' + (1 - t)B' = U^*CU$. Compare the diagonals: $\lambda_i(C) = ta'_{ii} + (1 - t)b'_{ii}$, where $a'_{ii}, b'_{ii} \in I$ by part 1. The convexity of $f$ and then part 1 for $A'$ and $B'$ give
$$ \begin{aligned} \operatorname{tr} f(C) = \sum_i f(ta'_{ii} + (1 - t)b'_{ii}) &\le t\sum_i f(a'_{ii}) + (1 - t)\sum_i f(b'_{ii}) \\ &\le t\operatorname{tr} f(A') + (1 - t)\operatorname{tr} f(B') . \end{aligned} $$
Finally $A'$ has the eigenvalues of $A$, so $\operatorname{tr} f(A') = \operatorname{tr} f(A)$, and the same holds for $B'$.

Part 3. By @prop:wmin-monotone, $\lambda_k(A) \le \lambda_k(B)$ for each $k$. Since $f$ is nondecreasing, $f(\lambda_k(A)) \le f(\lambda_k(B))$. Add over $k$.
:::

Part 3 compares the traces only. The matrices $f(A)$ and $f(B)$ need not satisfy $f(A) \preceq f(B)$. Take $f(t) = t^2$ on $[0, \infty)$ and
$$ A = \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix} , \qquad B = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix} . $$
Then $B - A = \operatorname{diag}(1, 0) \succeq 0$, and $A$ and $B$ are positive semidefinite. But $B^2 - A^2 = \begin{pmatrix} 3 & 1 \\ 1 & 0 \end{pmatrix}$ has the determinant $-1$, so it has a negative eigenvalue. The functions with $f(A) \preceq f(B)$ for all $A \preceq B$ are the subject of Chapter 8.

## Entropy

Put $\eta(t) = t\log t$ for $t > 0$ and $\eta(0) = 0$. In @sec:majz-schur-convex we saw that $\eta$ is convex on $[0, \infty)$, with the value $0$ at $0$ included.

The entropy of a positive semidefinite matrix $A$ is $S(A) = -\operatorname{tr}\eta(A) = -\sum_i \eta(\lambda_i(A))$. If $\operatorname{tr} A = 1$, then $\lambda(A)$ is a probability vector, and $S(A)$ is the entropy $H(\lambda(A))$ of @sec:majz-schur-convex. Apply the theorem to the convex function $\eta$ on $I = [0, \infty)$.

::: corollary cor:shor-entropy (Entropy of a matrix) {lean="none: Mathlib has no entropy of a matrix"}
The entropy $S$ is concave on the positive semidefinite $n \times n$ matrices. For each positive semidefinite $A$
$$ S(A) \le -\sum_{i = 1}^n \eta(a_{ii}) . $$
:::

::: proof
Part 2 of the theorem shows that $\operatorname{tr}\eta$ is convex, so $S = -\operatorname{tr}\eta$ is concave. Part 1 gives $\sum_i \eta(a_{ii}) \le \operatorname{tr}\eta(A)$.
:::

For $\operatorname{tr} A = 1$ the diagonal is a probability vector, and the corollary says $H(\lambda(A)) \le H(a_{11}, \dots, a_{nn})$. For $A = \frac12 \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$ the eigenvalues are $1$ and $0$, so $S(A) = 0$, and the diagonal $(1/2, 1/2)$ has the entropy $\log 2$. In quantum mechanics a positive semidefinite matrix of trace $1$ describes a state, and $S(A)$ is the entropy of the state.

::: check chk:shor-trace
1. Find $f(A)$ for $A = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ and $f(t) = t^3$, and check part 1 of the theorem.
2. Why is the set $H_n((0, \infty))$ of the positive definite matrices convex?
3. Compute $S(A)$ for $A = \frac14 \begin{pmatrix} 3 & 1 \\ 1 & 1 \end{pmatrix}$ up to two digits, and compare it with the bound of the corollary.
:::
