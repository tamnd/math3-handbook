---
title: Clifford theory
---

Section 6.3 induced from a normal subgroup. This section goes the other way: it restricts an irreducible representation of $G$ to a normal subgroup $N$. The answer has a rigid shape, and it reduces the irreducible characters of $G$ to those of a subgroup between $N$ and $G$.

Throughout the section, $N$ is a normal subgroup of $G$. By Section 6.2, $G$ acts on the characters of $N$ by $({}^g\theta)(n) = \theta(g^{-1}ng)$, and it permutes $\operatorname{Irr}(N)$.

## The inertia group

::: definition def:mck-inertia (Inertia group)
Let $\theta \in \operatorname{Irr}(N)$. The **inertia group of a character** $\theta$ is its stabilizer
$$ I_G(\theta) = \{g \in G : {}^g\theta = \theta\}. $$
:::

::: lean def:mck-inertia
:::

The inertia group is a subgroup, and it contains $N$, since ${}^n\theta = \theta$ for $n \in N$. By the orbit-stabilizer theorem, $\theta$ has exactly $[G : I_G(\theta)]$ distinct conjugates.

For $\chi \in \operatorname{Irr}(G)$ and $\theta \in \operatorname{Irr}(N)$, we say that $\chi$ lies over $\theta$ when $\langle \operatorname{Res}_N\chi, \theta \rangle \ne 0$, and we write $\operatorname{Irr}(G \mid \theta)$ for the set of these $\chi$.

## Clifford's theorem

