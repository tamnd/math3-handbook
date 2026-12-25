---
title: The Mackey formula
---

Frobenius reciprocity turns the norm of an induced character into $\langle \psi, \operatorname{Res}\operatorname{Ind}\psi \rangle_H$. So we need the restriction of an induced character to a subgroup. This section computes $\operatorname{Res}_K \operatorname{Ind}_H \psi$ for any two subgroups $H$ and $K$, with one term for each double coset $KsH$.

## Conjugate representations

An element $s \in G$ moves $H$ to the subgroup $sHs^{-1}$, and it moves the representations of $H$ with it.

::: definition def:mck-conjugate (Conjugate representation)
Let $\sigma: H \to \mathrm{GL}(W)$ be a representation, and let $s \in G$. The **conjugate representation** ${}^s\sigma$ is the representation of $sHs^{-1}$ on the same space $W$ given by
$$ {}^s\sigma(x) = \sigma(s^{-1}xs) \qquad (x \in sHs^{-1}). $$
We write ${}^sW$ for $W$ with this action. For a class function $\psi$ on $H$, the conjugate ${}^s\psi$ is the class function $x \mapsto \psi(s^{-1}xs)$ on $sHs^{-1}$.
:::

::: lean def:mck-conjugate
:::

The map $x \mapsto s^{-1}xs$ is an isomorphism from $sHs^{-1}$ onto $H$, and ${}^s\sigma$ is $\sigma$ composed with it. So ${}^sW$ is irreducible exactly when $W$ is, and ${}^s\psi$ is the character of ${}^sW$. The rule ${}^{st}\psi = {}^s({}^t\psi)$ holds, since $(st)^{-1}x(st) = t^{-1}(s^{-1}xs)t$. For $h \in H$, ${}^h\psi = \psi$, since $\psi$ is a class function. When $H$ is normal, $sHs^{-1} = H$, so ${}^s\psi$ is again a class function on $H$, and $G$ acts on the characters of $H$.

## The formula

Let $S$ be a set of representatives of the double cosets $K \backslash G / H$. For $s \in S$ put
$$ K_s = K \cap sHs^{-1}, $$
a subgroup of $K$. The conjugate ${}^s\psi$ is defined on $sHs^{-1}$, so it restricts to $K_s$. @fig:mck-formula shows the groups involved.

::: figure fig:mck-formula {fig=a8-mck-formula width=0.85}
The subgroups in the Mackey formula. The group $K_s = K \cap sHs^{-1}$ lies in $K$ and in the conjugate $sHs^{-1}$ of $H$. The path of the formula goes from $H$ to $sHs^{-1}$ by conjugation with $s$, then down to $K_s$ by restriction, and up to $K$ by induction.
:::

::: theorem thm:mck-formula (The Mackey formula) {lean="none: the proof needs the decomposition of a restricted induced representation over the double cosets, which Mathlib does not have, and is left to a later pass"}
Let $W$ be a representation of $H$ with the character $\psi$. Then
$$ \operatorname{Res}^G_K\operatorname{Ind}_H^G W \cong \bigoplus_{s \in S}\operatorname{Ind}_{K_s}^K\operatorname{Res}^{sHs^{-1}}_{K_s}{}^sW. $$
For each class function $\psi$ on $H$,
$$ \operatorname{Res}^G_K\operatorname{Ind}_H^G\psi = \sum_{s \in S}\operatorname{Ind}_{K_s}^K\operatorname{Res}_{K_s}{}^s\psi. $$
:::

The right side does not depend on the choice of $S$, since the left side does not. We call this the **Mackey formula**. We prove it twice: once for class functions, with the formula of Frobenius, and once for modules.

::: proof
First we write the induced class function as a sum over cosets. In @def:indr-induced-character, the terms for $x$ and $xh$ with $h \in H$ agree, since $\psi$ is a class function on $H$. So
$$ \operatorname{Ind}_H^G\psi(g) = \sum_{xH \in G/H,\ gxH = xH}\psi(x^{-1}gx), \qquad (\ast) $$
since $gxH = xH$ exactly when $x^{-1}gx \in H$.

Let $k \in K$. The cosets $xH$ in $G/H$ fall into the double cosets $KsH$, so the sum $(\ast)$ splits into one part for each $s \in S$. The cosets inside $KsH$ are the cosets $k'sH$ with $k' \in K$. Two of them agree, $k'sH = k''sH$, exactly when $k''^{-1}k' \in sHs^{-1}$, that is, when $k''^{-1}k' \in K_s$. So $k'K_s \mapsto k'sH$ is a bijection from $K/K_s$ onto the cosets in $KsH$.

