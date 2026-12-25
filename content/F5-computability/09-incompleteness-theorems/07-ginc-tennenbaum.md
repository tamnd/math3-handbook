---
title: Tennenbaum's theorem
---

Countable nonstandard models of $\mathsf{PA}$ exist (@thm:pa-nonstandard-exists), and each has a copy whose universe is $\mathbb{N}$. F2 stated that none of them can be computed (@thm:pa-tennenbaum). This is **Tennenbaum's theorem**, and this section proves it for addition. The proof is an inseparable pair coded into one nonstandard element.

Let $p_x$ be the $x$-th prime, with $p_0 = 2$. Its graph is definable, and $\mathsf{PA}$ proves the facts about primes used below: division with remainder (@prop:pa-division), and the lemma of Euclid that a prime dividing a product divides a factor. Let $\varphi(x)$ be a formula, possibly with parameters. By induction on $N$, $\mathsf{PA}$ proves that some $a$ has $p_x \mid a \leftrightarrow (x < N \wedge \varphi(x))$ for all $x$. For $N = 0$ take $a = 1$. For the step keep $a$ when $\varphi(N)$ fails, and take $a \cdot p_N$ when it holds: by Euclid's lemma, $p_x \mid a \cdot p_N$ exactly when $p_x \mid a$ or $x = N$.

::: theorem thm:ginc-tennenbaum (Tennenbaum's theorem) {lean="none: the proof needs the coding of finite sets inside a nonstandard model, and it is long"}
Let $\mathfrak{M}$ be a nonstandard model of $\mathsf{PA}$ whose universe is $\mathbb{N}$. Then the addition $+^{\mathfrak{M}}$ is not computable.
:::

::: proof
Let $A$ and $B$ be the recursively inseparable sets of @thm:cenum-inseparable, defined by $\exists w \, \theta_A(x, w)$ and $\exists w \, \theta_B(x, w)$ with $\theta_A$, $\theta_B$ bounded. Let $\delta(y)$ be the bounded formula
$$ \forall x < y \; \neg \bigl( \exists w < y \; \theta_A(x, w) \wedge \exists w < y \; \theta_B(x, w) \bigr) . $$
For each $n$ the sentence $\delta(\bar{n})$ is true, since $A \cap B = \emptyset$, so $\mathfrak{M} \models \delta(\bar{n})$ by @prop:pa-delta-zero-absolute. By overspill (@thm:pa-overspill), $\mathfrak{M} \models \delta(N)$ for some nonstandard $N$. Take $a \in \mathfrak{M}$ with $p_x \mid a \leftrightarrow (x < N \wedge \exists w < N \, \theta_A(x, w))$ for all $x$, and let $C = \{ n : \mathfrak{M} \models p_{\bar{n}} \mid a \}$.

$C$ separates $A$ from $B$. Let $n \in A$ with the witness $w$. Then $\mathfrak{M} \models \theta_A(\bar{n}, \bar{w})$, and $\bar{n}, \bar{w} < N$ since $N$ is nonstandard, so $n \in C$. Let $n \in B$. In the same way $\mathfrak{M} \models \exists w < N \, \theta_B(\bar{n}, w)$, so $\delta(N)$ forbids $\exists w < N \, \theta_A(\bar{n}, w)$, and $n \notin C$. So $C$ is not decidable.

Now suppose $+^{\mathfrak{M}}$ is computable. The numerals are computable: $\bar{n}^{\mathfrak{M}}$ is a sum of $n$ copies of the fixed number $\bar{1}^{\mathfrak{M}}$. By division in $\mathfrak{M}$, $a = q \cdot \bar{p}_n + r$ with $r < \bar{p}_n$, and $r$ is one of $\bar{0}, \dots, \overline{p_n - 1}$ by @prop:pa-numerals. Here $q \cdot \bar{p}_n$ is the sum of $p_n$ copies of $q$. So the search for $q \in \mathbb{N}$ and $j < p_n$ with $a = q + \dots + q + \bar{j}$, computed with $+^{\mathfrak{M}}$, halts, and $n \in C$ exactly when $j = 0$. This decides $C$, a contradiction.
:::

@fig:ginc-tennenbaum draws the proof. Tennenbaum proved that $\cdot^{\mathfrak{M}}$ is not computable either (@thm:pa-tennenbaum) [@tennenbaum1959]. A second element $b$ codes the $x < N$ with $p_x \nmid a$. For each $n$, exactly one of $a$ and $b$ is a product $\bar{p}_n \cdot c$, and a search with $\cdot^{\mathfrak{M}}$ finds which. The extra work is to reach the numerals $\bar{p}_n$ without $+$ [@kaye1991].

::: figure fig:ginc-tennenbaum {fig=f5-ginc-tennenbaum width=1.0}
A nonstandard model: the standard numbers, then blocks of nonstandard ones. Overspill gives a nonstandard $N$ below which $A$ and $B$ stay disjoint, and one element $a$ codes $A$ below $N$ by the primes that divide it. The standard numbers $n$ with $p_n \mid a$ form a set $C$ that contains $A$ and misses $B$.
:::

The order of a nonstandard model is another matter. Its type is $\mathbb{N}$ followed by $\mathbb{Q}$ copies of $\mathbb{Z}$ (@thm:pa-order-type), and a program can compute an order of this type. So a model can have a computable order, but never a computable addition. Up to isomorphism, the standard model is the only model of $\mathsf{PA}$ that a program can compute.

::: check chk:ginc-tennenbaum
1. Where does the proof use that $N$ is nonstandard?
2. Why is $\bar{n}^{\mathfrak{M}}$ computable from $n$ when $+^{\mathfrak{M}}$ is computable?
3. Is the successor function $S^{\mathfrak{M}}$ computable when $+^{\mathfrak{M}}$ is?
:::
