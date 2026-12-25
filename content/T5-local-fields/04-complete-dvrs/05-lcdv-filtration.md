---
title: The filtration of the units
---

By @prop:lcmp-units we know $K^\times$ if we know $U_K$. Chapter 2 defined the subgroups $U_K^{(n)} = 1 + \pi^n\mathcal{O}_K$. For $n \geq 1$ we call $U_K^{(n)}$ the $n$-th **higher unit group** of $K$. The elements of $U_K^{(1)}$ are called *principal units*. The level of $u \in U_K$ with $u \neq 1$ is $v_K(u - 1)$, the largest $n$ with $u \in U_K^{(n)}$.

::: proposition prop:lcdv-filtration (The quotients of the filtration) {lean="none: this library has stated only part 1, on the first quotient"}
1. The reduction gives an isomorphism $U_K/U_K^{(1)} \cong k^\times$.
2. For $n \geq 1$ the map $1 + \pi^nx \mapsto \bar x$ gives an isomorphism of $U_K^{(n)}/U_K^{(n + 1)}$ with the additive group $k$.
3. If $k$ has $q$ elements, then $U_K^{(n)}$ has the index $(q - 1)q^{n - 1}$ in $U_K$ for $n \geq 1$.
4. If $u_j \in U_K^{(n_j)}$ with $n_j \to \infty$, then the product $\prod_j u_j$ converges in $U_K$.
5. If $k$ is perfect of characteristic $p$, then $U_K$ is the product of the group of all $[a]$ with $a \in k^\times$ and of $U_K^{(1)}$.
:::

::: proof
1. The reduction $\mathcal{O}_K \to k$ maps the units onto $k^\times$, and the kernel is $U_K^{(1)}$.

