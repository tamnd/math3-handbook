---
title: From local to global
---

Now let $E/F$ be an extension of number fields. For a prime $\mathfrak{P}$ of $E$ over the prime $\mathfrak{p}$ of $F$ let $E_\mathfrak{P}$ and $F_\mathfrak{p}$ be the completions, with the rings of integers $\mathcal{O}_\mathfrak{P}$ and $\mathcal{O}_\mathfrak{p}$. T2 defined the different $\mathfrak{D}_{E/F}$ with the traces of $E/F$ (@def:ramk-different). We show that its exponent at $\mathfrak{P}$ depends only on the extension $E_\mathfrak{P}/F_\mathfrak{p}$.

::: theorem thm:ldif-local-global (The different is local) {lean="none: Mathlib has the different, but not its compatibility with completion"}
1. For each prime $\mathfrak{P}$ of $E$ the exponent of $\mathfrak{P}$ in $\mathfrak{D}_{E/F}$ is $d(E_\mathfrak{P}/F_\mathfrak{p})$. That is, $\mathfrak{D}_{E/F}\mathcal{O}_\mathfrak{P} = \mathfrak{D}_{E_\mathfrak{P}/F_\mathfrak{p}}$.
2. For $F = \mathbb{Q}$ we have
$$ \lvert d_E \rvert = \prod_p p^{s_p} , \qquad s_p = \sum_{\mathfrak{P} \mid p} f(\mathfrak{P}/p)\,d(E_\mathfrak{P}/\mathbb{Q}_p) = \sum_{\mathfrak{P} \mid p} v_p(\mathfrak{d}_{E_\mathfrak{P}/\mathbb{Q}_p}) . $$ {#eq:ldif-local-global}
:::

::: proof
*Part 1.* Let $\mathfrak{P}^m$ be the power of $\mathfrak{P}$ in $\mathfrak{D}_{E/F}$, and $d = d(E_\mathfrak{P}/F_\mathfrak{p})$. We use that the trace of $E/F$ is the sum of the local traces: $\operatorname{Tr}_{E/F}(z) = \sum_{\mathfrak{Q} \mid \mathfrak{p}} \operatorname{Tr}_{E_\mathfrak{Q}/F_\mathfrak{p}}(z)$ for $z \in E$ (@cor:lext-local-norm).

*$m \leq d$.* The ideal $\mathfrak{D}_{E/F}^{-1} = \mathcal{O}_E^\vee$ has an element $x$ with $v_\mathfrak{P}(x) = -m$. We show that $x$ is in the dual of $\mathcal{O}_\mathfrak{P}$. Let $y \in \mathcal{O}_\mathfrak{P}$. By @prop:dede-crt there is a $z \in \mathcal{O}_E$ that is near to $y$ in $E_\mathfrak{P}$ and near to $0$ in $E_\mathfrak{Q}$ for each other $\mathfrak{Q} \mid \mathfrak{p}$. We choose it so near that $x(z - y)$ is in $\mathcal{O}_\mathfrak{P}$ and $xz$ is in $\mathcal{O}_\mathfrak{Q}$ for all these $\mathfrak{Q}$. Then
$$ \operatorname{Tr}_{E_\mathfrak{P}/F_\mathfrak{p}}(xy) = \operatorname{Tr}_{E/F}(xz) - \operatorname{Tr}_{E_\mathfrak{P}/F_\mathfrak{p}}(x(z - y)) - \sum_{\mathfrak{Q} \neq \mathfrak{P}} \operatorname{Tr}_{E_\mathfrak{Q}/F_\mathfrak{p}}(xz) . $$
All terms on the right are in $\mathcal{O}_\mathfrak{p}$, the first one because $x \in \mathcal{O}_E^\vee$.

*$d \leq m$.* By @prop:dede-crt there is an $x \in \mathfrak{P}^{-d}$ with $v_\mathfrak{P}(x) = -d$. Then $v_\mathfrak{Q}(x) \geq 0$ for all other primes $\mathfrak{Q}$ of $E$. Let $y \in \mathcal{O}_E$. At a prime $\mathfrak{q}$ of $F$ the element $\operatorname{Tr}_{E/F}(xy)$ is a sum of local traces. Those at $\mathfrak{Q} \neq \mathfrak{P}$ are integral because $xy$ is. The one at $\mathfrak{P}$ is integral because $x$ is in the dual of $\mathcal{O}_\mathfrak{P}$. So $\operatorname{Tr}_{E/F}(xy)$ is integral at each prime of $F$, that is, it lies in $\mathcal{O}_F$. Hence $x \in \mathcal{O}_E^\vee = \mathfrak{D}_{E/F}^{-1}$, and $-d \geq -m$.

*Part 2.* By @thm:ramk-different-norm $\lvert d_E \rvert$ is the norm of $\mathfrak{D}_{E/\mathbb{Q}}$. The norm of $\mathfrak{P}$ is $p^{f(\mathfrak{P}/p)}$. This gives the first formula for $s_p$, and the second one is part 1 of @prop:ldif-rules.
:::

The theorem turns each result on complete fields into a result on number fields. For example, @thm:ldif-exponent says that the exponent of $\mathfrak{P}$ in the different of a number field is at most $e - 1 + e\,v_p(e)$. T2 had only the lower bound.

To use the theorem we need the completions. If $E = \mathbb{Q}(a)$ and $h(x)$ is the minimal polynomial of $a$, they come from the factors of $h(x)$ over $\mathbb{Q}_p$. The polynomial also gives an upper bound for the exponent.

::: corollary cor:ldif-factors (Factors of the polynomial) {lean="none: the proof needs the local form of the different, which Mathlib does not have"}
Let $a \in \mathcal{O}_E$ with $E = \mathbb{Q}(a)$, and let $h = h_1 \cdots h_g$ be the factorization of its minimal polynomial into monic irreducible polynomials over $\mathbb{Q}_p$. Let $L_j = \mathbb{Q}_p[x]/(h_j)$. Then
$$ v_p(d_E) = \sum_{j = 1}^g v_p(\mathfrak{d}_{L_j/\mathbb{Q}_p}) , \qquad v_p(\operatorname{disc}h) = \sum_{j = 1}^g v_p(\operatorname{disc}h_j) + 2\sum_{i < j} v_p(\operatorname{Res}(h_i, h_j)) . $$ {#eq:ldif-factors}
Here $\operatorname{Res}(h_i, h_j)$ is the [[resultant]] of the two polynomials.
:::

::: proof
The first formula is the theorem, because the $L_j$ are the completions of $E$ over $p$ (@thm:lext-tensor). For the second write $\operatorname{disc}h$ as the product of all $(\alpha - \beta)^2$ over the pairs of roots of $h(x)$. The pairs inside one factor $h_j(x)$ give $\operatorname{disc}h_j$. The pairs with one root in $h_i(x)$ and one in $h_j(x)$ give $\operatorname{Res}(h_i, h_j)^2$.
:::

By @thm:nrmd-index $\operatorname{disc}h$ is $d_E$ times the square of a whole number. So $v_p(\operatorname{disc}h) - v_p(d_E)$ is even and not negative.

So a prime can divide $\operatorname{disc}h$ too often for two reasons. The ring $\mathbb{Z}_p[x]/(h_j)$ of one factor can be too small, or roots of different factors can be near to each other.

::: example ex:ldif-cube-root-ten (All primes of $\mathbb{Q}(\sqrt[3]{10})$)
For $p = 2$ and $p = 5$ there is one place with $e = 3$ and $f = 1$. It is tame, so $d = 2$. For $p = 3$ the places have $e = 1$ and $e = 2$. Both are tame, with $d = 0$ and $d = 1$. For $p = 7$ there is one place with $f = 3$ and $d = 0$. @fig:ldif-local-global shows these places. So $\lvert d_E \rvert = 2^2 \cdot 3 \cdot 5^2 = 300$. No derivative and no integral basis was necessary, only $e$ and $f$.
:::

::: figure fig:ldif-local-global {fig=t5-ldif-local-global width=0.95}
The places of $E = \mathbb{Q}(\sqrt[3]{10})$ over $2$, $3$, $5$ and $7$. Each box is a completion with its numbers $e$, $f$ and $d$. The width is the degree $ef$. The sum of the numbers $f \cdot d$ in a row is the exponent of $p$ in $d_E = -300$.
:::

::: example ex:ldif-dedekind (Dedekind's cubic field)
Chapter 3 began with $P(x) = x^3 + x^2 - 2x + 8$, with the discriminant $-2012 = -4 \cdot 503$. Is the factor $4$ a part of $d_E$ for the field $E$ of a root? Over $\mathbb{Q}_2$ the polynomial has three roots, with the valuations $0$, $1$ and $2$. So all completions over $2$ are $\mathbb{Q}_2$, and the exponent of $2$ in $d_E$ is $0$. The factor $4$ comes from the two even roots. Their difference has the valuation $1$, and its square is $4$ times a unit.

The prime $503$ divides $\operatorname{disc}P$ once. The exponents of $503$ in $\operatorname{disc}P$ and in $d_E$ differ by an even number, so $503$ divides $d_E$ once. Hence $\lvert d_E \rvert = 503$. In T2 this needed the integral basis of Dedekind.
:::

::: example ex:ldif-sextic (The splitting field of $x^3 - 2$)
Let $E = \mathbb{Q}(\zeta_3, \sqrt[3]2)$, of degree $6$. Over $3$ there is one place with $e = 6$, because the completion of @ex:lunr-splitting has the degree $6$. By @ex:ldif-hilbert its exponent is $d = 7$, from the breaks $0$ and $1$. Over $2$ there is one place with $e = 3$ and $f = 2$. It is tame, so $d = 2$ and $s_2 = 2 \cdot 2 = 4$. All other primes are unramified, since they do not divide the discriminants of $x^3 - 2$ and $x^2 + x + 1$. So
$$ \lvert d_E \rvert = 2^4 \cdot 3^7 = 34992 . $$
$E$ has three pairs of complex embeddings and no real one, so $d_E = -34992$ by @prop:nrmd-sign.
:::

::: pitfall pit:ldif-global (The exponent of the discriminant is a sum)
The exponent of $p$ in $d_E$ is not the exponent of one local different. All places over $p$ count, and each of them with the factor $f$. For Galois fields all places over $p$ have the same $e$, $f$ and $d$, and the exponent is $\frac{[E : \mathbb{Q}]}e \cdot d$. For @ex:ldif-sextic and $p = 2$ this is $\frac63 \cdot 2 = 4$.
:::

::: check chk:ldif-local-global
1. Find the discriminant of $\mathbb{Q}(i, \sqrt5)$ from the completions over $2$ and $5$.
2. The polynomial $x^3 - x - 2$ has the discriminant $-104$. Find $d_E$ for the field $E$ of a root.
3. Let $E$ be generated by a root of $h(x)$, with $h(x) \equiv (x - 1)^2(x - 2) \pmod p$ and $v_p(\operatorname{disc}h) = 1$. What are the places of $E$ over $p$, for odd $p$?
:::
