---
title: Artinian means Noetherian of dimension 0
---

Both directions of the main theorem rest on one lemma about a chain of ideals whose factors are vector spaces. A vector space $V$ over a field has a rising and a falling chain of subspaces that never stop when $\dim V = \infty$. Pick independent vectors $v_1, v_2, \dots$ and use the spans of $v_1, \dots, v_n$, and of $v_{n + 1}, v_{n + 2}, \dots$. When $\dim V = n$ is finite, $V$ has length $n$ (A6, @prop:flen-vector-space). So a vector space satisfies either chain condition exactly when its dimension is finite.

::: lemma lem:nart-chain-length (A product of maximal ideals equal to zero)
Let $A$ be a ring with maximal ideals $\mathfrak{m}_1, \dots, \mathfrak{m}_n$, not necessarily distinct, such that $\mathfrak{m}_1 \mathfrak{m}_2 \cdots \mathfrak{m}_n = 0$. Then $A$ is Noetherian exactly when $A$ is Artinian, and in that case $A$ has finite length.
:::

::: proof
Put $I_0 = A$ and $I_j = \mathfrak{m}_1 \cdots \mathfrak{m}_j$, so that
$$ A = I_0 \supseteq I_1 \supseteq \dots \supseteq I_n = 0 . $$ {#eq:nart-chain}
The factor $V_j = I_{j - 1}/I_j$ is an $A$-module killed by $\mathfrak{m}_j$, so it is a vector space over the field $A/\mathfrak{m}_j$. Its $A$-submodules are its subspaces, so $V_j$ is a Noetherian $A$-module exactly when it is an Artinian one, exactly when its dimension is finite. By A6, @prop:flen-extension, applied to $I_j \subseteq I_{j - 1}$ for $j = n, n - 1, \dots, 1$, the ring $A$ is Noetherian exactly when every $V_j$ is. In the same way $A$ is Artinian exactly when every $V_j$ is. So the two conditions agree. A module that is Noetherian and Artinian has finite length (A6, @thm:flen-finite-length).
:::

::: lean lem:nart-chain-length
:::

For $\mathbb{Z}/12$ the chain @eq:nart-chain with $\mathfrak{m}_1 = \mathfrak{m}_2 = (2)$ and $\mathfrak{m}_3 = (3)$ is @eq:nart-chain-z12 read from the top. Its factors are $\mathbb{Z}/2$, $\mathbb{Z}/2$, $\mathbb{Z}/3$, each of dimension $1$ over its field. For $k[x]/(x^3)$ the chain is $A \supseteq (x) \supseteq (x^2) \supseteq 0$, a composition series with three factors equal to $k$ (@fig:nart-length).

::: figure fig:nart-length {fig=a7-nart-length width=0.65}
A composition series of $A = k[x]/(x^3)$. Each box is an ideal with a basis of monomials, and each arrow drops one monomial. So each factor is a copy of $k$, and $\ell(A) = 3$.
:::

::: theorem thm:nart-akizuki (Akizuki's theorem)
A ring $A$ is Artinian exactly when it is Noetherian and every prime ideal of $A$ is maximal. For $A \neq 0$ the second condition says that $\dim A = 0$.
:::

::: proof
Let $A$ be Artinian. Every prime is maximal by @prop:nart-primes-maximal. By @cor:nart-artinian-radical there are finitely many maximal ideals with $(\mathfrak{m}_1 \cdots \mathfrak{m}_r)^N = 0$. This is a product of $rN$ maximal ideals equal to $0$, so $A$ is Noetherian by @lem:nart-chain-length.

Conversely, let $A \neq 0$ be Noetherian with every prime maximal. By @sec:prsp-noetherian, $A$ has finitely many minimal primes $\mathfrak{m}_1, \dots, \mathfrak{m}_r$, and they are maximal. Every maximal ideal contains a minimal prime by @prop:prsp-minimal-exist, so it is one of the $\mathfrak{m}_i$. With $I = 0$, @eq:prsp-radical-minimal gives $\operatorname{nil}(A) = \mathfrak{m}_1 \cap \dots \cap \mathfrak{m}_r$. It is nilpotent by @prop:nart-radical-power, say $\operatorname{nil}(A)^N = 0$. Then $(\mathfrak{m}_1 \cdots \mathfrak{m}_r)^N = 0$, and @lem:nart-chain-length shows that $A$ is Artinian.
:::

::: lean thm:nart-akizuki
:::

This keeps the promise of A4, @sec:noeth-artinian: an Artinian ring is Noetherian. For the first half of the proof one can also quote the Hopkins-Levitzki theorem of A6, which holds for rings that are not commutative (A6, @thm:jrad-hopkins-levitzki). It gives more: an Artinian ring has finite length as a module over itself, and so has every finitely generated module over it.

The second half fails for rings that are not commutative. The first Weyl algebra over $\mathbb{Q}$ is Noetherian and simple, so $(0)$ is its only prime and is maximal, but it is not Artinian. It also fails without the Noetherian condition. The ring $k[x_1, x_2, \dots]/(x_1^2, x_2^2, \dots)$ has dimension $0$ and is not Artinian.

::: example ex:nart-akizuki-tests (Testing with the theorem)
1. $k[x, y]/(x^2, xy)$ is Noetherian. Its primes contain $x$, so they match the primes of $k[y]$, and $(x) \subsetneq (x, y)$ is a chain of length $1$. So it is not Artinian. This is the line with an embedded point of @ex:prsp-embedded (@exr:nart-embedded).
2. $\mathbb{Z}[x]/(4, x^2)$ is Noetherian, and its primes contain $2$ and $x$, so $(2, x)$ is its only prime. So it is Artinian, with $16$ elements.
3. $(\mathbb{Z}/12)[x]$ is Noetherian, and $(2) \subsetneq (2, x)$ is a chain of primes. So its dimension is at least $1$, and it is not Artinian.
:::

::: check chk:nart-akizuki
1. Write down the chain @eq:nart-chain for $\mathbb{Z}/360$ and its factors.
2. Is $\mathbb{Z}_{(p)}/(p^n)$ Artinian? What is its length?
3. Which step of the proof of @thm:nart-akizuki fails for $k[x_1, x_2, \dots]/(x_1^2, x_2^2, \dots)$?
:::
