---
title: The spectral theorem
---

The Borel calculus of @sec:spbd-borel applied to indicator functions gives the projection-valued measure of $A$. Here $A \in B(\mathcal{H})$ is self-adjoint and $K = \sigma(A)$.

::: theorem thm:spbd-spectral (Spectral theorem for bounded self-adjoint operators)
There is exactly one projection-valued measure $E$ on $\mathbb{R}$ with bounded support such that
$$ A = \int \lambda \, dE(\lambda) . $$ {#eq:spbd-spectral}
It is $E(\Omega) = \chi_{\Omega \cap K}(A)$, it has $E(\mathbb{R} \setminus K) = 0$ and $\mu^E_x = \mu_x$ for every $x$, and $f(A) = \int f \, dE$ for every $f \in B_b(K)$.
:::

::: proof
*Existence.* Let $E(\Omega) = \chi_{\Omega \cap K}(A)$. Since $\chi^2 = \chi = \overline{\chi}$, part 1 of @thm:spbd-borel-calculus makes $E(\Omega)$ a self-adjoint idempotent, that is, an orthogonal projection. $E(\emptyset) = 0$, $E(\mathbb{R}) = 1(A) = I$ and $E(\mathbb{R} \setminus K) = 0$. If the $\Omega_n$ are disjoint, the indicators of $\Omega_1 \cup \dots \cup \Omega_N$ tend to that of the union pointwise and are bounded by $1$, so part 3 gives @eq:spbd-pvm. By @eq:spbd-borel, $\langle x, E(\Omega) y \rangle = \mu_{x, y}(\Omega \cap K)$, so $\mu^E_{x, y} = \mu_{x, y}$, and the defining formulas of $\int f \, dE$ in @prop:spbd-pvm-integral and of $f(A)$ in @eq:spbd-borel agree. With $f(\lambda) = \lambda$ this is @eq:spbd-spectral.

*Uniqueness.* Let $F$ be a projection-valued measure with support in a compact set $L$ and $A = \int \lambda \, dF$, where the integrand is the bounded function $\lambda \chi_L$. By the multiplicativity in @prop:spbd-pvm-integral, applied to the bounded functions $\lambda^k \chi_L$, $\int p \, dF = p(A)$ for every polynomial $p$. So $\int p \, d\mu^F_x = \langle x, p(A) x \rangle = \int p \, d\mu_x$. Both measures live on $K \cup L$, where the polynomials are dense in $C(K \cup L)$ (@thm:sw-stone-weierstrass), so $\mu^F_x = \mu_x$. Thus $\langle x, F(\Omega) x \rangle = \langle x, E(\Omega) x \rangle$ for every $x$, and by polarization $F(\Omega) = E(\Omega)$.
:::

This is the **spectral theorem for bounded self-adjoint operators**, promised at the end of N7, Section 11.6. It contains the matrix case: there $E(\Omega)$ is the sum of the eigenprojections $P_j$ with $\lambda_j \in \Omega$, by uniqueness. The integral @eq:spbd-spectral is a norm limit of sums. Cover $K$ by disjoint intervals $\Delta_1, \dots, \Delta_m$ of length at most $\delta$, and pick $\lambda_j \in \Delta_j$. The step function $s = \sum_j \lambda_j \chi_{\Delta_j}$ has $|\lambda - s(\lambda)| \le \delta$ on $K$, so by @eq:spbd-pvm-norm
$$ \Big\lVert A - \sum_{j=1}^{m} \lambda_j E(\Delta_j) \Big\rVert \le \delta . $$ {#eq:spbd-riemann}
So $A$ is a norm limit of real combinations of commuting projections whose sum is $I$: it is diagonal up to $\delta$.

::: proposition prop:spbd-support (Support and eigenvalues)
Let $E$ be the projection-valued measure of $A$.

1. The support of $E$ is $\sigma(A)$.
2. $\lambda$ is an eigenvalue of $A$ if and only if $E(\{\lambda\}) \ne 0$, and $E(\{\lambda\})$ is the orthogonal projection onto $\ker(A - \lambda)$.
:::

The proof is @exr:spbd-support. For part 1, if $E$ vanishes on an interval about $\lambda$, then $(\lambda - t)^{-1}$ is bounded off that interval and gives an inverse of $\lambda - A$.

::: example ex:spbd-position
For $M_x$ on $L^2[0, 1]$, the projection-valued measure of @ex:spbd-pvm-multiplication has bounded support and $\int \lambda \, dE = M_x$. By uniqueness it is the spectral measure of $M_x$: $E(\Omega)$ is the multiplication by $\chi_\Omega$, $g(M_x) = M_g$ for $g \in B_b([0, 1])$, and the spectral measure of $u \in L^2[0, 1]$ is $d\mu_u = |u|^2 \, dx$. It has no atoms, in line with part 2: $M_x$ has no eigenvalues.
:::

::: example ex:spbd-diagonal
Let $A e_n = \frac1n e_n$ on $\ell^2$ with the standard basis $(e_n)_{n \ge 1}$. Then $\sigma(A) = \{0\} \cup \{\frac1n : n \ge 1\}$. Let $P_n$ be the projection onto $\mathbb{C} e_n$ and $E(\Omega) = \sum_{1/n \in \Omega} P_n$, a strong sum. This is a projection-valued measure with $\int \lambda \, dE = \sum_n \frac1n P_n = A$, so it is the one of the theorem, and $\mu_x = \sum_n |x_n|^2 \delta_{1/n}$. This is @thm:cst-spectral again. The point $0$ is in the support but $E(\{0\}) = 0$: it is in the spectrum without being an eigenvalue.
:::

::: example ex:spbd-projection
Let $P$ be an orthogonal projection, $P \ne 0, I$. Then $\sigma(P) = \{0, 1\}$, and on this set $\chi_{\{1\}}(t) = t$ and $\chi_{\{0\}}(t) = 1 - t$. So $E(\{1\}) = P$ and $E(\{0\}) = I - P$, and $\mu_x = \lVert (I - P) x \rVert^2 \delta_0 + \lVert P x \rVert^2 \delta_1$ has two atoms.
:::

::: pitfall
$E(\{\lambda\}) = 0$ does not mean that $\lambda \notin \sigma(A)$, as $0$ in @ex:spbd-diagonal and every $\lambda \in [0, 1]$ in @ex:spbd-position show. The spectrum is the support of $E$, a closed set, and it can carry no atom at all.
:::

::: check chk:spbd-theorem
1. For $A$ of @ex:spbd-diagonal, find $E((\frac13, 1])$ and $E([0, \frac1{10}))$.
2. For $M_x$ on $L^2[0, 1]$, find $E(\mathbb{Q})$.
:::
