---
title: Examples and duals
---

We write $L(a, b)$ for $L(a\omega_1 + b\omega_2)$ when $\mathfrak{g}$ has rank two.

## Modules of $\mathfrak{sl}_n$

For $\mathfrak{sl}_3$ we have $\omega_1 = \varepsilon_1$ and $\omega_2 = \varepsilon_1 + \varepsilon_2 = -\varepsilon_3$. The pictures of @sec:hwm-opening give $L(1, 0) \cong \mathbb{C}^3$ and $L(0, 1) \cong (\mathbb{C}^3)^*$. The adjoint module is $L(1, 1)$, because $\alpha_1 + \alpha_2 = \omega_1 + \omega_2$. The symmetric square of @ex:hwm-sym2 is $L(2, 0)$.

For larger $n$ the fundamental weights belong to the exterior powers (@def:wedge-exterior-power). The algebra $\mathfrak{sl}_n$ acts on $\Lambda^k\mathbb{C}^n$ by $x(v_1 \wedge \dots \wedge v_k) = \sum_i v_1 \wedge \dots \wedge xv_i \wedge \dots \wedge v_k$.

::: proposition prop:hwm-sl-n-fundamental (Fundamental modules of $\mathfrak{sl}_n$) {lean="none: needs exterior powers as modules of sl n and the theorem of the highest weight; Mathlib has neither"}
Let $n \geq 2$ and $1 \leq k \leq n - 1$. Then $L(\omega_k) \cong \Lambda^k\mathbb{C}^n$ as $\mathfrak{sl}_n$-modules. Its dimension is $\binom{n}{k}$, all multiplicities are $1$, and $W = S_n$ permutes the weights transitively.
:::

::: proof
By @thm:wedge-basis the vectors $e_S$, for the subsets $S$ of $\{1, \dots, n\}$ with $k$ elements, form a basis. The weight of $e_S$ is $\varepsilon_S = \sum_{i \in S} \varepsilon_i$. The only relation between the $\varepsilon_i$ on $H$ is that their sum is $0$. If $\varepsilon_S = \varepsilon_T$ on $H$, then $\varepsilon_S - \varepsilon_T$ is a multiple of $\varepsilon_1 + \dots + \varepsilon_n$ with the sum $k - k = 0$ of its coefficients, so $S = T$. Hence every weight space has dimension $1$.

If $i \in S$ and $j \notin S$, then $E_{ji}e_S = \pm e_T$, where $T$ is $S$ with $j$ in place of $i$. Such steps lead from $S$ to every subset with $k$ elements. Let $N \neq 0$ be a submodule. It is a sum of weight spaces, so it contains some $e_S$, and then all of them. So $\Lambda^k\mathbb{C}^n$ is irreducible. For $S = \{1, \dots, k\}$ and $i < j$ we have $E_{ij}e_S = 0$. So $e_S$ is a highest weight vector, of weight $\varepsilon_1 + \dots + \varepsilon_k = \omega_k$. The group $S_n$ permutes the $\varepsilon_i$, and it is transitive on the subsets with $k$ elements.
:::

## Multiplicities

@prop:hwm-weight-set gives the weights of $L(\lambda)$, but not their multiplicities. A direct method uses this fact: a vector of weight $\nu \neq \lambda$ in $L(\lambda)$ that all $e_j$ kill is $0$. For otherwise it is a highest weight vector and generates a proper submodule. So a vector $w$ of weight $\nu$ is known when the vectors $e_1w, \dots, e_\ell w$ are known. By @lem:hwm-generators, the vectors $f_iu$ with $u$ of weight $\nu + \alpha_i$ span $L(\lambda)_\nu$. The images $e_jf_iu$ follow from $[e_j, f_i] = \delta_{ij}h_i$. For $i \neq j$ this holds because $\alpha_j - \alpha_i$ is not a root. So we can compute the weight spaces level by level from $\lambda$ downward, with one rank for each weight. The function `Multiplicities` in `examples/A9/weights` does this with exact fractions. Chapter 12 proves two formulas for the multiplicities and one for the dimension.

::: example ex:hwm-27 (A module of $\mathfrak{sl}_3$ of dimension $27$)
Let $\lambda = 2\omega_1 + 2\omega_2$. By @ex:hwm-dominant the $19$ weights are five orbits. The program gives the multiplicity $1$ for $(2, 2)$, $(3, 0)$ and $(0, 3)$, then $2$ for $(1, 1)$, and $3$ for $(0, 0)$. So $\dim L(2, 2) = 12 \cdot 1 + 6 \cdot 2 + 1 \cdot 3 = 27$. The multiplicity $2$ also follows from @exr:hwm-structure, because $\omega_1 + \omega_2 = \lambda - \alpha_1 - \alpha_2$. @fig:hwm-27 shows the hexagons.
:::

::: figure fig:hwm-27 {fig=a9-hwm-27 width=0.72}
The weights of the module $L(2, 2)$ of $\mathfrak{sl}_3$ with their multiplicities. The outer hexagon has $12$ weights of multiplicity $1$, and the inner one has $6$ weights of multiplicity $2$. The weight $0$ has multiplicity $3$.
:::

::: example ex:hwm-g2-seven (The module of $G_2$ of dimension $7$)
Let $\mathfrak{g}$ be of type $G_2$ with the short simple root $\alpha_1$. By @ex:hwm-lattice-rank-two, $\omega_1 = 2\alpha_1 + \alpha_2$, which is the highest short root. The other fundamental weight $\omega_2 = 3\alpha_1 + 2\alpha_2$ is the highest root, so $L(0, 1)$ is the adjoint module, of dimension $14$.

