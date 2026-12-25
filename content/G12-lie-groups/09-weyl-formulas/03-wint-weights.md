---
title: Weights and lattices
---

The irreducible representations of a torus $T$ are the $e^\lambda$ with $\lambda \in X^*(T)$. We now restrict a representation of $G$ to $T$ and look at the weights that occur.

## Two lattices of the torus

::: definition def:wint-cocharacter-lattice (Cocharacter lattice)
The **cocharacter lattice** of $T$ is $X_*(T) = \{H \in i\mathfrak{t} : \exp(2\pi iH) = e\}$.
:::

::: lean def:wint-cocharacter-lattice
:::

::: definition def:wint-integral-weights (Integral weights)
An **analytically integral weight** of $T$ is an element of
$$ X^*(T) = \{\lambda \in i\mathfrak{t}^* : \lambda(H) \in \mathbb{Z} \text{ for all } H \in X_*(T)\} . $$ {#eq:wint-integral}
It is dominant if $\lambda(\alpha^\vee) \ge 0$ for all $\alpha \in \Phi^+$.
:::

::: lean def:wint-integral-weights
:::

These are the lattices of @eq:mtor-lattices, and both have the rank $\dim T$. In A9 a weight is integral if its values on the coroots are integers. We write
$$ P = \{\lambda \in i\mathfrak{t}^* : \lambda(\alpha^\vee) \in \mathbb{Z} \text{ for all } \alpha \in \Phi\} . $$ {#eq:wint-algebraic}
If $G$ is semisimple, then this is the [[weight-lattice|weight lattice]] of A9. It depends only on the Lie algebra. The lattice $X^*(T)$ depends on the group.

::: proposition prop:wint-lattices (Three lattices) {lean="none: the statement uses the roots of a compact Lie group, which this library has not defined yet"}
Let $G$ be semisimple. Then $\mathbb{Z}\Phi \subseteq X^*(T) \subseteq P$, all three are lattices in $i\mathfrak{t}^*$ of the rank $\dim T$, and each one has a finite index in the next one.
:::

::: proof
The roots are weights of the representation $\operatorname{Ad}$, so $\Phi \subset X^*(T)$. The coroots are in $X_*(T)$ by @thm:mtor-su2-root. So the values of $\lambda \in X^*(T)$ on them are integers, and $\lambda \in P$.

As $G$ is semisimple, $\mathfrak{z} = 0$, and the base $\alpha_1, \dots, \alpha_\ell$ is a basis of $i\mathfrak{t}^*$ (@prop:mtor-roots-a9). So $\mathbb{Z}\Phi$ is a lattice of the rank $\ell = \dim T$. The reflections in the mirrors of the $\alpha_i$ give each root from the base (@thm:wgrp-generated), and $s_i\beta = \beta - \beta(\alpha_i^\vee)\alpha_i$. The coroots $\alpha_1^\vee, \dots, \alpha_\ell^\vee$ are a basis of $i\mathfrak{t}$. Hence the $\lambda$ with integer values on them form a lattice of the rank $\ell$, and $P$ is contained in it. So $P$ is a lattice, and a subgroup of $P$ of the same rank has a finite index in $P$.
:::

If $G$ has a center of positive dimension, then the two inclusions still hold, but $\mathbb{Z}\Phi$ has a smaller rank and $P$ is not a lattice. For $U(n)$ the roots span a space of dimension $n - 1$ only. The multiples $c(\theta_1 + \dots + \theta_n)$ with real $c$ are all in $P$. The lattice $X^*(T)$ consists of the $\lambda = \lambda_1\theta_1 + \dots + \lambda_n\theta_n$ with integers $\lambda_j$, and $\lambda$ is dominant exactly if $\lambda_1 \ge \dots \ge \lambda_n$. Negative entries are allowed. We also write $\lambda = (\lambda_1, \dots, \lambda_n)$.

::: example ex:wint-lattices (Rank one and rank two)
*$SU(2)$ and $SO(3)$.* Both groups have one pair of roots $\pm\alpha$, and $P = \mathbb{Z}\frac\alpha2$. For $SU(2)$ the coroot $\operatorname{diag}(1, -1)$ is a basis of $X_*(T)$, so $X^*(T) = P$. For $SO(3)$ the coroot is twice a basis element, so $X^*(T) = \mathbb{Z}\alpha$. Here $\rho = \frac\alpha2$, and for $SO(3)$ this is *not* in $X^*(T)$.

*$SU(3)$.* The coroots $\operatorname{diag}(1, -1, 0)$ and $\operatorname{diag}(0, 1, -1)$ are a basis of $X_*(T)$, so $X^*(T) = P$. The [[fundamental-weight|fundamental weights]] are $\omega_1 = \theta_1$ and $\omega_2 = \theta_1 + \theta_2$. The dominant weights are the $a\omega_1 + b\omega_2$ with integers $a, b \ge 0$, and $\rho = \omega_1 + \omega_2 = \alpha_1 + \alpha_2$. The weight $a\omega_1 + b\omega_2$ is in $\mathbb{Z}\Phi$ exactly if $a - b$ is divisible by $3$ (@fig:wint-lattices).
:::

::: figure fig:wint-lattices {fig=g12-wint-lattices width=0.75}
The weights of $SU(3)$. The large dots are the points of the root lattice $\mathbb{Z}\Phi$, and the small ones are the other points of $P = X^*(T)$. The shaded cone contains the dominant weights, which start at $0$, $\omega_1$ and $\omega_2$. The arrows are the roots $\alpha_1$ and $\alpha_2$.
:::

## The weights of a representation

Let $V$ be a representation of $G$. The elements of $T$ act by commuting unitary operators, so $V$ is the orthogonal sum of the spaces
$$ V_\mu = \{v \in V : tv = e^\mu(t)v \text{ for all } t \in T\} , \qquad \mu \in X^*(T) . $$ {#eq:wint-weight-spaces}
The $\mu$ with $V_\mu \ne 0$ are the weights of $V$, and $\dim V_\mu$ is the multiplicity of $\mu$. So on $T$ the character is a finite sum with whole coefficients,
$$ \chi_V|_T = \sum_{\mu} (\dim V_\mu)\, e^\mu , \qquad \dim V_{w\mu} = \dim V_\mu \;\; \text{for } w \in W . $$ {#eq:wint-character-sum}
For the second equation let $w = nT$. Then $nV_\mu = V_{w\mu}$, because $tnv = n(n^{-1}tn)v = e^\mu(w^{-1}t)nv = e^{w\mu}(t)nv$.

By @thm:mtor-conjugacy the character is known on $G$ when it is known on $T$. So by @cor:pewe-characters the weights of $V$ with their multiplicities determine $V$ up to isomorphism. The weights of $\mathbb{C}^n$ under $U(n)$ are $\theta_1, \dots, \theta_n$. The weights of $\mathfrak{g}_{\mathbb{C}}$ under $\operatorname{Ad}$ are the roots, each once, and $0$ with the multiplicity $\dim T$.

## The order

For $\mu, \lambda \in i\mathfrak{t}^*$ we write $\mu \le \lambda$ if $\lambda - \mu = k_1\alpha_1 + \dots + k_\ell\alpha_\ell$ with integers $k_i \ge 0$. This is the partial order of A9. For weights $\mu, \lambda \in X^*(T)$ of $U(n)$ it means that the sums of all entries agree, and that $\mu_1 + \dots + \mu_j \le \lambda_1 + \dots + \lambda_j$ for each $j$. If $G$ is a torus, then $\mu \le \lambda$ only for $\mu = \lambda$.

::: lemma lem:wint-dominant (Dominant weights and orbits) {lean="none: the statement uses dominant weights, which this library has not defined yet"}
1. Each orbit of $W$ in $X^*(T)$ contains exactly one dominant weight.
2. If $\lambda \in X^*(T)$ is dominant, then $w\lambda \le \lambda$ for all $w \in W$.
3. $\lambda \in X^*(T)$ is dominant exactly if $(\lambda + \rho)(\alpha_i^\vee) > 0$ for all $i$. In this case the $w(\lambda + \rho)$ with $w \in W$ are $|W|$ different points.
:::

::: proof
*Part 1.* The scalar product @eq:mtor-form identifies $i\mathfrak{t}^*$ with $i\mathfrak{t}$. It takes $\lambda$ to a point of $\overline{C}$ exactly if $\lambda$ is dominant. Each orbit of $W$ in $i\mathfrak{t}$ meets $\overline{C}$ in one point (@prop:wgrp-fundamental-domain).

*Part 2.* Let $\mu$ be in the orbit of $\lambda$, and let $\mu'$ be a maximal element of the orbit with $\mu \le \mu'$. For each $i$ the number $\mu'(\alpha_i^\vee)$ is an integer, and $s_i\mu' = \mu' - \mu'(\alpha_i^\vee)\alpha_i$. If the integer were negative, then $s_i\mu' > \mu'$, against the choice of $\mu'$. So $\mu'$ is dominant. By part 1 $\mu' = \lambda$.

*Part 3.* We have $\rho(\alpha_i^\vee) = 1$ by the proof of @lem:wint-denominator, and $\lambda(\alpha_i^\vee)$ is an integer. Each positive coroot is a sum of simple coroots, so it is enough to look at the $\alpha_i^\vee$. So $\lambda(\alpha_i^\vee) \ge 0$ means the same as $(\lambda + \rho)(\alpha_i^\vee) > 0$. Such a point corresponds to a point of the chamber $C$, and only $w = e$ fixes it.
:::

::: check chk:wint-weights
1. Find the weights of $S^2\mathbb{C}^3$ under $U(3)$ and say which of them is the largest one in the order.
2. Is $\rho \in X^*(T)$ for $U(2)$? For $U(3)$?
3. Which $a\omega_1 + b\omega_2$ have the property that $e^{a\omega_1 + b\omega_2}$ is $1$ on the center of $SU(3)$?
:::
