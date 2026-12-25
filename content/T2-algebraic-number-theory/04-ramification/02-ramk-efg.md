---
title: Primes over a prime
---

Let $K \subseteq L$ be number fields. A prime $\mathfrak{p}$ of $K$ generates the ideal $\mathfrak{p}\mathcal{O}_L$ of $\mathcal{O}_L$, and this ideal is a product of primes of $L$. In this section we name the numbers that describe the product, and we prove the one relation that always holds between them.

## Ramification index and residue degree

By @lem:idfn-extension, $\mathfrak{p}\mathcal{O}_L \cap K = \mathfrak{p}$, so $\mathfrak{p}\mathcal{O}_L \neq \mathcal{O}_L$. Hence there is at least one prime factor. A prime $\mathfrak{P}$ of $L$ is a factor of $\mathfrak{p}\mathcal{O}_L$ exactly when $\mathfrak{P} \cap \mathcal{O}_K = \mathfrak{p}$. If $\mathfrak{P}$ divides $\mathfrak{p}\mathcal{O}_L$, then $\mathfrak{P} \cap \mathcal{O}_K$ is a prime ideal that contains the maximal ideal $\mathfrak{p}$, so it is $\mathfrak{p}$. The converse holds because containing is dividing (@prop:idfn-divides). In this case we say that $\mathfrak{P}$ *lies over* $\mathfrak{p}$. The inclusion $\mathcal{O}_K \subseteq \mathcal{O}_L$ then gives an inclusion of finite fields $\mathcal{O}_K/\mathfrak{p} \to \mathcal{O}_L/\mathfrak{P}$, the residue fields.

