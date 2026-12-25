---
title: From a subgroup to the group
---

A subgroup $H$ of $G$ and the group $G$ pass representations to each other in two directions. From $G$ to $H$ the step is easy: keep the matrices of the elements of $H$ and forget the others. From $H$ to $G$ the step needs a construction, as in @fig:indr-opening, where one line for each coset gave a space of dimension $3$. This section treats the easy direction. The rest of the chapter treats the other one.

Throughout the chapter, $G$ is a finite group, $H$ is a subgroup, and representations are over $\mathbb{C}$ and of finite dimension.

## Restriction

::: definition def:indr-restriction (Restriction)
Let $\rho: G \to \mathrm{GL}(V)$ be a representation. The **restriction of a representation** $\rho$ to $H$ is the representation $\operatorname{Res}^G_H \rho = \rho|_H$ of $H$ on the same space $V$. If $\rho$ has the character $\chi$, then the restricted representation has the restricted character $\operatorname{Res}^G_H \chi = \chi|_H$. For a class function $\varphi$ on $G$, $\operatorname{Res}^G_H \varphi = \varphi|_H$ in the same way.
:::

::: lean def:indr-restriction
:::

In the language of A6, $\operatorname{Res}^G_H V$ is the $\mathbb{C}[G]$-module $V$ with its scalars restricted to $\mathbb{C}[H]$, the module that A6 writes as $\operatorname{Res} V$. We drop $G$ and $H$ from the notation when they are clear.

Restriction keeps the degree, and it turns direct sums, duals and tensor products into the same operations for $H$. So $\operatorname{Res}$ sends characters to characters, and it is additive and multiplicative on class functions. If $K \le H \le G$, then $\operatorname{Res}^H_K \operatorname{Res}^G_H = \operatorname{Res}^G_K$. A class function of $G$ restricts to a class function of $H$, since elements that are conjugate in $H$ are conjugate in $G$. The converse fails: two elements of $H$ can be conjugate in $G$ and not in $H$. For example, the $3$-cycles $(1\ 2\ 3)$ and $(1\ 3\ 2)$ are conjugate in $S_4$, but not in $A_4$, as Section 5.5 shows.

## Irreducible, then reducible

An irreducible representation can restrict to a reducible one. Let $V$ be the plane of the triangle, with the character $\chi = 2, 0, -1$ of $S_3$ on the classes of $1$, $(1\ 2)$ and $(1\ 2\ 3)$. It is irreducible by @thm:chor-irreducibility, since $\langle \chi, \chi \rangle = \frac{1}{6}(4 + 0 + 2) = 1$.

Restrict $V$ to $C_3 = \langle r \rangle$ with $r = (1\ 2\ 3)$. The rotation $r$ has the eigenvalues $\omega$ and $\omega^2$, with $\omega = e^{2\pi i/3}$. Let $\lambda$ be the linear character of $C_3$ with $\lambda(r) = \omega$. Then $\operatorname{Res}\chi$ has the values $2, -1, -1$ at $1, r, r^2$, and these are the values of $\lambda + \bar\lambda$, since $\omega + \omega^2 = -1$. So $\operatorname{Res}^{S_3}_{C_3} V$ is the sum of two lines, the eigenlines of $r$.

Restrict $V$ to $C_2 = \langle (1\ 2) \rangle$ instead. The reflection $(1\ 2)$ has the eigenvalues $1$ and $-1$. So $\operatorname{Res}\chi = 1 + \varepsilon$, where $\varepsilon$ is the nontrivial character of $C_2$.

In both cases the degree $2$ of $\chi$ is split among characters of degree $1$. The irreducible characters of an abelian group all have degree $1$ (@thm:rgal-abelian-degree-one), so the restriction of any representation to an abelian subgroup is a sum of lines. Section 5.5 turns this around: the restrictions to a subgroup bound the degrees of the irreducible characters of $G$.

## Inner products on two groups

Two groups now carry inner products of class functions. We write the group as a subscript: $\langle \varphi, \psi \rangle_G$ for class functions on $G$, and $\langle \varphi, \psi \rangle_H$ for class functions on $H$, both as in @def:chor-inner-product. The multiplicity of an irreducible character $\psi$ of $H$ in $\operatorname{Res}\chi$ is $\langle \operatorname{Res}\chi, \psi \rangle_H$ by @cor:chor-multiplicity. In the example, $\langle \operatorname{Res}\chi, \lambda \rangle_{C_3} = \frac{1}{3}(2 \cdot 1 + (-1)\bar\omega + (-1)\omega) = \frac{1}{3}(2 + 1) = 1$.

The same formula gives the norm of a restriction. For an irreducible $\chi$,
$$ \langle \operatorname{Res}\chi, \operatorname{Res}\chi \rangle_H = \frac{1}{|H|}\sum_{h \in H}|\chi(h)|^2 \le \frac{1}{|H|}\sum_{g \in G}|\chi(g)|^2 = [G : H]. $$
So the restriction of an irreducible character to a subgroup of index $2$ has the norm $1$ or $2$. It is irreducible, or it is the sum of two distinct irreducible characters. For the plane of $S_3$ and $C_3$, the norm is $2$.

::: check chk:indr-opening
1. Restrict the character $\chi_3 = 3, 1, -1, 0, -1$ of $S_4$ to $S_3$, the stabilizer of the point $4$. What is the result?
2. Show that a linear character restricts to a linear character.
3. Let $\chi$ be irreducible and let $[G : H] = 2$. Show that $\operatorname{Res}\chi$ is irreducible when $\chi$ is not $0$ at some element outside $H$.
:::
