---
title: Symmetric operators
---

## The spectral theorem at work

Let $U \subset \mathbb{R}^n$ be bounded, open and not empty. Let $A$ be *symmetric* and satisfy @eq:ewk-elliptic, let $c$ be bounded and measurable, and let $\rho$ be measurable with $0 < \rho_0 \le \rho \le \rho_1$. We write
$$ a(u, v) = \int_U \big( A \nabla u \cdot \nabla v + c \, u v \big) \, dx , \qquad \langle u, v \rangle_\rho = \int_U \rho \, u v \, dx . $$ {#eq:eei-forms}
A number $\lambda$ is an *eigenvalue* if there is a function $u \ne 0$ in $H_0^1(U)$ with
$$ a(u, v) = \lambda \, \langle u, v \rangle_\rho \qquad \text{for all } v \in H_0^1(U) . $$ {#eq:eei-weak}
This $u$ is an eigenfunction. It is a weak solution of $-\operatorname{div}(A \nabla u) + cu = \lambda \rho u$. The term $cu$ costs nothing, and we need it in @sec:eei-stable.

::: theorem thm:eei-spectrum (Eigenfunctions of a symmetric operator)
Let $U$, $A$, $c$ and $\rho$ be as above.

1. The eigenvalues form a sequence $\lambda_1 \le \lambda_2 \le \cdots$ with $\lambda_k \to \infty$, in which each one stands as many times as the finite dimension of its eigenspace. There are eigenfunctions $\varphi_k$ for $\lambda_k$ with $\langle \varphi_j, \varphi_k \rangle_\rho = 0$ for $j \ne k$ and $\langle \varphi_k, \varphi_k \rangle_\rho = 1$. They are complete in $L^2(U)$.
2. Let $u = \sum_k c_k \varphi_k \in L^2(U)$. Then $u \in H_0^1(U)$ if and only if $\sum_k |\lambda_k| c_k^2 < \infty$. In this case $a(u, u) = \sum_k \lambda_k c_k^2$, and the series converges in $H^1(U)$.
3. For each $k \ge 1$
$$ \lambda_k = \min_{\dim E = k} \ \max_{u \in E, \, u \ne 0} \frac{a(u, u)}{\langle u, u \rangle_\rho} , $$ {#eq:eei-minmax}
where $E$ runs over the subspaces of $H_0^1(U)$ of dimension $k$. The minimum is attained for the span of $\varphi_1, \dots, \varphi_k$.
:::

::: proof
*Shift.* Let $K = \frac{1}{\rho_0} \sup c_-$. If we replace $c$ by $c + K \rho \ge 0$, then $a(u, u)$ grows by $K \langle u, u \rangle_\rho$. The eigenfunctions stay, and each eigenvalue grows by $K$. All claims are true for the new problem exactly if they are true for the old one. For part 2 note that $\sum_k c_k^2 < \infty$. So let $c \ge 0$.

*The operator.* By @prop:psv-poincare the form $a$ is an inner product on $H_0^1(U)$, and its norm is equivalent to the norm of $H^1(U)$. For $u \in L^2(U)$ let $Gu \in H_0^1(U)$ be the weak solution of $a(Gu, v) = \langle u, v \rangle_\rho$ for all $v \in H_0^1(U)$ (@thm:ewk-existence). $G$ is bounded from $L^2(U)$ to $H_0^1(U)$. Let $T$ be its restriction to the Hilbert space $H = H_0^1(U)$ with the inner product $a$. $T$ is compact, because $H_0^1(U) \to L^2(U)$ is compact (@thm:esm-rellich-kondrachov). It is self-adjoint, since $a(Tu, v) = \langle u, v \rangle_\rho$ is symmetric in $u$ and $v$. For $u \ne 0$ we have $a(Tu, u) = \langle u, u \rangle_\rho > 0$, so all eigenvalues of $T$ are positive and $\ker T = \{0\}$.

*Part 1.* $H$ is separable, as a subspace of the product of $n + 1$ copies of $L^2(U)$. By @cor:cst-eigenbasis it has a complete orthonormal system $w_1, w_2, \dots$ of eigenvectors of $T$, with eigenvalues $\tau_1 \ge \tau_2 \ge \cdots > 0$. It is infinite, because $H$ has infinite dimension, and $\tau_k \to 0$. By definition $T w = \tau w$ means $\langle w, v \rangle_\rho = \tau \, a(w, v)$ for all $v$. So $w$ is an eigenfunction for $\lambda = \frac1\tau$, and we get all of them in this way. Let $\lambda_k = \frac{1}{\tau_k}$ and $\varphi_k = \sqrt{\lambda_k} \, w_k$. Then
$$ \langle \varphi_j, \varphi_k \rangle_\rho = \sqrt{\lambda_j \lambda_k} \, \tau_j \, a(w_j, w_k) , $$
which is $1$ for $j = k$ and $0$ otherwise. The span of the $\varphi_k$ is dense in $H_0^1(U)$, and this space is dense in $L^2(U)$. The norm of $\langle \cdot, \cdot \rangle_\rho$ is equivalent to the norm of $L^2(U)$. So the $\varphi_k$ are complete.

*Part 2.* Let $u \in H_0^1(U)$. Then $u = \sum_k d_k w_k$ in $H$ with $d_k = a(u, w_k)$, and $a(u, u) = \sum_k d_k^2$. The series converges also in $L^2(U)$, so $c_k \sqrt{\lambda_k} = d_k$. This gives $\sum_k \lambda_k c_k^2 = a(u, u)$. Conversely, if $\sum_k \lambda_k c_k^2 < \infty$, then $\sum_k \sqrt{\lambda_k} \, c_k w_k$ converges in $H$. Its limit is in $H_0^1(U)$, and it is $u$, because the series converges to $u$ in $L^2(U)$.

*Part 3.* The Rayleigh quotient of $T$ in $H$ is $\langle u, u \rangle_\rho / a(u, u)$. By @thm:cst-min-max $\tau_k$ is the maximum over $E$ of its minimum on $E$, and the span of $w_1, \dots, w_k$ attains it. Take reciprocals.
:::

The proof is the one of @thm:psv-eigenfunctions. Nothing in it uses that $A$ is smooth, or that $\partial U$ is.

## Which tones go down

The formula @eq:eei-minmax compares two problems without solving one of them.

::: corollary cor:eei-monotone (Comparison of eigenvalues)
1. Let $A \xi \cdot \xi \le \tilde A \xi \cdot \xi$ for all $\xi$ and $c \le \tilde c$ almost everywhere, with the same $\rho$ and $U$. Then $\lambda_k \le \tilde \lambda_k$ for all $k$.
2. Let $c \ge 0$ and $\rho \le \tilde \rho$, with the same $A$, $c$ and $U$. Then $\lambda_k \ge \tilde \lambda_k$ for all $k$.
3. Let $\tilde U \subseteq U$ be open and not empty, with the same $A$, $c$ and $\rho$. Then $\lambda_k(U) \le \lambda_k(\tilde U)$ for all $k$.
:::

::: proof
In parts 1 and 2 the quotient in @eq:eei-minmax changes in one direction for each $u$, so the maxima over $E$ and their minimum do too. In part 2 we use $a(u, u) \ge 0$. In part 3 a function of $H_0^1(\tilde U)$, extended by $0$, is in $H_0^1(U)$ with the same integrals. So $U$ has more spaces $E$, and its minimum is not larger.
:::

Stiffer or smaller drums have higher tones, and heavier drums have lower ones. The answer holds for each tone, not only for the first. For $c = 0$ let $\lambda_k^0$ be the eigenvalues of $-\Delta$ in $U$. The corollary and $a_0 |\xi|^2 \le A \xi \cdot \xi \le a_1 |\xi|^2$ give
$$ \frac{a_0}{\rho_1} \, \lambda_k^0 \le \lambda_k \le \frac{a_1}{\rho_0} \, \lambda_k^0 . $$ {#eq:eei-two-sided}
If $\partial U$ is a null set, then Weyl's law (@thm:psv-weyl) shows that $\lambda_k$ lies between two positive multiples of $k^{2/n}$. In the same way, if two operators on the same $U$ with the same $\rho$ have $(1 - \varepsilon) A \xi \cdot \xi \le \tilde A \xi \cdot \xi \le (1 + \varepsilon) A \xi \cdot \xi$ and $c = \tilde c = 0$, then all their eigenvalues agree up to the factor $1 \pm \varepsilon$. So eigenvalues are stable, even where the coefficients are rough.

::: example ex:eei-stiff (One half gets stiffer)
Let $U = (0, 1)$, $\rho = 1$, and let $A = 1$ on the left half and $A = \kappa$ on the right half. @fig:eei-monotone shows the first three eigenvalues. They increase with $\kappa$, by part 1. For $\kappa = 1$ they are $9.870$, $39.48$ and $88.83$. For $\kappa \to \infty$ the right half becomes a rigid rod that is fixed at $x = 1$. The left half feels a fixed end at $x = \frac12$, and $\lambda_k \to 4 k^2 \pi^2$, the eigenvalues of $(0, \frac12)$. By part 3 these numbers are upper bounds for all $\kappa$.
:::

::: figure fig:eei-monotone {fig=n11-eei-monotone width=0.85}
The first three eigenvalues of $-(A u')' = \lambda u$ on $(0, 1)$ with $A = 1$ on $(0, \frac12)$ and $A = \kappa$ on $(\frac12, 1)$, against $\kappa$ on logarithmic scales. The dashed lines are the limits $4 \pi^2$, $16 \pi^2$ and $36 \pi^2$ for $\kappa \to \infty$.
:::

## Smooth data

N9 proved that the eigenfunctions of $-\Delta$ are smooth inside $U$, and it left the boundary to this volume.

::: proposition prop:eei-regularity (Smooth eigenfunctions)
Let $u$ be an eigenfunction as in @eq:eei-weak.

1. If $A$, $c$ and $\rho$ are of class $C^\infty$ in $U$, then $u \in C^\infty(U)$, after a change on a null set.
2. If in addition $\partial U$ is of class $C^\infty$ and $A$, $c$ and $\rho$ are in $C^\infty(\bar U)$, then $u \in C^\infty(\bar U)$, and $u = 0$ on $\partial U$.
:::

::: proof
The function $u \in H_0^1(U)$ is a weak solution of $-\operatorname{div}(A \nabla u) + (c - \lambda \rho) u = 0$. The right side $0$ is smooth. So part 1 is @thm:edq-interior-smooth, and part 2 is @cor:edq-smooth. The boundary value is $0$ by @thm:esb-trace-kernel.
:::

The trick is to put $\lambda \rho u$ on the left side. The theorems of Chapter 4 do not ask for the sign of the last coefficient. If $A$ jumps, then $\nabla u$ can jump too, and Chapter 9 shows what remains: eigenfunctions are Hölder continuous for all bounded $A$.

Is $\lambda_1$ simple? For $-\Delta$ in a connected set it is, by @prop:psv-first. In a connected set the same is true for every operator of this section (@exr:eei-simple).

::: check chk:eei-symmetric
1. Where does the proof of @thm:eei-spectrum use that $A$ is symmetric?
2. Let $U$ be a disc, $A = I$ and $c = 0$. We replace $\rho = 1$ in a small hole by $\rho = 100$. Give bounds for the new $\lambda_1$ that hold for each hole.
3. Why does part 2 of @cor:eei-monotone need $c \ge 0$? Give an example with constant functions $c$ and $\rho$.
4. The square $(0, 1)^2$ has no smooth boundary. Are its eigenfunctions smooth on the closure?
:::
