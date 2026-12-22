---
title: Commuting operators
---

Two bounded self-adjoint operators commute if $A B = B A$. For unbounded operators this equation is a statement about domains as well, and it is the wrong condition: there are self-adjoint operators that commute on a dense set mapped into itself by both, whose spectral projections do not commute. The right condition is put on the projection-valued measures.

::: definition def:spub-strongly-commuting (Strongly commuting operators)
Two self-adjoint operators $A$ and $B$ in $\mathcal{H}$ are **strongly commuting operators**, or commute strongly, if $E_A(\Omega) E_B(\Omega') = E_B(\Omega') E_A(\Omega)$ for all Borel sets $\Omega, \Omega' \subseteq \mathbb{R}$.
:::

::: proposition prop:spub-commuting-resolvents (Commuting resolvents)
Self-adjoint operators $A$ and $B$ commute strongly if and only if $R_A(z) R_B(w) = R_B(w) R_A(z)$ for all $z, w \in \{ i, -i \}$, and then for all nonreal $z$ and $w$.
:::

::: proof
For nonreal $z$, the argument of the uniqueness part of the proof of @thm:spub-spectral gives $R_A(z) = \int (z - \lambda)^{-1} \, dE_A(\lambda)$. The function $(z - \lambda)^{-1}$ is bounded and continuous, hence a uniform limit of simple functions, so $R_A(z)$ is a norm limit of linear combinations of the projections $E_A(\Omega)$ by @eq:spbd-pvm-norm. The same holds for $R_B(w)$, so strong commutation gives commuting resolvents. Conversely, suppose the four products commute. By the remark after @thm:spub-spectral, $R_B(i)$ and $R_B(-i)$ then commute with every $E_A(\Omega)$. By the same remark applied to $B$, each $E_A(\Omega)$ commutes with every $E_B(\Omega')$.
:::

So $A$ and $B$ commute strongly when all functions of $A$ commute with all functions of $B$. When $A$ and $B$ are bounded, this is the usual commutation, by part 4 of @thm:spbd-borel-calculus.

::: example ex:spub-position-momentum (Position and momentum)
Let $Q = M_x$ on $L^2(\mathbb{R})$ with its maximal domain, and $P = -i \frac{d}{dx}$ on $H^1(\mathbb{R})$. On $\mathcal{S}(\mathbb{R})$, which both map into itself,
$$ (Q P - P Q) u = -i x u' + i (x u)' = i u , $$
the relation behind @thm:uncp-heisenberg. They do not commute strongly either. Let $E_1 = E_Q([0, 1]) = M_{\chi_{[0, 1]}}$ and $E_2 = E_P([-2\pi, 2\pi])$, the multiplier $\chi_{[-1, 1]}(\xi)$ (@ex:spub-momentum). If $E_1$ and $E_2$ commuted, $E_1 E_2$ would be the projection onto $\operatorname{ran} E_1 \cap \operatorname{ran} E_2$. A function $u$ in this intersection vanishes outside $[0, 1]$, and $u(x) = \int_{-1}^1 \hat u(\xi) e^{2\pi i x \xi} \, d\xi$ extends to an entire function of $x$, by differentiation under the integral. An entire function that vanishes on $(1, 2)$ is $0$, so $E_1 E_2 = 0$, and $E_2 E_1 = (E_1 E_2)^* = 0$ too. But $u(x) = \int_{-1}^1 e^{2\pi i x \xi} \, d\xi = \frac{\sin 2\pi x}{\pi x}$ lies in $\operatorname{ran} E_2$ and $E_1 u \ne 0$, since $u(0) = 2$. So $E_1$ and $E_2$ do not commute.
:::

Commuting families have a joint projection-valued measure on $\mathbb{R}^n$, defined as in @def:spbd-pvm with the Borel sets of $\mathbb{R}^n$. Recall $h(t) = t / \sqrt{1 + t^2}$ and its inverse $\tilde h$ from @sec:spub-multiplication.

::: theorem thm:spub-joint (Joint spectral theorem)
Let $A_1, \dots, A_n$ be self-adjoint operators that commute strongly in pairs.

1. There is exactly one projection-valued measure $E$ on $\mathbb{R}^n$ with
$$ E(\Omega_1 \times \dots \times \Omega_n) = E_{A_1}(\Omega_1) \cdots E_{A_n}(\Omega_n) $$
for all Borel $\Omega_k \subseteq \mathbb{R}$. For it, $A_k = \int \lambda_k \, dE(\lambda)$ for each $k$.
2. If $\mathcal{H}$ is separable, there are a finite measure space $(X, \mu)$, real measurable functions $g_1, \dots, g_n$ on $X$ and a unitary $W \colon L^2(X, \mu) \to \mathcal{H}$ with $W^{-1} A_k W = M_{g_k}$ for every $k$.
:::

::: proof
*Bounded operators.* Let $B_k = h(A_k)$. By the proof of @thm:spub-multiplication-form, $E_{B_k} = h_* E_{A_k}$, so the values of the $E_{B_k}$ commute, and they are carried by $[-1, 1]$. Fix $m$, split $[-1, 1]$ into disjoint intervals $J_1, \dots, J_r$ of length at most $1/m$, pick $c_l \in J_l$, and let $B_k^{(m)} = \sum_l c_l E_{B_k}(J_l)$. Then $\lVert B_k^{(m)} - B_k \rVert \le 1/m$ by @eq:spbd-pvm-norm. For a multi-index $\alpha = (l_1, \dots, l_n)$ let $P_\alpha = E_{B_1}(J_{l_1}) \cdots E_{B_n}(J_{l_n})$ and $c_\alpha = (c_{l_1}, \dots, c_{l_n})$. The $P_\alpha$ are orthogonal projections with $P_\alpha P_\beta = 0$ for $\alpha \ne \beta$ and $\sum_\alpha P_\alpha = I$, and $B_k^{(m)} = \sum_\alpha (c_\alpha)_k P_\alpha$. So for a polynomial $p$ in $n$ variables, $p(B^{(m)}) = \sum_\alpha p(c_\alpha) P_\alpha$, and with $K = [-1, 1]^n$,
$$ \lVert p(B_1^{(m)}, \dots, B_n^{(m)}) \rVert \le \sup_K |p| . $$
Letting $m \to \infty$ gives $\lVert p(B_1, \dots, B_n) \rVert \le \sup_K |p|$. By @thm:sw-stone-weierstrass the polynomials are dense in $C(K)$, so $p \mapsto p(B_1, \dots, B_n)$ extends to a linear, multiplicative map $\Phi$ on $C(K)$ with $\Phi(\overline f) = \Phi(f)^*$, $\Phi(1) = I$ and $\lVert \Phi(f) \rVert \le \lVert f \rVert_\infty$. The construction of Sections 3.2 and 3.4 uses only these properties and the Riesz representation theorem, which holds on $K$ as well. It gives a projection-valued measure $G$ on $\mathbb{R}^n$, carried by $K$, with $\int f \, dG = \Phi(f)$ for $f \in C(K)$.

*The rectangles.* Let $\pi_k(s) = s_k$. Then $(\pi_k)_* G$ has bounded support and $\int s \, d(\pi_k)_* G(s) = \Phi(\pi_k) = B_k$, so $(\pi_k)_* G = E_{B_k}$ by the uniqueness in @thm:spbd-spectral. Hence $G(\pi_k^{-1}(\Omega_k)) = E_{B_k}(\Omega_k)$, and since $\Omega_1 \times \dots \times \Omega_n$ is the intersection of the sets $\pi_k^{-1}(\Omega_k)$, $G(\Omega_1 \times \dots \times \Omega_n) = E_{B_1}(\Omega_1) \cdots E_{B_n}(\Omega_n)$.

*Back to the $A_k$.* Let $H(s) = (\tilde h(s_1), \dots, \tilde h(s_n))$ and $E = H_* G$. Since $E_{A_k} = \tilde h_* E_{B_k}$,
$$ E(\Omega_1 \times \dots \times \Omega_n) = \prod_k E_{B_k}(\tilde h^{-1}(\Omega_k)) = \prod_k E_{A_k}(\Omega_k) . $$
In particular $(\pi_k)_* E = E_{A_k}$, so $\int \lambda_k \, dE(\lambda) = \int t \, dE_{A_k}(t) = A_k$ by @lem:spub-image.

*Uniqueness.* If $E'$ is another such measure, then for each $x$ the finite measures $\langle x, E(\cdot) x \rangle$ and $\langle x, E'(\cdot) x \rangle$ agree on the rectangles. The rectangles are closed under finite intersections and generate the Borel sets of $\mathbb{R}^n$, so the two measures agree, and $E = E'$ by polarization.

*Part 2.* For $x \in \mathcal{H}$ let $\mathcal{H}_x$ be the closure of $\{ \int f \, dE \, x : f \text{ bounded Borel} \}$. The proof of @lem:spbd-cyclic-decomposition, with these operators in place of the polynomials in $A$, gives vectors $x_1, x_2, \dots$ with $\mathcal{H} = \bigoplus_j \mathcal{H}_{x_j}$, and we may take $\lVert x_j \rVert = 2^{-j}$. By @eq:spub-bounded-norm, $f \mapsto \int f \, dE \, x_j$ is an isometry from the bounded Borel functions in $L^2(\mathbb{R}^n, \mu_{x_j})$ onto a dense subspace of $\mathcal{H}_{x_j}$, so it extends to a unitary $U_j$. Let $X$ be the disjoint union of copies $X_j$ of $\mathbb{R}^n$, with $\mu = \mu_{x_j}$ on $X_j$, a finite measure. Let $\ell \colon X \to \mathbb{R}^n$ be the identity on each copy, and $W = \bigoplus_j U_j$. Then $W^{-1} E(\Omega) W$ is the multiplication by $\chi_\Omega \circ \ell$, since $E(\Omega) \int f \, dE \, x_j = \int \chi_\Omega f \, dE \, x_j$. The argument of @ex:spub-multiplication-pvm now gives $W^{-1} A_k W = M_{g_k}$ with $g_k = \pi_k \circ \ell$.
:::

The measure $E$ is the **joint spectral measure** of $A_1, \dots, A_n$, and its support is their joint spectrum. For a Borel function $f$ on $\mathbb{R}^n$ we write $f(A_1, \dots, A_n) = \int f \, dE$.

::: example ex:spub-partial-derivatives (The partial derivatives)
On $L^2(\mathbb{R}^2)$ let $P_k = -i \partial_k = \mathcal{F}^{-1} M_{2\pi \xi_k} \mathcal{F}$ on $\{ u : \xi_k \hat u \in L^2 \}$. Their spectral projections are the multipliers $\chi_\Omega(2\pi \xi_k)$, which commute, and the joint spectral measure is $E(\Omega) = \mathcal{F}^{-1} M_{\chi_\Omega(2\pi\xi)} \mathcal{F}$ for Borel $\Omega \subseteq \mathbb{R}^2$. Its support, the joint spectrum, is the whole plane. By @lem:spub-image,
$$ P_1^2 + P_2^2 = \int (\lambda_1^2 + \lambda_2^2) \, dE(\lambda) = -\Delta , \qquad E_{-\Delta}(\Omega) = E(\{ \lambda : \lambda_1^2 + \lambda_2^2 \in \Omega \}) , $$
so a spectral projection of $-\Delta$ is the joint projection of an annulus (@fig:spub-joint).
:::

::: figure fig:spub-joint {fig=n12-spub-joint width=0.95}
The joint spectrum of $-i\partial_1$ and $-i\partial_2$ is the plane. (a) A disc $\Omega$ and its projection $\pi_1(\Omega)$ on the $\lambda_1$ axis: $E(\Omega) \le E(\pi_1^{-1}(\pi_1(\Omega))) = E_{P_1}(\pi_1(\Omega))$. (b) The annulus $\{ 1 \le \lambda_1^2 + \lambda_2^2 \le 4 \}$, whose joint projection is $E_{-\Delta}([1, 4])$.
:::

<!-- mhb:allow W002 the standard name of the property, not a hedge -->
Nelson showed that commutation on a common dense invariant domain does not suffice [@nelson1959]. He found self-adjoint $A$ and $B$ and a dense subspace $D$ with $A D \subseteq D$ and $B D \subseteq D$, such that $A B x = B A x$ for $x \in D$ and both operators are essentially self-adjoint on $D$, but $A$ and $B$ do not commute strongly. The space is $L^2$ of the Riemann surface of $\sqrt z$, the operators are $-i \partial_x$ and $-i \partial_y$, and $D$ consists of the smooth functions with compact support away from the branch point (@exr:spub-nelson). In the same paper he proved that the conclusion does hold when, in addition, $A^2 + B^2$ is essentially self-adjoint on $D$.

::: check chk:spub-commuting
1. Let $A$ be self-adjoint. Show that $A$ commutes strongly with $f(A)$ for every real Borel $f$.
2. Let $A$ and $B$ commute strongly. Show that $e^{isA}$ and $e^{itB}$ commute for all real $s$ and $t$.
:::
