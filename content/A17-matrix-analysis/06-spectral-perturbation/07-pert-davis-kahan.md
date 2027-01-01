---
title: Principal angles and the theorem of Davis and Kahan
---

An eigenvector is fixed only up to a scalar factor, and for a multiple eigenvalue only its eigenspace is fixed. So to compare eigenvectors of $A$ and of $A + H$ we compare subspaces, and we measure the distance of two subspaces by angles. In this section $P$ and $Q$ are orthogonal projections on $\mathbb{C}^n$ ([[orthogonal-projection|orthogonal projections]]), that is, $P^* = P = P^2$, and we write
$$ P' = I - P , \qquad Q' = I - Q . $$
Then $P'$ is the orthogonal projection onto the orthogonal complement of the range of $P$, and $PP' = P'P = 0$. If the $n \times k$ matrix $P_1$ has orthonormal columns that span the range of $P$, then $P = P_1P_1^*$.

## Principal angles

Two lines in $\mathbb{C}^n$, spanned by unit vectors $p$ and $q$, have the angle $\theta \in [0, \pi/2]$ with $\cos\theta = |q^*p|$. For two subspaces of the same dimension $k$ there are $k$ angles.

::: definition def:pert-angles (Principal angles) {lean="none: Mathlib has inner product spaces, but no principal angles between subspaces"}
Let $\mathcal{P}$ and $\mathcal{Q}$ be subspaces of $\mathbb{C}^n$ of the same dimension $k \ge 1$. Let the columns of the $n \times k$ matrices $P_1$ and $Q_1$ be orthonormal bases of $\mathcal{P}$ and of $\mathcal{Q}$. The singular values of the $k \times k$ matrix $Q_1^*P_1$ lie in $[0, 1]$, and we write them as $\cos\theta_1 \ge \dots \ge \cos\theta_k$ with $0 \le \theta_1 \le \dots \le \theta_k \le \pi/2$. We call $\theta_1, \dots, \theta_k$ the *principal angles* between $\mathcal{P}$ and $\mathcal{Q}$, and we put $\Theta = \operatorname{diag}(\theta_1, \dots, \theta_k)$.
:::

The singular values lie in $[0, 1]$, since $\lVert Q_1^*P_1 \rVert \le \lVert Q_1^* \rVert \, \lVert P_1 \rVert = 1$. The angles do not depend on the choice of the bases. Other orthonormal bases have the form $P_1W$ and $Q_1V$ with unitary $k \times k$ matrices $W$ and $V$, and $(Q_1V)^*(P_1W) = V^*(Q_1^*P_1)W$ has the same singular values. The angles are symmetric in $\mathcal{P}$ and $\mathcal{Q}$, since $P_1^*Q_1 = (Q_1^*P_1)^*$ has the same singular values. For $k = 1$ we get the angle of two lines. The angle $\theta_1$ is $0$ exactly when the two subspaces share a nonzero vector, and all the angles are $0$ exactly when $\mathcal{P} = \mathcal{Q}$.

::: example ex:pert-two-planes (Two planes in space)
In $\mathbb{R}^3$ let $\mathcal{P}$ be the plane $x_3 = 0$, with the basis $e_1, e_2$. Let $\mathcal{Q}$ have the orthonormal basis $e_1$ and $w = (0, \cos\varphi, \sin\varphi)$ for an angle $0 \le \varphi \le \pi/2$. Then
$$ Q_1^*P_1 = \begin{pmatrix} e_1^{\mathsf T}e_1 & e_1^{\mathsf T}e_2 \\ w^{\mathsf T}e_1 & w^{\mathsf T}e_2 \end{pmatrix} = \begin{pmatrix} 1 & 0 \\ 0 & \cos\varphi \end{pmatrix} , $$
so the principal angles are $\theta_1 = 0$ and $\theta_2 = \varphi$. The angle $0$ belongs to the common line through $e_1$. The angle $\varphi$ is the angle between $e_2$ and $w$, two vectors perpendicular to the common line. @fig:pert-angles shows the two planes.
:::

