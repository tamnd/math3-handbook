---
title: Order and symbols
---

A polynomial ring has a degree, and the degree of a product is the sum of the degrees. The Weyl algebra has two such measures. Each one gives a filtration, and in each case the relation $[\partial_i, x_i] = 1$ only changes terms of lower degree. So the top parts of elements multiply as in a polynomial ring in $2n$ variables. This section makes that precise.

## Filtered rings

::: definition def:weya-filtered-ring (Filtered ring) {lean="none: Mathlib has graded rings but no filtered ring with its associated graded ring in this form"}
A filtration of a ring $R$ is a sequence of additive subgroups $F_0 R \subseteq F_1 R \subseteq F_2 R \subseteq \cdots$ with $1 \in F_0 R$, with $F_i R \cdot F_j R \subseteq F_{i+j} R$ for all $i, j$, and with $\bigcup_m F_m R = R$. A ring with a filtration is a **filtered ring**. We set $F_{-1} R = 0$. When $R$ is a $k$-algebra we ask that each $F_m R$ is a subspace.
:::

The associated graded ring collects the layers of a filtration. For $m \geq 0$ let $\operatorname{gr}_m R = F_m R / F_{m-1} R$, and let $\operatorname{gr} R$ be the direct sum of the groups $\operatorname{gr}_m R$. For $u \in F_i R$ and $v \in F_j R$ we set

