---
title: The multiplication form
---

From here on $\mathcal{H}$ is separable. The aim is to turn the projection-valued measure into the unitary equivalence of @eq:spbd-laplacian-symbol. The first step is a vector that sees all of $A$.

::: definition def:spbd-cyclic (Cyclic vector)
Let $A \in B(\mathcal{H})$ be self-adjoint, and let $x \in \mathcal{H}$. The closed span $\mathcal{H}_x$ of $x, A x, A^2 x, \dots$ is the cyclic subspace of $x$. The vector $x$ is a **cyclic vector** for $A$ if $\mathcal{H}_x = \mathcal{H}$.
:::

$\mathcal{H}_x$ reduces $A$. It is invariant, and if $y \perp \mathcal{H}_x$, then $\langle A^k x, A y \rangle = \langle A^{k+1} x, y \rangle = 0$, so $\mathcal{H}_x^\perp$ is invariant too. So the projection $P$ onto $\mathcal{H}_x$ commutes with $A$, and by part 4 of @thm:spbd-borel-calculus, $f(A) x = f(A) P x = P f(A) x \in \mathcal{H}_x$ for every $f \in B_b(K)$.

::: lemma lem:spbd-cyclic-decomposition (Cyclic decomposition)
Let $A \in B(\mathcal{H})$ be self-adjoint. There are nonzero vectors $x_1, x_2, \dots$, finitely or countably many, with
$$ \mathcal{H} = \bigoplus_n \mathcal{H}_{x_n} , $$
an orthogonal sum.
:::

::: proof
Let $z_1, z_2, \dots$ be dense in $\mathcal{H}$. Suppose $x_1, \dots, x_n$ are chosen with $\mathcal{H}_{x_1}, \dots, \mathcal{H}_{x_n}$ orthogonal, and let $P_n$ be the projection onto their sum, which is closed. Each $\mathcal{H}_{x_j}$ reduces $A$, so $P_n$ commutes with $A$. If every $z_k$ lies in $\operatorname{ran} P_n$, stop. Otherwise let $k$ be the least index with $z_k \notin \operatorname{ran} P_n$, and put $x_{n+1} = (I - P_n) z_k$. The range of $I - P_n$ is closed and invariant under $A$, so $\mathcal{H}_{x_{n+1}}$ lies in it and is orthogonal to the earlier ones. Now $z_k = P_n z_k + x_{n+1}$ lies in $\operatorname{ran} P_{n+1}$, and so do $z_1, \dots, z_{k-1}$. So every $z_k$ lies in the closed sum of all the $\mathcal{H}_{x_n}$, which is therefore $\mathcal{H}$.
:::

On a cyclic subspace, $A$ is a multiplication. Let $x$ be a cyclic vector and $\mu = \mu_x$. For $f \in B_b(K)$ put $V f = f(A) x$. By part 2 of @thm:spbd-borel-calculus, $\lVert V f \rVert^2 = \int |f|^2 \, d\mu$, so $V$ preserves the norm of $L^2(\mu)$, and it extends to an isometry of $L^2(\mu)$ into $\mathcal{H}$, since the bounded functions are dense in $L^2(\mu)$. Its range is closed and contains every $p(A) x$, so it is $\mathcal{H}_x = \mathcal{H}$, and $V$ is unitary. Since $A f(A) x = (\lambda f)(A) x$, $V^{-1} A V$ is the multiplication by $\lambda$ on $L^2(\mu)$.

::: theorem thm:spbd-multiplication-form (Multiplication form of the spectral theorem)
Let $\mathcal{H}$ be separable and $A \in B(\mathcal{H})$ self-adjoint.

1. There are finite Borel measures $\mu_1, \mu_2, \dots$ on $\sigma(A)$ and a unitary $V \colon \bigoplus_n L^2(\mu_n) \to \mathcal{H}$ such that $V^{-1} A V$ is the multiplication by $\lambda$ on each summand.
2. There are a finite measure space $(X, \mu)$, a bounded real measurable $g$ on $X$ and a unitary $W \colon L^2(X, \mu) \to \mathcal{H}$ with $W^{-1} A W = M_g$.
:::