::: theorem thm:mck-clifford (Clifford's theorem) {lean="none: Mathlib has no Clifford theory, and the proof is left to a later pass"}
Let $\chi \in \operatorname{Irr}(G)$, and let $\theta$ be an irreducible constituent of $\operatorname{Res}_N\chi$. Let $\theta_1 = \theta, \theta_2, \dots, \theta_t$ be the distinct conjugates of $\theta$ under $G$. Then
$$ \operatorname{Res}_N\chi = e\,(\theta_1 + \theta_2 + \dots + \theta_t), $$
where $e = \langle \operatorname{Res}_N\chi, \theta \rangle$ and $t = [G : I_G(\theta)]$. In particular, $\chi(1) = et\,\theta(1)$.
:::

We call this **Clifford's theorem**. The constituents of the restriction form one orbit of $G$, and they all have the same multiplicity.

::: proof
For $g \in G$, the function $\operatorname{Res}_N\chi$ satisfies $\chi(g^{-1}ng) = \chi(n)$, so ${}^g(\operatorname{Res}_N\chi) = \operatorname{Res}_N\chi$. The substitution $n \mapsto g^{-1}ng$ is a bijection of $N$, so
$$ \langle \operatorname{Res}_N\chi, {}^g\theta \rangle = \frac{1}{|N|}\sum_{n \in N}\chi(n)\overline{\theta(g^{-1}ng)} = \frac{1}{|N|}\sum_{m \in N}\chi(m)\overline{\theta(m)} = e. $$
So each conjugate $\theta_i$ occurs with the multiplicity $e$.

It remains to show that every irreducible constituent $\varphi$ of $\operatorname{Res}_N\chi$ is a conjugate of $\theta$. By @thm:indr-frobenius-reciprocity, $\chi$ is a constituent of $\operatorname{Ind}_N^G\theta$, so $\varphi$ is a constituent of $\operatorname{Res}_N\operatorname{Ind}_N^G\theta$. Apply @thm:mck-formula with $H = K = N$. Since $N$ is normal, $NsN = sN$, so the double cosets are the cosets of $N$, and $N \cap sNs^{-1} = N$. So
$$ \operatorname{Res}_N\operatorname{Ind}_N^G\theta = \sum_{sN \in G/N}{}^s\theta, $$
and $\varphi = {}^s\theta$ for some $s$. Finally, $t = [G : I_G(\theta)]$ by the orbit-stabilizer theorem, and the degrees give $\chi(1) = et\,\theta(1)$.
:::

Here is a first example. In $A_4$, let $N = V_4$, with the four linear characters $1, \mu_1, \mu_2, \mu_3$. Conjugation by $(1\ 2\ 3)$ permutes the three double transpositions cyclically, so it permutes $\mu_1, \mu_2, \mu_3$ cyclically. So $I_{A_4}(\mu_1) = V_4$ and $t = 3$. The character $\psi$ of degree $3$ restricts to $V_4$ as $3, -1, -1, -1$, which is $\mu_1 + \mu_2 + \mu_3$, with $e = 1$.

In $S_4$ with the same $N = V_4$, the group $S_4/V_4 \cong S_3$ permutes $\mu_1, \mu_2, \mu_3$ in all ways (@fig:mck-clifford). The inertia group of $\mu_1$ has order $8$, so $t = 3$. Both characters $\chi_3$ and $\chi_3'$ restrict to $\mu_1 + \mu_2 + \mu_3$. The character $\chi_2 = 2, 0, 2, -1, 0$ is $2$ on $V_4$, so $\operatorname{Res}\chi_2 = 2 \cdot 1$, with $t = 1$ and $e = 2$. The multiplicity $e$ can be larger than $1$.

::: figure fig:mck-clifford {fig=a8-mck-clifford width=0.85}
The four linear characters of $V_4$, with their values at the three double transpositions. The group $S_3 \cong S_4/V_4$ fixes the trivial character and permutes the other three in all ways, so there are two orbits. The inertia group of $\mu_1$ is $V_4 \rtimes \langle (1\ 2) \rangle$, a dihedral group of order $8$.
:::

## The Clifford correspondence

Let $\theta \in \operatorname{Irr}(N)$ and $I = I_G(\theta)$. The characters of $G$ over $\theta$ come from those of the smaller group $I$.

::: proposition prop:mck-clifford-correspondence (The Clifford correspondence) {lean="none: Mathlib has no Clifford theory, and the proof is left to a later pass"}
The map $\eta \mapsto \operatorname{Ind}_I^G\eta$ is a bijection from $\operatorname{Irr}(I \mid \theta)$ onto $\operatorname{Irr}(G \mid \theta)$.
:::

::: proof
Let $t = [G : I]$, and let $\theta_1, \dots, \theta_t$ be the conjugates of $\theta$. Let $\eta \in \operatorname{Irr}(I \mid \theta)$. Since $\theta$ is invariant in $I$, @thm:mck-clifford for $N \le I$ gives $\operatorname{Res}_N\eta = f\theta$ with $f \ge 1$. Apply @thm:mck-formula to $\operatorname{Res}_N\operatorname{Ind}_I^G\eta$. Since $N \subseteq I$ and $N$ is normal, $NsI = sI$ and $N \cap sIs^{-1} = N$. So
$$ \operatorname{Res}_N\operatorname{Ind}_I^G\eta = \sum_{sI \in G/I}{}^s(f\theta) = f(\theta_1 + \dots + \theta_t), $$
since the cosets $sI$ give each conjugate of $\theta$ once.

Let $\chi$ be an irreducible constituent of $\operatorname{Ind}\eta$. By reciprocity, $\eta$ is a constituent of $\operatorname{Res}_I\chi$, so $\operatorname{Res}_N\chi$ contains $f\theta$. By @thm:mck-clifford, $\operatorname{Res}_N\chi = e(\theta_1 + \dots + \theta_t)$ with $e \ge f$. But $\chi$ is a part of $\operatorname{Ind}\eta$, so $e \le f$. Hence $\operatorname{Res}_N\chi = \operatorname{Res}_N\operatorname{Ind}\eta$, and $\chi(1) = \operatorname{Ind}\eta(1)$. So $\operatorname{Ind}\eta = \chi$ is irreducible, and it lies over $\theta$.

For injectivity, write $\operatorname{Res}_I\chi = \eta + \beta$ with $\beta$ a character or $0$. Then $\operatorname{Res}_N\beta = e(\theta_2 + \dots + \theta_t)$ does not contain $\theta$. So $\eta$ is the only constituent of $\operatorname{Res}_I\chi$ over $\theta$. If $\operatorname{Ind}\eta' = \chi$ for some $\eta' \in \operatorname{Irr}(I \mid \theta)$, then $\eta'$ is such a constituent by reciprocity, and $\eta' = \eta$.

For surjectivity, let $\chi \in \operatorname{Irr}(G \mid \theta)$. Some irreducible constituent $\eta$ of $\operatorname{Res}_I\chi$ has $\theta$ in its restriction to $N$, so $\eta \in \operatorname{Irr}(I \mid \theta)$. By reciprocity $\chi$ is a constituent of $\operatorname{Ind}\eta$, which is irreducible. So $\chi = \operatorname{Ind}\eta$.
:::

So the problem for $G$ over $\theta$ becomes the problem for $I$ over $\theta$, where $\theta$ is invariant. When $I = N$, the set $\operatorname{Irr}(N \mid \theta)$ is $\{\theta\}$, and $\operatorname{Ind}\theta$ is irreducible. This is @prop:mck-normal-criterion again.

## Subgroups of index two

::: corollary cor:mck-index-two (Restriction to a subgroup of index 2) {lean="none: Mathlib has no Clifford theory, and the proof is left to a later pass"}
Let $N$ have index $2$ in $G$, let $\varepsilon$ be the linear character of $G$ with kernel $N$, and let $\chi \in \operatorname{Irr}(G)$. Then either $\operatorname{Res}_N\chi$ is irreducible, or it is the sum of two distinct conjugate irreducible characters of degree $\chi(1)/2$. The second case holds exactly when $\chi = 0$ outside $N$, that is, when $\chi\varepsilon = \chi$.
:::

::: proof
Split the sum in $\langle \chi, \chi \rangle_G = 1$ into $N$ and its complement:
$$ \langle \operatorname{Res}\chi, \operatorname{Res}\chi \rangle_N = \frac{2}{|G|}\sum_{n \in N}|\chi(n)|^2 = 2 - \frac{2}{|G|}\sum_{g \notin N}|\chi(g)|^2. $$
By @thm:mck-clifford the left side is $e^2t$. It is at most $2$, so $e = 1$ and $t \in \{1, 2\}$. If $t = 1$, the restriction is irreducible. If $t = 2$, it is $\theta_1 + \theta_2$ with $\theta_1(1) = \theta_2(1)$, and the norm $2$ means that $\chi = 0$ outside $N$. Conversely, if $\chi = 0$ outside $N$, the norm is $2$, so $t = 2$. Since $\varepsilon = -1$ outside $N$, this is the same as $\chi\varepsilon = \chi$.
:::

For $S_4$ and $A_4$, the character $\chi_2 = 2, 0, 2, -1, 0$ is $0$ at the odd classes of $(1\ 2)$ and $(1\ 2\ 3\ 4)$. So it splits, into $\lambda + \bar\lambda$. The character $\chi_3$ is $1$ at $(1\ 2)$, so it stays irreducible, as $\psi$. This is the picture of Chapter 5. For $S_5$ and $A_5$, let $V$ be the representation of degree $4$ with the character $\pi - 1$, and take the character of $\Lambda^2 V$, of degree $6$. On the classes of $1$, $(1\ 2)$, $(1\ 2)(3\ 4)$, $(1\ 2\ 3)$, $(1\ 2\ 3)(4\ 5)$, $(1\ 2\ 3\ 4)$ and $(1\ 2\ 3\ 4\ 5)$, it has the values $6, 0, -2, 0, 0, 0, 1$, and its norm is $1$. It is $0$ at the three odd classes, so it splits into the two characters of degree $3$ of $A_5$ (@thm:ctab-a5).

::: check chk:mck-clifford
1. Let $N$ be abelian and normal, and let $\chi \in \operatorname{Irr}(G)$. Show that $\chi(1) = et$ in Clifford's theorem.
2. Find $I_{D_4}(\lambda_1)$ for $N = C_4 = \langle r \rangle$ in $D_4$.
3. Which irreducible characters of $S_3$ split on $A_3$?
:::