::: figure fig:pert-angles {fig=a17-pert-angles width=0.8}
The planes $\mathcal{P}$ (the plane $x_3 = 0$) and $\mathcal{Q}$ of @ex:pert-two-planes for $\varphi = 40^\circ$. They meet in the line through $e_1$, which gives the principal angle $\theta_1 = 0$. The vectors $e_2$ in $\mathcal{P}$ and $w$ in $\mathcal{Q}$ are perpendicular to this line, and their angle is $\theta_2 = \varphi$.
:::

The next result connects the angles with the norm of $P - Q$.

::: proposition prop:pert-angles (Angles and projections) {lean="none: Mathlib has orthogonal projections, but no principal angles"}
Let $P$ and $Q$ be orthogonal projections on $\mathbb{C}^n$.

1. $\lVert P - Q \rVert = \max(\lVert Q'P \rVert, \lVert P'Q \rVert)$.
2. Let $P$ and $Q$ both have the rank $k \ge 1$, and let $\theta_1 \le \dots \le \theta_k$ be the principal angles between their ranges. Then the singular values of $Q'P$ are $\sin\theta_k, \dots, \sin\theta_1$ and $n - k$ zeros, and so are the singular values of $P'Q$. In particular
$$ \lVert P - Q \rVert = \lVert Q'P \rVert = \sin\theta_k , $$ {#eq:pert-angles}
the sine of the largest principal angle.
:::

::: proof
1. Expand: $Q'P - QP' = P - QP - Q + QP = P - Q$. Let $x \in \mathbb{C}^n$, and write $u = Px$ and $w = P'x$, so $x = u + w$ and $\lVert x \rVert^2 = \lVert u \rVert^2 + \lVert w \rVert^2$. Then $(P - Q)x = Q'u - Qw$. The vectors $Q'u$ and $Qw$ are orthogonal, since $(Qw)^*Q'u = w^*QQ'u = 0$. So
$$ \lVert (P - Q)x \rVert^2 = \lVert Q'Pu \rVert^2 + \lVert QP'w \rVert^2 \le \lVert Q'P \rVert^2\lVert u \rVert^2 + \lVert QP' \rVert^2\lVert w \rVert^2 \le m^2\lVert x \rVert^2 , $$
where $m = \max(\lVert Q'P \rVert, \lVert QP' \rVert)$. So $\lVert P - Q \rVert \le m$. Conversely $Q'(P - Q) = Q'P$, since $Q'Q = 0$, so $\lVert Q'P \rVert \le \lVert Q' \rVert \, \lVert P - Q \rVert \le \lVert P - Q \rVert$. In the same way $(P - Q)P' = -QP'$ gives $\lVert QP' \rVert \le \lVert P - Q \rVert$. So $\lVert P - Q \rVert = m$. Finally $\lVert QP' \rVert = \lVert (QP')^* \rVert = \lVert P'Q \rVert$.

2. Write $P = P_1P_1^*$ and $Q = Q_1Q_1^*$ as in @def:pert-angles, and let $C = Q_1^*P_1$. The matrix $Q'$ is Hermitian with $Q'^2 = Q'$, so
$$ (Q'P)^*(Q'P) = PQ'P = P - PQP = P_1P_1^* - P_1C^*CP_1^* = P_1(I - C^*C)P_1^* . $$
The Hermitian matrix $C^*C$ has the eigenvalues $\cos^2\theta_i$, so $C^*C = W\operatorname{diag}(\cos^2\theta_1, \dots, \cos^2\theta_k)W^*$ with a unitary $W$. Let $V = P_1W$. It has orthonormal columns $v_1, \dots, v_k$, and
$$ PQ'P = V\operatorname{diag}(\sin^2\theta_1, \dots, \sin^2\theta_k)V^* . $$
So $PQ'P\,v_i = \sin^2\theta_i \, v_i$, and $PQ'P$ maps each vector orthogonal to $v_1, \dots, v_k$ to $0$. Thus the eigenvalues of $(Q'P)^*(Q'P)$ are the numbers $\sin^2\theta_i$ and $n - k$ zeros, and the singular values of $Q'P$ are their square roots. The angles are symmetric in the two subspaces, so the same argument with $P$ and $Q$ exchanged gives the claim for $P'Q$. The largest singular value of each is $\sin\theta_k$, and part 1 gives @eq:pert-angles.
:::

