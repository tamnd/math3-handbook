---
title: Crossed products
---

From a field $K$, a finite group $G$ of automorphisms and a function $c$ on pairs of elements of $G$ we build an algebra. It is central simple over the fixed field, and each such algebra with a suitable subfield arises so.

## Factor sets and the product

In this section $K$ is a field, $G$ a finite group of automorphisms of $K$ with $n = \lvert G \rvert$, and $F = K^G$. So $[K : F] = n$ by @thm:divr-artin.

::: definition def:divr-crossed-product (Factor set and crossed product) {lean="none: Mathlib has group cohomology but no crossed product algebra (K, G, c) of a field"}
A *factor set* for $G$ is a function $c : G \times G \to K^\times$ with
$$ c(\sigma, \tau) \, c(\sigma\tau, \rho) = \sigma\bigl(c(\tau, \rho)\bigr) \, c(\sigma, \tau\rho) \qquad \text{for all } \sigma, \tau, \rho \in G . $$ {#eq:divr-cocycle}
The *crossed product* $(K, G, c)$ is the vector space over $K$ with a basis $u_\sigma$, one for each $\sigma \in G$, and the product
$$ (a \, u_\sigma)(b \, u_\tau) = a \, \sigma(b) \, c(\sigma, \tau) \, u_{\sigma\tau} \qquad (a, b \in K) , $$ {#eq:divr-crossed-rule}
extended to sums by the distributive laws.
:::

This is the convention of A6, @eq:csa-cocycle: $G$ acts on $K$ from the left, $u_\sigma a = \sigma(a) u_\sigma$, and $u_\sigma u_\tau = c(\sigma, \tau) u_{\sigma\tau}$. @fig:divr-crossed shows the products of the basis elements for a group of order $3$.

::: figure fig:divr-crossed {fig=a18-divr-crossed width=0.75}
The products $u_\sigma u_\tau = c(\sigma, \tau) \, u_{\sigma\tau}$ for $G = \{1, \sigma, \sigma^2\}$. The row gives the left factor and the column the right factor. To move $a \in K$ past $u_\sigma$, replace it by $\sigma(a)$.
:::

::: lemma lem:divr-associative (Associativity) {lean="none: Mathlib has no crossed product algebras"}
The product @eq:divr-crossed-rule is associative exactly when $c$ satisfies @eq:divr-cocycle.
:::

::: proof
The product is additive in each factor, so it is associative exactly when it is associative on the elements $a u_\sigma$, $b u_\tau$, $d u_\rho$. By @eq:divr-crossed-rule, used twice,
$$ \bigl( (a u_\sigma)(b u_\tau) \bigr)(d u_\rho) = a \, \sigma(b) \, c(\sigma, \tau) \, (\sigma\tau)(d) \, c(\sigma\tau, \rho) \, u_{\sigma\tau\rho} , $$
$$ (a u_\sigma) \bigl( (b u_\tau)(d u_\rho) \bigr) = a \, \sigma(b) \, (\sigma\tau)(d) \, \sigma\bigl(c(\tau, \rho)\bigr) \, c(\sigma, \tau\rho) \, u_{\sigma\tau\rho} , $$
since $\sigma(b \, \tau(d) \, c(\tau, \rho)) = \sigma(b) \, (\sigma\tau)(d) \, \sigma(c(\tau, \rho))$. If @eq:divr-cocycle holds, the two right sides are equal. Conversely, if the product is associative, then $a = b = d = 1$ gives @eq:divr-cocycle.
:::

## The identity and the field inside

Let $c$ be a factor set. Put $\sigma = \tau = 1$ in @eq:divr-cocycle. This gives $c(1, 1) \, c(1, \rho) = c(1, \rho) \, c(1, \rho)$, so
$$ c(1, \rho) = c(1, 1) \qquad \text{for all } \rho . $$
Put $\tau = \rho = 1$. This gives $c(\sigma, 1) \, c(\sigma, 1) = \sigma(c(1, 1)) \, c(\sigma, 1)$, so
$$ c(\sigma, 1) = \sigma\bigl(c(1, 1)\bigr) \qquad \text{for all } \sigma . $$ {#eq:divr-c-one}
Let $e = c(1, 1)^{-1} u_1$. By @eq:divr-crossed-rule and @eq:divr-c-one,
$$ e \, (b u_\tau) = c(1, 1)^{-1} \, b \, c(1, \tau) \, u_\tau = b u_\tau , \qquad (b u_\tau) \, e = b \, \tau\bigl(c(1, 1)\bigr)^{-1} c(\tau, 1) \, u_\tau = b u_\tau . $$
So $e$ is the identity of $(K, G, c)$. The map $a \mapsto a e$ is a one to one ring homomorphism from $K$, since $(a e)(b e) = a b e$. We write $a$ for $a e$, so that $K \subseteq (K, G, c)$ and $u_1 = c(1, 1)$. This agrees with the $K$-space structure, since $(a e)(b u_\tau) = a b u_\tau$. Also $u_\sigma (a e) = \sigma(a) \, \sigma(c(1, 1))^{-1} c(\sigma, 1) \, u_\sigma = \sigma(a) u_\sigma$ by @eq:divr-c-one. So in $(K, G, c)$
$$ u_\sigma \, a = \sigma(a) \, u_\sigma \quad (a \in K) , \qquad u_\sigma u_\tau = c(\sigma, \tau) \, u_{\sigma\tau} . $$ {#eq:divr-crossed-rules}
For $f \in F$ we have $\sigma(f) = f$, so $f$ commutes with each $u_\sigma$ and with $K$. Thus $(K, G, c)$ is an algebra over $F$. The factor set is *normalized* when $c(1, 1) = 1$. Then $u_1 = 1$.

## The main theorem

::: theorem thm:divr-crossed-product (Crossed products are central simple) {lean="none: Mathlib has no crossed product algebras"}
Let $c$ be a factor set for $G$, and let $A = (K, G, c)$. Then $A$ is a central simple algebra over $F$ of dimension $n^2$, and $C_A(K) = K$.
:::

::: proof
The plan of the proof has four steps.

1. *Dimension.* $A$ has dimension $n$ over $K$, and $[K : F] = n$ by @thm:divr-artin. By the tower law (A2, @thm:fld-tower), $\dim_F A = n^2$.
2. *The centralizer of $K$.* Let $x = \sum_\sigma x_\sigma u_\sigma$ commute with every $a \in K$. By @eq:divr-crossed-rules, $x a = \sum_\sigma x_\sigma \sigma(a) u_\sigma$ and $a x = \sum_\sigma a x_\sigma u_\sigma$. So $x_\sigma (\sigma(a) - a) = 0$ for all $a$ and $\sigma$. For $\sigma \neq 1$ some $a$ has $\sigma(a) \neq a$, so $x_\sigma = 0$. Thus $x = x_1 u_1 \in K$. Since $K$ is commutative, $C_A(K) = K$.
3. *The center.* Each $u_\sigma$ is a unit: $u_\sigma u_{\sigma^{-1}} = c(\sigma, \sigma^{-1}) u_1$ and $u_{\sigma^{-1}} u_\sigma = c(\sigma^{-1}, \sigma) u_1$ are nonzero elements of $K$, so $u_\sigma$ has a right inverse and a left inverse, and they are equal. Let $z$ be central. By step 2, $z \in K$. Then $\sigma(z) u_\sigma = u_\sigma z = z u_\sigma$, so $\sigma(z) = z$ for all $\sigma$, and $z \in F$. Conversely $F$ is central. So the center of $A$ is $F$.
4. *Simplicity.* Let $I \neq 0$ be a two-sided ideal of $A$. Take $x = \sum_\sigma x_\sigma u_\sigma$ in $I$, $x \neq 0$, with the fewest nonzero coefficients, and take $\sigma_0$ with $x_{\sigma_0} \neq 0$. For $a \in K$ the element
$$ y = \sigma_0(a) \, x - x \, a = \sum_\sigma x_\sigma \bigl( \sigma_0(a) - \sigma(a) \bigr) u_\sigma $$
lies in $I$. Its coefficient at $\sigma_0$ is $0$, so it has fewer nonzero coefficients than $x$, and $y = 0$. If $x_\sigma \neq 0$ for some $\sigma \neq \sigma_0$, then $\sigma(a) = \sigma_0(a)$ for all $a$, which is false. So $x = x_{\sigma_0} u_{\sigma_0}$, a product of two units by step 3. Thus $1 \in I$ and $I = A$. Since $A \neq 0$, it is simple.
:::

By A6, @prop:csa-maximal-subfield, the equality $C_A(K) = K$ says that $K$ is a maximal subfield of degree $n$ of $A$. The case $G = \{1\}$ is $A = K = F$, and $n = 1$.

## The converse

::: proposition prop:divr-crossed-converse (Algebras with a maximal subfield) {lean="none: Mathlib has no crossed product algebras and no Skolem-Noether theorem"}
Let $A$ be a central simple algebra over a field $F$ with $\dim_F A = n^2$. Let $K$ be a subfield of $A$ with $F \subseteq K$ and $[K : F] = n$, and let $G$ be a group of $n$ automorphisms of $K$ with fixed field $F$. Then there are units $u_\sigma \in A$, $\sigma \in G$, with $u_1 = 1$ and $u_\sigma a u_\sigma^{-1} = \sigma(a)$ for $a \in K$. For each such choice, $c(\sigma, \tau) = u_\sigma u_\tau u_{\sigma\tau}^{-1}$ is a factor set with values in $K^\times$, and $A \cong (K, G, c)$.
:::

::: proof
Let $\sigma \in G$. The inclusion $K \to A$ and the map $a \mapsto \sigma(a)$ from $K$ to $A$ are homomorphisms of $F$-algebras, since $\sigma$ fixes $F$. The field $K$ is simple and of finite dimension over $F$. By the Skolem-Noether theorem (A6, @thm:csa-skolem-noether) there is a unit $u_\sigma$ with $\sigma(a) = u_\sigma a u_\sigma^{-1}$ for all $a \in K$, and we may take $u_1 = 1$.

Let $w = u_\sigma u_\tau u_{\sigma\tau}^{-1}$. For $a \in K$ we have $u_{\sigma\tau}^{-1} a u_{\sigma\tau} = (\sigma\tau)^{-1}(a)$, so
$$ w a w^{-1} = u_\sigma u_\tau \, (\sigma\tau)^{-1}(a) \, u_\tau^{-1} u_\sigma^{-1} = u_\sigma \, \sigma^{-1}(a) \, u_\sigma^{-1} = a . $$
So $w \in C_A(K)$. Since $[K : F] = n$ and $A$ has degree $n$, A6, @prop:csa-maximal-subfield gives $C_A(K) = K$. So $c(\sigma, \tau) = w$ is a unit of $K$, and $u_\sigma u_\tau = c(\sigma, \tau) u_{\sigma\tau}$.

The $u_\sigma$ are linearly independent over $K$, where $K$ acts by left multiplication. Otherwise take a relation $\sum_\sigma a_\sigma u_\sigma = 0$ with the fewest nonzero $a_\sigma$, and $a_{\sigma_0} \neq 0$. For $b \in K$,
$$ 0 = \Bigl(\sum_\sigma a_\sigma u_\sigma\Bigr) b - \sigma_0(b) \sum_\sigma a_\sigma u_\sigma = \sum_\sigma a_\sigma \bigl( \sigma(b) - \sigma_0(b) \bigr) u_\sigma , $$
a shorter relation, so all its coefficients are $0$. As in step 4 above, only $a_{\sigma_0}$ is nonzero, and $a_{\sigma_0} u_{\sigma_0} = 0$ is false for a unit $u_{\sigma_0}$. So the $u_\sigma$ span a $K$-space of $F$-dimension $n \cdot n = \dim_F A$, and they form a basis of $A$ over $K$.

In this basis the product of $A$ follows @eq:divr-crossed-rule. The proof of @lem:divr-associative, done inside $A$, shows that $c$ satisfies @eq:divr-cocycle. So $c$ is a factor set, and $\sum_\sigma a_\sigma u_\sigma \mapsto \sum_\sigma a_\sigma u_\sigma$ is an isomorphism from $(K, G, c)$ to $A$.
:::

So the central simple algebras with a maximal subfield $K$ of this kind are exactly the crossed products for $K$ and $G$. In a division algebra $D$ of degree $n$, every subfield $K$ with $[K : F] = n$ is maximal. The question is whether some such $K$ has a group of $n$ automorphisms with fixed field $F$. @sec:divr-next returns to it.

::: check chk:divr-crossed-product

1. Let $G = \{1, \sigma\}$ have order $2$ and $c(\sigma, \sigma) = b \in F^\times$, with all other values $1$. Show that $c$ satisfies @eq:divr-cocycle for $\sigma = \tau = \rho$.
2. In $(K, G, c)$, show that $u_\sigma^{-1} = c(\sigma^{-1}, \sigma)^{-1} c(1, 1)^{-1} u_{\sigma^{-1}}$.
3. Why is $\dim_F A = n^2$ needed in @prop:divr-crossed-converse?
:::
