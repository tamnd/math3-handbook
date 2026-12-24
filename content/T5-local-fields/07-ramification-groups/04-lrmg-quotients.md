---
title: The quotients
---

The chain of the ramification groups is a copy of a part of the filtration of the units of $L$. The map is $\sigma \mapsto \frac{\sigma(\Pi)}\Pi$. In @prop:lunr-tame-group we used it for tame extensions, and there it was enough to look at the class modulo $\Pi$. Now we go through all levels. Recall that $U_L^{(0)} = U_L$, that $U_L/U_L^{(1)} \cong \ell^\times$, and that $U_L^{(i)}/U_L^{(i + 1)} \cong \ell$ for $i \geq 1$ (@prop:lcdv-filtration).

::: theorem thm:lrmg-quotients (The quotients of the chain) {lean="none: the proof is long and is left to a later pass"}
For each $i \geq 0$ the map
$$ \theta_i \colon G_i/G_{i + 1} \to U_L^{(i)}/U_L^{(i + 1)} , \qquad \sigma \mapsto \frac{\sigma(\Pi)}\Pi , $$ {#eq:lrmg-theta}
is an injective homomorphism. It does not depend on the choice of the uniformizer $\Pi$. So $G_0/G_1$ is isomorphic to a subgroup of $\ell^\times$, and for $i \geq 1$ the group $G_i/G_{i + 1}$ is isomorphic to a subgroup of the additive group $\ell$.
:::

::: proof
Let $\sigma \in G_i$ with $i \geq 0$. By part 6 of @prop:lrmg-lower the quotient $\frac{\sigma(\Pi)}\Pi$ lies in $U_L^{(i)}$, and it lies in $U_L^{(i + 1)}$ exactly for $\sigma \in G_{i + 1}$.

*Another uniformizer.* It has the form $u\Pi$ with a unit $u$ of $L$. We have
$$ \frac{\sigma(u\Pi)}{u\Pi} = \frac{\sigma(u)}u \cdot \frac{\sigma(\Pi)}\Pi . $$
Here $\sigma(u) - u$ is divisible by $\Pi^{i + 1}$, because $\sigma \in G_i$. So $\frac{\sigma(u)}u \in U_L^{(i + 1)}$, and the class does not change.

*A homomorphism.* Let $\sigma, \tau \in G_i$. Then
$$ \frac{\sigma\tau(\Pi)}\Pi = \frac{\sigma(\tau(\Pi))}{\tau(\Pi)} \cdot \frac{\tau(\Pi)}\Pi . $$
The element $\tau(\Pi)$ is a uniformizer. So the first factor has the same class as $\frac{\sigma(\Pi)}\Pi$. The kernel of $G_i \to U_L^{(i)}/U_L^{(i + 1)}$ is $G_{i + 1}$, by the first remark.
:::

For $i \geq 1$ the isomorphism $U_L^{(i)}/U_L^{(i + 1)} \cong \ell$ sends the class of $1 + a\Pi^i$ to the class of $a$. This one depends on $\Pi$. When we write $\theta_i(\sigma) \in \ell$, we have chosen a uniformizer.

::: corollary cor:lrmg-structure (Orders) {lean="none: the proof needs the injections of the quotients of the chain into the unit groups, which this library has not stated yet"}
Let $p$ be the characteristic of $k$.

1. If $p = 0$, then $G_1 = 1$, and $G_0$ is cyclic.
2. If $p > 0$, then $G_0/G_1$ is cyclic of an order prime to $p$. For $i \geq 1$ the group $G_i/G_{i + 1}$ is a product of cyclic groups of order $p$. The group $G_1$ is a $p$-group, and it is the only Sylow $p$-subgroup of $G_0$.
3. If $k$ is finite with $q$ elements, then $\lvert G_0/G_1 \rvert$ divides $q^f - 1$. If $G$ is abelian, it divides $q - 1$.
:::

::: proof
A finite subgroup of the multiplicative group of a field is cyclic (@prop:fab-field-cyclic). In characteristic $p > 0$ no element of $\ell^\times$ has the order $p$, since $x^p - 1 = (x - 1)^p$. So $G_0/G_1$ is cyclic of an order prime to $p$ in part 2, and it is cyclic in part 1.

If $p = 0$, then the additive group $\ell$ has no finite subgroup except $0$. So $G_1 = G_2 = \dots = 1$. If $p > 0$, then $px = 0$ for all $x \in \ell$. So each $G_i/G_{i + 1}$ with $i \geq 1$ is a finite vector space over $\mathbb{F}_p$. The order of $G_1$ is the product of the orders of these quotients, a power of $p$. The index of $G_1$ in $G_0$ is prime to $p$, so $G_1$ is a Sylow subgroup. It is normal, so it is the only one.

For part 3 the group $\ell^\times$ has $q^f - 1$ elements. Let $G$ be abelian, let $\sigma \in G_0$, and let $\varphi \in G$ act on $\ell$ as $\alpha \mapsto \alpha^q$. Then $\varphi\sigma\varphi^{-1} = \sigma$. As in the proof of @eq:lunr-tame-relation this gives $\theta_0(\sigma)^q = \theta_0(\sigma)$. So $\theta_0(\sigma) \in \mathbb{F}_q^\times$.
:::

The order of $G_0/G_1$ is therefore the part of $e$ that is prime to $p$, and the order of $G_1$ is the power of $p$ in $e$.

::: corollary cor:lrmg-solvable (Galois groups over a local field are solvable) {lean="none: the proof needs the structure of the ramification groups, which this library has not stated yet"}
Let $K$ be a local field. Then the Galois group of each finite Galois extension of $K$ is a [[solvable-group]].
:::

::: proof
Consider the chain $G \supseteq G_0 \supseteq G_1 \supseteq \dots \supseteq G_n = 1$ of normal subgroups. The quotient $G/G_0 \cong \operatorname{Gal}(\ell/k)$ is cyclic, because $k$ is finite. All other quotients are abelian by @thm:lrmg-quotients. So $G$ is solvable, by part 3 of @thm:solv-closure used $n + 1$ times.
:::

The corollary has a consequence for equations. The splitting field of a polynomial $g(x)$ over $\mathbb{Q}_p$ has a solvable group. So over $\mathbb{Q}_p$ each equation can be solved by radicals (@thm:kumm-criterion). In particular no polynomial over $\mathbb{Q}_p$ has the group $S_5$, while over $\mathbb{Q}$ there are quintic polynomials with this group.

::: example ex:lrmg-reduction-five (A decomposition group is never $S_5$)
The polynomial $g(x) = x^5 - 4x + 2$ has the group $S_5$ over $\mathbb{Q}$ (@thm:quin-example). Let $L$ be its splitting field over $\mathbb{Q}$, and $w$ a place of $L$ over $p$. By @thm:lext-decomposition the group of $L_w/\mathbb{Q}_p$ is the subgroup $D_w$ of $S_5$. It is solvable. The solvable subgroups of $S_5$ have at most $24$ elements, so $L$ has at least $5$ places over each prime $p$.

Take $p = 2$. Then $g(x)$ is an Eisenstein polynomial. Its root generates a totally ramified tame extension of $\mathbb{Q}_2$ of degree $5$, that is $\mathbb{Q}_2(\sqrt[5]{\pi'})$ for a uniformizer $\pi'$ of $\mathbb{Q}_2$ (@thm:lunr-tame). The splitting field also contains $\zeta_5$, and the order of $2$ modulo $5$ is $4$. So $L_w/\mathbb{Q}_2$ has $e = 5$ and $f = 4$, the group $D_w$ has $20$ elements, and $L$ has $6$ places over $2$.
:::

Which groups are possible? The structure is strong: a normal $p$-group $G_1$, a cyclic group $G_0/G_1$ of order prime to $p$, and a cyclic group on the top.

::: example ex:lrmg-a4 (The group $A_4$)
Suppose that $G = A_4$ for a local field $K$. The normal subgroups of $A_4$ are $1$, the group $V$ of order $4$, and $A_4$. The group $A_4$ has no cyclic quotient of order larger than $3$, and $V$ is not cyclic. If $G_1 = 1$, then $G_0$ is a cyclic normal subgroup, so $G_0 = 1$ and $G$ is cyclic. This is false. So $G_1 = V$ or $G_1 = A_4$. The second one is not a $p$-group. Hence $G_1 = V$ and $p = 2$. For odd $p$ the field $\mathbb{Q}_p$ has no extension with the group $A_4$. For $p = 2$, either $G_0 = V$ with $f = 3$, or $G_0 = A_4$ with $e = 12$. In the second case $3$ divides $q^f - 1$ with $f = 1$. So $q \equiv 1 \pmod 3$, and $K = \mathbb{Q}_2$ is not possible.
:::

::: pitfall pit:lrmg-wild (Wild does not mean abelian)
The quotients $G_i/G_{i + 1}$ are abelian, but $G_1$ can be a nonabelian $p$-group. @exr:lrmg-quaternion studies the case of the quaternion group of order $8$. Also $G_0$ need not be abelian, as the group $S_3$ over $\mathbb{Q}_3$ shows. In @prop:lunr-tame-group the inertia group was cyclic, because there $G_1 = 1$.
:::

::: check chk:lrmg-quotients
1. Compute $\theta_2(\sigma_4)$ for $\mathbb{Q}_3(\zeta_9)$ and $\Pi = \zeta - 1$, as an element of $\mathbb{F}_3$.
2. Let $L/\mathbb{Q}_5$ be a totally ramified Galois extension of degree $20$. What are the orders of $G_0$ and $G_1$?
3. Show that a Galois extension of $\mathbb{Q}_2$ with a group of odd order is tame.
:::