::: definition def:ramk-ef (Ramification index and residue degree)
Let the prime $\mathfrak{P}$ of $L$ lie over the prime $\mathfrak{p}$ of $K$. The **ramification index of a prime ideal** $\mathfrak{P}$ over $\mathfrak{p}$ is the exponent
$$ e(\mathfrak{P}/\mathfrak{p}) = v_{\mathfrak{P}}(\mathfrak{p}\mathcal{O}_L) \geq 1 . $$ {#eq:ramk-e}
The **residue degree** of $\mathfrak{P}$ over $\mathfrak{p}$ is the degree $f(\mathfrak{P}/\mathfrak{p}) = [\mathcal{O}_L/\mathfrak{P} : \mathcal{O}_K/\mathfrak{p}]$.
:::

::: lean def:ramk-ef
:::

So $\operatorname{N}\mathfrak{P} = (\operatorname{N}\mathfrak{p})^{f(\mathfrak{P}/\mathfrak{p})}$. For $K = \mathbb{Q}$ and $\mathfrak{p} = p\mathbb{Z}$ we say that $\mathfrak{P}$ lies over $p$, and $f$ is the exponent in $\operatorname{N}\mathfrak{P} = p^f$. We write $e$ and $f$ when the primes are clear. The residue degree $f$ has nothing to do with a polynomial $f(x)$, which always shows its variable.

In a tower $F \subseteq K \subseteq L$ with primes $\mathfrak{P}$ over $\mathfrak{p}$ over $\mathfrak{q}$ of $F$, both numbers multiply:
$$ e(\mathfrak{P}/\mathfrak{q}) = e(\mathfrak{P}/\mathfrak{p})\,e(\mathfrak{p}/\mathfrak{q}) , \qquad f(\mathfrak{P}/\mathfrak{q}) = f(\mathfrak{P}/\mathfrak{p})\,f(\mathfrak{p}/\mathfrak{q}) . $$ {#eq:ramk-tower-ef}
For $f$ this is the tower law for degrees of fields. For $e$, factor $\mathfrak{q}\mathcal{O}_K$ into primes and extend each factor to $\mathcal{O}_L$. Only $\mathfrak{p}\mathcal{O}_L$ has the factor $\mathfrak{P}$, because $\mathfrak{P}$ lies over only one prime of $K$.

## The sum of the products

::: theorem thm:ramk-fundamental (Degrees over a prime add up)
Let $K \subseteq L$ be number fields and $\mathfrak{p}$ a prime of $K$. Let $\mathfrak{P}_1, \dots, \mathfrak{P}_g$ be the primes of $L$ over $\mathfrak{p}$, with $e_i = e(\mathfrak{P}_i/\mathfrak{p})$ and $f_i = f(\mathfrak{P}_i/\mathfrak{p})$. Then
$$ \sum_{i=1}^{g} e_if_i = [L : K] . $$ {#eq:ramk-fundamental}
:::

::: lean thm:ramk-fundamental
:::

For $K = \mathbb{Q}$ the norm gives a proof in one line: $p^n = \operatorname{N}(p\mathcal{O}_L) = \prod \operatorname{N}\mathfrak{P}_i^{e_i} = p^{\sum e_if_i}$. In general we want the same count for the ring $\mathcal{O}_L/\mathfrak{p}\mathcal{O}_L$ as a vector space over $k = \mathcal{O}_K/\mathfrak{p}$. The difficulty is that $\mathcal{O}_L$ need not have a basis over $\mathcal{O}_K$ (compare A7, @thm:dede-steinitz). After localization at $\mathfrak{p}$ it has one.

::: proof
Let $n = [L : K]$ and $S = \mathcal{O}_K \setminus \mathfrak{p}$. Let $A = S^{-1}\mathcal{O}_K$ be the localization at $\mathfrak{p}$, and $B = S^{-1}\mathcal{O}_L$, both inside $L$.

*Step 1: $B$ is a free $A$-module of rank $n$.* The ring $A$ is a discrete valuation ring (A7, @prop:dede-local), so it is a principal ideal domain. The group $\mathcal{O}_L$ is finitely generated (@thm:nfld-integral-basis), so $B$ is a finitely generated $A$-module. It is torsion free, because it lies in the field $L$. So it is free (A4, @cor:snf-torsion-free). A basis of $B$ over $A$ is independent over $K$. It spans $L$ over $K$, because every element of $L$ is an integer of $L$ divided by a positive integer (@prop:nfld-fractions). So it has $n$ elements. Hence $B/\mathfrak{p}B$ is a vector space of dimension $n$ over $A/\mathfrak{p}A$.

*Step 2: localization does not change the quotients.* We show that the map $\mathcal{O}_L/\mathfrak{p}\mathcal{O}_L \to B/\mathfrak{p}B$ is an isomorphism. Let $y \in \mathcal{O}_L$ and $s \in S$. Since $\mathfrak{p}$ is maximal, there is $t \in \mathcal{O}_K$ with $1 - st \in \mathfrak{p}$. Then $y/s - ty = (1 - st)y/s$ is in $\mathfrak{p}B$, so the map is surjective. Now let $y \in \mathcal{O}_L \cap \mathfrak{p}B$. Then $sy \in \mathfrak{p}\mathcal{O}_L$ for some $s \in S$, and with $t$ as before $y = t(sy) + (1 - st)y$ is in $\mathfrak{p}\mathcal{O}_L$. So the map is injective. In the same way $k = \mathcal{O}_K/\mathfrak{p}$ is isomorphic to $A/\mathfrak{p}A$. So
$$ \dim_k \mathcal{O}_L/\mathfrak{p}\mathcal{O}_L = n . $$ {#eq:ramk-dimension}

*Step 3: the other count.* By the Chinese remainder theorem (A4, @thm:rcrt-crt),
$$ \mathcal{O}_L/\mathfrak{p}\mathcal{O}_L \cong \mathcal{O}_L/\mathfrak{P}_1^{e_1} \times \dots \times \mathcal{O}_L/\mathfrak{P}_g^{e_g} . $$ {#eq:ramk-crt}
Let $\mathfrak{P}$ be one of the $\mathfrak{P}_i$, with exponent $e$ and residue degree $f$. The ring $\mathcal{O}_L/\mathfrak{P}^e$ has the chain of subspaces $\mathfrak{P}^j/\mathfrak{P}^e$ for $j = 0, \dots, e$. We claim that for each $j \geq 0$
$$ \mathfrak{P}^j/\mathfrak{P}^{j+1} \cong \mathcal{O}_L/\mathfrak{P} \quad \text{as } \mathcal{O}_L\text{-modules}. $$ {#eq:ramk-graded}
Choose $\alpha \in \mathfrak{P}^j$ with $\alpha \notin \mathfrak{P}^{j+1}$, and send $x \in \mathcal{O}_L$ to the coset of $\alpha x$. The image of the map comes from the ideal $\alpha\mathcal{O}_L + \mathfrak{P}^{j+1}$. Its exponent at $\mathfrak{P}$ is $j$ and its other exponents are $0$, so it is $\mathfrak{P}^j$, and the map is surjective. The kernel consists of the $x$ with $v_{\mathfrak{P}}(\alpha x) \geq j + 1$, that is, of $\mathfrak{P}$. This proves the claim. So each of the $e$ steps of the chain has dimension $f$ over $k$, and $\dim_k \mathcal{O}_L/\mathfrak{P}^e = ef$. Now @eq:ramk-dimension and @eq:ramk-crt give the theorem.
:::

::: corollary cor:ramk-norm-extension (The norm of an extended ideal)
Let $\mathfrak{a}$ be a nonzero ideal of $\mathcal{O}_K$. Then $\operatorname{N}(\mathfrak{a}\mathcal{O}_L) = (\operatorname{N}\mathfrak{a})^{[L : K]}$.
:::

::: proof
Both sides are multiplicative in $\mathfrak{a}$ (@thm:idfn-norm-multiplicative), so let $\mathfrak{a} = \mathfrak{p}$ be a prime. Then the left side is $\prod \operatorname{N}\mathfrak{P}_i^{e_i} = \prod (\operatorname{N}\mathfrak{p})^{e_if_i}$. Use @eq:ramk-fundamental.
:::

::: lean cor:ramk-norm-extension
:::

## The names of the shapes

::: definition def:ramk-splitting (Split, inert, ramified)
Let $\mathfrak{p}$ be a prime of $K$, and let $e_i$, $f_i$ and $g$ be as in @thm:ramk-fundamental.

1. $\mathfrak{p}$ is a **prime that splits completely** in $L$ if $g = [L : K]$. Then all $e_i$ and $f_i$ are $1$.
2. $\mathfrak{p}$ is an **inert prime** in $L$ if $\mathfrak{p}\mathcal{O}_L$ is a prime of $L$. Then $g = 1$, $e_1 = 1$ and $f_1 = [L : K]$.
3. $\mathfrak{p}$ is a **ramified prime** in $L$ if some $e_i$ is greater than $1$, and it is *unramified* in $L$ if all $e_i$ are $1$.
4. $\mathfrak{p}$ is *totally ramified* in $L$ if $g = 1$ and $e_1 = [L : K]$. Then $f_1 = 1$.
:::

::: lean def:ramk-splitting
:::

In a quadratic field these cases cover every $p$. The sum of the $e_if_i$ is $2$, so $p$ splits completely, is inert, or is totally ramified. The rule for $\mathbb{Z}[\sqrt{-5}]$ in A7, @prop:dede-quadratic-primes, now reads: $2$ and $5$ ramify, $3$ and $7$ split completely, and $11$ is inert (@fig:ramk-spec).

::: figure fig:ramk-spec {fig=t2-ramk-spec width=0.95}
The primes of $\mathbb{Z}[\sqrt{-5}]$ over $2$, $3$, $5$, $7$ and $11$. Over $2$ and $5$ the two sheets touch, and there is one prime with $e = 2$. Over $3$ and $7$ there are two primes with $e = f = 1$. Over $11$ the sheets also join, in one large point, but there $e = 1$: it is the prime $(11)$ with $f = 2$.
:::

A field of degree $3$ has more shapes, and three of them are in @fig:ramk-efg. The next section shows how to find them. Over $5$ there are two primes with different residue degrees. So $5$ is neither inert nor does it split completely.

::: figure fig:ramk-efg {fig=t2-ramk-efg width=0.95}
The primes over $5$, $7$ and $31$ in $K = \mathbb{Q}(\sqrt[3]{2})$. All are unramified, and each branch carries the residue degree $f$. In every tree the numbers $f$ add to $[K : \mathbb{Q}] = 3$.
:::

::: pitfall pit:ramk-relative
The words belong to an extension and not to a prime. The prime $2$ is inert in $\mathbb{Q}(\sqrt5)$, it splits completely in $\mathbb{Q}(\sqrt{-7})$, and it is ramified in $\mathbb{Q}(i)$. Also, a ramified prime need not be totally ramified. Over a ramified $p$ there can be a prime with $e = 2$ beside one with $e = 1$, as we will see for $p = 503$ in @sec:ramk-discriminant.
:::

::: check chk:ramk-efg
1. A prime $\mathfrak{p}$ is unramified in an extension of degree $4$. List the possible residue degrees $f_1 \leq \dots \leq f_g$.
2. Let $[L : K] = 5$ and let $\mathfrak{p}$ have exactly two primes over it, with $f_1 = f_2 = 1$. What are the possible pairs $(e_1, e_2)$? Is $\mathfrak{p}$ ramified?
3. Let $p$ split completely in $L$, and let $K \subseteq L$. Use @eq:ramk-tower-ef to show that $p$ splits completely in $K$.
:::
