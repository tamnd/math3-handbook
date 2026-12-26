---
title: Summary
---

- A symplectic form adds signed areas of shadows (@eq:slin-standard-form).
- $\dim W + \dim W^\omega = 2n$ and $W^{\omega\omega} = W$ (@def:slin-complement, @prop:slin-complement). A subspace can be isotropic, coisotropic, Lagrangian or symplectic (@def:slin-subspaces), and its dimension and rank determine it up to a symplectic map (@thm:slin-adapted-basis). If $W$ is coisotropic, $W/W^\omega$ is symplectic (@prop:slin-reduction).
- $P$ is symplectic exactly if $P^{\mathsf T}J_0P = J_0$ (@def:slin-group). Its eigenvalues come with $1/\lambda$ and $\bar\lambda$ (@prop:slin-eigenvalues). The Lie algebra consists of the matrices $-J_0S$ with $S$ symmetric (@prop:slin-lie-algebra). $U(n)$ is the intersection of any two of $\operatorname{Sp}(2n)$, $O(2n)$ and $\mathrm{GL}_n(\mathbb{C})$ (@prop:slin-unitary).
- The Cayley transform sends the tamed structures to the $W$ with $\lVert W \rVert < 1$ and $WJ_0 = -J_0W$, and the compatible ones to the symmetric $W$ (@def:slin-compatible, @thm:slin-cayley). Both sets are contractible (@cor:slin-contractible).
- $P = US$ with $U$ unitary and $S$ positive (@thm:slin-polar). So $\pi_1(\operatorname{Sp}(2n)) \cong \mathbb{Z}$ by the determinant of $U$ (@thm:slin-pi1), and the integer of a loop is its Maslov index (@def:slin-maslov-loop).
- $\Lambda(n) = U(n)/O(n)$ has the dimension $n(n + 1)/2$ (@prop:slin-lagrangian-grassmannian). The squared determinant gives the index of a loop of Lagrangian subspaces (@thm:slin-maslov), and $\mu(PL) = \mu(L) + 2\mu(P)$ (@prop:slin-maslov-rules).
- A symplectic map brings a positive definite form to $\sum_j |z_j|^2/r_j^2$ with unique $r_j$ (@thm:slin-williamson), and the $r_j$ grow with the ellipsoid (@cor:slin-williamson-monotone).
- An affine symplectic map puts $B^{2n}(r)$ into $Z(R)$ only if $r \le R$ (@thm:slin-nonsqueezing), and the shadow on the plane of $q_1$ and $p_1$ has the area $\pi r^2$ at least (@prop:slin-shadow). An ellipsoid has the linear width $\pi r_1^2$ (@def:slin-linear-width, @thm:slin-width-ellipsoid).
- If $P$ and $P^{-1}$ squeeze no linear ball into a thinner linear cylinder, then $P^*\omega_0 = \pm\omega_0$ (@thm:slin-rigidity).

## Symbols

| Symbol | Meaning | Section |
|---|---|---|
| $\omega_0$ | the standard symplectic form of $\mathbb{R}^{2n}$, the sum of $dq_i \wedge dp_i$ | @sec:slin-opening |
| $W^\omega$ | the symplectic complement of a subspace $W$, the vectors $v$ with $\omega(v, w) = 0$ for all $w$ in $W$ | @sec:slin-subspaces |
| $\operatorname{Sp}(2n)$ | the group of the linear symplectic maps of $\mathbb{R}^{2n}$ | @sec:slin-group |
| $J_0$ | the standard complex structure of $\mathbb{R}^{2n}$, the multiplication by $i$ on $z = q + ip$ | @sec:slin-group |
| $\mathfrak{sp}(2n)$ | the Lie algebra of $\operatorname{Sp}(2n)$ | @sec:slin-group |
| $J$ | a complex structure on a vector space, a linear map with the square $-1$ | @sec:slin-compatible |
| $g_J$ | the inner product $\omega(v, Jw)$ of a compatible complex structure $J$ | @sec:slin-compatible |
| $\mu(L)$ | the Maslov index of a loop of symplectic maps or of Lagrangian subspaces | @sec:slin-topology |
| $\Lambda(n)$ | the space of the Lagrangian subspaces of $\mathbb{R}^{2n}$ | @sec:slin-lagrangian-grassmannian |
| $E(a_1, \dots, a_n)$ | the open ellipsoid with the areas $a_1, \dots, a_n$ | @sec:slin-williamson |
| $B^{2n}(r)$ | the open ball of radius $r$ with its center at $0$ in $\mathbb{R}^{2n}$ | @sec:slin-nonsqueezing |
| $Z(R)$ | the open cylinder of radius $R$ over a disc in the plane of $q_1$ and $p_1$ | @sec:slin-nonsqueezing |
| $w_L(A)$ | the linear symplectic width of a set $A$, the supremum of $\pi r^2$ over the balls of radius $r$ that an affine symplectic map puts into $A$ | @sec:slin-nonsqueezing |
