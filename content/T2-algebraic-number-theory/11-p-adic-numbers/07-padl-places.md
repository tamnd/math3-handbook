---
title: The places of a number field
---

Let $K$ be a number field of degree $n$. Which absolute values does $K$ have?

## The completion at a prime

Let $\mathfrak{p}$ be a prime of $K$ over $p$, with ramification index $e$ and residue degree $f$. For $x \in K^\times$ let $v_{\mathfrak{p}}(x)$ be the exponent of $\mathfrak{p}$ in the ideal $(x)$. This is a discrete valuation, and its ring is the localization of $\mathcal{O}_K$ at $\mathfrak{p}$ (A7, @prop:dede-local and @eq:dede-ideal-valuation). So
$$ \lvert x \rvert_{\mathfrak{p}} = (\operatorname{N}\mathfrak{p})^{-v_{\mathfrak{p}}(x)} $$ {#eq:padl-prime-value}
is a nonarchimedean absolute value on $K$. Let $K_{\mathfrak{p}}$ be the completion, a field by @lem:padl-completion, and let $\mathcal{O}_{\mathfrak{p}}$ be its closed unit ball. We fix $\pi \in \mathcal{O}_K$ with $v_{\mathfrak{p}}(\pi) = 1$. As for $\mathbb{Z}_p$, the ring $\mathcal{O}_{\mathfrak{p}}$ is a discrete valuation ring with uniformizer $\pi$.

For $x \in \mathbb{Q}$ we have $v_{\mathfrak{p}}(x) = e\,v_p(x)$ and $\operatorname{N}\mathfrak{p} = p^f$, so $\lvert x \rvert_{\mathfrak{p}} = \lvert x \rvert_p^{ef}$. Hence the closure of $\mathbb{Q}$ in $K_{\mathfrak{p}}$ is $\mathbb{Q}_p$.

::: theorem thm:padl-local-degree (The local degree) {lean="none: the local degree as e times f needs the completion at a prime as a field extension of the p-adic numbers, and Mathlib has the adic completion but not this degree"}
The field $K_{\mathfrak{p}}$ is an extension of $\mathbb{Q}_p$ of degree $ef$. The ring $\mathcal{O}_{\mathfrak{p}}$ is a free $\mathbb{Z}_p$-module of rank $ef$, and it is the integral closure of $\mathbb{Z}_p$ in $K_{\mathfrak{p}}$.
:::

::: proof
*The residue field.* Let $x \in \mathcal{O}_{\mathfrak{p}}$. There is $y \in K$ with $x - y \in \pi\mathcal{O}_{\mathfrak{p}}$. Then $v_{\mathfrak{p}}(y) \geq 0$, so $y = a/s$ with $a, s \in \mathcal{O}_K$ and $s \notin \mathfrak{p}$. Since $\mathfrak{p}$ is maximal, there is $t \in \mathcal{O}_K$ with $st - 1 \in \mathfrak{p}$, and $x - at \in \pi\mathcal{O}_{\mathfrak{p}}$. So $\mathcal{O}_{\mathfrak{p}}/\pi\mathcal{O}_{\mathfrak{p}} = \mathcal{O}_K/\mathfrak{p}$, a field with $p^f$ elements. Let $w_1, \dots, w_f \in \mathcal{O}_K$ give a basis of it over $\mathbb{F}_p$. We show that the $ef$ products $w_i\pi^j$ with $0 \leq j < e$ are a basis of $\mathcal{O}_{\mathfrak{p}}$ over $\mathbb{Z}_p$.

*They span.* Every $x \in \mathcal{O}_{\mathfrak{p}}$ is $\sum_i a_iw_i + \pi x'$ with $a_i \in \{0, \dots, p - 1\}$ and $x' \in \mathcal{O}_{\mathfrak{p}}$. We do the same with $x'$, and so on for $e$ steps. Since $\pi^e$ is $p$ times a unit, $x = y_0 + px_1$, where $y_0$ is a combination of the products with coefficients in $\{0, \dots, p - 1\}$. We repeat this with $x_1$ and get $x = y_0 + py_1 + p^2y_2 + \cdots$. The coefficient of each product is a $p$-adic expansion, so it is in $\mathbb{Z}_p$.

*They are independent.* Let $s_j = \sum_i a_{ij}w_i$ with $a_{ij} \in \mathbb{Q}_p$, not all $0$ for this $j$, and let $m = \min_i v_p(a_{ij})$. The coefficients of $p^{-m}s_j$ are in $\mathbb{Z}_p$ and not all divisible by $p$. So $p^{-m}s_j$ is a unit, and $v_{\mathfrak{p}}(s_j\pi^j) = em + j$. For different $j$ these values are different modulo $e$. So a sum of such terms has exactly one largest term, and by @eq:padl-isosceles it is not $0$.

*The field and the integral closure.* Every $x \in K_{\mathfrak{p}}$ is $p^{-k}$ times an element of $\mathcal{O}_{\mathfrak{p}}$ for some $k$. So the products are a basis of $K_{\mathfrak{p}}$ over $\mathbb{Q}_p$. The elements of $\mathcal{O}_{\mathfrak{p}}$ are integral over $\mathbb{Z}_p$, because this module is finitely generated. Conversely let $x^k = c_{k - 1}x^{k - 1} + \dots + c_0$ with $c_i \in \mathbb{Z}_p$. If $\lvert x \rvert_{\mathfrak{p}} > 1$, the left side is larger than each term on the right. So $\lvert x \rvert_{\mathfrak{p}} \leq 1$.
:::

## Factors over $\mathbb{Q}_p$

The theorem of Kummer and Dedekind factors a polynomial modulo $p$, and it leaves out the primes that divide the index. Over $\mathbb{Q}_p$ there is no exception.

::: theorem thm:padl-factors (Primes as factors) {lean="none: the proof uses the formula for the local degree, which Mathlib does not have"}
Let $K = \mathbb{Q}(a)$, let $h(x)$ be the minimal polynomial of $a$ over $\mathbb{Q}$, and let $p$ be a prime number. For each prime $\mathfrak{p}$ of $K$ over $p$ let $h_{\mathfrak{p}}(x)$ be the minimal polynomial of $a \in K_{\mathfrak{p}}$ over $\mathbb{Q}_p$. Then
$$ h(x) = \prod_{\mathfrak{p} \mid p} h_{\mathfrak{p}}(x) . $$ {#eq:padl-factors}
The factors are different and irreducible, and $h_{\mathfrak{p}}(x)$ has the degree $e(\mathfrak{p}/p)f(\mathfrak{p}/p)$.
:::

::: proof
The basis $w_i\pi^j$ lies in $K = \mathbb{Q}(a)$. So $K_{\mathfrak{p}} = \mathbb{Q}_p(a)$, and the degree of $h_{\mathfrak{p}}(x)$ is $ef$. Since $h(a) = 0$, $h_{\mathfrak{p}}(x)$ divides $h(x)$.

Suppose that $h_{\mathfrak{p}}(x) = h_{\mathfrak{q}}(x)$ for two primes. Then an isomorphism $K_{\mathfrak{p}} \to K_{\mathfrak{q}}$ over $\mathbb{Q}_p$ sends $a$ to $a$. It is the identity on $K$, and it maps $\mathcal{O}_{\mathfrak{p}}$ to $\mathcal{O}_{\mathfrak{q}}$, since both are the integral closure of $\mathbb{Z}_p$. By @prop:dede-crt there is $x \in \mathcal{O}_K$ with $x \equiv 1 \pmod{\mathfrak{p}}$ and $x \in \mathfrak{q}$. Then $1/x$ is in $\mathcal{O}_{\mathfrak{p}}$ and not in $\mathcal{O}_{\mathfrak{q}}$, a contradiction.

So the $h_{\mathfrak{p}}(x)$ are different irreducible factors of $h(x)$. The sum of their degrees is $\sum ef = n$ by @thm:ramk-fundamental, and this is the degree of $h(x)$.
:::

::: example ex:padl-factors (Two cubic fields)
- Let $h(x) = x^3 - 2$ and $p = 5$. Modulo $5$ the number $3$ is a root and $h'(3) = 27$ is a unit. So there is a root $\xi \in \mathbb{Z}_5$, with the digits $3, 0, 2, 2, \dots$, and $h(x) = (x - \xi)(x^2 + \xi x + \xi^2)$. The second factor has the discriminant $-3\xi^2$, and $-3 \equiv 2$ is not a square modulo $5$. So the degrees are $1$ and $2$, as for the primes over $5$ in @ex:ramk-cbrt2.
- Dedekind's field, where $2$ splits completely, has $h(x) = x^3 - x^2 - 2x - 8$ and an even index for every generator (@prop:ramk-no-power-basis). Modulo $2$ we have $h(x) \equiv x^2(x + 1)$, and this does not show the primes. For $a = 4, 6, 7$ we have $\lvert h(a) \rvert_2 < \lvert h'(a) \rvert_2^2$. So @thm:padl-hensel gives three roots in $\mathbb{Z}_2$, congruent to $20, 22, 23$ modulo $32$.
:::

## All places

An embedding $\sigma \colon K \to \mathbb{C}$ gives the absolute value $\lvert \sigma(x) \rvert$, and the conjugate embedding gives the same one. For the product formula we set $\lvert x \rvert_\sigma = \lvert \sigma(x) \rvert$ for a real $\sigma$ and $\lvert x \rvert_\sigma = \lvert \sigma(x) \rvert^2$ for a complex one. The square is not an absolute value (@pit:padl-square), but it counts both conjugate embeddings.

::: theorem thm:padl-places (The places of $K$ and the product formula) {lean="none: this library has the product formula, but not the list of all places"}
1. Every nontrivial absolute value on $K$ is equivalent to $\lvert x \rvert_{\mathfrak{p}}$ for one prime $\mathfrak{p}$, or to $\lvert \sigma(x) \rvert$ for one embedding $\sigma$, which is unique up to conjugation.
2. Let $x \in K^\times$. Then $\lvert x \rvert_v = 1$ for all but finitely many places $v$, and $\prod_v \lvert x \rvert_v = 1$. Here $v$ runs through the primes and through the embeddings up to conjugation.
:::

::: proof
1. *Nonarchimedean case.* Let $\lVert x \rVert$ be the absolute value. We have $\lVert x \rVert \leq 1$ for $x \in \mathcal{O}_K$, as for the integral closure in @thm:padl-local-degree. So $\mathfrak{p} = \{x \in \mathcal{O}_K : \lVert x \rVert < 1\}$ is a prime ideal. It is not $0$, because the absolute value is not trivial. If $v_{\mathfrak{p}}(x) = 0$, then $x = a/s$ with $a, s \in \mathcal{O}_K \setminus \mathfrak{p}$, and $\lVert x \rVert = 1$. So $\lVert x \rVert = \lVert \pi \rVert^{v_{\mathfrak{p}}(x)}$ for all $x \in K^\times$, a power of $\lvert x \rvert_{\mathfrak{p}}$. The absolute value determines $\mathfrak{p}$.

    *Archimedean case.* By @prop:padl-nonarchimedean some integer has $\lVert m \rVert > 1$. So $\lVert x \rVert = \lvert x \rvert_\infty^s$ on $\mathbb{Q}$ by @thm:padl-ostrowski. The completion of $K$ contains the closure $\mathbb{R}$ of $\mathbb{Q}$. Let $K = \mathbb{Q}(a)$. The field $\mathbb{R}(a)$ is algebraic over $\mathbb{R}$, so we can identify it with $\mathbb{R}$ or $\mathbb{C}$, and this gives an embedding $\sigma$ of $K$. Let $z \in \mathbb{R}(a)$ with $\lvert z \rvert = 1$. Every power is $z^k = u + iv$ with $\lvert u \rvert, \lvert v \rvert \leq 1$, and $\lVert i \rVert = 1$. So $\lVert z \rVert^k \leq 2$ for all $k \in \mathbb{Z}$, and $\lVert z \rVert = 1$. A general $z \neq 0$ is $\lvert z \rvert$ times such a number. Hence $\lVert x \rVert = \lvert \sigma(x) \rvert^s$ on $K$.

    *Uniqueness.* Let $\lvert \sigma(x) \rvert = \lvert \tau(x) \rvert^s$ for all $x \in K$. With $x = 2$ we get $s = 1$. We compare $\lvert \sigma(a + 1) \rvert^2$ and $\lvert \tau(a + 1) \rvert^2$ and see that $\sigma(a)$ and $\tau(a)$ have the same real part. So they are equal or conjugate.
2. It is enough to take $x \in \mathcal{O}_K$, since every element of $K^\times$ is a quotient of such elements. Only the primes that divide $(x)$ have $\lvert x \rvert_{\mathfrak{p}} \neq 1$. The norm of ideals is multiplicative (@thm:idfn-norm-multiplicative). So the product over all primes is $1/\operatorname{N}(x\mathcal{O}_K)$, and this is $1/\lvert \operatorname{N}(x) \rvert$ by @prop:idfn-norm-principal. The product over the embeddings is $\lvert \operatorname{N}(x) \rvert$ by @prop:nrmd-embeddings.
:::

So the places of $K$ lie over the places of $\mathbb{Q}$, and over each of them the local degrees have the sum $n$ (@fig:padl-places). For $\infty$ this is $r_1 + 2r_2 = n$ with $r_1$ real embeddings and $r_2$ pairs of complex ones.

::: figure fig:padl-places {fig=t2-padl-places width=0.95}
The places of $\mathbb{Q}(\sqrt[3]2)$ over the places $2, 3, 5, 7, 31, \infty$ of $\mathbb{Q}$. Each box has the local degree as its width, so all columns have the width $3$.
:::

::: check chk:padl-places
1. Let $K = \mathbb{Q}(i)$ and $x = 2 + i$. Find all places with $\lvert x \rvert_v \neq 1$, and check the product formula.
2. How many factors does $x^2 + 1$ have over $\mathbb{Q}_2$, $\mathbb{Q}_3$, $\mathbb{Q}_5$?
3. Which degrees do the irreducible factors of $x^4 + 1$ over $\mathbb{Q}_3$ and over $\mathbb{Q}_{17}$ have?
:::
