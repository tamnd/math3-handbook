---
title: The little group method
---

Many groups of this book are semidirect products $G = A \rtimes H$ with $A$ abelian: the dihedral groups, $A_4$, $S_4$, $F_{20}$ and the affine groups. For them the Clifford correspondence becomes a complete recipe. The characters of $A$ are linear, and $H$ permutes them. Each orbit, together with the irreducible characters of its stabilizer, gives irreducible characters of $G$.

## The method

Let $A$ be an abelian normal subgroup of $G$, and $H$ a subgroup with $A \cap H = 1$ and $AH = G$. By A3, @thm:sdp-internal-semidirect, $G \cong A \rtimes H$, and each $g \in G$ is $ah$ for exactly one pair $a \in A$, $h \in H$. Let $\hat A = \operatorname{Irr}(A)$, a set of $|A|$ linear characters (@thm:rgal-abelian-degree-one, @thm:chor-basis). The group $H$ acts on $\hat A$ by ${}^h\lambda(a) = \lambda(h^{-1}ah)$, and each element of $A$ fixes each $\lambda$, since $A$ is abelian. So $I_G(\lambda) = AH_\lambda$, where $H_\lambda$ is the stabilizer of $\lambda$ in $H$.

::: theorem thm:mck-little-group (The little group method) {lean="none: Mathlib has no Clifford theory, and the proof is left to a later pass"}
Let $G = A \rtimes H$ with $A$ abelian. Let $\lambda_1, \dots, \lambda_r$ be representatives of the orbits of $H$ on $\hat A$. Let $H_i$ be the stabilizer of $\lambda_i$ in $H$, and let $G_i = AH_i$.

1. The function $\tilde\lambda_i(ah) = \lambda_i(a)$, for $a \in A$ and $h \in H_i$, is a linear character of $G_i$.
2. For $\rho \in \operatorname{Irr}(H_i)$, let $\tilde\rho(ah) = \rho(h)$ on $G_i$. Then $\theta_{i, \rho} = \operatorname{Ind}_{G_i}^G(\tilde\lambda_i\tilde\rho)$ is irreducible, of degree $[H : H_i]\rho(1)$.
3. Each irreducible character of $G$ is $\theta_{i, \rho}$ for exactly one pair $(i, \rho)$.
:::

The subgroups $H_i$ are the little groups, and the theorem is the **little group method**. It goes back to Wigner and to Mackey [@serre1977, Section 8.2].

