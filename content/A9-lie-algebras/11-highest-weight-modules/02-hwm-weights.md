---
title: The weight lattice
---

The weights of all modules of finite dimension lie in one lattice in $H^*$.

## Weights with integer values

For $\lambda \in H^*$ and $\alpha \in \Phi$ we write $\langle\lambda, \alpha\rangle = \lambda(h_\alpha)$. When $\lambda$ is a root, this is the integer $\langle\lambda, \alpha\rangle$ of Chapter 7, by @eq:rtsp-cartan-integer. So by linearity it is the pairing of Chapter 7 on the real space $E$ that the roots span. The reflection $s_\alpha(\lambda) = \lambda - \langle\lambda, \alpha\rangle\alpha$ extends to $H^*$, and so does the action of $W$.

::: definition def:hwm-weight-lattice (Weight lattice)
The **weight lattice** of $\Phi$ is $\Lambda = \{\lambda \in H^* : \langle\lambda, \alpha\rangle \in \mathbb{Z} \text{ for all } \alpha \in \Phi\}$.
:::

::: lean def:hwm-weight-lattice
:::

$\Lambda$ is a subgroup of $H^*$. It contains the [[root-lattice|root lattice]] $Q$ (@thm:rtsp-euclidean).

The coroots $h_{\alpha_1}, \dots, h_{\alpha_\ell}$ of the simple roots form a basis of $H$. For the isomorphism $H \cong H^*$ of the Killing form sends $h_{\alpha_i}$ to $2\alpha_i/(\alpha_i, \alpha_i)$, and $\Delta$ is a basis of $H^*$. So the dual basis exists.

::: definition def:hwm-fundamental-weight (Fundamental weights)
The **fundamental weights** $\omega_1, \dots, \omega_\ell \in H^*$ are the elements with $\langle\omega_i, \alpha_j\rangle = \delta_{ij}$ for $1 \leq i, j \leq \ell$.
:::

::: lean def:hwm-fundamental-weight
:::

::: proposition prop:hwm-lattice-basis (A basis of the weight lattice) {lean="none: needs the existence of the fundamental weights, which Mathlib does not give"}
An element $\lambda \in H^*$ is in $\Lambda$ if and only if $\langle\lambda, \alpha_i\rangle \in \mathbb{Z}$ for all $i$. So $\Lambda$ is a free abelian group with the basis $\omega_1, \dots, \omega_\ell$. It is contained in $E$, and $W$ maps it onto itself.
:::

::: proof
Let $\Lambda'$ be the set of the $\lambda$ with $\langle\lambda, \alpha_i\rangle \in \mathbb{Z}$ for all $i$. For every $\lambda \in H^*$ we have $\lambda = \sum_i \langle\lambda, \alpha_i\rangle\omega_i$, so the $\omega_i$ are a basis of the group $\Lambda'$. In particular $\alpha_i = \sum_j \langle\alpha_i, \alpha_j\rangle\omega_j$. The matrix of these integers is invertible, since $\Delta$ is also a basis of $H^*$. So each $\omega_i$ is a combination of $\Delta$ with rational coefficients, and $\Lambda' \subseteq E$.

If $\lambda \in \Lambda'$, then $s_i\lambda = \lambda - \langle\lambda, \alpha_i\rangle\alpha_i$ is in $\Lambda'$, because $\alpha_i \in \Lambda'$. Hence $w\Lambda' = \Lambda'$ for all $w \in W$ (@thm:wgrp-generated). Let $\beta$ be a positive root. By @prop:rsys-add-simple, $\beta = w\alpha_i$ for some $w \in W$ and some $i$. By @prop:wgrp-finite, $\langle\lambda, \beta\rangle = \langle w^{-1}\lambda, \alpha_i\rangle \in \mathbb{Z}$. Since $\langle\lambda, -\beta\rangle = -\langle\lambda, \beta\rangle$, this gives $\Lambda' = \Lambda$.
:::

So a point of $\Lambda$ is a list of $\ell$ integers $p_i = \langle\lambda, \alpha_i\rangle$. We often write $(p_1, \dots, p_\ell)$ for $p_1\omega_1 + \dots + p_\ell\omega_\ell$. In $\mathfrak{sl}_n$ we have $\langle\varepsilon_k, \alpha_i\rangle = \delta_{ki} - \delta_{k,i+1}$, so $\omega_k = \varepsilon_1 + \dots + \varepsilon_k$ for $1 \leq k \leq n - 1$.

