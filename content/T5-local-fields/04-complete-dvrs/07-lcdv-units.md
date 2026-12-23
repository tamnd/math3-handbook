---
title: The structure of the units
---

Let $K$ be a local field with $q = p^f$ elements in the residue field. By @prop:lcmp-units and part 5 of @prop:lcdv-filtration we have
$$ K^\times = \pi^{\mathbb{Z}} \times \mu_{q - 1} \times U_K^{(1)} , $$ {#eq:lcdv-three-parts}
where $\pi^{\mathbb{Z}}$ is the group of the powers of $\pi$ and $\mu_{q - 1}$ is the group of roots of unity of order prime to $p$. It is cyclic of order $q - 1$. The group $U_K^{(1)}$ remains. We write it as a module.

## Powers with a p-adic exponent

::: lemma lem:lcdv-zp-powers (Principal units as a $\mathbb{Z}_p$-module) {lean="none: Mathlib has no powers of units near 1 with p-adic exponents"}
Let $k$ have characteristic $p > 0$, let $u \in U_K^{(1)}$ and $a \in \mathbb{Z}_p$. If the integers $a_j$ converge to $a$ in $\mathbb{Z}_p$, then $u^{a_j}$ converges to an element $u^a \in U_K^{(1)}$ that depends only on $u$ and $a$. With this operation $U_K^{(1)}$ is a $\mathbb{Z}_p$-module, written multiplicatively, and each $U_K^{(n)}$ is a submodule. If $K$ has characteristic $0$, then $\log(u^a) = a\log u$.
:::

::: proof
By @lem:lcdv-congruence, $u \equiv 1 \pmod \pi$ gives $u^{p^s} \equiv 1 \pmod{\pi^{s + 1}}$. If $a_i \equiv a_j \pmod{p^s}$, then $u^{a_i} \equiv u^{a_j} \pmod{\pi^{s + 1}}$. So the sequence converges, and two sequences with the same limit $a$ give the same $u^a$. The group $U_K^{(1)}$ is closed, so it contains the limit. The rules
$$ u^{a + b} = u^au^b , \qquad (uw)^a = u^aw^a , \qquad (u^a)^b = u^{ab} $$ {#eq:lcdv-power-rules}
hold for integers. The first two pass to the limit at once. For the third, let $a_j \to a$ and $b_j \to b$ be integers. By the congruences above, $u^{a_jb_j}$ is near $(u^a)^{b_j}$, since $u^{a_j}$ is near $u^a$ and powers with integer exponents keep a congruence. Each $U_K^{(n)}$ is closed. The last claim follows since $\log$ is a continuous homomorphism.
:::

For $p$ odd and $u = 1 + p$ in $\mathbb{Q}_p$ the map $a \mapsto (1 + p)^a$ is an isomorphism $\mathbb{Z}_p \to U_K^{(1)}$. Indeed $\log$ maps $U_K^{(1)}$ isomorphically to $p\mathbb{Z}_p$, and $\log(1 + p)$ has valuation $1$, so its multiples by $\mathbb{Z}_p$ fill $p\mathbb{Z}_p$.

## Characteristic 0

::: theorem thm:lcdv-units-zero (Units in characteristic 0) {lean="none: the proof needs the p-adic logarithm, which Mathlib does not have"}
Let $K$ be a local field of characteristic $0$, of degree $d$ over $\mathbb{Q}_p$. The roots of unity in $K$ whose order is a power of $p$ form a finite cyclic group $\mu_{p^r}$, and
$$ U_K^{(1)} \cong \mu_{p^r} \times \mathbb{Z}_p^d , \qquad K^\times \cong \mathbb{Z} \times \mathbb{Z}/(q - 1) \times \mathbb{Z}/p^r \times \mathbb{Z}_p^d . $$ {#eq:lcdv-units-zero}
The first is an isomorphism of $\mathbb{Z}_p$-modules, and both are isomorphisms of topological groups.
:::

::: proof
Let $n > \frac{e_K}{p - 1}$. By @thm:lcdv-log-exp the logarithm is an isomorphism $U_K^{(n)} \to \mathfrak{m}_K^n$, and by the lemma it respects the action of $\mathbb{Z}_p$. Multiplication by $\pi^n$ is an isomorphism $\mathcal{O}_K \to \mathfrak{m}_K^n$ of $\mathbb{Z}_p$-modules, and $\mathcal{O}_K \cong \mathbb{Z}_p^d$ by @prop:lcdv-over-qp. So $U_K^{(n)} \cong \mathbb{Z}_p^d$.

The group $U_K^{(1)}/U_K^{(n)}$ is finite. So $U_K^{(1)}$ is a finitely generated $\mathbb{Z}_p$-module, and by @cor:snf-torsion-split we have $U_K^{(1)} \cong T \times \mathbb{Z}_p^s$ with a finitely generated torsion module $T$. Such a module is finite, since it is a quotient of some $(\mathbb{Z}/p^N)^l$. We compare ranks. The map $U_K^{(n)} \to U_K^{(1)}/T$ is injective, because $U_K^{(n)}$ has no torsion. So $d \leq s$. For $p^N = [U_K^{(1)} : U_K^{(n)}]$ the map $u \mapsto u^{p^N}$ embeds the factor $\mathbb{Z}_p^s$ into $U_K^{(n)}$. So $s \leq d$.

The elements of $T$ are the $u \in U_K^{(1)}$ with $u^{p^N} = 1$ for some $N$. By part 3 of @thm:lcdv-log-exp these are the roots of unity of $p$-power order in $K$. A finite subgroup of $K^\times$ is cyclic (@prop:fab-field-cyclic). A $\mathbb{Z}_p$-linear map $\mathbb{Z}_p^d \times T \to U_K^{(1)}$ is continuous, and a continuous bijection from a compact space to a Hausdorff space has a continuous inverse. With @eq:lcdv-three-parts the claim on $K^\times$ follows.
:::

::: corollary cor:lcdv-units-qp (Units of $\mathbb{Q}_p$) {lean="none: the proof needs the p-adic logarithm, which Mathlib does not have"}
For odd $p$ we have $\mathbb{Q}_p^\times \cong \mathbb{Z} \times \mathbb{Z}/(p - 1) \times \mathbb{Z}_p$, and each unit is $\zeta(1 + p)^a$ with exactly one $\zeta \in \mu_{p - 1}$ and exactly one $a \in \mathbb{Z}_p$. For $p = 2$ we have $\mathbb{Q}_2^\times \cong \mathbb{Z} \times \mathbb{Z}/2 \times \mathbb{Z}_2$, and each unit is $\pm 5^a$ with exactly one sign and exactly one $a \in \mathbb{Z}_2$.
:::

::: proof
For odd $p$ we saw above that $1 + p$ generates $U_K^{(1)}$. For $p = 2$ the logarithm maps $1 + 4\mathbb{Z}_2$ onto $4\mathbb{Z}_2$, and $\log 5$ has valuation $2$. So $1 + 4\mathbb{Z}_2$ is the group of the $5^a$. Each unit of $\mathbb{Z}_2$ is $1$ or $-1$ modulo $4$, so it is $\pm 1$ times an element of $1 + 4\mathbb{Z}_2$ in exactly one way.
:::

@fig:lcdv-units draws the three parts for $p = 5$: an integer, a root of unity and a $5$-adic integer.

::: figure fig:lcdv-units {fig=t5-lcdv-units width=0.95}
The three parts of $\mathbb{Q}_5^\times$. An element $5^m\zeta(1 + 5)^a$ has a valuation $m \in \mathbb{Z}$, a root of unity $\zeta \in \{[1], [2], [3], [4]\}$, and an exponent $a \in \mathbb{Z}_5$, drawn as a tree of residue classes. The marked path belongs to $7 = [2] \cdot 6^a$ with $a \equiv 20 \pmod{25}$.
:::

::: example ex:lcdv-unit-seven (The coordinates of 7 in $\mathbb{Q}_5^\times$)
Write $7 = [2] \cdot 6^a$, as in @fig:lcdv-units. Modulo $25$ we have $[2] \equiv 7$, so $6^a \equiv 1 \pmod{25}$ and $5$ divides $a$. Modulo $125$ we have $[2] \equiv 57$ and $7 \cdot 57^{-1} \equiv 101$. Since $6^5 \equiv 26$ and $6^{20} \equiv 26^4 \equiv 101 \pmod{125}$, we get $a \equiv 20 \pmod{25}$. The logarithm gives the same without a search: $a = \log(7/[2])/\log 6$, and this is $\frac{\log(7^4)}{4\log 6}$.
:::

## Characteristic p

::: theorem thm:lcdv-units-p (Units in characteristic $p$) {lean="none: the proof is long and is left to a later pass"}
Let $K = \mathbb{F}_q((t))$ with $q = p^f$, and let $w_1, \dots, w_f$ be a basis of $\mathbb{F}_q$ over $\mathbb{F}_p$. Let $I$ be the set of pairs $(n, i)$ with $n \geq 1$ prime to $p$ and $1 \leq i \leq f$. The map
$$ \prod_{(n, i) \in I} \mathbb{Z}_p \to U_K^{(1)} , \qquad (a_{n, i}) \mapsto \prod_{(n, i) \in I} (1 + w_it^n)^{a_{n, i}} , $$ {#eq:lcdv-units-p}
is an isomorphism of topological groups and of $\mathbb{Z}_p$-modules. So $U_K^{(1)}$ is a product of countably many copies of $\mathbb{Z}_p$.
:::

::: proof
**The map.** The factor of $(n, i)$ lies in $U_K^{(n)}$, and only finitely many pairs have $n$ below a bound. So the product converges, in any order. It is a homomorphism by @eq:lcdv-power-rules. It is continuous: modulo $t^N$ only the finitely many $a_{n, i}$ with $n < N$ matter, and of each only finitely many digits.

**The levels.** Write $a_{n, i} = \sum_{s \geq 0} c_{n, i, s}p^s$ with digits $c_{n, i, s} \in \{0, \dots, p - 1\}$. In characteristic $p$,
$$ (1 + w_it^n)^{p^s} = 1 + w_i^{p^s}t^{np^s} . $$
Each integer $m \geq 1$ is $np^s$ for exactly one $s \geq 0$ and one $n$ prime to $p$. So the image of $(a_{n, i})$ is the product over all $m = np^s \geq 1$ of the elements
$$ g_m = \prod_{i = 1}^f \bigl( 1 + w_i^{p^s}t^m \bigr)^{c_{n, i, s}} \in U_K^{(m)} . $$ {#eq:lcdv-level-factor}
The class of $g_m$ in $U_K^{(m)}/U_K^{(m + 1)} \cong \mathbb{F}_q$ is $\sum_i c_{n, i, s}w_i^{p^s}$. The map $w \mapsto w^{p^s}$ is an automorphism of $\mathbb{F}_q$ over $\mathbb{F}_p$, so the $w_i^{p^s}$ are a basis too. So for each $m$ the $p^f$ choices of the $f$ digits give each class exactly once.

**Bijective.** Let $u \in U_K^{(1)}$. There is exactly one choice of digits for $m = 1$ with $ug_1^{-1} \in U_K^{(2)}$, then exactly one for $m = 2$ with $u(g_1g_2)^{-1} \in U_K^{(3)}$, and so on. The product of all $g_m$ is $u$. If two families have the same image, then the same argument shows level by level that their digits are equal. A continuous bijection from a compact space to a Hausdorff space is a homeomorphism.
:::

::: example ex:lcdv-units-f2 (The first factors in characteristic 2)
Here $f = 1$, and the generators are $1 + t, 1 + t^3, 1 + t^5, \ldots$ Take $u = 1 + t + t^2$. We have $u/(1 + t) = 1 + t^2/(1 + t) = 1 + t^2 + t^3 + \cdots$ The factor for $m = 2 = 1 \cdot 2$ is $(1 + t)^2 = 1 + t^2$. In the next step we find the factor $1 + t^3$. In fact $u(1 + t) = 1 + t^3$, so $u = (1 + t)^{-1}(1 + t^3)$, and $-1 = 1 + 2 + 4 + \cdots$ in $\mathbb{Z}_2$.
:::

The two theorems describe different groups. In characteristic $0$ the $\mathbb{Z}_p$-module $U_K^{(1)}$ is finitely generated and can have torsion. In characteristic $p$ it needs infinitely many generators and has no torsion. The logarithm @eq:lcdv-log does not exist in characteristic $p$, because the terms with $p \mid n$ have the denominator $0$.

::: check chk:lcdv-units
1. For which $a \in \mathbb{Z}_2$ is $5^a \equiv 1 \pmod{64}$?
2. What is $K^\times$ for $K = \mathbb{Q}_3(\sqrt{-3})$, up to isomorphism? Use @ex:lcdv-roots-of-order-p, and that this field has no element of order $9$.
3. Write $1 + t^2 + t^3 \in \mathbb{F}_2((t))$ as a product of the generators, modulo $t^4$.
:::