$$
(u + F_{i-1} R)(v + F_{j-1} R) = uv + F_{i+j-1} R ,
$$ {#eq:weya-graded-product}

and we extend the product to all of $\operatorname{gr} R$ by the distributive law. The product is well defined: if we replace $u$ by $u + s$ with $s \in F_{i-1} R$, the product changes by $sv \in F_{i+j-1} R$, and the same holds for $v$. Associativity and the unit $1 + F_{-1} R$ come from those of $R$. So $\operatorname{gr} R$ is a ring, the associated graded ring of the filtration.

Each nonzero $P \in R$ lies in some $F_m R$. Its degree is the least $d$ with $P \in F_d R$. Its **symbol** is $\sigma(P) = P + F_{d-1} R$ in $\operatorname{gr}_d R$. The symbol is never $0$, because $P \notin F_{d-1} R$.

::: lemma lem:weya-symbol-product (Symbols of products and commutators) {lean="none: Mathlib has no filtered ring with symbols"}
Let $R$ be a filtered ring, and let $P, Q \in R$ be nonzero with degrees $d$ and $e$.

1. If $\sigma(P) \sigma(Q) \neq 0$ in $\operatorname{gr} R$, then $PQ \neq 0$, the degree of $PQ$ is $d + e$, and $\sigma(PQ) = \sigma(P) \sigma(Q)$.
2. If $\operatorname{gr} R$ is commutative, then $[F_i R, F_j R] \subseteq F_{i+j-1} R$ for all $i, j$.
:::

::: proof
(1) By @eq:weya-graded-product, $\sigma(P) \sigma(Q) = PQ + F_{d+e-1} R$. This class is not $0$, so $PQ \notin F_{d+e-1} R$. Since $PQ \in F_{d+e} R$, the degree of $PQ$ is $d + e$ and its symbol is that class. (2) For $u \in F_i R$ and $v \in F_j R$, the class of $uv - vu$ in $\operatorname{gr}_{i+j} R$ is $\bar u \bar v - \bar v \bar u$, where the bars are the classes of $u$ and $v$ in $\operatorname{gr}_i R$ and $\operatorname{gr}_j R$. It is $0$ because $\operatorname{gr} R$ is commutative, so $uv - vu \in F_{i+j-1} R$.
:::

## Two filtrations of the Weyl algebra

We need one fact about products of monomials. Moving the letters of $\partial^b x^c$ into normal order uses the relations @eq:weya-relations. Each step either moves some $\partial_i$ past some $x_j$, or deletes a pair $\partial_i x_i$. A deletion lowers both the number of letters $x_i$ and the number of letters $\partial_i$ by one. So

$$
x^a \partial^b \cdot x^c \partial^d = x^{a+c} \partial^{b+d} + \sum_{j \neq 0} \nu_j\, x^{a + c - j} \partial^{b + d - j}
$$ {#eq:weya-leading}

for some integers $\nu_j$, where $j$ runs over the nonzero multi-indices with $j \leq b$ and $j \leq c$ in each place. @exr:weya-dpow-xpow gives the $\nu_j$ for $n = 1$; we need only their existence. The formula holds in every characteristic.

::: definition def:weya-two-filtrations (Order and Bernstein filtrations) {lean="none: Mathlib has no Weyl algebra"}
Let $k$ be any field. On $A_n(k)$, the order filtration has $F_m A_n$ spanned by the monomials $x^a \partial^b$ with $\lvert b \rvert \leq m$. The **Bernstein filtration** has $B_m$ spanned by the monomials $x^a \partial^b$ with $\lvert a \rvert + \lvert b \rvert \leq m$. The degree of $P \neq 0$ for the order filtration is the order of $P$.
:::

Both are filtrations. The spaces grow with $m$, they contain $1$, and their union is $A_n(k)$ by @prop:weya-basis. In @eq:weya-leading each term after the first has fewer letters $\partial$, and $\lvert a + c - j \rvert + \lvert b + d - j \rvert = \lvert a \rvert + \lvert b \rvert + \lvert c \rvert + \lvert d \rvert - 2 \lvert j \rvert$. So the product of an element of $F_i A_n$ and one of $F_j A_n$ lies in $F_{i+j} A_n$, and the same holds for the spaces $B_m$.

The order is the usual order of a differential operator. The space $F_m A_n$ has infinite dimension, since it contains all of $k[x_1, \dots, x_n]$. Each space $B_m$ has finite dimension, and this is what makes the Bernstein filtration useful for counting, in a later chapter on Bernstein's inequality.

::: proposition prop:weya-graded (The associated graded rings) {lean="none: Mathlib has no Weyl algebra"}
Let $k$ be any field. For the order filtration and for the Bernstein filtration, the associated graded ring of $A_n(k)$ is isomorphic to the polynomial ring $k[x_1, \dots, x_n, \xi_1, \dots, \xi_n]$ in $2n$ variables. The isomorphism sends the class of $x^a \partial^b$ to $x^a \xi^b$. Also $\dim_k B_m = \binom{m + 2n}{2n}$.
:::

::: proof
We treat the order filtration; the Bernstein filtration is the same with $\lvert a \rvert + \lvert b \rvert$ in place of $\lvert b \rvert$. By @prop:weya-basis, $F_m A_n$ has the basis of all $x^a \partial^b$ with $\lvert b \rvert \leq m$. So the classes of the $x^a \partial^b$ with $\lvert b \rvert = m$ form a basis of $\operatorname{gr}_m A_n$. Let $\varphi$ be the linear map from $k[x, \xi]$ to $\operatorname{gr} A_n$ that sends $x^a \xi^b$ to the class of $x^a \partial^b$ in $\operatorname{gr}_{\lvert b \rvert} A_n$. It sends a basis to a basis, so it is bijective.

The map $\varphi$ is multiplicative on monomials. By @eq:weya-graded-product, the product of the classes of $x^a \partial^b$ and $x^c \partial^d$ is the class of their product in $\operatorname{gr}_{\lvert b \rvert + \lvert d \rvert} A_n$. By @eq:weya-leading this product is $x^{a+c} \partial^{b+d}$ plus terms of order less than $\lvert b \rvert + \lvert d \rvert$. So the product of the classes is $\varphi(x^{a+c} \xi^{b+d})$. By linearity, $\varphi$ is a ring isomorphism.

For the dimension, $B_m$ has a basis of the monomials of degree at most $m$ in $2n$ letters. A monomial $z_1^{e_1} \cdots z_N^{e_N}$ of degree at most $m$ in $N$ letters matches the monomial $z_1^{e_1} \cdots z_N^{e_N} z_{N+1}^{m - \sum e_i}$ of degree exactly $m$ in $N + 1$ letters. Those are counted by placing $N$ bars among $m + N$ places, so there are $\binom{m + N}{N}$ of them. Take $N = 2n$.
:::

So the letter $\xi_i$ is the symbol of $\partial_i$. The relation $\partial_i x_i - x_i \partial_i = 1$ becomes $\xi_i x_i - x_i \xi_i = 0$, since the $1$ has lower degree. The program `examples/A18/weyl` counts the monomials of $B_m$ and agrees with the binomial coefficient for $n \leq 3$ and $m \leq 5$.

::: example ex:weya-two-symbols (One operator, two symbols)
Let $P = x \partial^2 + x^3 \partial$ in $A_1(k)$. For the order filtration, $x \partial^2$ has order $2$ and $x^3 \partial$ has order $1$. So $P$ has order $2$ and $\sigma(P) = x \xi^2$. For the Bernstein filtration, the two terms have degrees $3$ and $4$. So $P$ has degree $4$ and $\sigma(P) = x^3 \xi$. The two symbols keep different terms of $P$. In both filtrations $\partial x = x \partial + 1$ has symbol $x \xi$, the same as $x \partial$.
:::

@fig:weya-filtrations compares the two filtrations of $A_1(k)$ on the grid of monomials.

::: figure fig:weya-filtrations {fig=a18-weya-filtrations width=0.85}
The two filtrations on the grid of monomials $x^a \partial^b$ of $A_1(k)$. On the left, $F_2 A_1$ is the strip $b \leq 2$, with infinitely many points. On the right, $B_3$ is the triangle $a + b \leq 3$, with $10$ points. The top layer of each, which carries the symbols, is drawn darker.
:::

::: check chk:weya-filtrations
1. What are the order, the Bernstein degree and the two symbols of $\partial^3 + x^2 \partial x$ in $A_1(k)$?
2. Compute $\dim B_1$ and $\dim B_2$ for $A_1(k)$.
3. Why does $[F_i A_n, F_j A_n] \subseteq F_{i+j-1} A_n$ hold?
:::
