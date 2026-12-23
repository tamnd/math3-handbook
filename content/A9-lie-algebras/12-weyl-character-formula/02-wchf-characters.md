---
title: Formal characters
---

A module of finite dimension is a sum of weight spaces. We write its weights, with multiplicities, as one element of a ring, so that sums and tensor products of modules become sums and products.

## The group ring of the weight lattice

::: definition def:wchf-group-ring (Group ring of the weight lattice)
Let $\mathbb{Z}[\Lambda]$ be the free abelian group with a basis $\{e^\mu : \mu \in \Lambda\}$. Its elements are the sums $\sum_\mu a_\mu e^\mu$ with $a_\mu \in \mathbb{Z}$, almost all $0$. The product is bilinear with
$$ e^\mu e^\nu = e^{\mu + \nu} . $$
With it $\mathbb{Z}[\Lambda]$ is a commutative ring with $1 = e^0$, the group ring of $\Lambda$.
:::

::: lean def:wchf-group-ring
:::

Here $e^\mu$ is a symbol, not a value of the exponential function. Let $x_i = e^{\omega_i}$. The fundamental weights are a basis of $\Lambda$ (@prop:hwm-lattice-basis). So $e^\mu$ with $\mu = \sum p_i\omega_i$ is the monomial $x_1^{p_1} \cdots x_\ell^{p_\ell}$. Therefore $\mathbb{Z}[\Lambda]$ is the ring of the polynomials in $x_1, \dots, x_\ell$ and their inverses. It lies in the field of rational functions, so it is an integral domain.

The Weyl group acts on this ring by $w(e^\mu) = e^{w\mu}$. Each $w$ is an automorphism of the ring, because $w(\mu + \nu) = w\mu + w\nu$.

## The character

::: definition def:wchf-formal-character (Formal character)
Let $V$ be a $\mathfrak{g}$-module of finite dimension. Its **formal character** is
$$ \operatorname{ch} V = \sum_{\mu \in \Lambda} (\dim V_\mu)\, e^\mu \in \mathbb{Z}[\Lambda] . $$
For $\lambda \in \Lambda^+$ and $\mu \in \Lambda$ we write $m_\lambda(\mu) = \dim L(\lambda)_\mu$.
:::

::: lean def:wchf-formal-character
:::

By @prop:hwm-weights-integral all weights of $V$ are in $\Lambda$, so no weight is lost. The sum of the coefficients of $\operatorname{ch} V$ is $\dim V$.

::: proposition prop:wchf-character-ring (Rules for characters) {lean="none: needs characters of modules of finite dimension, which Mathlib does not have for Lie algebras"}
Let $V$ and $V'$ be $\mathfrak{g}$-modules of finite dimension, and let $w \in W$.