::: proof
Take $x_n$ from @lem:spbd-cyclic-decomposition and replace each by $2^{-n} x_n / \lVert x_n \rVert$, which has the same cyclic subspace. Apply the construction above to $A$ on $\mathcal{H}_{x_n}$ with $\mu_n = \mu_{x_n}$, and add the unitaries $V_n$ over $n$. This is part 1. For part 2 let $X$ be the disjoint union of the copies $\sigma(A) \times \{n\}$, with $\mu(\Omega \times \{n\}) = \mu_n(\Omega)$ and $g(\lambda, n) = \lambda$. Then $\mu(X) = \sum_n 4^{-n} \le \frac13$, $L^2(X, \mu)$ is $\bigoplus_n L^2(\mu_n)$, and $M_g$ is the multiplication by $\lambda$ on each summand.
:::

By @thm:ubd-multiplication-spectrum, $\sigma(A)$ is the essential range of $g$. In part 1 the measures are not unique: a cyclic vector can be replaced by $f(A) x$ with $f$ bounded and $1/f$ bounded, which changes $\mu_x$ to $|f|^2 \mu_x$.

::: example ex:spbd-laplacian-form
For $A = -\Delta$ on $\ell^2(\mathbb{Z})$, @eq:spbd-laplacian-symbol is part 2 with $X = \mathbb{T}$ and $g = 2 - 2 \cos \theta$. For part 1, note that $A$ commutes with the reflection $u(n) \mapsto u(-n)$, so the even and the odd sequences reduce $A$. The vector $A^k \delta_0$ is even, supported in $[-k, k]$, with the entries $(-1)^k$ at $\pm k$. So the span of $\delta_0, \dots, A^m \delta_0$ is the even sequences supported in $[-m, m]$, and $\mathcal{H}_{\delta_0}$ is the even part of $\ell^2(\mathbb{Z})$. In the same way $y = \delta_1 - \delta_{-1}$ is cyclic for the odd part. Since $U y = 2i \sin \theta$, the substitution of @eq:spbd-arcsine gives $d\mu_y = \pi^{-1} \sqrt{\lambda (4 - \lambda)} \, d\lambda$ on $[0, 4]$. So $A$ is the multiplication by $\lambda$ on $L^2(\mu_{\delta_0}) \oplus L^2(\mu_y)$ (@fig:spbd-multiplication). Each $\lambda \in (0, 4)$ is the value of $g$ at two points $\pm \theta$, and it appears in both summands.
:::

::: figure fig:spbd-multiplication {fig=n12-spbd-multiplication width=0.95}
The multiplication form of $-\Delta$ on $\ell^2(\mathbb{Z})$. (a) The function $g(\theta) = 2 - 2 \cos \theta$ on $\mathbb{T}$; each level $\lambda \in (0, 4)$ is reached at $\pm \theta$. (b) The densities of $\mu_{\delta_0}$, the arcsine law, and of $\mu_y$ for $y = \delta_1 - \delta_{-1}$, on the even and the odd sequences.
:::

::: example ex:spbd-no-cyclic
$A = \operatorname{diag}(1, 1, 2)$ on $\mathbb{C}^3$ has no cyclic vector. Since $(A - 1)(A - 2) = 0$, $A^2 x$ is a combination of $x$ and $A x$, so $\dim \mathcal{H}_x \le 2$ for every $x$. Two cyclic subspaces are enough: $x_1 = e_1 + e_3$ gives $\mathcal{H}_{x_1} = \operatorname{span} \{e_1, e_3\}$, and $\mathcal{H}_{e_2} = \mathbb{C} e_2$ (@fig:spbd-cyclic).
:::

::: figure fig:spbd-cyclic {fig=n12-spbd-cyclic width=0.8}
$\operatorname{diag}(1, 1, 2)$ on $\mathbb{C}^3$. The eigenvalue $1$ has the plane of $e_1, e_2$ as its eigenspace. The cyclic subspace of $e_1 + e_3$ is the plane of $e_1, e_3$, and the line of $e_2$ is the second cyclic subspace.
:::

::: pitfall
The cyclic decomposition depends on choices, and the number of summands is not an invariant. For $-\Delta$ it can be two, or infinitely many, one for each $E(\Delta_j) \delta_0$ and each $E(\Delta_j) y$ with disjoint intervals $\Delta_j$ covering $[0, 4]$. What is invariant is how many times the spectrum is covered, its multiplicity, which is $2$ on $(0, 4)$ for $-\Delta$ (@exr:spbd-multiplicity).
:::

::: check chk:spbd-multiplication
1. Show that $x = (1, 1, 1)$ is a cyclic vector of $\operatorname{diag}(1, 2, 3)$, and find $\mu_x$.
2. Find the cyclic subspace of an eigenvector, and that of $e_1 + e_2$ for $\operatorname{diag}(1, 1, 2)$.
:::
