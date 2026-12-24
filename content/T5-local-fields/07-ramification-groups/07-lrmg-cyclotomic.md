---
title: The fields of roots of unity
---

Let $p$ be a prime, $\zeta$ a root of unity of order $p^n$ with $n \geq 1$, and $L = \mathbb{Q}_p(\zeta)$. By @thm:lunr-cyclotomic the extension $L/\mathbb{Q}_p$ is totally ramified, $\mathcal{O}_L = \mathbb{Z}_p[\zeta]$, and $G = (\mathbb{Z}/p^n)^\times$. For $0 \leq m \leq n$ let
$$ G(m) = \{a \in (\mathbb{Z}/p^n)^\times : a \equiv 1 \pmod{p^m}\} . $$ {#eq:lrmg-congruence-group}
So $G(0) = G$ and $G(n) = 1$. For $m > n$ we also put $G(m) = 1$.

::: proposition prop:lrmg-cyclotomic (Ramification groups of the cyclotomic fields) {lean="none: Mathlib has no p-adic cyclotomic fields"}
1. Let $a \not\equiv 1 \pmod{p^n}$, and let $p^m$ be the largest power of $p$ that divides $a - 1$. Then $i_G(\sigma_a) = p^m$.
2. We have $G_u = G$ for $-1 \leq u \leq 0$. For $1 \leq m \leq n$ and $p^{m - 1} - 1 < u \leq p^m - 1$ we have $G_u = G(m)$.
3. $\varphi_{L/\mathbb{Q}_p}(p^m - 1) = m$ for $0 \leq m \leq n$.
4. For $v \geq 0$ we have $G^v = G(\lceil v \rceil)$, where $\lceil v \rceil$ is the least whole number $\geq v$.
:::

::: proof
*Part 1.* By part 1 of @prop:lrmg-lower $i_G(\sigma_a) = v_L(\zeta^a - \zeta) = v_L(\zeta^{a - 1} - 1)$. The number $\zeta' = \zeta^{a - 1}$ is a root of unity of order $p^{n - m}$, and $n - m \geq 1$. So $\zeta' - 1$ is a uniformizer of $\mathbb{Q}_p(\zeta')$. Its valuation $v_L$ is the ramification index of $L/\mathbb{Q}_p(\zeta')$, that is
$$ \frac{\varphi(p^n)}{\varphi(p^{n - m})} = \frac{p^{n - 1}(p - 1)}{p^{n - m - 1}(p - 1)} = p^m . $$

*Part 2.* $\sigma_a \in G_u$ means $p^m \geq u + 1$, or $a = 1$. If $p^{m' - 1} < u + 1 \leq p^{m'}$, then this says $m \geq m'$, so $a \in G(m')$.

*Part 3.* The interval from $p^{j - 1} - 1$ to $p^j - 1$ has the length $\varphi(p^j)$. There the slope of $\varphi_{L/\mathbb{Q}_p}$ is $\frac{\lvert G(j) \rvert}{\lvert G \rvert} = \frac1{\varphi(p^j)}$. So the function grows by $1$ on this interval. Add this for $j = 1, \dots, m$.

*Part 4.* For $v = 0$ we have $G^0 = G_0 = G = G(0)$. For $m - 1 < v \leq m$ with $1 \leq m \leq n$ part 3 gives $p^{m - 1} - 1 < \psi(v) \leq p^m - 1$. So $G^v = G(m)$ by part 2. For $v > n$ we have $G^v \subseteq G^n = 1$.
:::

The lower breaks grow like the powers of $p$. For odd $p$ they are $p^m - 1$ with $0 \leq m < n$, and the upper breaks are $0, 1, \dots, n - 1$. For $p = 2$ we have $G(1) = G$, so the first ones are missing: the lower breaks are $1, 3, 7, \dots, 2^{n - 1} - 1$, and the upper breaks are $1, 2, \dots, n - 1$. @fig:lrmg-cyclotomic shows the case $p^n = 27$.

::: figure fig:lrmg-cyclotomic {fig=t5-lrmg-cyclotomic width=0.95}
The group $(\mathbb{Z}/27)^\times$ with its $18$ elements $a$. The inner sets are $G(1)$, with $9$ elements, and $G(2) = \{1, 10, 19\}$. The labels give the numbers $u \geq 0$ and $v \geq 0$ with $G_u$ and $G^v$ equal to the set. All upper breaks $0, 1, 2$ are whole numbers. The lower breaks are $0, 2, 8$.
:::

The upper numbers do not depend on $n$. So they pass to the limit.

::: example ex:lrmg-infinite-tower (All roots of unity of $p$-power order)
Let $\Omega$ be the union of all $\mathbb{Q}_p(\zeta_{p^n})$. An automorphism $\sigma$ of $\Omega$ has a number $a_n \in (\mathbb{Z}/p^n)^\times$ for each $n$, with $a_{n + 1} \equiv a_n \pmod{p^n}$. So $\operatorname{Gal}(\Omega/\mathbb{Q}_p)$ is the inverse limit $\mathbb{Z}_p^\times$. By @cor:lrmg-infinite and part 4 of the proposition
$$ \operatorname{Gal}(\Omega/\mathbb{Q}_p)^v = 1 + p^{\lceil v \rceil}\mathbb{Z}_p \quad (v > 0) , $$ {#eq:lrmg-tower-groups}
and the group is $\mathbb{Z}_p^\times$ for $v = 0$. The breaks are the numbers $0, 1, 2, \dots$, without $0$ if $p = 2$. So the upper numbering is the filtration of the units $U_{\mathbb{Q}_p}^{(m)}$ from Chapter 4. The upper number counts the levels one by one, while the lower number of the same group is $p^m - 1$.
:::

In the example the Galois group is the group of units, and the chains agree. Class field theory proves this for each local field $K$: the units $U_K$ are the inertia group of the largest abelian extension of $K$, and $U_K^{(m)}$ goes to the group with the upper number $m$. This is a subject of T6. The next section proves a first piece.

::: check chk:lrmg-cyclotomic
1. Give the lower and upper breaks of $\mathbb{Q}_5(\zeta_{25})$.
2. Find $i_G(\sigma_{-1})$ for $\mathbb{Q}_2(\zeta_{2^n})$ with $n \geq 2$. Which upper break does the quotient by $\{1, \sigma_{-1}\}$ have if $n = 3$?
3. Which group is $G^{5/2}$ for $\mathbb{Q}_3(\zeta_{81})$? Give its order.
:::