For two lines at the angle $30^\circ$ in the plane, $\lVert P - Q \rVert = \sin 30^\circ = \frac12$. If the ranks differ, the two terms in part 1 can differ. For $P = e_1e_1^*$ and $Q = I$ on $\mathbb{C}^2$ we get $Q'P = 0$, but $P'Q = e_2e_2^*$, and $\lVert P - Q \rVert = 1$.

Part 2 gives a name to the numbers $\lVert Q'P \rVert_\Phi$. For projections of the same rank, the singular values of $Q'P$ are the sines of the principal angles. So $\lVert Q'P \rVert_\Phi = \Phi(\sin\theta_k, \dots, \sin\theta_1, 0, \dots, 0)$, and we write $\lVert \sin\Theta \rVert_\Phi$ for this number. In the operator norm it is $\sin\theta_k$, and in the Frobenius norm it is $(\sum_i \sin^2\theta_i)^{1/2}$.

## The theorem of Davis and Kahan

Let $A \in H_n$ have the orthonormal eigenvectors $u_1, \dots, u_n$ with $Au_i = \lambda_iu_i$. For a set $S$ of real numbers, the projection $\sum_{\lambda_i \in S} u_iu_i^*$ is the orthogonal projection onto the sum of the eigenspaces of $A$ for the eigenvalues in $S$. So it does not depend on the choice of the eigenvectors. We call it the projection of $A$ for the eigenvalues in $S$. It commutes with $A$, since both products are $\sum_{\lambda_i \in S} \lambda_iu_iu_i^*$.

