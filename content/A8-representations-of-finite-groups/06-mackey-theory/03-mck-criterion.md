---
title: Mackey's irreducibility criterion
---

An induced character is irreducible when its norm is $1$. With $K = H$, @cor:mck-intertwining writes the norm as a sum of terms over the double cosets $HsH$, and each term is an integer at least $0$. So the norm is $1$ exactly when one term is $1$ and the others vanish.

## The criterion

For $s \in G$ put $H_s = H \cap sHs^{-1}$. Two class functions on a group are disjoint when their inner product is $0$. For characters, this means that they have no irreducible constituent in common.

::: theorem thm:mck-criterion (Mackey's irreducibility criterion) {lean="none: the proof needs the decomposition of a restricted induced representation over the double cosets, which Mathlib does not have, and is left to a later pass"}
Let $\psi$ be a character of $H$. Then $\operatorname{Ind}_H^G\psi$ is irreducible exactly when both of the following hold:

1. $\psi$ is irreducible;
2. for each $s \in G$ with $s \notin H$, the characters $\operatorname{Res}_{H_s}{}^s\psi$ and $\operatorname{Res}_{H_s}\psi$ are disjoint.
:::

We call this **Mackey's irreducibility criterion**.

::: proof
Let $s \notin H$. Then $HsH \ne H$, so we can choose a set $S$ of representatives of $H \backslash G/H$ with $1 \in S$ and $s \in S$. By @cor:mck-intertwining with $K = H$ and $\varphi = \psi$,
$$ \langle \operatorname{Ind}\psi, \operatorname{Ind}\psi \rangle_G = \langle \psi, \psi \rangle_H + \sum_{t \in S,\ t \ne 1}\langle \operatorname{Res}_{H_t}{}^t\psi, \operatorname{Res}_{H_t}\psi \rangle_{H_t}. $$
Each term is an inner product of two characters, so it is an integer at least $0$ by @cor:chor-multiplicity. The first term is at least $1$, since $\psi \ne 0$.

Suppose that $\operatorname{Ind}\psi$ is irreducible. Then the sum is $1$ (@thm:chor-irreducibility), so $\langle \psi, \psi \rangle = 1$ and every other term is $0$, including the term for $t = s$. This gives 1 and 2.

Conversely, suppose that 1 and 2 hold. Fix one set $S$ with $1 \in S$. Each $t \in S$ with $t \ne 1$ lies outside $H$, so its term is $0$ by 2. The first term is $1$ by 1. So the norm is $1$, and $\operatorname{Ind}\psi$ is irreducible.
:::

In practice we check condition 2 for one $s$ in each double coset other than $H$. The proof shows that this is enough.

A first example has $H$ not normal. Let $H = \{1, (1\ 2)\}$ in $S_3$, and let $\varepsilon$ be its sign. For $s = (1\ 3)$, $sHs^{-1} = \{1, (2\ 3)\}$, so $H_s = 1$. On the trivial group, both restrictions are the trivial character, and they are not disjoint. So $\operatorname{Ind}\varepsilon$ is reducible, as Chapter 5 found: $\operatorname{Ind}\varepsilon = \operatorname{sgn} + \chi$. The same happens for every $\psi$ with $H_s = 1$ for some $s \notin H$: the induced character is reducible.

## Normal subgroups

When $H$ is normal, $H_s = H$ for all $s$, and the criterion becomes a test on the conjugates ${}^s\psi$, which are characters of $H$ (Section 6.2).

::: proposition prop:mck-normal-criterion (The criterion for a normal subgroup) {lean="none: the proof needs the decomposition of a restricted induced representation over the double cosets, which Mathlib does not have, and is left to a later pass"}
Let $H$ be a normal subgroup of $G$, and let $\psi$ be a character of $H$. Then $\operatorname{Ind}_H^G\psi$ is irreducible exactly when $\psi$ is irreducible and ${}^s\psi \ne \psi$ for each $s \in G$ with $s \notin H$.
:::

::: proof
Since $H$ is normal, $sHs^{-1} = H$, and $H_s = H$. If $\psi$ is irreducible, so is ${}^s\psi$, and two irreducible characters are disjoint exactly when they differ (@thm:chor-orthogonality). So condition 2 of @thm:mck-criterion says ${}^s\psi \ne \psi$ for $s \notin H$.
:::

The set of $s$ with ${}^s\psi = \psi$ is a subgroup that contains $H$, the inertia group of Section 6.4. The proposition says that, for an irreducible $\psi$, $\operatorname{Ind}\psi$ is irreducible exactly when this subgroup is $H$. This is the claim of @exr:indr-normal-restriction.

## Three examples

Dihedral groups. Let $D_n = \langle r, s \rangle$ act on the $n$-gon, with the linear characters $\lambda_k(r^j) = \zeta^{jk}$ of $C_n = \langle r \rangle$, where $\zeta = e^{2\pi i/n}$. Since $s^{-1}rs = r^{-1}$,
$$ {}^s\lambda_k(r^j) = \lambda_k(r^{-j}) = \lambda_{-k}(r^j), $$
so ${}^s\lambda_k = \lambda_{-k}$. This differs from $\lambda_k$ exactly when $2k \not\equiv 0 \pmod n$. So $\operatorname{Ind}\lambda_k$ is irreducible for these $k$, as Chapter 5 found by computing its norm. For $n = 5$, the reflection pairs $\lambda_1$ with $\lambda_4$ and $\lambda_2$ with $\lambda_3$, and fixes only $\lambda_0$ (@fig:mck-criterion).

::: figure fig:mck-criterion {fig=a8-mck-criterion width=0.8}
The five linear characters $\lambda_k$ of $C_5$, drawn as the values $\lambda_k(r) = \zeta^k$ on the unit circle. A reflection $s$ of $D_5$ sends $\lambda_k$ to $\lambda_{-k}$, the mirror image in the real axis. The pairs $\{\lambda_1, \lambda_4\}$ and $\{\lambda_2, \lambda_3\}$ give the two irreducible characters of degree $2$, and the fixed point $\lambda_0$ gives none.
:::

The quaternion group. Let $Q_8 = \{\pm 1, \pm i, \pm j, \pm k\}$, and let $H = \langle i \rangle$, a normal subgroup of order $4$. Let $\lambda$ be the faithful character of $H$ with $\lambda(i) = i$. Since $j^{-1}ij = -i$,
$$ {}^j\lambda(i) = \lambda(-i) = -i \ne \lambda(i). $$
So $\operatorname{Ind}_H^{Q_8}\lambda$ is irreducible of degree $2$. It is the character of degree $2$ of $Q_8$ in @prop:ctab-d4-q8.

The group of order $20$. In $F_{20}$, the maps $x \mapsto ax + b$ of $\mathbb{Z}/5$, let $T$ be the translations, with $\theta(x \mapsto x + b) = \zeta^b$ and $\zeta = e^{2\pi i/5}$. Let $s$ be $x \mapsto 2x$. Then $s^{-1}(x \mapsto x + 1)s$ is $x \mapsto x + 3$, since $3 \cdot 2 = 6 \equiv 1$. So ${}^s\theta(x \mapsto x + 1) = \zeta^3 \ne \zeta$. A map $x \mapsto ax + b$ with $a \ne 1$ sends $\theta$ to the character with value $\zeta^{a^{-1}}$ at $x \mapsto x + 1$, which differs from $\theta$. So $\operatorname{Ind}_T^{F_{20}}\theta$ is irreducible of degree $4$, the last row of the table in Chapter 5.

::: check chk:mck-criterion
1. Let $H$ be a subgroup of index $2$ in $G$. Show that $\operatorname{Ind}_H^G\psi$ is irreducible exactly when $\psi$ is irreducible and ${}^s\psi \ne \psi$ for one $s \notin H$.
2. In $D_6$, for which $k$ is $\operatorname{Ind}_{C_6}^{D_6}\lambda_k$ irreducible?
3. Let $H \ne G$ and $\psi = 1$. Show that $\operatorname{Ind}_H^G 1$ is never irreducible.
:::
