---
title: Frobenius reciprocity
---

The induced character $\operatorname{Ind}_{C_2}^{S_3}\varepsilon = \operatorname{sgn} + \chi$ of Section 5.2 is reducible, and $\operatorname{Ind}_{C_3}^{S_3}\lambda = \chi$ is irreducible. One identity predicts both: the inner products of an induced character with the characters of $G$ are inner products on $H$.

## The reciprocity formula

::: theorem thm:indr-frobenius-reciprocity (Frobenius reciprocity)
Let $\psi$ be a class function on $H$ and $\varphi$ a class function on $G$. Then
$$ \langle \operatorname{Ind}_H^G\psi, \varphi \rangle_G = \langle \psi, \operatorname{Res}^G_H\varphi \rangle_H. $$
:::

::: lean thm:indr-frobenius-reciprocity
:::

We call this identity **Frobenius reciprocity**. It says that $\operatorname{Ind}$ and $\operatorname{Res}$ are adjoint for the inner products of class functions.

::: proof
By the definition of $\operatorname{Ind}$,
$$ \langle \operatorname{Ind}\psi, \varphi \rangle_G = \frac{1}{|G|\,|H|}\sum_{x \in G}\sum_{g \in G}\psi^{\circ}(x^{-1}gx)\overline{\varphi(g)}. $$
Put $y = x^{-1}gx$. Since $\varphi$ is a class function, $\varphi(g) = \varphi(y)$. For each fixed $x$, the map $g \mapsto y$ is a bijection of $G$. So the inner sum is $\sum_{y \in G}\psi^{\circ}(y)\overline{\varphi(y)}$ for each of the $|G|$ values of $x$, and
$$ \langle \operatorname{Ind}\psi, \varphi \rangle_G = \frac{1}{|H|}\sum_{y \in G}\psi^{\circ}(y)\overline{\varphi(y)} = \frac{1}{|H|}\sum_{h \in H}\psi(h)\overline{\varphi(h)} = \langle \psi, \operatorname{Res}\varphi \rangle_H. $$
The middle step uses that $\psi^{\circ}$ is $0$ outside $H$.
:::

A second proof comes from modules. Let $\psi$ be the character of a representation $W$ of $H$, and $\chi$ the character of a representation $V$ of $G$. By @prop:chor-hom-dim and A6, @prop:hadj-frobenius-reciprocity,
$$ \langle \operatorname{Ind}\psi, \chi \rangle_G = \dim \operatorname{Hom}_G(\operatorname{Ind}W, V) = \dim \operatorname{Hom}_H(W, \operatorname{Res}V) = \langle \psi, \operatorname{Res}\chi \rangle_H. $$
Both sides of the theorem are linear in $\psi$ and conjugate linear in $\varphi$. The characters span the class functions of $H$ and of $G$ (@thm:chor-basis), so the case of characters gives the theorem. The first proof uses only the formula, and the second one shows where the formula comes from: an isomorphism of spaces of maps.

## Reading the formula as a table

Let $\chi \in \operatorname{Irr}(G)$ and $\psi \in \operatorname{Irr}(H)$, and put $m(\chi, \psi) = \langle \operatorname{Ind}\psi, \chi \rangle_G$. By @cor:chor-multiplicity, $m(\chi, \psi)$ is the multiplicity of $\chi$ in $\operatorname{Ind}\psi$. By the theorem, it is also the multiplicity of $\psi$ in $\operatorname{Res}\chi$. So one table of integers gives both decompositions:
$$ \operatorname{Res}\chi = \sum_{\psi \in \operatorname{Irr}(H)} m(\chi, \psi)\,\psi, \qquad \operatorname{Ind}\psi = \sum_{\chi \in \operatorname{Irr}(G)} m(\chi, \psi)\,\chi. $$

For $C_3$ in $S_3$, the restrictions are $\operatorname{Res}1 = 1$, $\operatorname{Res}\operatorname{sgn} = 1$ and $\operatorname{Res}\chi = \lambda + \bar\lambda$ (Section 5.1). @fig:indr-reciprocity draws the numbers $m(\chi, \psi)$ as edges between $\operatorname{Irr}(S_3)$ and $\operatorname{Irr}(C_3)$. Read from the top, the edges give the restrictions. Read from the bottom, they give the induced characters with no further computation:
$$ \operatorname{Ind}1 = 1 + \operatorname{sgn}, \qquad \operatorname{Ind}\lambda = \chi, \qquad \operatorname{Ind}\bar\lambda = \chi. $$
The degrees agree: $\operatorname{Ind}\psi(1) = 2\psi(1)$ is $2$ in each case.