For $x = k's$, the condition $gxH = xH$ with $g = k$ says $s^{-1}k'^{-1}kk's \in H$. Since $k'^{-1}kk' \in K$, this means $k'^{-1}kk' \in K_s$. The term is then $\psi(s^{-1}(k'^{-1}kk')s) = {}^s\psi(k'^{-1}kk')$. So the part of $(\ast)$ for $s$ is
$$ \sum_{k'K_s \in K/K_s,\ k'^{-1}kk' \in K_s}{}^s\psi(k'^{-1}kk'), $$
and by $(\ast)$ for $K_s \le K$, this is $\operatorname{Ind}_{K_s}^K\operatorname{Res}_{K_s}{}^s\psi(k)$. Summing over $s \in S$ gives the formula for class functions.
:::

::: proof
Now the modules. By A6, @def:hadj-induced-module, $V = \operatorname{Ind}_H^G W = \bigoplus_{xH \in G/H} x \otimes W$, and $g(x \otimes w) = gx \otimes w$. For $s \in S$, let $V_s$ be the sum of the spaces $x \otimes W$ with $xH \subseteq KsH$. Then $V = \bigoplus_{s \in S}V_s$. An element $k \in K$ maps $x \otimes W$ onto $kx \otimes W$, and $kxH \subseteq KsH$. So each $V_s$ is a $K$-submodule, and $\operatorname{Res}_K V = \bigoplus_s V_s$.

Fix $s$, and let $W_s = s \otimes W \subseteq V_s$. For $k \in K_s$ write $k = shs^{-1}$ with $h \in H$. Then
$$ k(s \otimes w) = sh \otimes w = s \otimes hw = s \otimes \sigma(s^{-1}ks)w. $$
So $W_s$ is a $K_s$-submodule, and $w \mapsto s \otimes w$ is an isomorphism from $\operatorname{Res}_{K_s}{}^sW$ onto $W_s$. The map
$$ \Phi: \mathbb{C}[K] \otimes_{\mathbb{C}[K_s]} W_s \to V_s, \qquad k \otimes u \mapsto ku, $$
is well defined and $K$-linear, since $kk_0 \otimes u$ and $k \otimes k_0u$ have the same image for $k_0 \in K_s$. Its image contains $k's \otimes W$ for each $k' \in K$, so $\Phi$ is onto. Both sides have the dimension $[K : K_s]\dim W$, by the count of cosets above. So $\Phi$ is an isomorphism, and $V_s \cong \operatorname{Ind}_{K_s}^K\operatorname{Res}_{K_s}{}^sW$.
:::

The first proof needs no modules. The second proof shows more: it finds the summands inside $\operatorname{Ind}W$, one block $V_s$ for each double coset.

## Intertwining numbers

Reciprocity turns the formula into a formula for inner products.

::: corollary cor:mck-intertwining (Intertwining numbers) {lean="none: the proof needs the decomposition of a restricted induced representation over the double cosets, which Mathlib does not have, and is left to a later pass"}
Let $\psi$ be a class function on $H$ and $\varphi$ a class function on $K$. Then
$$ \langle \operatorname{Ind}_H^G\psi, \operatorname{Ind}_K^G\varphi \rangle_G = \sum_{s \in S}\langle \operatorname{Res}_{K_s}{}^s\psi, \operatorname{Res}_{K_s}\varphi \rangle_{K_s}. $$
:::

::: proof
By @thm:indr-frobenius-reciprocity for $K$, the left side is $\langle \operatorname{Res}_K\operatorname{Ind}_H\psi, \varphi \rangle_K$. Expand it with @thm:mck-formula, and apply reciprocity for $K_s \le K$ to each term.
:::

For $\psi = 1$ and $\varphi = 1$, each term is $1$. So $\langle \operatorname{Ind}_H^G 1, \operatorname{Ind}_K^G 1 \rangle = |K \backslash G/H|$, the number of double cosets. For $H = K$ this is the rank of $G$ on $G/H$ from Chapter 5.

## The Young subgroup again

Take $G = S_4$ and $H = K = Y = \langle (1\ 2), (3\ 4) \rangle$, with the representatives $1$, $(2\ 3)$ and $(1\ 3)(2\ 4)$ of Section 6.1. The element $(1\ 3)(2\ 4)$ normalizes $Y$, so $K_s = Y$ for $s = 1$ and for $s = (1\ 3)(2\ 4)$. For $s = (2\ 3)$, $K_s = 1$. With $\psi = 1$, the formula gives
$$ \operatorname{Res}_Y\operatorname{Ind}_Y^{S_4}1 = 1 + \operatorname{Ind}_1^Y 1 + 1 = 1 + \chi_{\mathrm{reg}} + 1, $$
of degree $1 + 4 + 1 = 6$. Its values at $1$, $(1\ 2)$, $(3\ 4)$ and $(1\ 2)(3\ 4)$ are $6, 2, 2, 2$.

The left cosets of $Y$ are the $6$ pairs $\{i, j\}$, so $\pi = \operatorname{Ind}_Y^{S_4}1$ is the permutation character on the pairs. On the classes of $1$, $(1\ 2)$, $(1\ 2)(3\ 4)$, $(1\ 2\ 3)$ and $(1\ 2\ 3\ 4)$, it is $\pi = 6, 2, 2, 0, 0$. Its restriction to $Y$ agrees with the formula. By @cor:mck-intertwining, $\langle \pi, \pi \rangle = 3$, and indeed $\pi = 1 + \chi_2 + \chi_3$ in the notation of Chapter 5. The test of the package `examples/A8/mackey` checks the formula on $S_4$ for both Young subgroups $S_2 \times S_2$ and $S_3 \times S_1$, with the trivial and the sign characters.

::: check chk:mck-formula
1. Let $H = 1$. What does the Mackey formula say about $\operatorname{Res}_K\chi_{\mathrm{reg}}$?
2. Let $K = H$ be normal in $G$. Show that $\operatorname{Res}_H\operatorname{Ind}_H\psi = \sum_{s \in G/H}{}^s\psi$.
3. Use @cor:mck-intertwining to compute $\langle \operatorname{Ind}_Y^{S_4}1, \operatorname{Ind}_{S_3}^{S_4}1 \rangle$, where $S_3$ fixes the point $4$.
:::
