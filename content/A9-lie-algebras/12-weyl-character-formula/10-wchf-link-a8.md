---
title: "Link: characters of groups"
---

For a finite group the character of a representation is a function on the group, the trace of each element. The formal characters of this chapter are such functions too, for a compact group in place of a finite one.

## Traces of diagonal matrices {#sec:wchf-link-a8-torus link=A8}

In A8 the character of a representation $V$ of a finite group $G$ is the function $\chi_V(g) = \operatorname{tr}(g_V)$. It is a [[class-function|class function]]: it has the same value on conjugate elements. The characters of the irreducible representations form an orthonormal basis of the space of the class functions.

Replace $G$ by the group $SU(3)$ of the unitary $3 \times 3$ matrices of determinant $1$. A matrix $x \in \mathfrak{sl}_3$ acts on $L(\lambda)$ as an operator $x_{L(\lambda)}$. We first see that $SU(3)$ acts on this space too. The module $L(a, b)$ is a submodule of a tensor product of $a$ copies of $\mathbb{C}^3$ and $b$ copies of $(\mathbb{C}^3)^*$. For it contains the highest weight vector $e_1 \otimes \dots \otimes e_1 \otimes e_3^* \otimes \dots \otimes e_3^*$ of weight $(a, b)$. The group acts on this tensor product. Each $g \in SU(3)$ is $\exp(x)$ for a skew-Hermitian $x \in \mathfrak{sl}_3$, because $g$ has an orthonormal basis of eigenvectors. Its eigenvalues are $e^{i\theta_1}, e^{i\theta_2}, e^{i\theta_3}$ with $\theta_1 + \theta_2 + \theta_3 \in 2\pi\mathbb{Z}$, and we can change $\theta_3$ by a multiple of $2\pi$ so that the sum is $0$. Then $g$ acts as the exponential of the action of $x$, so it maps $L(a, b)$ to itself.

Let $T \subseteq SU(3)$ be the group of the diagonal matrices $t = \operatorname{diag}(t_1, t_2, t_3)$ with $\lvert t_i\rvert = 1$ and $t_1t_2t_3 = 1$. If $t = \exp(h)$ with $h \in H$, then $t$ acts on a vector of weight $\mu$ as $e^{\mu(h)}$. For $\mu = \sum c_i\varepsilon_i$ with integers $c_i$ this is $t_1^{c_1}t_2^{c_2}t_3^{c_3}$. So
$$ \chi_{L(\lambda)}(t) = \sum_{\mu} m_\lambda(\mu)\, t_1^{c_1}t_2^{c_2}t_3^{c_3} , $$ {#eq:wchf-torus}
and this is the formal character with $e^{\varepsilon_i}$ replaced by $t_i$. Every element of $SU(3)$ is conjugate to an element of $T$. So the formal character determines the function $\chi_{L(\lambda)}$ on the whole group.

::: example ex:wchf-torus-values (Values of the character of $L(1, 1)$)
By @prop:wchf-tensor-sl3, $\chi_{L(1, 1)}(t) = \lvert t_1 + t_2 + t_3\rvert^2 - 1$. At the three multiples of the identity this is $8$. At $\operatorname{diag}(1, -1, -1)$ it is $0$. At $\operatorname{diag}(1, \zeta, \zeta^2)$ with $\zeta = e^{2\pi i/3}$ it is $-1$, the smallest value. The order of the three entries does not matter. @fig:wchf-torus shows the function on $T$.
:::

::: figure fig:wchf-torus {fig=a9-wchf-torus width=0.8}
The character of $L(1, 1)$ on the diagonal matrices $\operatorname{diag}(e^{iu}, e^{iv}, e^{-i(u + v)})$ of $SU(3)$, for $u$ and $v$ from $-\pi$ to $\pi$. Large dots mean large values. The three marked points with the value $8$ are the multiples of the identity. At the six points with the value $-1$ the eigenvalues are the three cube roots of $1$. The value $0$ is marked at $\operatorname{diag}(1, -1, -1)$.
:::

## Orthogonality {#sec:wchf-link-a8-orthogonality link=A8}

For finite groups one takes the mean over all group elements. On a compact group there is a mean value as well: the integral for the unique probability measure that is invariant under translations. Weyl's integration formula reduces it to the diagonal matrices. We state it without proof.

Let $K$ be a compact connected Lie group with a maximal torus $T$, a maximal connected commutative closed subgroup. Let $W$ be the Weyl group of $(K, T)$, and let $f$ be a continuous class function on $K$. Then, with the invariant probability measures on both sides [@etingof2022, Proposition 44.21],
$$ \int_K f(k)\,dk = \frac1{\lvert W\rvert}\int_T f(t)\prod_{\alpha \in \Phi} (1 - e^\alpha(t))\,dt . $$ {#eq:wchf-integration}
Here $\Phi$ is the set of the roots, the nonzero weights of $T$ on the complex Lie algebra of $K$. The number $e^\alpha(t)$ is the one by which $t$ acts for the weight $\alpha$.

For $K = SU(3)$ the group $T$ is the one above, and $\lvert W\rvert = 6$. The product over $\Phi$ is $\lvert D(t)\rvert^2$, because the factors for $\alpha$ and $-\alpha$ are complex conjugates. Let $\lambda, \mu \in \Lambda^+$. By the character formula $\chi_{L(\lambda)}(t)D(t) = A_{\lambda + \rho}(t)$. So
$$ \int_K \chi_{L(\lambda)}\overline{\chi_{L(\mu)}}\,dk = \frac16\int_T A_{\lambda + \rho}(t)\,\overline{A_{\mu + \rho}(t)}\,dt . $$
The functions $e^\nu(t)$ for $\nu \in \Lambda$ are orthonormal on $T$. If $\lambda \neq \mu$, the two alternating sums have no common weight, and the integral is $0$. If $\lambda = \mu$, it is $\tfrac16 \cdot 6 = 1$. So the irreducible characters are orthonormal, as for finite groups.

Weyl went in the opposite direction. He used the integration formula and the orthogonality to find the characters [@weyl1925]. The volume G12 on Lie groups treats compact groups.

::: check chk:wchf-link-a8
1. Find $\chi_{L(2, 0)}$ at $\operatorname{diag}(1, -1, -1)$.
2. For $SU(2)$ write $\chi_{V(m)}$ at $\operatorname{diag}(e^{iu}, e^{-iu})$ as a quotient of two sines.
:::
