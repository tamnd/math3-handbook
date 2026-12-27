---
title: Symmetric indefinite systems
---

Conjugate gradients needs a symmetric positive definite matrix. For a symmetric matrix with eigenvalues of both signs, its iterate can fail to exist, since $T_k$ can be singular. GMRES works, and for a symmetric matrix it has a short recurrence.

## MINRES

Let $A$ be symmetric. Then $H_k = V_k^{\mathsf T} A V_k$ is symmetric and Hessenberg, so it is the tridiagonal matrix $T_k$ of the Lanczos process (@def:arn-lanczos). The Arnoldi relation becomes $A V_k = V_{k + 1} \tilde{T}_k$, where $\tilde{T}_k$ is $T_k$ with the row $\beta_k e_k^{\mathsf T}$ added. Each column of $\tilde{T}_k$ has at most three entries, so after the rotations the triangular $R_k$ has only its diagonal and two diagonals above it.

::: definition def:gmr-minres (MINRES) {lean="none: an informal definition of an algorithm by reference to GMRES, the Lanczos process and an update in pseudocode"}
**MINRES** is GMRES for a symmetric matrix, carried out with the Lanczos process in place of Arnoldi and with the update below.
:::

Let $D_k = V_k R_k^{-1}$, with columns $d_1, \dots, d_k$. Then $D_k R_k = V_k$, and since $R_k$ has three diagonals, column $j$ of this equation gives
$$ d_j = \bigl( v_j - r_{j - 1, j} \, d_{j - 1} - r_{j - 2, j} \, d_{j - 2} \bigr) / r_{jj} . $$ {#eq:gmr-minres-d}
The entries $g_1, \dots, g_{k - 1}$ do not change at step $k$ (@prop:gmr-givens-residual), so $x_k = x_0 + D_k g = x_{k - 1} + g_k d_k$.

::: algorithm alg:gmr-minres (MINRES)
1. $\gamma_1 \leftarrow \lVert r_0 \rVert$, $v_1 \leftarrow r_0 / \gamma_1$, $d_0 = d_{-1} \leftarrow 0$
2. for $k = 1, 2, \dots$
3. | one Lanczos step: $\alpha_k$, $\beta_k$, $v_{k + 1}$
4. | apply $G_{k - 2}$, $G_{k - 1}$ to the column $(\beta_{k - 1}, \alpha_k, \beta_k)$; choose $G_k$ that zeroes $\beta_k$
5. | $d_k$ by @eq:gmr-minres-d; $\ x_k \leftarrow x_{k - 1} + c_k \gamma_k d_k$; $\ \gamma_{k + 1} \leftarrow -s_k \gamma_k$
6. | if $\lvert \gamma_{k + 1} \rvert \le \mathrm{tol} \cdot \lVert b \rVert$, stop
:::

A step costs one product and about $15 n$ operations, and MINRES stores a few vectors (about seven). In exact arithmetic its iterates are those of GMRES, and the Go test `TestMINRES` finds the two residual curves equal to $10^{-12}$. MINRES is due to Paige and Saunders [@paige1975].

## Two intervals

For symmetric $A$, @thm:gmr-diagonalizable holds with $\kappa(X) = 1$, so the problem is the polynomial approximation on the eigenvalues. Let them lie in $[-b, -a] \cup [a, b]$ with $0 < a < b$, and let $\kappa = b / a$. Write $C_l$ for the Chebyshev polynomial of degree $l$ (@def:bap-chebyshev-t), since $T_k$ is the Lanczos matrix.

::: proposition prop:gmr-minres-intervals (MINRES on two intervals) {lean="none: the bound needs the eigenvalue bound, thm:gmr-diagonalizable, and a polynomial of the Chebyshev problem on two intervals, and neither is stated here"}
If the eigenvalues of the symmetric $A$ lie in $[-b, -a] \cup [a, b]$, then
$$ \frac{\lVert r_k \rVert}{\lVert r_0 \rVert} \le 2 \Bigl( \frac{\kappa - 1}{\kappa + 1} \Bigr)^{\lfloor k / 2 \rfloor} . $$ {#eq:gmr-two-intervals}
:::

::: proof
Let $l = \lfloor k / 2 \rfloor$ and $t_0 = (b^2 + a^2) / (b^2 - a^2)$. The polynomial
$$ q(x) = \frac{C_l \bigl( (b^2 + a^2 - 2 x^2) / (b^2 - a^2) \bigr)}{C_l(t_0)} $$
has degree $2 l \le k$ and $q(0) = 1$, so $q \in \mathcal{P}_k^0$. For $a^2 \le x^2 \le b^2$ the argument of $C_l$ lies in $[-1, 1]$, so $\lvert q(x) \rvert \le 1 / C_l(t_0)$. By @eq:bap-chebyshev-outside, $C_l(t_0) \ge \frac12 \bigl( t_0 + \sqrt{t_0^2 - 1} \bigr)^l$, and
$$ t_0 + \sqrt{t_0^2 - 1} = \frac{\kappa^2 + 1 + 2 \kappa}{\kappa^2 - 1} = \frac{\kappa + 1}{\kappa - 1} . $$
Now use @thm:gmr-diagonalizable with $\kappa(X) = 1$.
:::

The substitution $x \mapsto x^2$ maps both intervals onto $[a^2, b^2]$, whose condition number is $\kappa^2$. So two steps on two intervals gain what one step gains on one interval with the condition number $\kappa^2$. For a positive definite matrix with eigenvalues in $[a, b]$, the rate per step is $(\sqrt{\kappa} - 1) / (\sqrt{\kappa} + 1)$; on two intervals it is about $((\kappa - 1) / (\kappa + 1))^{1/2}$, much slower. For two intervals of the same length, $[\alpha, \beta] \cup [\gamma, \delta]$ with $\alpha < \beta < 0 < \gamma < \delta$, the same idea gives the bound [@greenbaum1997]
$$ 2 \Bigl( \frac{\sqrt{\lvert \alpha \delta \rvert} - \sqrt{\lvert \beta \gamma \rvert}}{\sqrt{\lvert \alpha \delta \rvert} + \sqrt{\lvert \beta \gamma \rvert}} \Bigr)^{\lfloor k / 2 \rfloor} . $$

@fig:gmr-minres-intervals shows the case $a = 1$, $b = 2$, where the bound is $2 (1/3)^{\lfloor k / 2 \rfloor}$. The residual follows the bound closely, and it does not move at odd steps. The spectrum is symmetric about 0 and $r_0$ has equal weights on $\pm \lambda$, so the even part $(p(x) + p(-x))/2$ of a polynomial is as good as the polynomial. MINRES needs 26 steps to reduce the residual by $10^{-6}$. On $[1, 2]$ it needs 8.

::: figure fig:gmr-minres-intervals {fig=c3-gmr-minres-intervals width=0.9}
MINRES on a diagonal matrix with 100 eigenvalues equally spaced in each of $[-2, -1]$ and $[1, 2]$. (a) The polynomial $q$ of the proof for $k = 6$. (b) The residuals, the bound $2 (1/3)^{\lfloor k / 2 \rfloor}$, and MINRES on 200 eigenvalues in $[1, 2]$.
:::

::: check chk:gmr-minres
1. Why is $H_k$ tridiagonal when $A$ is symmetric?
2. Why does MINRES need to store only a few vectors?
3. Why is a spectrum on both sides of 0 harder than one on one side?
:::