::: proof
For part 1, let $a, a' \in A$ and $h, h' \in H_i$. Then $(ah)(a'h') = a(ha'h^{-1}) \cdot hh'$, and $\lambda_i(ha'h^{-1}) = {}^{h^{-1}}\lambda_i(a') = \lambda_i(a')$, since $h^{-1} \in H_i$. So $\tilde\lambda_i$ is multiplicative. The function $\tilde\rho$ is the lift of $\rho$ along $G_i \to G_i/A \cong H_i$, so it is irreducible by @prop:ctab-lift.

By Section 6.4, $I_G(\lambda_i) = G_i$. By @prop:mck-clifford-correspondence, it is enough to show that $\rho \mapsto \tilde\lambda_i\tilde\rho$ is a bijection from $\operatorname{Irr}(H_i)$ onto $\operatorname{Irr}(G_i \mid \lambda_i)$. Since $|\tilde\lambda_i(g)| = 1$, the norm of $\tilde\lambda_i\tilde\rho$ is the norm $1$ of $\tilde\rho$. So $\tilde\lambda_i\tilde\rho$ is irreducible, and its restriction to $A$ is $\rho(1)\lambda_i$. The map is one to one, since $\tilde\lambda_i$ has no zeros. Let $\eta \in \operatorname{Irr}(G_i \mid \lambda_i)$. The character $\lambda_i$ is invariant in $G_i$, so $\operatorname{Res}_A\eta = e\lambda_i$ by @thm:mck-clifford. Then $\eta' = \eta\overline{\tilde\lambda_i}$ is irreducible, and $\eta'(a) = e = \eta'(1)$ for $a \in A$. So $A \subseteq \ker\eta'$ (@def:ctab-kernel), and $\eta' = \tilde\rho$ for some $\rho \in \operatorname{Irr}(H_i)$ by @prop:ctab-lift. Hence $\eta = \tilde\lambda_i\tilde\rho$.

For part 3, let $\chi \in \operatorname{Irr}(G)$. Some $\lambda \in \hat A$ is a constituent of $\operatorname{Res}_A\chi$. By @thm:mck-clifford the constituents form one orbit, so $\chi$ lies over exactly one $\lambda_i$. Then $\chi = \theta_{i, \rho}$ for exactly one $\rho$, by the bijection above.
:::

The degrees check the count. The orbit of $\lambda_i$ has $[H : H_i]$ elements, so
$$ \sum_{i, \rho}\theta_{i, \rho}(1)^2 = \sum_i [H : H_i]^2\sum_{\rho}\rho(1)^2 = \sum_i [H : H_i]^2|H_i| = |H|\sum_i [H : H_i] = |H|\,|A|, $$
which is $|G|$, as @cor:chor-sum-squares requires.

## Four examples

Dihedral groups. Here $D_n = C_n \rtimes \langle s \rangle$, and $s$ sends $\lambda_k$ to $\lambda_{-k}$ (Section 6.3). For $n$ odd, the orbits are $\{\lambda_0\}$ and $(n - 1)/2$ pairs. The fixed $\lambda_0$ has the little group $C_2$, which gives $2$ linear characters, and each pair gives a character of degree $2$. For $n$ even, $\lambda_{n/2}$ is fixed too. This gives $4$ linear characters and $(n - 2)/2$ of degree $2$. For $n = 6$, $4 + 2 \cdot 4 = 12$.

The group $A_4 = V_4 \rtimes \langle (1\ 2\ 3) \rangle$. The orbits on $\hat V_4$ are $\{1\}$ and $\{\mu_1, \mu_2, \mu_3\}$ (Section 6.4). The first has the little group $C_3$, with $3$ linear characters, and these give $1, \lambda, \bar\lambda$. The second has the little group $1$, and gives $\operatorname{Ind}_{V_4}^{A_4}\mu_1 = \psi$ of degree $3$.

The group $S_4 = V_4 \rtimes S_3$, with $S_3$ the stabilizer of the point $4$. The orbit $\{1\}$ has the little group $S_3$, whose characters $1, \operatorname{sgn}$ and the character of degree $2$ lift to $1$, $\operatorname{sgn}$ and $\chi_2$. The orbit $\{\mu_1, \mu_2, \mu_3\}$ has a little group of order $2$, and its two characters give two characters of degree $3 \cdot 1 = 3$, which are $\chi_3$ and $\chi_3'$. The degrees are $1, 1, 2, 3, 3$, the table of Chapter 4.

The group $F_{20} = T \rtimes C_4$, with $C_4 = \{x \mapsto ax\}$. As in Section 6.3, $x \mapsto ax$ sends the character $\theta_c(x \mapsto x + b) = \zeta^{cb}$ to $\theta_{c/a}$. For $a = 2$ this is $c \mapsto 3c$, the cycle $1 \to 3 \to 4 \to 2 \to 1$ (@fig:mck-little-group). The orbit $\{\theta_0\}$ gives the $4$ linear characters of $C_4$, and the orbit of the other four characters has the little group $1$. It gives one character of degree $4$.

::: figure fig:mck-little-group {fig=a8-mck-little-group width=0.8}
The five characters $\theta_c$ of $T \cong C_5$, placed at the values $\theta_c(x \mapsto x + 1) = \zeta^c$ on the unit circle. The element $x \mapsto 2x$ of $F_{20}$ sends $\theta_c$ to $\theta_{3c}$, and the arrows show this $4$-cycle. So $C_4$ has two orbits: $\{\theta_0\}$, with the little group $C_4$, and the other four characters, with the little group $1$.
:::

## The affine group of a finite field

Let $F$ be a finite field with $q$ elements. The affine group $\operatorname{Aff}(F)$ is the group of the maps $x \mapsto ax + b$ of $F$, with $a \ne 0$, of order $q(q - 1)$. The translations form an abelian normal subgroup $A \cong (F, +)$, and the maps $x \mapsto ax$ form a complement $H \cong F^{\times}$.

::: proposition prop:mck-affine-group (The affine group) {lean="none: the statement lists the irreducible characters of the affine group of a finite field, which needs the little group method and is left to a later pass"}
Let $q \ge 3$. The group $\operatorname{Aff}(F)$ has $q - 1$ linear characters, which are $1$ on the translations, and one more irreducible character $\psi_{q-1}$, of degree $q - 1$. Its value is $q - 1$ at $1$, $-1$ at each translation $x \mapsto x + b$ with $b \ne 0$, and $0$ at each map with $a \ne 1$.
:::

::: proof
Let $\tau$ be a linear character of $(F, +)$ other than $1$. It exists since $|\hat A| = q \ge 2$. For $c \in F$ put $\tau_c(b) = \tau(cb)$. If $\tau_c = \tau_{c'}$ with $c \ne c'$, then $\tau((c - c')b) = 1$ for all $b$, and $(c - c')b$ runs through $F$, so $\tau = 1$. This is false. So the $q$ characters $\tau_c$ are distinct, and $\hat A = \{\tau_c : c \in F\}$.

Let $h$ be $x \mapsto ax$, and $t_b$ the map $x \mapsto x + b$. Then $h^{-1}t_bh = t_{a^{-1}b}$, so ${}^h\tau_c = \tau_{c/a}$. The orbits of $H$ are $\{\tau_0\}$, with the little group $H$, and the set of the $q - 1$ characters $\tau_c$ with $c \ne 0$, with the little group $1$. By @thm:mck-little-group, the first orbit gives the $q - 1$ linear characters of the abelian group $H$, lifted to $G$. The second gives $\psi_{q-1} = \operatorname{Ind}_A^G\tau_1$, of degree $q - 1$.

For the values, $A$ is normal, so $\psi_{q-1} = 0$ outside $A$ by @thm:indr-induced-character. The maps $x \mapsto ax$ represent the cosets of $A$, so by the coset form $(\ast)$ of Section 6.2,
$$ \psi_{q-1}(t_b) = \sum_{a \ne 0}\tau(a^{-1}b) = \sum_{c \ne 0}\tau(c) = -1 \qquad (b \ne 0), $$
since $\sum_{c \in F}\tau(c) = |F|\langle \tau, 1 \rangle = 0$.
:::

For $q = 5$ this is the table of $F_{20}$ again. For $q = 7$, $\operatorname{Aff}(\mathbb{Z}/7)$ has order $42$, with $6$ linear characters and one of degree $6$, and $6 \cdot 1 + 36 = 42$. The group acts on the $7$ points of $\mathbb{Z}/7$ (@fig:mck-affine). The stabilizer of $0$ is $H$, and it acts on the other $6$ points as $F^{\times}$ acts on itself, with no fixed points. So the action is doubly transitive, and $\psi_6 = \pi - 1$ by @thm:indr-doubly-transitive.

::: figure fig:mck-affine {fig=a8-mck-affine width=0.95}
The affine group of $\mathbb{Z}/7$ acting on the $7$ points. Left: the translation $x \mapsto x + 1$ moves every point, in one $7$-cycle. Right: the map $x \mapsto 3x$ fixes $0$ and moves the other six points in the cycle $1 \to 3 \to 2 \to 6 \to 4 \to 5 \to 1$, since $3$ generates $(\mathbb{Z}/7)^{\times}$.
:::

::: check chk:mck-little-group
1. Use the little group method to find the degrees of the irreducible characters of $D_4$.
2. Let $G = A \times H$ be a direct product with $A$ abelian. What are the orbits and the little groups?
3. How many irreducible characters does $\operatorname{Aff}(F)$ have? Compare with its number of classes.
:::