A dominant $\mu \leq \omega_1$ is in $Q$ and satisfies $(\mu, \mu) \leq (\omega_1, \omega_1)$ by @eq:hwm-norm. For $\mu = a\omega_1 + b\omega_2$ with integers $a, b \geq 0$ this leaves only $\omega_1$ and $0$, because $\omega_2$ is longer and $(\omega_1, \omega_2) > 0$. So the weights of $L(1, 0)$ are the six short roots, of multiplicity $1$, and $0$ (@fig:hwm-g2-seven). The long root $\alpha_2$ is not a weight, so $L(1, 0)_0 = f_1L(1, 0)_{\alpha_1}$ has dimension $1$. Hence $\dim L(1, 0) = 7$.
:::

::: figure fig:hwm-g2-seven {fig=a9-hwm-g2-seven width=0.6}
The seven weights of the module $L(1, 0)$ of $G_2$: the six short roots and $0$, each of multiplicity $1$. The thin arrows are the six long roots, which are not weights. The path shows the maps $f_1$ and $f_2$ from the highest weight $\omega_1$ to the lowest weight $-\omega_1$.
:::

::: example ex:hwm-b2 (Modules of $B_2$)
Let $\mathfrak{g} = \mathfrak{so}_5$, with $\omega_1 = \varepsilon_1$ and $\omega_2 = \tfrac12(\varepsilon_1 + \varepsilon_2)$. The only dominant weight $\leq \omega_2$ is $\omega_2$ itself, since no shorter dominant weight lies in $\omega_2 + Q$. So $L(0, 1)$ has the four weights $\tfrac12(\pm\varepsilon_1 \pm \varepsilon_2)$ with multiplicity $1$. This module of dimension $4$ is the spin module of $\mathfrak{so}_5$.

The natural module $\mathbb{C}^5$ has the highest weight $\varepsilon_1$. The weights of $L(1, 0)$ are $\pm\varepsilon_1$, $\pm\varepsilon_2$ and $0$, so its dimension is at least $5$, and $L(1, 0) \cong \mathbb{C}^5$. The table has multiplicities from the program. An orbit has $4$ points, except $1$ for $(0, 0)$ and $8$ for $(1, 1)$.

| Module | Dominant weights | Multiplicities | Dimension |
| --- | --- | --- | --- |
| $L(1, 0)$ | $(1, 0)$, $(0, 0)$ | $1$, $1$ | $5$ |
| $L(0, 1)$ | $(0, 1)$ | $1$ | $4$ |
| $L(0, 2)$, adjoint | $(0, 2)$, $(1, 0)$, $(0, 0)$ | $1$, $1$, $2$ | $10$ |
| $L(1, 1)$ | $(1, 1)$, $(0, 1)$ | $1$, $2$ | $16$ |
:::

## The dual of an irreducible module

Let $w_0$ be the [[longest-element|longest element]] of $W$, with $w_0(\Phi^+) = \Phi^-$.

::: proposition prop:hwm-dual (Duals) {lean="none: needs the theorem of the highest weight and the longest element, which Mathlib does not have"}
Let $\lambda \in \Lambda^+$. Then $L(\lambda)^* \cong L(-w_0\lambda)$. For $\mathfrak{sl}_3$ this is $L(a, b)^* \cong L(b, a)$.
:::

::: proof
Let $V = L(\lambda)$. If $N \subseteq V^*$ is a submodule, then $\{v \in V : \varphi(v) = 0 \text{ for all } \varphi \in N\}$ is a submodule of $V$, so it is $0$ or $V$. Hence $N$ is $V^*$ or $0$, and $V^*$ is irreducible. By @prop:hwm-finite-dominant, $V^* \cong L(\lambda')$ for some $\lambda' \in \Lambda^+$.

By @prop:lalg-new-modules an element $h \in H$ acts on $V^*$ by $(h\varphi)(v) = -\varphi(hv)$. So the weights of $V^*$ are the negatives of the weights of $V$. Let $\mu$ be a weight of $V$. Then $w_0^{-1}\mu$ is a weight, so $\lambda - w_0^{-1}\mu \in Q^+$. Since $w_0$ maps $Q^+$ onto $-Q^+$, we get $w_0\lambda - \mu \in -Q^+$, that is, $\mu \geq w_0\lambda$. So every weight $-\mu$ of $V^*$ is $\leq -w_0\lambda$, and $-w_0\lambda$ is a weight of $V^*$. Hence $\lambda' = -w_0\lambda$.

In $A_2$ we have $w_0(\alpha_1) = -\alpha_2$ and $w_0(\alpha_2) = -\alpha_1$ (@ex:wgrp-longest-plane). So $-w_0$ exchanges $\omega_1$ and $\omega_2$.
:::

For $\mathfrak{sl}_n$ the element $w_0$ sends $\varepsilon_i$ to $\varepsilon_{n+1-i}$, so $-w_0\omega_k = \omega_{n-k}$ and $(\Lambda^k\mathbb{C}^n)^* \cong \Lambda^{n-k}\mathbb{C}^n$. In $B_2$ and $G_2$ we have $w_0 = -1$ (@ex:wgrp-longest-plane), so every module of finite dimension is isomorphic to its dual.

::: check chk:hwm-examples
1. Which $L(\lambda)$ is $\Lambda^2\mathbb{C}^4$ for $\mathfrak{sl}_4$? Is it isomorphic to its dual?
2. What is the dual of the symmetric square $L(2, 0)$ of $\mathfrak{sl}_3$? Find its weights.
3. Let $\theta$ be the highest weight of the adjoint module of a simple $\mathfrak{g}$. Use @prop:hwm-dual to show that $w_0\theta = -\theta$.
:::