2. The map is onto $k$, and $1 + \pi^nx \mapsto 0$ exactly for the elements of $U_K^{(n + 1)}$. It is a homomorphism, because
$$ (1 + \pi^nx)(1 + \pi^ny) = 1 + \pi^n(x + y + \pi^nxy) . $$ {#eq:lcdv-product-level}

3. Multiply the orders of the quotients.

4. Let $P_j$ be the partial products. They are units, so $\lvert P_{j + 1} - P_j \rvert = \lvert u_{j + 1} - 1 \rvert \to 0$. By completeness they converge, and the limit is a unit since $U_K$ is closed.

5. By part 1 each unit $u$ in the class $a$ is $[a] \cdot u'$ with $u' \in U_K^{(1)}$, and this is the only way, since $[a] \in U_K^{(1)}$ only for $a = 1$.
:::

The isomorphism in part 2 depends on $\pi$. For another uniformizer $\varepsilon\pi$ the value is multiplied by $\bar\varepsilon^{-n}$. @fig:lcdv-filtration shows the chain of groups.

::: figure fig:lcdv-filtration {fig=t5-lcdv-filtration width=0.95}
The chain $U_K \supset U_K^{(1)} \supset U_K^{(2)} \supset \cdots$ with its quotients. The first quotient is the multiplicative group $k^\times$, and all others are the additive group $k$. For $q = 5$ the indices in $U_K$ are $4$, $20$, $100$ and $500$.
:::

## The $p$-th power

Let $k$ have characteristic $p$. All quotients of $U_K^{(1)}$ by higher unit groups are built from copies of $k$, where $p$ is $0$. So $u \mapsto u^p$ must raise the level of each principal unit. How far?

::: lemma lem:lcdv-p-power (The $p$-th power on the levels) {lean="none: the proof is long and is left to a later pass"}
Let $k$ have characteristic $p > 0$, let $e = e_K$, and let $n \geq 1$ be an integer.

1. If $u \in U_K$ has the level $n$, then $v_K(u^p - 1) \geq \min(pn, n + e)$, with equality if $pn \neq n + e$.
2. Let $K$ have characteristic $0$ and let $n > \frac e{p - 1}$. Then $u \mapsto u^p$ is an isomorphism $U_K^{(n)} \to U_K^{(n + e)}$.
3. Let $K$ have characteristic $0$ and let $n = \frac e{p - 1}$ be an integer. Let $c \in k^\times$ be the class of $p/\pi^e$. Then $u \mapsto u^p$ maps $U_K^{(n)}$ to $U_K^{(n + e)}$. By part 2 of @prop:lcdv-filtration it gives on the quotients of $U_K^{(n)}$ and $U_K^{(n + e)}$ by the next groups the map
$$ k \to k , \qquad a \mapsto a^p + ca . $$ {#eq:lcdv-critical-level}
:::

::: proof
1. Let $u = 1 + x$ with $v_K(x) = n$. Then
$$ u^p - 1 = px + \sum_{i = 2}^{p - 1} \binom pi x^i + x^p . $$ {#eq:lcdv-p-power}
The first term has the valuation $n + e$ and the last one $pn$. If $e$ is finite, each term in the middle has at least the valuation $e + 2n > n + e$. If $e = \infty$, they are $0$. So the valuation of the sum is at least the minimum. If $pn \neq n + e$, exactly one term has the least valuation.

2. The condition says $n + e < pn$, and it holds for all larger $n$ too. By part 1 each $u \in U_K^{(n)}$ of level $m$ is mapped to the level $m + e$. So the map is injective. On the quotients it is
$$ U_K^{(m)}/U_K^{(m + 1)} \to U_K^{(m + e)}/U_K^{(m + e + 1)} , \qquad a \mapsto ca , $$
by the first term of @eq:lcdv-p-power, and this is a bijection $k \to k$ for each $m \geq n$. Let $w \in U_K^{(n + e)}$. There is $u_0 \in U_K^{(n)}$ with $wu_0^{-p} \in U_K^{(n + e + 1)}$. Then there is $u_1 \in U_K^{(n + 1)}$ with $w(u_0u_1)^{-p} \in U_K^{(n + e + 2)}$, and so on. The product $u = u_0u_1u_2 \cdots$ converges, and $u^p = w$.

3. Now $pn = n + e$. For $x = \pi^ny$ the first and the last term of @eq:lcdv-p-power are $\pi^{n + e}(p/\pi^e)y$ and $\pi^{pn}y^p$. The others are divisible by $\pi^{n + e + 1}$.
:::

@fig:lcdv-p-power draws the rule. Below the critical level $e/(p - 1)$ the level is multiplied by $p$, as in characteristic $p$. Above it, $e$ is added.

::: figure fig:lcdv-p-power {fig=t5-lcdv-p-power width=0.95}
The level of $u^p$ against the level $n$ of $u$ for $p = 3$ and $e_K = 4$. The dots are $\min(3n, n + 4)$. The two lines meet at the critical level $n = e_K/(p - 1) = 2$. There the level of $u^3$ can be larger than $6$, and the arrow marks this.
:::

::: corollary cor:lcdv-p-roots (Roots of unity of order $p$) {lean="none: the proof needs the rule for the p-th power on the levels, which this library has not stated yet"}
Let $K$ have mixed characteristic with $k$ of characteristic $p$, and let $e = e_K$.

1. An element $\zeta \in K$ of order $p$ in $K^\times$ has the level $\frac e{p - 1}$. For $n > \frac e{p - 1}$ the group $U_K^{(n)}$ has no element of finite order except $1$.
2. $K$ contains an element of order $p$ if and only if $p - 1$ divides $e$ and $-c$ is a $(p - 1)$-th power in $k$, where $c$ is the class of $p/\pi^e$.
:::

::: proof
1. The class of $\zeta$ in $k$ is a root of $x^p - 1 = (x - 1)^p$, so $\zeta \in U_K^{(1)}$. Let $n$ be its level. Since $\zeta^p - 1 = 0$, part 1 of the lemma allows only $pn = n + e$. Let $u \in U_K^{(n)}$ have the finite order $m > 1$, with $n > \frac{e}{p - 1}$. If $p$ divides $m$, then $u^{m/p}$ is an element of order $p$ in $U_K^{(n)}$, and part 2 of the lemma excludes this. So $p$ does not divide $m$, and $m$ is a unit in $\mathcal{O}_K$. For $u = 1 + x$ the number $u^m - 1 = mx + \cdots$ has the valuation $v_K(x) < \infty$. This is a contradiction.

2. If $\zeta$ exists, then $n = \frac e{p - 1}$ is an integer, and the class $a \neq 0$ of $(\zeta - 1)/\pi^n$ satisfies $a^p + ca = 0$, so $a^{p - 1} = -c$. Conversely let $n(p - 1) = e$ and $a^{p - 1} = -c$. Take $u \in U_K^{(n)}$ in the class $a$. Then $u^p \in U_K^{(n + e + 1)}$ by part 3 of the lemma. By part 2 there is $w \in U_K^{(n + 1)}$ with $w^p = u^p$. The element $u/w$ has the level $n$, and its $p$-th power is $1$.
:::

::: example ex:lcdv-roots-of-order-p (Which fields contain $p$-th roots of unity?)
For odd $p$ the number $p - 1$ does not divide $e = 1$. So $\mathbb{Q}_p$ has no root of unity of order $p$. For $p = 2$ the condition holds with $\pi = 2$, $c = 1$, and we find $-1$. Let $K$ contain $\mathbb{Q}_3$ with $e_K = 2$, and let $\pi^2 = 3\varepsilon$. Then $c = \bar\varepsilon^{-1}$, and $K$ has an element of order $3$ exactly when $-\bar\varepsilon$ is a square in $k$. For $\mathbb{Q}_3(\sqrt{-3})$ we can take $\varepsilon = -1$, and the elements exist. For $\mathbb{Q}_3(\sqrt3)$ we have $\varepsilon = 1$, and $-1$ is not a square in $\mathbb{F}_3$. So this field contains no element of order $3$.
:::

::: check chk:lcdv-filtration
1. What is the index of $U_K^{(3)}$ in $U_K$ for $K = \mathbb{Q}_2$ and for $K = \mathbb{Q}_2(i)$?
2. In which level is $(1 + \pi)^3$ for $K = \mathbb{Q}_3(\sqrt3)$ and $\pi = \sqrt3$?
3. Show that each element of $1 + p^2\mathbb{Z}_p$ is a $p$-th power in $\mathbb{Q}_p$ for odd $p$. What is the statement for $p = 2$?
:::
