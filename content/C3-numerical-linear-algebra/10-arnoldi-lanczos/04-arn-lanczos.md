---
title: The Lanczos process
---

For a symmetric matrix the Arnoldi process simplifies a great deal. The Hessenberg matrix becomes tridiagonal, and each new vector needs only the two before it.

## Three terms

::: proposition prop:arn-lanczos-recurrence (The Lanczos recurrence) {lean="none: it follows from the Arnoldi relation, thm:arn-arnoldi-relation, which is also not stated"}
Let $A$ be symmetric, and suppose the Arnoldi process runs $k$ steps without stopping. Then $H_k$ is a symmetric tridiagonal matrix $T_k$ with the diagonal $\alpha_j = h_{jj}$ and the entries $\beta_j = h_{j + 1, j} = h_{j, j + 1} > 0$ beside it, and
$$ \beta_j v_{j + 1} = A v_j - \alpha_j v_j - \beta_{j - 1} v_{j - 1} \qquad (1 \le j \le k) , $$ {#eq:arn-lanczos}
with $\beta_0 v_0 = 0$.
:::

::: proof
By @thm:arn-arnoldi-relation, $H_k = V_k^{\mathsf T} A V_k$, which is symmetric. A symmetric upper Hessenberg matrix has zeros below the first subdiagonal and, by symmetry, above the first superdiagonal, so it is tridiagonal. The entries $h_{j + 1, j}$ are norms, so they are positive when the process does not stop, and $h_{j, j + 1} = h_{j + 1, j}$. Column $j$ of @eq:arn-arnoldi now reads $A v_j = \beta_{j - 1} v_{j - 1} + \alpha_j v_j + \beta_j v_{j + 1}$.
:::

So we do not need the inner products with $v_1, \dots, v_{j - 2}$: they are zero in exact arithmetic. This gives the method of Lanczos [@lanczos1950].

::: definition def:arn-lanczos (Lanczos process)
Let $A$ be a symmetric $n \times n$ matrix and $v \ne 0$. The **Lanczos process** sets $v_0 = 0$, $\beta_0 = 0$, $v_1 = v / \lVert v \rVert$, and for $j = 1, 2, \dots$
$$ w = A v_j - \beta_{j - 1} v_{j - 1} , \quad \alpha_j = v_j^{\mathsf T} w , \quad w \leftarrow w - \alpha_j v_j , \quad \beta_j = \lVert w \rVert , \quad v_{j + 1} = w / \beta_j . $$
It stops when $\beta_j = 0$. After $k$ steps, $T_k$ is the $k \times k$ symmetric tridiagonal matrix with the diagonal $\alpha_1, \dots, \alpha_k$ and the entries $\beta_1, \dots, \beta_{k - 1}$ beside it, and
$$ A V_k = V_k T_k + \beta_k v_{k + 1} e_k^{\mathsf T} . $$ {#eq:arn-lanczos-relation}
:::

::: lean def:arn-lanczos
:::

The process computes $\alpha_j$ after it subtracts $\beta_{j - 1} v_{j - 1}$. In exact arithmetic this changes nothing, since $v_j \perp v_{j - 1}$, and in floating point it is the more accurate order, as Paige showed. The Go function `Lanczos` of `examples/C3/krylov` adds the reorthogonalization of @sec:arn-finite as an option.

::: algorithm alg:arn-lanczos (Lanczos process)
1. $v_1 \leftarrow v / \lVert v \rVert$, $\beta_0 \leftarrow 0$
2. for $j = 1, 2, \dots, k$
3. | $w \leftarrow A v_j - \beta_{j - 1} v_{j - 1}$
4. | $\alpha_j \leftarrow v_j^{\mathsf T} w$, $\ w \leftarrow w - \alpha_j v_j$
5. | optionally, orthogonalize $w$ against earlier vectors (@sec:arn-finite)
6. | $\beta_j \leftarrow \lVert w \rVert$; if $\beta_j = 0$, stop
7. | $v_{j + 1} \leftarrow w / \beta_j$
:::

A step costs one product and about $9n$ flops, whatever $j$ is. If we want only the eigenvalues, the process keeps two vectors and $w$. The Ritz vectors $y = V_k s$ need all of $V_k$, or a second run of the recurrence that forms $y$ as the vectors come back.

## Orthogonal polynomials

Let $A = \sum_{i} \lambda_i u_i u_i^{\mathsf T}$ with orthonormal eigenvectors $u_i$, and let $v_1$ be a unit vector. For polynomials $f$ and $g$ put
$$ \langle f, g \rangle = v_1^{\mathsf T} f(A) \, g(A) \, v_1 = \sum_{i = 1}^{n} w_i f(\lambda_i) g(\lambda_i) , \qquad w_i = (u_i^{\mathsf T} v_1)^{2} . $$ {#eq:arn-spectral-measure}
This is the inner product of a discrete measure, the spectral measure of $A$ and $v_1$. It puts the weight $w_i$ at $\lambda_i$, and its weights add up to $\lVert v_1 \rVert^{2} = 1$.

Let $\pi_j(t) = \det(t I - T_j)$, with $\pi_0 = 1$. Expanding the determinant along its last row gives
$$ \pi_j(t) = (t - \alpha_j) \, \pi_{j - 1}(t) - \beta_{j - 1}^{2} \, \pi_{j - 2}(t) , $$ {#eq:arn-pi-recurrence}
with $\pi_{-1} = 0$. Compare with @eq:arn-lanczos, written as $\beta_j v_{j + 1} = (A - \alpha_j I) v_j - \beta_{j - 1} v_{j - 1}$. Induction on $j$ with @eq:arn-pi-recurrence gives
$$ v_{j + 1} = \frac{\pi_j(A) \, v_1}{\beta_1 \beta_2 \cdots \beta_j} . $$

So the orthonormality of the Lanczos vectors says that $\langle \pi_i, \pi_j \rangle = 0$ for $i \ne j$, and $\langle \pi_j, \pi_j \rangle = (\beta_1 \cdots \beta_j)^{2}$. The characteristic polynomials of the $T_j$ are the monic orthogonal polynomials of the spectral measure, and @eq:arn-pi-recurrence is the three-term recurrence of @thm:bap-three-term. The coefficients match: the $\alpha_k$ of C1 is our $\alpha_{k + 1}$, and the $\beta_k$ of C1 is our $\beta_k^{2} = \langle \pi_k, \pi_k \rangle / \langle \pi_{k - 1}, \pi_{k - 1} \rangle$. The Lanczos process computes the recurrence of a measure that it never sees, with products by $A$ in place of integrals.

## Lanczos as Gauss quadrature

Write $T_k = S \Theta S^{\mathsf T}$ with $\Theta = \operatorname{diag}(\theta_1, \dots, \theta_k)$ and $S$ orthogonal, and let $s_{1i}$ be the first entry of column $i$ of $S$. The Ritz values $\theta_i$ are the roots of $\pi_k$, which are the nodes of the Gauss rule of C1.

::: theorem thm:arn-gauss-quadrature (Lanczos and Gauss quadrature) {lean="none: the statement needs the spectral measure of A at v_1 and the Gauss rule for it, and Mathlib has no Gauss quadrature"}
Let $A$ be symmetric, and suppose the Lanczos process runs $k$ steps from the unit vector $v_1$ with $\beta_1, \dots, \beta_{k - 1} > 0$. Then for every polynomial $p$ of degree at most $2k - 1$,
$$ v_1^{\mathsf T} p(A) \, v_1 = e_1^{\mathsf T} p(T_k) \, e_1 = \sum_{i = 1}^{k} s_{1i}^{2} \, p(\theta_i) . $$ {#eq:arn-gauss}
The right side is the Gauss rule with $k$ nodes for the spectral measure @eq:arn-spectral-measure.
:::

::: proof
The proof of @thm:arn-minimal, with $H_k = T_k$, shows that $A^{a} v_1 = V_k T_k^{a} e_1$ for $a \le k - 1$, and that $A^{k} v_1 = V_k T_k^{k} e_1 + c \, v_{k + 1}$ with $v_{k + 1} \perp V_k$ (if $\beta_k = 0$, take $c = 0$). Let $m \le 2k - 1$, and write $m = a + b$ with $0 \le a \le k - 1$ and $0 \le b \le k$. Then
$$ v_1^{\mathsf T} A^{m} v_1 = (A^{a} v_1)^{\mathsf T} (A^{b} v_1) = e_1^{\mathsf T} T_k^{a} V_k^{\mathsf T} \bigl( V_k T_k^{b} e_1 + c' v_{k + 1} \bigr) = e_1^{\mathsf T} T_k^{m} e_1 , $$
where $c' = 0$ unless $b = k$. Both sides of @eq:arn-gauss are linear in $p$, so the first equation holds. For the second, $e_1^{\mathsf T} p(T_k) e_1 = e_1^{\mathsf T} S p(\Theta) S^{\mathsf T} e_1 = \sum_i s_{1i}^{2} p(\theta_i)$.

The nodes $\theta_i$ are the roots of $\pi_k$, the orthogonal polynomial of degree $k$ for the measure. The rule integrates every polynomial of degree less than $k$ exactly, so it is the interpolatory rule with these nodes, which is the Gauss rule of @def:qdr-gauss.
:::

The weights $s_{1i}^{2}$ are positive and add up to $\lVert S^{\mathsf T} e_1 \rVert^{2} = 1$, as for every Gauss rule. The rule is exact for degree $2k - 1$ and no more. For $p = \pi_k^{2}$ the right side of @eq:arn-gauss is 0, while the left side is $(\beta_1 \cdots \beta_k)^{2}$ (@exr:arn-gauss-degree). @fig:arn-gauss shows the rule for $A = \operatorname{diag}(1, \dots, 20)$ and $v_1$ with equal entries, where the spectral measure puts the weight $1/20$ at each integer from 1 to 20. With five steps the rule gives $v_1^{\mathsf T} A^{j} v_1$ to rounding for $j \le 9$, and with the relative error $1.05 \cdot 10^{-5}$ for $j = 10$.

::: figure fig:arn-gauss {fig=c3-arn-gauss width=0.85}
Lanczos as Gauss quadrature for $A = \operatorname{diag}(1, \dots, 20)$ and $v_1$ with equal entries. The thin stems are the spectral measure, the weight $1/20$ at each eigenvalue. The thick stems are the nodes $\theta_i$ and the weights $s_{1i}^{2}$ of five Lanczos steps. The weights are 0.1227, 0.2368, 0.2811, 0.2368 and 0.1227 at 1.5091, 5.1774, 10.5, 15.8226 and 19.4909. The rule is exact for $v_1^{\mathsf T} A^{j} v_1$ with $j \le 9$.
:::

This view gives estimates $e_1^{\mathsf T} f(T_k) e_1$ of quadratic forms $v_1^{\mathsf T} f(A) v_1$, for example with $f(t) = 1/t$ [@golubmeurant2010]. It also gives the error estimates for the conjugate gradient method that Chapter 12 uses [@meurantstrakos2006].

## Interlacing

The matrix $T_k$ is $T_{k + 1}$ without its last row and column. So the Cauchy interlacing theorem applies.

::: proposition prop:arn-ritz-interlace (The Ritz values interlace) {lean="none: the proof is the Cauchy interlacing theorem for T_k inside T_(k+1), and Mathlib has no interlacing theorem for the eigenvalues of symmetric matrices"}
Let $A$ be symmetric, and let $\theta_1^{(k)} \ge \dots \ge \theta_k^{(k)}$ be the Ritz values after $k$ Lanczos steps. If the process runs $k + 1$ steps, then
$$ \theta_1^{(k + 1)} \ge \theta_1^{(k)} \ge \theta_2^{(k + 1)} \ge \theta_2^{(k)} \ge \dots \ge \theta_k^{(k)} \ge \theta_{k + 1}^{(k + 1)} . $$
:::

The proof is @exr:arn-ritz-interlace. So the largest Ritz value increases with $k$ and the smallest decreases, as the fan of @fig:arn-opening shows.

::: check chk:arn-lanczos
1. Compute $\alpha_1$, $\beta_1$ and $\alpha_2$ for $A = \operatorname{diag}(1, 3)$ and $v = (1, 1)^{\mathsf T}$, and find the Ritz values of $T_2$.
2. Why does the Lanczos process not need the inner products $v_i^{\mathsf T} A v_j$ for $i \le j - 2$?
3. Which degree of polynomial does the Gauss rule of 10 Lanczos steps integrate exactly?
:::
