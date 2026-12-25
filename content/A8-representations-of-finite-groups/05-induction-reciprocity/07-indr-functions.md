---
title: Induction with functions
---

The tensor product $\mathbb{C}[G] \otimes_{\mathbb{C}[H]} W$ is one model of the induced representation. A second model uses functions on $G$, and it needs no choice of coset representatives.

::: proposition prop:indr-function-model (Induced representations as functions)
Let $\sigma: H \to \mathrm{GL}(W)$ be a representation. Let $F$ be the space of functions $f: G \to W$ with $f(hx) = \sigma(h)f(x)$ for all $h \in H$ and $x \in G$, with $(g \cdot f)(x) = f(xg)$. Then $F$ is a representation of $G$, and
$$ \Psi(f) = \frac{1}{|H|}\sum_{x \in G} x \otimes f(x^{-1}) $$
is an isomorphism $\Psi: F \to \operatorname{Ind}_H^G W$.
:::

::: proof
If $f \in F$, then $(g \cdot f)(hx) = f(hxg) = \sigma(h)f(xg)$, so $g \cdot f \in F$. Also $(g' \cdot (g \cdot f))(x) = f(xg'g)$, so this is an action. For $h \in H$, $xh \otimes f(h^{-1}x^{-1}) = xh \otimes \sigma(h)^{-1}f(x^{-1}) = x \otimes f(x^{-1})$. So the terms are constant on each coset $xH$, and $\Psi(f) = \sum_i g_i \otimes f(g_i^{-1})$. The substitution $x = gy$ gives $\Psi(g \cdot f) = g\Psi(f)$.

The right cosets $Hg_i^{-1}$ cover $G$, and $f(hg_i^{-1}) = \sigma(h)f(g_i^{-1})$. So $f \mapsto (f(g_i^{-1}))_i$ is a bijection $F \to W^t$, and $\dim F = [G : H]\dim W$. If $\Psi(f) = 0$, then each $f(g_i^{-1})$ is $0$, since the sum $\bigoplus_i g_i \otimes W$ is direct. So $f = 0$, and $\Psi$ is an injective map between spaces of the same dimension.
:::

::: lean prop:indr-function-model
:::

For $H = 1$ and $W = \mathbb{C}$, $F$ is the space of all functions on $G$, and $g \cdot \delta_y = \delta_{yg^{-1}}$ for the indicator $\delta_y$ of $y$. The map $\Psi$ sends $\delta_y$ to the basis vector $e_{y^{-1}}$ of $\mathbb{C}[G]$. So $\operatorname{Ind}_1^G 1$ is the regular representation, in both models.

The function model gives the second adjunction. For a representation $V$ of $G$, the map $\phi \mapsto (v \mapsto \phi(v)(1))$ is an isomorphism $\operatorname{Hom}_G(V, F) \cong \operatorname{Hom}_H(\operatorname{Res}V, W)$. Its inverse sends $\alpha$ to $v \mapsto (x \mapsto \alpha(xv))$. So $\operatorname{Ind}$ is a right adjoint of $\operatorname{Res}$ as well as a left adjoint. For an infinite group and a subgroup of infinite index, the two models differ.

::: check chk:indr-functions
1. Let $H = G$. Show that $f \mapsto f(1)$ is an isomorphism $F \to W$.
2. Let $H = \{1, (1\ 2)\}$ in $S_3$ and $W = \mathbb{C}$ with the trivial action. What is $\dim F$?
3. In the same case, find the functions in $F$ that $G$ fixes.
:::
