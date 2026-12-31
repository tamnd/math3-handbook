---
title: Factor sets and matrices
---

Many factor sets give the same algebra. A change of the basis $u_\sigma$ changes the factor set by a coboundary, and the factor set $1$ gives the matrix algebra $M_n(F)$.

## Change of basis

As before, $G$ is a finite group of automorphisms of $K$, $n = \lvert G \rvert$ and $F = K^G$. Let $c$ be a factor set and $A = (K, G, c)$. Let $d : G \to K^\times$ be any function, and put $u'_\sigma = d(\sigma) u_\sigma$. These elements form a new basis of $A$ over $K$, and by @eq:divr-crossed-rules
$$ u'_\sigma u'_\tau = d(\sigma) \, \sigma\bigl(d(\tau)\bigr) \, c(\sigma, \tau) \, u_{\sigma\tau} = c'(\sigma, \tau) \, u'_{\sigma\tau} , \qquad c'(\sigma, \tau) = \frac{d(\sigma) \, \sigma(d(\tau))}{d(\sigma\tau)} \, c(\sigma, \tau) . $$ {#eq:divr-coboundary}
The product of $A$ follows @eq:divr-crossed-rule in the basis $u'_\sigma$ with $c'$ in place of $c$. Since $A$ is associative, the proof of @lem:divr-associative shows that $c'$ is a factor set. The map $\sum_\sigma a_\sigma u'_\sigma \mapsto \sum_\sigma a_\sigma d(\sigma) u_\sigma$ is an isomorphism of $F$-algebras from $(K, G, c')$ to $(K, G, c)$.

The function $d(\sigma)\sigma(d(\tau))d(\sigma\tau)^{-1}$ is a *coboundary*. Two factor sets that differ by a coboundary factor are *cohomologous*, and they give isomorphic crossed products. For example, the constant function $d = c(1, 1)^{-1}$ gives $c'(1, 1) = d \, c(1, 1) = 1$. So every factor set is cohomologous to a normalized one.

## The trivial factor set

::: proposition prop:divr-split (The trivial factor set) {lean="none: Mathlib has no crossed product algebras"}
Let $c(\sigma, \tau) = 1$ for all $\sigma, \tau$. The map $\Phi : (K, G, 1) \to \operatorname{End}_F(K)$ with
$$ \Phi\Bigl( \sum_\sigma a_\sigma u_\sigma \Bigr)(x) = \sum_\sigma a_\sigma \, \sigma(x) \qquad (x \in K) $$
is an isomorphism of $F$-algebras. So $(K, G, 1) \cong M_n(F)$, and $(K, G, c) \cong M_n(F)$ whenever $c$ is a coboundary.
:::

::: proof
Each $\sigma$ is $F$-linear, so $\Phi(y)$ lies in $\operatorname{End}_F(K)$, and $\Phi$ is $F$-linear. On basis elements,
$$ \Phi(a u_\sigma) \bigl( \Phi(b u_\tau)(x) \bigr) = a \, \sigma\bigl( b \, \tau(x) \bigr) = a \, \sigma(b) \, (\sigma\tau)(x) = \Phi\bigl( a \sigma(b) u_{\sigma\tau} \bigr)(x) , $$
and $a \sigma(b) u_{\sigma\tau} = (a u_\sigma)(b u_\tau)$ by @eq:divr-crossed-rule with $c = 1$. So $\Phi$ is multiplicative. The factor set $1$ is normalized, so $u_1 = 1$, and $\Phi(1)$ is the identity map. If $\Phi(y) = 0$, then $\sum_\sigma a_\sigma \sigma(x) = 0$ for all $x$, and all $a_\sigma = 0$ by @prop:divr-independence. So $\Phi$ is one to one. Both algebras have dimension $n^2$ over $F$: the first by @thm:divr-crossed-product, the second since $[K : F] = n$. So $\Phi$ is bijective. A basis of $K$ over $F$ identifies $\operatorname{End}_F(K)$ with $M_n(F)$. If $c$ is a coboundary, then $c$ is cohomologous to $1$, and $(K, G, c) \cong (K, G, 1)$ by @eq:divr-coboundary.
:::

For $K = \mathbb{C}$ and $G = \{1, \sigma\}$ with complex conjugation $\sigma$, take the basis $1, i$ of $\mathbb{C}$ over $\mathbb{R}$. Then $\Phi(u_\sigma)$ is conjugation, with matrix $\begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$, and $\Phi(i)$ is multiplication by $i$, with matrix $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$.

## Products and the relative Brauer group

If $c$ and $c'$ are factor sets, then so is the product $cc'$, since $K^\times$ is commutative and each $\sigma$ is multiplicative. So the factor sets form a group under products, the coboundaries form a subgroup, and the quotient is the cohomology group $H^2(G, K^\times)$.

By @thm:divr-crossed-product, $K$ is a subfield of $(K, G, c)$ with $[K : F] = n$, and so $K$ splits $(K, G, c)$ (A6, @prop:csa-subfield-splits). The **relative Brauer group** $\operatorname{Br}(K/F)$ is the set of classes $[A]$ in the Brauer group $\operatorname{Br}(F)$ of the central simple algebras $A$ that $K$ [[algebra-splitting-field|splits]]. Whether $K$ splits $A$ depends only on the class $[A]$. Indeed $M_m(A) \otimes_F K \cong M_m(A \otimes_F K)$, and the algebra $A \otimes_F K$ is simple by A6, @thm:csa-tensor. By the uniqueness in Wedderburn's theorem (A6, @thm:artw-wedderburn), the first algebra is a matrix algebra over $K$ exactly when $A \otimes_F K$ is one. We state the main facts without proof [@gilleszamuely2017]. The map $[c] \mapsto [(K, G, c)]$ is a bijection from $H^2(G, K^\times)$ onto $\operatorname{Br}(K/F)$, and $(K, G, c) \otimes_F (K, G, c')$ is Brauer equivalent to $(K, G, cc')$, so the bijection is an isomorphism of groups. Volume A10 proves these facts with group cohomology. @exr:divr-tensor proves the second fact for cyclic algebras.

## The factor set of a cyclic group

Let $G = \{1, \sigma, \dots, \sigma^{n-1}\}$ be cyclic of order $n$, and let $b \in F^\times$. For $0 \leq i, j < n$ put
$$ c_b(\sigma^i, \sigma^j) = \begin{cases} 1 & \text{if } i + j < n , \\ b & \text{if } i + j \geq n . \end{cases} $$ {#eq:divr-cyclic-factor-set}
This is a factor set. Its values lie in $F$, so $\sigma$ fixes them, and @eq:divr-cocycle for $\sigma^i, \sigma^j, \sigma^k$ asks that $c_b(\sigma^i, \sigma^j) \, c_b(\sigma^{i+j}, \sigma^k) = c_b(\sigma^j, \sigma^k) \, c_b(\sigma^i, \sigma^{j+k})$. Write $i + j = n q + r$ with $0 \leq r < n$, so that $c_b(\sigma^i, \sigma^j) = b^q$ and $\sigma^{i+j} = \sigma^r$. Then $c_b(\sigma^r, \sigma^k) = b^{q'}$ with $r + k = n q' + r'$, and the left side is $b^{q + q'}$. Here $q + q'$ is the integer part of $(i + j + k)/n$. In the same way the right side is $b$ to the integer part of $(i + j + k)/n$.

Let $n \geq 2$. In $(K, G, c_b)$ put $u = u_\sigma$. Then $u_1 = 1$, since $c_b(1, 1) = 1$. For $i + 1 < n$ we have $u_{\sigma^i} u_\sigma = u_{\sigma^{i+1}}$, so $u^i = u_{\sigma^i}$ for $0 \leq i < n$, and $u^n = u_{\sigma^{n-1}} u_\sigma = b \, u_1 = b$. So $1, u, \dots, u^{n-1}$ is a basis over $K$, with $u a = \sigma(a) u$ and $u^n = b$. This algebra is the subject of @sec:divr-cyclic. The package `examples/A18/cyclic` checks @eq:divr-cocycle for $c_b$ with $n = 1, 2, 3$ and several $b$, and it checks @eq:divr-coboundary for random $d$.

::: check chk:divr-factor-sets

1. Let $n = 2$ and $d(1) = 1$, $d(\sigma) = a \in K^\times$. Compute $c'(\sigma, \sigma)$ from @eq:divr-coboundary for $c = c_b$.
2. With $c = 1$, find $\Phi(u_\sigma)$ for $K = \mathbb{Q}(\sqrt 2)$ in the basis $1, \sqrt 2$.
3. Why is $c_b$ with $b = 0$ not a factor set?
:::
