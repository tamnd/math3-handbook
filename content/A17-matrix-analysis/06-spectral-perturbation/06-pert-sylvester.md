---
title: The equation AX - XB = Y
---

The next two sections compare eigenvectors in place of eigenvalues. Let $A$ be Hermitian, and let $\hat A = A + H$. Eigenvectors of $A$ for one group of eigenvalues span a subspace. How far does this subspace turn when $A$ changes to $\hat A$? Section 6.7 shows that the answer comes from a linear equation for an unknown matrix $X$. This section studies that equation.

Let $A \in M_m$, $B \in M_n$ and $Y \in \mathbb{C}^{m \times n}$. We call
$$ AX - XB = Y , \qquad X \in \mathbb{C}^{m \times n} , $$ {#eq:pert-sylvester}
the **Sylvester equation** for $A$ and $B$. The map $X \mapsto AX - XB$ is linear on the space $\mathbb{C}^{m \times n}$. By @cor:tp-sylvester, used with $-B$ in place of $B$, the equation has exactly one solution for each $Y$ if and only if $A$ and $B$ have no common eigenvalue.

For $m = n = 1$ the equation is $ax - xb = y$, with the solution $x = y/(a - b)$ when $a \ne b$. So the solution is large when $a$ and $b$ are close, and $|x| = |y|/|a - b|$. For matrices we want a bound of the same form: the norm of $X$ is at most the norm of $Y$ divided by the distance between the two spectra. This holds in some cases, and in other cases it holds only with a constant.

## Separated spectra

For two finite sets $S$ and $T$ of complex numbers, we call the number $\min\{|s - t| : s \in S, t \in T\}$ their separation. When $S$ and $T$ are the sets of eigenvalues of two matrices, this number is the **separation of two spectra**. We use the same words for two parts of the eigenvalues of one matrix. If $A$ and $B$ have the separation $\delta > 0$, then they have no common eigenvalue, and the Sylvester equation has exactly one solution.

For the norms we use the unitarily invariant norms $\lVert \cdot \rVert_\Phi$ of Chapter 5. Let $X$ be an $m \times n$ matrix and put $s = \max(m, n)$. Then $\lVert X \rVert_\Phi$ is the norm of the $s \times s$ matrix with $X$ in its upper left corner and zeros elsewhere, where $\Phi$ is a symmetric gauge function on $\mathbb{R}^s$ (Section 5.2). So $\lVert X \rVert_\Phi = \Phi(\sigma_1(X), \dots, \sigma_s(X))$. This includes the operator norm and the Frobenius norm.

::: theorem thm:pert-sylvester (A bound for the Sylvester equation) {lean="none: Mathlib has no unitarily invariant norms"}
Let $A \in M_m$ be invertible and $B \in M_n$. Let $r \ge 0$ and $\delta > 0$ be numbers with
$$ \lVert A^{-1} \rVert \le \frac{1}{r + \delta} , \qquad \lVert B \rVert \le r . $$
Then for each $Y \in \mathbb{C}^{m \times n}$ the equation $AX - XB = Y$ has exactly one solution $X$, and
$$ \delta \, \lVert X \rVert_\Phi \le \lVert Y \rVert_\Phi $$ {#eq:pert-sylvester-bound}
for each symmetric gauge function $\Phi$.
:::

::: proof
Let $X$ be a solution. Multiply the equation by $A^{-1}$ on the left: $X = A^{-1}Y + A^{-1}XB$. By the triangle inequality and @prop:uinv-ideal for rectangular matrices,
$$ \lVert X \rVert_\Phi \le \lVert A^{-1} \rVert \, \lVert Y \rVert_\Phi + \lVert A^{-1} \rVert \, \lVert X \rVert_\Phi \, \lVert B \rVert \le \frac{\lVert Y \rVert_\Phi + r\lVert X \rVert_\Phi}{r + \delta} . $$
Multiply by $r + \delta$ and subtract $r\lVert X \rVert_\Phi$. This gives @eq:pert-sylvester-bound. For $Y = 0$ the bound gives $X = 0$, so the linear map $X \mapsto AX - XB$ on $\mathbb{C}^{m \times n}$ has the kernel $\{0\}$. A linear map of a finite-dimensional space to itself with the kernel $\{0\}$ is onto, so each $Y$ has exactly one solution.
:::

The conditions imply that the eigenvalues of $B$ lie in the disc $|z| \le r$, and those of $A$ lie in the region $|z| \ge r + \delta$. For a Hermitian matrix the norm is the largest $|\lambda|$, so we can move the center of the disc and get a form with an interval.

::: corollary cor:pert-sylvester-hermitian (An interval and its outside) {lean="none: Mathlib has no unitarily invariant norms"}
Let $A \in H_m$ and $B \in H_n$. Let $a \le b$ and $\delta > 0$. Suppose that all the eigenvalues of $B$ lie in $[a, b]$ and that no eigenvalue of $A$ lies in $(a - \delta, b + \delta)$. Then for each $Y \in \mathbb{C}^{m \times n}$ the equation $AX - XB = Y$ has exactly one solution, and $\delta\lVert X \rVert_\Phi \le \lVert Y \rVert_\Phi$ for each symmetric gauge function $\Phi$.
:::

::: proof
Let $c = (a + b)/2$ and $r = (b - a)/2$. Then $AX - XB = (A - cI)X - X(B - cI)$, so $X$ solves the equation for $A - cI$ and $B - cI$. By the spectral theorem (@thm:spec-complex), $B - cI = UDU^*$ with a unitary $U$ and a real diagonal $D$, whose entries are the numbers $\mu - c$ for the eigenvalues $\mu$ of $B$. These lie in $[-r, r]$, and $\lVert B - cI \rVert = \lVert D \rVert \le r$. Each eigenvalue $\lambda$ of $A$ has $\lambda \le a - \delta$ or $\lambda \ge b + \delta$, so $|\lambda - c| \ge r + \delta$. So $A - cI$ is invertible, and $(A - cI)^{-1}$ is unitarily similar to a diagonal matrix with the entries $1/(\lambda - c)$. Thus $\lVert (A - cI)^{-1} \rVert \le 1/(r + \delta)$. Now apply @thm:pert-sylvester.
:::

The roles of $A$ and $B$ can be exchanged. If $AX - XB = Y$ with Hermitian $A$ and $B$, then taking the adjoint gives $BX^* - X^*A = -Y^*$. The matrices $X^*X$ and $XX^*$ have the same nonzero eigenvalues, so $\lVert X^* \rVert_\Phi = \lVert X \rVert_\Phi$. So the bound also holds when the eigenvalues of $A$ lie in $[a, b]$ and those of $B$ lie outside $(a - \delta, b + \delta)$. @fig:pert-gap shows the first case: the eigenvalues of $B$ in $[a, b]$ and those of $A$ outside $(a - \delta, b + \delta)$.

::: figure fig:pert-gap {fig=a17-pert-gap width=0.95}
The positions of the eigenvalues of $B$ and of $A$ in @cor:pert-sylvester-hermitian, for $[a, b] = [1, 2]$ and $\delta = 0.5$. Top: the eigenvalues of $B$ (blue) lie in the interval $[a, b]$. Bottom: the eigenvalues of $A$ (black) lie outside the shaded interval $(a - \delta, b + \delta)$. The center $c$ and the half length $r$ of $[a, b]$ are the numbers of the proof. Section 6.7 uses the same picture for two parts of the spectra of $A$ and of $A + H$.
:::

## Normal matrices in the Frobenius norm

If we know only the separation of the two spectra, the Frobenius norm still gives the bound. We do not need that one spectrum lies in an interval that the other avoids.

::: proposition prop:pert-sylvester-frobenius (Normal matrices in the Frobenius norm) {lean="none: Mathlib has no Frobenius norm bound for the Sylvester equation"}
Let $A \in M_m$ and $B \in M_n$ be normal, and let $|\alpha - \beta| \ge \delta > 0$ for each eigenvalue $\alpha$ of $A$ and each eigenvalue $\beta$ of $B$. Then for each $Y$ the equation $AX - XB = Y$ has exactly one solution, and
$$ \delta \, \lVert X \rVert_F \le \lVert Y \rVert_F . $$ {#eq:pert-sylvester-frobenius}
:::

::: proof
By the spectral theorem (@thm:spec-complex), $A = UDU^*$ and $B = VEV^*$ with unitary $U$ and $V$, $D = \operatorname{diag}(\alpha_1, \dots, \alpha_m)$ and $E = \operatorname{diag}(\beta_1, \dots, \beta_n)$. Put $X' = U^*XV$ and $Y' = U^*YV$. Multiply the equation by $U^*$ on the left and by $V$ on the right. This gives $DX' - X'E = Y'$, that is,
$$ (\alpha_i - \beta_j) \, x'_{ij} = y'_{ij} \qquad \text{for all } i, j . $$
Each $\alpha_i - \beta_j$ is not $0$, so $x'_{ij} = y'_{ij}/(\alpha_i - \beta_j)$ is the only solution, and $|x'_{ij}| \le |y'_{ij}|/\delta$. Sum the squares over $i$ and $j$: $\lVert X' \rVert_F \le \lVert Y' \rVert_F/\delta$. The Frobenius norm does not change under the multiplication by unitary matrices on both sides, so $\lVert X' \rVert_F = \lVert X \rVert_F$ and $\lVert Y' \rVert_F = \lVert Y \rVert_F$.
:::

For the operator norm the constant $1$ is not enough in this case. Let $A = \operatorname{diag}(0, 2)$ and $B = \operatorname{diag}(1, 3)$. The separation is $1$, and the eigenvalues of $A$ and $B$ alternate on the line, so neither set lies in an interval that the other avoids. @exr:pert-sylvester-alternate finds a $Y$ with $\lVert Y \rVert = 1$ for which the solution has $\lVert X \rVert = \sqrt{3/2}$. For Hermitian matrices the constant that is needed is at most $\pi/2$.

::: theorem thm:pert-sylvester-pi-half (The constant $\pi/2$) {lean="none: stated without proof"}
Let $A \in H_m$ and $B \in H_n$, and let $|\alpha - \beta| \ge \delta > 0$ for each eigenvalue $\alpha$ of $A$ and each eigenvalue $\beta$ of $B$. Then for each $Y$ the solution of $AX - XB = Y$ satisfies
$$ \delta \, \lVert X \rVert \le \frac{\pi}{2} \lVert Y \rVert . $$
:::

We do not prove @thm:pert-sylvester-pi-half, and no proof in this book uses it. Albeverio and Motovilov state it for self-adjoint operators on Hilbert spaces, which may be unbounded [@albeveriomotovilov2013, Theorem 3.2]. In that setting no constant smaller than $\pi/2$ works [@albeveriomotovilov2013, Remark 3.3]. Their equation is $X\Lambda_0 - \Lambda_1X = Y$, which is our equation with $\Lambda_1 = A$, $\Lambda_0 = B$ and $-Y$ in place of $Y$.

::: check chk:pert-sylvester
1. Solve $AX - XB = Y$ for $A = \operatorname{diag}(3, 4)$, $B = 1$ and $Y = (1, 1)^{\mathsf T}$, and check the bound of @thm:pert-sylvester with $r = 1$ and $\delta = 2$ in the operator norm.
2. Why does the equation $AX - XA = Y$ never have exactly one solution for each $Y$?
3. In @cor:pert-sylvester-hermitian, let the eigenvalues of $B$ be $1$ and $2$ and those of $A$ be $-1$ and $5$. What is the largest $\delta$ that the corollary allows?
:::