::: theorem thm:pert-davis-kahan (Davis and Kahan) {lean="none: Mathlib has no unitarily invariant norms and no spectral projections of a matrix"}
Let $A \in H_n$ and $H \in H_n$, and let $\hat A = A + H$. Let $a \le b$ and $\delta > 0$. Let $P$ be the projection of $A$ for the eigenvalues in $[a, b]$, and let $Q'$ be the projection of $\hat A$ for the eigenvalues outside $(a - \delta, b + \delta)$. Then for each symmetric gauge function $\Phi$,
$$ \delta \, \lVert Q'P \rVert_\Phi \le \lVert Q'HP \rVert_\Phi \le \lVert H \rVert_\Phi . $$ {#eq:pert-davis-kahan}
:::

::: proof
Let $c = (a + b)/2$ and $r = (b - a)/2$. Let $\hat A$ have the orthonormal eigenvectors $v_j$ with $\hat Av_j = \mu_jv_j$, so that $Q' = \sum_{j \in J} v_jv_j^*$, where $J$ is the set of the $j$ with $\mu_j \notin (a - \delta, b + \delta)$. Define two Hermitian matrices:
$$ \hat A_c = \sum_{j \in J} (\mu_j - c) \, v_jv_j^* + \sum_{j \notin J} (r + \delta) \, v_jv_j^* , \qquad A_c = P(A - cI) = \sum_{\lambda_i \in [a, b]} (\lambda_i - c) \, u_iu_i^* . $$
The eigenvalues of $\hat A_c$ are the numbers $\mu_j - c$ with $j \in J$, which have $|\mu_j - c| \ge r + \delta$, and the number $r + \delta$. So $\hat A_c$ is invertible, and $\lVert \hat A_c^{-1} \rVert \le 1/(r + \delta)$. The eigenvalues of $A_c$ are the numbers $\lambda_i - c \in [-r, r]$ and zeros, so $\lVert A_c \rVert \le r$. Both sums show that $\hat A_cQ' = Q'(\hat A - cI)$, and $PA_c = A_c = (A - cI)P$.

Let $X = Q'P$. Then
$$ \hat A_cX - XA_c = Q'(\hat A - cI)P - Q'(A - cI)P = Q'(\hat A - A)P = Q'HP . $$
So $X$ solves a Sylvester equation, and @thm:pert-sylvester, applied to $\hat A_c$, $A_c$, $r$ and $\delta$, gives $\delta\lVert X \rVert_\Phi \le \lVert Q'HP \rVert_\Phi$. Finally $\lVert Q' \rVert \le 1$ and $\lVert P \rVert \le 1$, so @prop:uinv-ideal gives $\lVert Q'HP \rVert_\Phi \le \lVert H \rVert_\Phi$.
:::

We call @thm:pert-davis-kahan the theorem of Davis and Kahan. It says that the eigenvectors of $A$ for the eigenvalues in $[a, b]$ are almost orthogonal to the eigenvectors of $\hat A$ whose eigenvalues are far from $[a, b]$. The positions of the eigenvalues are those of @fig:pert-gap, with $A_c$ in place of $B$ and $\hat A_c$ in place of $A$. Often $\hat A$ has as many eigenvalues in $(a - \delta, b + \delta)$ as $A$ has in $[a, b]$. Then $Q = I - Q'$ has the same rank as $P$, and by part 2 of @prop:pert-angles the theorem says
$$ \lVert \sin\Theta \rVert_\Phi \le \frac{\lVert H \rVert_\Phi}{\delta} $$
for the principal angles between the range of $P$ and the range of $Q$.

The proof needs the positions of @fig:pert-gap. Suppose that we know only that the eigenvalues of $A$ in a set $S$ and the eigenvalues of $\hat A$ in a set $T$ have the separation $\delta$. Let $P$ and $Q'$ be the projections of $A$ for $S$ and of $\hat A$ for $T$. Let the columns of $P_1$ and $Q'_1$ be orthonormal eigenvectors for these eigenvalues, so that $AP_1 = P_1\Lambda_1$ and $\hat AQ'_1 = Q'_1M_1$ with real diagonal matrices $\Lambda_1$ and $M_1$. Then $Q_1'^*\hat A = M_1Q_1'^*$, and $X = Q_1'^*P_1$ satisfies
$$ M_1X - X\Lambda_1 = Q_1'^*\hat AP_1 - Q_1'^*AP_1 = Q_1'^*HP_1 . $$
By @prop:pert-sylvester-frobenius, $\delta\lVert X \rVert_F \le \lVert Q_1'^*HP_1 \rVert_F \le \lVert H \rVert_F$. The matrix $Q'P = Q'_1XP_1^*$ has $(Q'P)^*(Q'P) = P_1X^*XP_1^*$, and the argument of part 2 of @prop:pert-angles shows that its nonzero eigenvalues are those of $X^*X$. So $\lVert Q'P \rVert_F = \lVert X \rVert_F$, and $\delta\lVert Q'P \rVert_F \le \lVert H \rVert_F$ without the interval.

## One eigenvector

::: corollary cor:pert-vector (The angle of one eigenvector) {lean="none: Mathlib has no spectral projections of a matrix"}
Let $n \ge 2$. Let $A, H \in H_n$ and $\hat A = A + H$, with the eigenvalues $\lambda_1 \ge \dots \ge \lambda_n$ of $A$ and $\hat\lambda_1 \ge \dots \ge \hat\lambda_n$ of $\hat A$. Let $\lambda_i$ be a simple eigenvalue with the distance $\delta > 0$ to the other eigenvalues of $A$. Let $\lVert H \rVert < \delta/2$. Then $\hat\lambda_i$ is a simple eigenvalue of $\hat A$, and unit eigenvectors $u$ of $\lambda_i$ and $\hat u$ of $\hat\lambda_i$ have the angle $\theta$, with $\cos\theta = |\hat u^*u|$, that satisfies
$$ \sin\theta \le \frac{\lVert H \rVert}{\delta - \lVert H \rVert} \le \frac{2\lVert H \rVert}{\delta} . $$ {#eq:pert-vector}
If $\lVert H \rVert \ge \delta/2$, then $\sin\theta \le 1 \le 2\lVert H \rVert/\delta$ holds for any unit vectors $u$ and $\hat u$.
:::

::: proof
Let $\delta' = \delta - \lVert H \rVert$. Then $\delta' > \delta/2 > \lVert H \rVert$. By Weyl's inequalities (@cor:man-weyl), $|\hat\lambda_j - \lambda_j| \le \lVert H \rVert$ for each $j$. So $|\hat\lambda_i - \lambda_i| \le \lVert H \rVert < \delta'$. For $j \ne i$,
$$ |\hat\lambda_j - \lambda_i| \ge |\lambda_j - \lambda_i| - |\hat\lambda_j - \lambda_j| \ge \delta - \lVert H \rVert = \delta' . $$
So $\hat\lambda_i$ is the only eigenvalue of $\hat A$ in $(\lambda_i - \delta', \lambda_i + \delta')$, and it is simple. Its unit eigenvector $\hat u$ is fixed up to a factor of modulus $1$, which does not change $\theta$. Apply @thm:pert-davis-kahan in the operator norm with $a = b = \lambda_i$ and $\delta'$ in place of $\delta$. Then $P = uu^*$ and $Q' = I - \hat u\hat u^*$, and the theorem gives $\delta'\lVert Q'P \rVert \le \lVert H \rVert$. By part 2 of @prop:pert-angles with $k = 1$, $\lVert Q'P \rVert = \sin\theta$. This gives the first inequality, and $\delta' > \delta/2$ gives the second.
:::

::: example ex:pert-rotate-vector (A sharp case)
Let $A = \operatorname{diag}(1, 0)$ and $H = \begin{pmatrix} 0 & \varepsilon \\ \varepsilon & 0 \end{pmatrix}$ with $0 < \varepsilon < \frac12$. Here $\delta = 1$ and $\lVert H \rVert = \varepsilon$. Write $\hat A = \frac12 I + K$ with $K = \begin{pmatrix} 1/2 & \varepsilon \\ \varepsilon & -1/2 \end{pmatrix}$. Let $\rho = \sqrt{1/4 + \varepsilon^2}$ and choose $\theta$ with $\tan 2\theta = 2\varepsilon$ and $0 < 2\theta < \pi/2$. Then $K = \rho\begin{pmatrix} \cos 2\theta & \sin 2\theta \\ \sin 2\theta & -\cos 2\theta \end{pmatrix}$, and the double angle formulas show that $K(\cos\theta, \sin\theta)^{\mathsf T} = \rho(\cos\theta, \sin\theta)^{\mathsf T}$. So the top eigenvector turns from $e_1$ by the angle $\theta = \frac12\arctan 2\varepsilon$. The corollary gives $\sin\theta \le \varepsilon/(1 - \varepsilon)$. Since $\arctan x \le x$ for $x \ge 0$, we have $\sin\theta \le \theta \le \varepsilon$. For small $\varepsilon$ both $\sin\theta$ and the bound are about $\varepsilon$, so the bound cannot be improved by a constant factor.
:::

::: check chk:pert-davis-kahan
1. Find the principal angles between the line spanned by $(1, 1, 0)$ and the line spanned by $(1, 0, 0)$.
2. Let $P = e_1e_1^*$ and $Q = e_2e_2^*$ on $\mathbb{C}^2$. Find $\lVert P - Q \rVert$ and the principal angle.
3. In @cor:pert-vector, let $A = \operatorname{diag}(3, 1, 0)$ and $i = 1$. What is $\delta$, and which bound do you get for $\sin\theta$ if $\lVert H \rVert = 0.1$?
:::