::: proposition prop:hwm-index (The index of the root lattice) {lean="none: the index of the root lattice in the weight lattice is a determinant; Mathlib does not state it"}
Let $A = (\langle\alpha_i, \alpha_j\rangle)$. Then $\Lambda/Q$ is a finite group of order $\det A$.
:::

::: proof
The rows of $A$ are the coordinates of the $\alpha_i$ in the basis $(\omega_j)$. By @thm:fab-smith there are bases of $\Lambda$ and of $Q$ in which the matrix is $\operatorname{diag}(d_1, \dots, d_\ell)$ with integers $d_i \geq 0$, and $\det A = \pm d_1 \cdots d_\ell$. Since $\det A \neq 0$, the quotient $\Lambda/Q$ is the direct sum of the groups $\mathbb{Z}/d_i$, of order $\lvert\det A\rvert$. The matrix $A$ is the Gram matrix $((\alpha_i, \alpha_j))$ times the diagonal matrix with the entries $2/(\alpha_j, \alpha_j) > 0$. The Gram matrix of a basis has a positive determinant, so $\det A > 0$.
:::

::: example ex:hwm-lattice-rank-two (Rank two)
For $A_2$ the rows of $A$ are $(2, -1)$ and $(-1, 2)$, so the index is $3$. Here $\omega_1 = \tfrac13(2\alpha_1 + \alpha_2)$ and $\omega_2 = \tfrac13(\alpha_1 + 2\alpha_2)$. @fig:hwm-lattice-a2 shows both lattices.

For $B_2$ we take $\alpha_1 = \varepsilon_1 - \varepsilon_2$ and $\alpha_2 = \varepsilon_2$ (@ex:rsys-b2-base). The rows are $(2, -2)$ and $(-1, 2)$, and the index is $2$. Here $\omega_1 = \varepsilon_1$ and $\omega_2 = \tfrac12(\varepsilon_1 + \varepsilon_2)$ (@fig:hwm-fundamental-b2).

For $G_2$, with the short root $\alpha_1$, the rows are $(2, -1)$ and $(-3, 2)$. The index is $1$, so $\Lambda = Q$, with $\omega_1 = 2\alpha_1 + \alpha_2$ and $\omega_2 = 3\alpha_1 + 2\alpha_2$.
:::

::: figure fig:hwm-lattice-a2 {fig=a9-hwm-lattice-a2 width=0.72}
The weight lattice of $A_2$. The large dots are the root lattice $Q$. The small dots and the small rings are its two other cosets in $\Lambda$, those of $\omega_1$ and of $\omega_2$. The arrows are the simple roots and the fundamental weights.
:::

::: figure fig:hwm-fundamental-b2 {fig=a9-hwm-fundamental-b2 width=0.62}
The roots and the fundamental weights of $B_2$. The shaded region is the fundamental chamber. The dots are the points of $\Lambda$, and the large ones are in $Q$.
:::

## Weights of modules of finite dimension

::: proposition prop:hwm-weights-integral (Weights of finite-dimensional modules) {lean="none: needs Weyl's theorem and the modules of sl2, which Mathlib does not have"}
Let $V$ be a $\mathfrak{g}$-module of finite dimension, $\mu$ a weight of $V$ and $\alpha \in \Phi$.

1. $\mu \in \Lambda$.
2. $\dim V_{w\mu} = \dim V_\mu$ for all $w \in W$. So $W$ permutes the weights of $V$, and it keeps the multiplicities.
3. If $m = \langle\mu, \alpha\rangle \geq 0$, then $\dim V_{\mu - k\alpha} \geq \dim V_\mu$ for $0 \leq k \leq m$. So $\mu, \mu - \alpha, \dots, \mu - m\alpha$ are weights.
:::

