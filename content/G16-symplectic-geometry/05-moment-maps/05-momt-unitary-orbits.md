---
title: The orbits of the unitary group
---

For $U(n)$ the coadjoint orbits are sets of matrices that we know from linear algebra. They contain projective spaces, Grassmannians and flag manifolds, all with one formula for the form. By @eq:momt-pairing the dual space $\mathfrak{u}(n)^*$ is the space of the Hermitian $n \times n$ matrices, with $\langle A, \xi\rangle = \frac{i}{2}\operatorname{tr}(A\xi)$.

::: proposition prop:momt-unitary-orbits (Matrices with one spectrum) {lean="none: Mathlib has no coadjoint orbits"}
The coadjoint action of $U(n)$ on the Hermitian matrices is $g \cdot A = gAg^*$. The coadjoint orbits are the sets $\mathcal{O}_\lambda$ of all Hermitian matrices with the eigenvalues $\lambda_1 \ge \dots \ge \lambda_n$, counted with multiplicity. Each $\mathcal{O}_\lambda$ is a compact embedded submanifold with
$$ T_A\mathcal{O}_\lambda = \{ [\xi, A] : \xi \in \mathfrak{u}(n) \} , \qquad \omega_A\bigl( [\xi, A], [\zeta, A] \bigr) = \tfrac{i}{2}\operatorname{tr}\bigl( A[\xi, \zeta] \bigr) . $$ {#eq:momt-unitary-form}
If the different eigenvalues have the multiplicities $k_1, \dots, k_m$, then $\dim\mathcal{O}_\lambda = n^2 - \sum_i k_i^2$.
:::

::: proof
For $g \in U(n)$
$$ \langle g \cdot A, \xi\rangle = \tfrac{i}{2}\operatorname{tr}(Ag^{-1}\xi g) = \tfrac{i}{2}\operatorname{tr}(gAg^{-1}\xi) = \langle gAg^*, \xi\rangle . $$
By @thm:spec-complex a Hermitian matrix is $gDg^*$ with $g$ unitary and $D$ diagonal, and we can choose the order of the entries. So two Hermitian matrices lie in one orbit exactly if they have the same eigenvalues with the same multiplicities. The derivative of $e^{t\xi}Ae^{-t\xi}$ at $t = 0$ is $[\xi, A]$, and @eq:momt-kks is the formula for the form. The orbit is embedded and compact by @lem:momt-orbit. A unitary matrix commutes with the diagonal matrix $D$ exactly if it consists of blocks of the sizes $k_1, \dots, k_m$. So the stabilizer is $U(k_1) \times \dots \times U(k_m)$. Its dimension is $\sum_i k_i^2$, and $\dim U(n) = n^2$ (@prop:lgp-dimensions).
:::

A matrix in $\mathcal{O}_\lambda$ is determined by its eigenspaces, which are $m$ orthogonal subspaces of the dimensions $k_1, \dots, k_m$. This gives the geometry of the orbits.

::: example ex:momt-orbit-list (Projective spaces, Grassmannians, flags)

1. For $\lambda = (1, 0, \dots, 0)$ the orbit is the set of the projections $zz^*$ with $\lvert z\rvert = 1$. It is $\mathbb{C}P^{n-1}$, and its dimension is $n^2 - 1 - (n - 1)^2 = 2(n - 1)$.
2. For $k$ eigenvalues $1$ and $n - k$ eigenvalues $0$ the matrix is the projection onto a subspace of dimension $k$. The orbit is the Grassmannian of these subspaces, and its dimension is $n^2 - k^2 - (n - k)^2 = 2k(n - k)$.
3. For $n$ different eigenvalues the matrix is given by $n$ orthogonal lines $\ell_1, \dots, \ell_n$ in order. The sums $\ell_1 \oplus \dots \oplus \ell_j$ are a chain of subspaces, a *flag*. The orbit is the manifold of all flags in $\mathbb{C}^n$, and its dimension is $n^2 - n = n(n - 1)$. For $\operatorname{diag}(3, 1, 0)$ the dimension is $6$.
:::

The first orbit has two symplectic forms, the form of the orbit and the Fubini-Study form. They are equal. The bijection $\mu([z]) = zz^*/\lvert z\rvert^2$ of @prop:momt-projective is an equivariant moment map. By @prop:momt-poisson-map and @eq:momt-kks
$$ \omega_{\mathrm{FS}}(\xi_{\mathbb{C}P^{n-1}}, \zeta_{\mathbb{C}P^{n-1}}) = \langle\mu, [\xi, \zeta]\rangle = \omega(\xi \cdot \mu, \zeta \cdot \mu) , $$ {#eq:momt-fs-orbit}
and $d\mu$ takes $\xi_{\mathbb{C}P^{n-1}}$ to $\xi \cdot \mu$. The fields of the action span the tangent spaces, so $\mu^*\omega = \omega_{\mathrm{FS}}$. This is the reason for the factor in @eq:momt-pairing.

::: example ex:momt-two-by-two (The spheres of $U(2)$)
For $n = 2$ and $\lambda_1 > \lambda_2$ each matrix in $\mathcal{O}_\lambda$ is $\lambda_2I + (\lambda_1 - \lambda_2)P$ with a projection $P$ onto a line. The map $P \mapsto A$ is equivariant. The matrix $\lambda_2I$ pairs to $0$ with each commutator, so the form at $A$ is $\lambda_1 - \lambda_2$ times the form at $P$. The orbit of $P$ is $\mathbb{C}P^1$ with the area $\pi$. So the sphere $\mathcal{O}_\lambda$ has the area $\pi(\lambda_1 - \lambda_2)$.
:::

In @ex:momt-so3 the sphere of the radius $r$ has the area $4\pi r$. The two results do not contradict each other. Each of them uses its own identification of a dual space with a space of vectors or matrices, and a factor in the identification becomes a factor in the form.

## The diagonal

Let $T^n$ act on $\mathcal{O}_\lambda$ by the diagonal matrices of @ex:momt-torus, so $t \cdot A = D_tAD_t^{-1}$ with $D_t = \operatorname{diag}(e^{-2\pi it_1}, \dots, e^{-2\pi it_n})$.

::: proposition prop:momt-diagonal (The diagonal is a moment map) {lean="none: Mathlib has no moment maps"}
The action of $T^n$ on $\mathcal{O}_\lambda$ has the equivariant moment map
$$ A \mapsto \pi\,(a_{11}, a_{22}, \dots, a_{nn}) . $$ {#eq:momt-diagonal}
Its values lie in the hyperplane where the sum of the coordinates is $\pi(\lambda_1 + \dots + \lambda_n)$. The fixed points are the diagonal matrices in $\mathcal{O}_\lambda$.
:::

::: proof
The element $\tau \in \mathbb{R}^n$ of the Lie algebra of $T^n$ acts as $\xi = -2\pi i\operatorname{diag}(\tau_1, \dots, \tau_n) \in \mathfrak{u}(n)$. By @thm:momt-kks the function of $\xi$ on the orbit is
$$ \langle A, \xi\rangle = \tfrac{i}{2}\operatorname{tr}(A\xi) = \pi\sum_j \tau_ja_{jj} . $$
The entry $a_{jj}$ does not change under $A \mapsto D_tAD_t^{-1}$, so the map is invariant, and this is the equivariance for a torus. The trace of $A$ is $\sum_j \lambda_j$. The entry $a_{jk}$ goes to $e^{-2\pi i(t_j - t_k)}a_{jk}$. So $A$ is a fixed point exactly if $a_{jk} = 0$ for all $j \ne k$.
:::

So a question on matrices is a question on a moment map: which vectors are diagonals of Hermitian matrices with the eigenvalues $\lambda_1, \dots, \lambda_n$? For $n = 2$ the sphere $\mathcal{O}_\lambda$ turns around an axis, and the diagonals fill the segment between $(\lambda_1, \lambda_2)$ and $(\lambda_2, \lambda_1)$. We return to $n = 3$ at the end of @sec:momt-image.

::: check chk:momt-unitary-orbits
1. Find the dimension of the orbit of $\operatorname{diag}(2, 2, 1, 1, 0)$ in $\mathfrak{u}(5)^*$.
2. How many fixed points does $T^3$ have on the orbit of $\operatorname{diag}(3, 1, 0)$, and how many on the orbit of $\operatorname{diag}(1, 1, 0)$?
:::