::: figure fig:indr-reciprocity {fig=a8-indr-reciprocity width=0.9}
The irreducible characters of $S_3$ (top) and of $C_3$ (bottom). An edge joins $\chi$ and $\psi$ when $m(\chi, \psi) = \langle \operatorname{Res}\chi, \psi \rangle = \langle \chi, \operatorname{Ind}\psi \rangle$ is not $0$, and here each such number is $1$. The edges below a character of $S_3$ give its restriction. The edges above a character of $C_3$ give its induced character.
:::

::: corollary cor:indr-constituent (Constituents of induced characters) {lean="none: Mathlib has induced representations but not the formula for their characters, and the proof is left to a later pass"}
Let $\chi \in \operatorname{Irr}(G)$.

1. There is a $\psi \in \operatorname{Irr}(H)$ with $m(\chi, \psi) \ne 0$. Each such $\psi$ is a constituent of $\operatorname{Res}\chi$, and $\chi$ is then a constituent of $\operatorname{Ind}\psi$.
2. If $\chi$ is a constituent of $\operatorname{Ind}\psi$, then $\chi(1) \le [G : H]\psi(1)$.
3. For each $\psi \in \operatorname{Irr}(H)$, $\sum_{\chi} m(\chi, \psi)\chi(1) = [G : H]\psi(1)$.
:::

::: proof
The character $\operatorname{Res}\chi$ has the degree $\chi(1) \ge 1$, so it has an irreducible constituent $\psi$, and $m(\chi, \psi) \ne 0$. By the theorem, $\chi$ is then a constituent of $\operatorname{Ind}\psi$. This is part 1. For part 2, $\chi(1) \le \operatorname{Ind}\psi(1) = [G : H]\psi(1)$. Part 3 is the degree of $\operatorname{Ind}\psi = \sum_\chi m(\chi, \psi)\chi$.
:::

So each irreducible character of $G$ appears in a character induced from an irreducible character of $H$. Section 5.5 uses this to build tables.

## Inducing a product

::: proposition prop:indr-push-pull (Inducing a product)
Let $\psi$ be a class function on $H$ and $\varphi$ a class function on $G$. Then
$$ \operatorname{Ind}_H^G(\psi \cdot \operatorname{Res}^G_H\varphi) = (\operatorname{Ind}_H^G\psi) \cdot \varphi. $$
In particular, $\operatorname{Ind}\operatorname{Res}\varphi = \varphi \cdot \operatorname{Ind}_H^G 1$.
:::

::: proof
For $x, g \in G$, if $x^{-1}gx \in H$, then $\varphi(x^{-1}gx) = \varphi(g)$. So $(\psi \cdot \operatorname{Res}\varphi)^{\circ}(x^{-1}gx) = \psi^{\circ}(x^{-1}gx)\varphi(g)$ for all $x$, and this holds also when $x^{-1}gx \notin H$, since then both sides are $0$. Sum over $x$ and divide by $|H|$. The second claim is the case $\psi = 1$.
:::

::: lean prop:indr-push-pull
:::

The module form is $\operatorname{Ind}(W \otimes \operatorname{Res}V) \cong \operatorname{Ind}W \otimes V$ (@exr:indr-push-pull-modules). For example, let $H = C_2 = \{1, (1\ 2)\}$ in $S_3$, so that $\operatorname{Ind}1 = 3, 1, 0$. Then
$$ \operatorname{Ind}\operatorname{Res}\chi = \chi \cdot \operatorname{Ind}1 = (2, 0, -1) \cdot (3, 1, 0) = 6, 0, 0, $$
the regular character $1 + \operatorname{sgn} + 2\chi$. We can check this with the table of $S_3$ and $C_2$. From $\operatorname{Res}\chi = 1 + \varepsilon$, reciprocity gives $\operatorname{Ind}1 = 1 + \chi$ and $\operatorname{Ind}\varepsilon = \operatorname{sgn} + \chi$, and the sum is $1 + \operatorname{sgn} + 2\chi$.

Reciprocity also gives the norm of an induced character, $\langle \operatorname{Ind}\psi, \operatorname{Ind}\psi \rangle_G = \langle \psi, \operatorname{Res}\operatorname{Ind}\psi \rangle_H$. To use it we need $\operatorname{Res}\operatorname{Ind}\psi$. Chapter 6 computes it with the double cosets $HxH$. In the next section, $\psi = 1$, and the double cosets become orbits of $H$.

::: check chk:indr-reciprocity
1. Use @fig:indr-reciprocity to find $\operatorname{Ind}_{C_3}^{S_3}\bar\lambda$, where $\bar\lambda(r) = \omega^2$. Check the result with the class formula.
2. Show that if $\operatorname{Ind}\psi$ is irreducible, then $\psi$ is irreducible.
3. Let $G$ be abelian, and let $\lambda$ be a linear character of $H$. Show that exactly $[G : H]$ linear characters of $G$ restrict to $\lambda$.
:::