::: proof
Let $S_\alpha$ be the span of the triple $e_\alpha, h_\alpha, f_\alpha$ of @eq:rtsp-triple, a copy of $\mathfrak{sl}_2$. The space $U = \sum_{k \in \mathbb{Z}} V_{\mu + k\alpha}$ is an $S_\alpha$-module of finite dimension, because $e_\alpha$ and $f_\alpha$ change the weight by $\pm\alpha$. The element $h_\alpha$ acts on $V_{\mu + k\alpha}$ as the number $m + 2k$, where $m = \langle\mu, \alpha\rangle$. These numbers differ for different $k$, so $V_{\mu + k\alpha}$ is the weight space of $U$ for the weight $m + 2k$ of $\mathfrak{sl}_2$.

By @prop:sltw-symmetric, $m$ is an integer, which proves part 1. The weights $m$ and $-m$ of $U$ have equal multiplicities, and $-m$ belongs to $\mu - m\alpha = s_\alpha(\mu)$. The reflections generate $W$, so part 2 follows. For part 3, let $0 \leq k \leq m$. The multiplicities of $U$ increase from the weight $-m$ in steps of $2$ up to $0$ or $1$ and then decrease. So the multiplicity of $m - 2k$ is at least that of $m$.
:::

::: definition def:hwm-dominant (Dominant weights)
A **dominant weight**, also called a dominant integral weight, is a $\lambda \in \Lambda$ with $\langle\lambda, \alpha_i\rangle \geq 0$ for $1 \leq i \leq \ell$. The set of the dominant weights is $\Lambda^+$.
:::

::: lean def:hwm-dominant
:::

So the dominant weights are the points of $\Lambda$ in the closed [[weyl-chamber|fundamental chamber]] $\overline{C}$ of @eq:wgrp-closed-chamber.

## Orbits of weights

By @prop:wgrp-fundamental-domain every orbit of $W$ in $\Lambda$ contains exactly one dominant weight. The size of the orbit of a dominant $\lambda$ is $\lvert W\rvert$ divided by the order of the stabilizer. By @prop:wgrp-stabilizer the $s_i$ with $\langle\lambda, \alpha_i\rangle = 0$ generate the stabilizer. In $A_2$, where $\lvert W\rvert = 6$, the orbit of $(a, b)$ has $6$ points for $a, b > 0$. It has $3$ points when one of the two numbers is $0$, and the orbit of $0$ is one point.

The next algorithm finds the dominant weight first and then goes only downward in the order @eq:hwm-order, where $\mu \leq \lambda$ means that $\lambda - \mu$ is a sum of simple roots. It computes $s_i\mu$ with @eq:wgrp-point.

::: algorithm alg:hwm-orbit (The orbit of a weight)
Input: the integers $\langle\alpha_i, \alpha_j\rangle$ and a weight $\mu \in \Lambda$ by its numbers $p_j$. Output: the orbit $W\mu$, with the dominant weight first.

1. While some $p_i$ is negative, replace $\mu$ by $s_i\mu$.
2. Start a list with the result. For each $\nu$ of the list, in order, and each $i$ with $\langle\nu, \alpha_i\rangle > 0$, append $s_i\nu$ if it is new.
:::

If $p_i < 0$, then $s_i\mu = \mu - p_i\alpha_i > \mu$. The orbit is finite, so step 1 ends, and it ends at the dominant weight $\mu^+$ of the orbit. In particular $\mu \leq \mu^+$. Now let $\nu$ be any point of the orbit. Step 1 leads from $\nu$ up to $\mu^+$. A step from $\kappa$ to $s_i\kappa$ in this path has $\langle\kappa, \alpha_i\rangle < 0$, so $\langle s_i\kappa, \alpha_i\rangle > 0$. Hence step 2 can go back along the path, and it finds $\nu$. The function `Orbit` in `examples/A9/weights` is this algorithm.

::: check chk:hwm-weights
1. Write $\varepsilon_1$, $\varepsilon_2$ and $\varepsilon_3$ for $\mathfrak{sl}_3$ in the form $p_1\omega_1 + p_2\omega_2$. Which of them are dominant?
2. Find the dominant weight in the orbit of $-\omega_1$ for $A_2$, $B_2$ and $G_2$.
3. Can $\mu = \tfrac12\alpha_1$ be a weight of a module of finite dimension for $\mathfrak{sl}_2$, and for $\mathfrak{sl}_3$?
:::
