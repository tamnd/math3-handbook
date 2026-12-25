---
title: Subgroups
---

## Restriction

Let $H$ be a subgroup of $G$, and let $P \to \mathbb{Z}$ be a projective resolution over $\mathbb{Z}[G]$. The ring $\mathbb{Z}[G]$ is a free left $\mathbb{Z}[H]$-module, with one basis element in each coset $Hx$. So $P$ is also a projective resolution over $\mathbb{Z}[H]$. A homomorphism of $G$-modules is one of $H$-modules, so
$$ \operatorname{Hom}_G(P, A) \subseteq \operatorname{Hom}_H(P, A) . $$ {#eq:grco-restriction}
The **restriction** $\operatorname{res}\colon H^n(G, A) \to H^n(H, A)$ is the map on cohomology of this inclusion. In degree $0$ it is the inclusion $A^G \subseteq A^H$. The bar resolution of $H$ is a subcomplex of the one of $G$, and the inclusion is a map of resolutions over $\mathbb{Z}[H]$. So on cochains $\operatorname{res}$ restricts a function on $G^n$ to $H^n$. It commutes with the connecting maps, because @eq:grco-restriction is natural in $A$. If $f$ is the factor set of an extension $E$ of $A$ by $G$, then its restriction belongs to the subgroup $\pi^{-1}(H)$ of $E$, which is an extension of $A$ by $H$.

## Shapiro's lemma

Now let $B$ be an $H$-module. The **coinduced module** is the $G$-module
$$ \operatorname{Coind}_H^G B = \operatorname{Hom}_H(\mathbb{Z}[G], B) = \{ \varphi\colon G \to B : \varphi(hx) = h\varphi(x) \text{ for } h \in H \} , \qquad (g\varphi)(x) = \varphi(xg) . $$ {#eq:grco-coinduced}
Such a $\varphi$ is given by its values on representatives of the cosets $Hx$, so $\operatorname{Coind}_H^GB$ is a product of copies of $B$, one for each coset. The group $G$ moves the copies (@fig:grco-shapiro). For $H = 1$ it is the module of all functions $G \to B$. The next theorem is known as **Shapiro's lemma**.

::: figure fig:grco-shapiro {fig=a10-grco-shapiro width=0.95}
The coinduced module for $G = C_6$ and $H = \{1, s^3\}$, with a trivial $H$-module $B$. A function in it is constant on each coset of $H$, so it consists of three values. The generator $s$ moves the values in a circle. A function that $G$ fixes has one value, and this value is an element of $B$.
:::

::: theorem thm:grco-shapiro (Shapiro's lemma)
Let $H$ be a subgroup of $G$, and let $B$ be an $H$-module. For all $n$
$$ H^n(G, \operatorname{Coind}_H^G B) \cong H^n(H, B) , \qquad H_n(G, \mathbb{Z}[G] \otimes_H B) \cong H_n(H, B) . $$
The first isomorphism is restriction to $H$, followed by the map of the homomorphism $\varphi \mapsto \varphi(1)$ of $H$-modules.
:::

::: proof
Let $P \to \mathbb{Z}$ be a projective resolution over $\mathbb{Z}[G]$. To $\Phi \in \operatorname{Hom}_G(P_n, \operatorname{Coind}_H^GB)$ assign $\Psi(p) = \Phi(p)(1)$. This is $H$-linear, since $\Phi(hp)(1) = (h\Phi(p))(1) = \Phi(p)(h) = h\Phi(p)(1)$. Conversely, let $\Psi$ be $H$-linear, and put $\Phi(p)(x) = \Psi(xp)$. Then $\Phi(p)(hx) = h\Phi(p)(x)$, and $\Phi(gp)(x) = \Psi(xgp) = (g\Phi(p))(x)$. The two assignments are inverse to each other, because $\Phi(p)(x) = (x\Phi(p))(1) = \Phi(xp)(1)$. They commute with the differentials. So the complexes $\operatorname{Hom}_G(P, \operatorname{Coind}_H^GB)$ and $\operatorname{Hom}_H(P, B)$ are isomorphic, and the isomorphism is the one of the last claim. For homology, $P \otimes_G (\mathbb{Z}[G] \otimes_H B) = P \otimes_H B$.
:::

::: lean thm:grco-shapiro
:::

::: corollary cor:grco-coinduced-acyclic (Coinduced modules are acyclic) {lean="none: the proof is long and is left to a later pass"}
The module $\operatorname{Coind}_1^GB$ of all functions $G \to B$ has $H^n = 0$ for $n \geq 1$. Each $G$-module $A$ is a submodule of $\operatorname{Coind}_1^GA$, by $a \mapsto (x \mapsto xa)$.
:::

::: proof
The cohomology of the trivial group is $0$ in positive degrees. The map is injective, as $x = 1$ gives $a$. It is $G$-linear, since $ga$ goes to $x \mapsto xga$.
:::

So we can shift degrees: $H^n(G, A) \cong H^{n-1}(G, \operatorname{Coind}_1^GA/A)$ for $n \geq 2$ (@prop:drvf-shifting). Let the index $[G : H]$ be finite. For $b \in B$ take the function that is $hb$ at each $h \in H$ and $0$ outside $H$. These functions form a copy of $B$, and its translates give an isomorphism $\mathbb{Z}[G] \otimes_H B \cong \operatorname{Coind}_H^GB$. In particular the permutation module $\mathbb{Z}[G/H]$ has $H^n(G, \mathbb{Z}[G/H]) \cong H^n(H, \mathbb{Z})$.

## Corestriction

If the index of $H$ is finite, there is a map in the other direction. For $a \in A^H$ the element $\sum_{gH \in G/H} ga$ does not depend on the representatives, and $G$ fixes it. In the same way let $f \in \operatorname{Hom}_H(P_n, A)$, and put
$$ (\operatorname{Tr} f)(p) = \sum_{gH \in G/H} g f(g^{-1}p) . $$ {#eq:grco-transfer}
If $g$ is replaced by $gh$ with $h \in H$, then $ghf(h^{-1}g^{-1}p) = gf(g^{-1}p)$. So the sum is well defined. For $x \in G$ we have $(\operatorname{Tr}f)(xp) = \sum xg' f(g'^{-1}p)$ with $g' = x^{-1}g$, so $\operatorname{Tr} f$ is $G$-linear. It commutes with $f \mapsto fd$. The map on cohomology is the **corestriction** $\operatorname{cor}\colon H^n(H, A) \to H^n(G, A)$. It is natural in $A$ and commutes with the connecting maps. @fig:grco-transfer shows degree $0$.

::: figure fig:grco-transfer {fig=a10-grco-transfer width=0.95}
The sum over cosets for $G = C_6$ acting on functions on a hexagon, and $H = \{1, s^3\}$. Left: a function with $H$-symmetry, so opposite corners have equal values. Middle: its three translates under $1$, $s$, $s^2$. Right: their sum, which is constant. If the function was constant at the start, the sum is $3$ times this function.
:::

::: theorem thm:grco-cor-res (Restriction and corestriction) {lean="none: Mathlib has no corestriction on group cohomology in all degrees"}
Let $H$ be a subgroup of finite index in $G$. Then $\operatorname{cor} \circ \operatorname{res}\colon H^n(G, A) \to H^n(G, A)$ is multiplication by $[G : H]$.
:::

::: proof
Let $f \in \operatorname{Hom}_G(P_n, A)$. Then $gf(g^{-1}p) = f(p)$ for all $g$, so $\operatorname{Tr}f = [G : H]f$.
:::

For a finite $G$ and $H = 1$ this is @cor:grco-annihilate again, since $H^n(1, A) = 0$ for $n \geq 1$. For a Sylow subgroup it says more. For an abelian group $M$ let $M(p)$ be the subgroup of the elements whose order is a power of $p$.

::: corollary cor:grco-sylow (Sylow subgroups) {lean="none: the statement uses corestriction on group cohomology in all degrees, which Mathlib does not have"}
Let $G$ be finite, $n \geq 1$, and let $P$ be a Sylow $p$-subgroup of $G$. Then $H^n(G, A)$ is the direct sum of the groups $H^n(G, A)(p)$ for the primes $p$ that divide $\lvert G \rvert$. The restriction to $P$ is injective on $H^n(G, A)(p)$. So a class is $0$ when its restrictions to one Sylow subgroup for each $p$ are $0$.
:::

::: proof
The group $H^n(G, A)$ is killed by $\lvert G \rvert$, so it is the sum of its $p$-parts for these $p$. Let $x$ be in the $p$-part with $\operatorname{res}(x) = 0$. Then $[G : P]x = 0$. The order of $x$ is a power of $p$, and $[G : P]$ is not divisible by $p$. So $x = 0$. For the last claim let $x = \sum x_p$. The restriction of $x_q$ to $P$ lies in $H^n(P, A)$, which a power of $p$ kills, so it is $0$ for $q \neq p$. So $\operatorname{res}(x_p) = \operatorname{res}(x) = 0$ on $P$, and $x_p = 0$.
:::

::: example ex:grco-sylow-split (Splitting is seen on a Sylow subgroup)
Let $E$ be a finite group, let $A$ be an abelian normal subgroup whose order is a power of $p$, and let $G = E/A$. Let $S/A$ be a Sylow $p$-subgroup of $G$. The group $H^2(G, A)$ is killed by a power of $p$, so it is its own $p$-part. So the class of $E$ is $0$ exactly when its restriction to $S/A$ is $0$. By @thm:grco-extensions, $A$ has a complement in $E$ exactly when it has one in $S$, and $S$ is a Sylow $p$-subgroup of $E$. This is a theorem of Gaschütz [@gaschutz1952].

For instance, let $A$ be the subgroup $\{1, -1\}$ of the group $\mathrm{SL}_2(\mathbb{F}_3)$ of order $24$. Its Sylow $2$-subgroup is $Q_8$, in which $A$ has no complement. So $\mathrm{SL}_2(\mathbb{F}_3)$ does not split over $A$.
:::

::: check chk:grco-subgroups
1. The group $C_2$ exchanges the two coordinates of $\mathbb{Z}^2$. Use @thm:grco-shapiro to find $H^n(C_2, \mathbb{Z}^2)$ for all $n$.
2. What is $\operatorname{cor}\colon H^0(H, \mathbb{Z}) \to H^0(G, \mathbb{Z})$ for the trivial module and a subgroup $H$ of finite index?
3. Let $G = S_3$ and let $A$ be a vector space over $\mathbb{F}_2$. Which subgroup decides whether a class in $H^n(S_3, A)$ is $0$?
:::