1. $\operatorname{ch}(V \oplus V') = \operatorname{ch} V + \operatorname{ch} V'$. If $U$ is a submodule of $V$, then $\operatorname{ch} V = \operatorname{ch} U + \operatorname{ch}(V/U)$.
2. $\operatorname{ch}(V \otimes V') = \operatorname{ch} V \cdot \operatorname{ch} V'$.
3. $w(\operatorname{ch} V) = \operatorname{ch} V$.
4. $\operatorname{ch} V^*$ arises from $\operatorname{ch} V$ when each $e^\mu$ is replaced by $e^{-\mu}$.
:::

::: proof
1. By @lem:hwm-weights, $U$ is the direct sum of the spaces $U \cap V_\mu$. So $(V/U)_\mu \cong V_\mu/(U \cap V_\mu)$, and the dimensions add. The case $U = V'$ in $V \oplus V'$ is the first statement.

2. Choose bases $(v_i)$ of $V$ and $(v'_j)$ of $V'$ from weight vectors, of the weights $\mu_i$ and $\nu_j$. For $h \in H$ we have $h(v_i \otimes v'_j) = hv_i \otimes v'_j + v_i \otimes hv'_j = (\mu_i + \nu_j)(h)\, v_i \otimes v'_j$. The $v_i \otimes v'_j$ are a basis of $V \otimes V'$, so
$$ \operatorname{ch}(V \otimes V') = \sum_{i,j} e^{\mu_i + \nu_j} = \Bigl(\sum_i e^{\mu_i}\Bigr)\Bigl(\sum_j e^{\nu_j}\Bigr) . $$

3. By @prop:hwm-weights-integral, $\dim V_{w\mu} = \dim V_\mu$.

4. In the basis of $V^*$ dual to $(v_i)$, the element $h$ acts on the $i$-th vector as $-\mu_i(h)$.
:::

::: proposition prop:wchf-character-determines (The character determines the module) {lean="none: needs Weyl's theorem and the theorem of the highest weight, which Mathlib does not have"}
Let $V$ and $V'$ be $\mathfrak{g}$-modules of finite dimension. If $\operatorname{ch} V = \operatorname{ch} V'$, then $V \cong V'$.
:::

::: proof
Use induction on $\dim V = \dim V'$. If it is $0$, there is nothing to prove. Otherwise let $\lambda$ be maximal, for the order $\leq$, among the $\mu$ with coefficient $\neq 0$ in $\operatorname{ch} V$. Then $\mathfrak{n}^+V_\lambda = 0$, so each nonzero $v \in V_\lambda$ is a highest weight vector. By @cor:hwm-irreducible it generates an irreducible submodule isomorphic to $L(\lambda)$. By Weyl's theorem $V \cong L(\lambda) \oplus U$ for a module $U$. The same holds for $V'$ with a module $U'$. By @prop:wchf-character-ring, $\operatorname{ch} U = \operatorname{ch} V - \operatorname{ch} L(\lambda) = \operatorname{ch} U'$. By induction $U \cong U'$, and $V \cong V'$.
:::

So the decomposition of a module is a computation in $\mathbb{Z}[\Lambda]$: subtract $\operatorname{ch} L(\lambda)$ for a maximal weight $\lambda$, and repeat. For this we need the characters $\operatorname{ch} L(\lambda)$.

## Two examples

::: example ex:wchf-sl2-character (Characters of $\mathfrak{sl}_2$)
Here $\Lambda = \mathbb{Z}\omega_1$ and $x = e^{\omega_1}$, so $\mathbb{Z}[\Lambda] = \mathbb{Z}[x, x^{-1}]$. The module $V(m)$ has the weights $m, m - 2, \dots, -m$, each once. So @eq:wchf-sl2-quotient says
$$ \operatorname{ch} V(m) = \frac{x^{m+1} - x^{-m-1}}{x - x^{-1}} . $$ {#eq:wchf-sl2-character}
The quotient means that $(x - x^{-1})\operatorname{ch} V(m) = x^{m+1} - x^{-m-1}$. In an integral domain this determines $\operatorname{ch} V(m)$. @fig:wchf-sl2-character shows the product for $m = 4$.
:::

::: figure fig:wchf-sl2-character {fig=a9-wchf-sl2-character width=0.92}
On the left, the five terms of $\operatorname{ch} V(4)$, at the weights $4, 2, 0, -2, -4$. On the right, the product with $x - x^{-1}$. Multiplication by $x$ moves the dots one step up, and multiplication by $-x^{-1}$ moves them one step down with the sign $-$. Four pairs cancel, and $x^5 - x^{-5}$ remains.
:::

::: example ex:wchf-sl3-characters (Characters of $\mathfrak{sl}_3$)
Let $x_i = e^{\varepsilon_i}$ for $i = 1, 2, 3$. Since $\varepsilon_1 + \varepsilon_2 + \varepsilon_3 = 0$ on $H$, we have $x_1x_2x_3 = 1$. Then
$$ \operatorname{ch} \mathbb{C}^3 = x_1 + x_2 + x_3, \qquad \operatorname{ch}(\mathbb{C}^3)^* = x_1^{-1} + x_2^{-1} + x_3^{-1} . $$
The adjoint module has the character $2 + \sum_{i \neq j} x_ix_j^{-1}$. This is $\operatorname{ch} \mathbb{C}^3 \cdot \operatorname{ch}(\mathbb{C}^3)^* - 1$. By @prop:wchf-character-determines, $\mathbb{C}^3 \otimes (\mathbb{C}^3)^* \cong L(1, 1) \oplus L(0, 0)$.
:::

The group $W$ is $S_3$ here. It permutes $x_1, x_2, x_3$, and the characters are symmetric in these variables.

::: check chk:wchf-characters
1. Compute $\operatorname{ch} V(2) \cdot \operatorname{ch} V(2)$ for $\mathfrak{sl}_2$ and write it as a sum of characters $\operatorname{ch} V(m)$.
2. Let $f = e^{\omega_1}$ in rank one. Why is $f$ not the character of a module?
3. Let $V$ be a module of $\mathfrak{sl}_3$ with $\operatorname{ch} V = \operatorname{ch} V^*$. Is $V$ isomorphic to $V^*$?
:::
