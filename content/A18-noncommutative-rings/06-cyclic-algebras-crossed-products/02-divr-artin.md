---
title: Finite groups of automorphisms
---

A finite group $G$ of automorphisms of a field $K$ fixes a subfield $F$. We prove that $[K : F] = \lvert G \rvert$, and we define the norm from $K$ to $F$.

## The fixed field

Let $K$ be a field and $G$ a finite group of automorphisms of $K$, with $n = \lvert G \rvert$. Its **fixed field** is
$$ F = K^G = \{ a \in K : \sigma(a) = a \text{ for all } \sigma \in G \} . $$
It is a subfield: if $\sigma(a) = a$ and $\sigma(b) = b$, then $\sigma(a - b) = a - b$, $\sigma(ab) = ab$, and $\sigma(a^{-1}) = a^{-1}$ for $a \neq 0$. So $K$ is a vector space over $F$, and each $\sigma \in G$ is an $F$-linear map of $K$, since $\sigma(fa) = f\sigma(a)$ for $f \in F$. In this chapter we use nothing more about $K$ and $F$ than this. No result of Galois theory is needed.

::: proposition prop:divr-independence (Dedekind's lemma) {lean="none: Mathlib states this lemma as linearIndependent_monoidHom for monoid homomorphisms into a field; the chapter has no Lean file"}
Let $\sigma_1, \dots, \sigma_m$ be distinct automorphisms of a field $K$, and let $c_1, \dots, c_m \in K$. If $c_1 \sigma_1(x) + \dots + c_m \sigma_m(x) = 0$ for all $x \in K$, then $c_1 = \dots = c_m = 0$.
:::

::: proof
Suppose that a relation with not all $c_i = 0$ exists, and take one with the fewest nonzero coefficients. Number the $\sigma_i$ so that exactly $c_1, \dots, c_m$ are nonzero. If $m = 1$, then $x = 1$ gives $c_1 = 0$, which is false. So $m \geq 2$. Since $\sigma_1 \neq \sigma_m$, there is $y \in K$ with $\sigma_1(y) \neq \sigma_m(y)$. Put $yx$ in place of $x$ in the relation. Since $\sigma_i(yx) = \sigma_i(y)\sigma_i(x)$, we get
$$ \sum_{i=1}^{m} c_i \, \sigma_i(y) \, \sigma_i(x) = 0 \quad \text{for all } x . $$
Subtract $\sigma_m(y)$ times the first relation:
$$ \sum_{i=1}^{m-1} c_i \bigl( \sigma_i(y) - \sigma_m(y) \bigr) \sigma_i(x) = 0 \quad \text{for all } x . $$
Its first coefficient $c_1 (\sigma_1(y) - \sigma_m(y))$ is not $0$, and it has fewer nonzero coefficients than the first relation. This contradicts the choice of the first relation.
:::

## Artin's theorem

::: theorem thm:divr-artin (Artin's theorem on fixed fields) {lean="none: Mathlib has FixedPoints.finrank_eq_card, which is this statement; the chapter has no Lean file"}
Let $G$ be a finite group of automorphisms of a field $K$, and let $F = K^G$. Then $[K : F] = \lvert G \rvert$.
:::

::: proof
Let $G = \{\sigma_1, \dots, \sigma_n\}$. We prove $[K : F] \geq n$ and then $[K : F] \leq n$.

*At least $n$.* If $K$ has infinite dimension over $F$, there is nothing to prove. Otherwise let $a_1, \dots, a_m$ span $K$ over $F$, and suppose $m < n$. The system
$$ \sum_{i=1}^{n} c_i \, \sigma_i(a_j) = 0 , \qquad j = 1, \dots, m , $$
has $m$ equations and $n$ unknowns $c_i \in K$. So it has a solution with not all $c_i = 0$ (A1, @cor:more-unknowns). Each $x \in K$ is $x = \sum_j f_j a_j$ with $f_j \in F$, and $\sigma_i(f_j) = f_j$. So
$$ \sum_{i} c_i \, \sigma_i(x) = \sum_j f_j \sum_i c_i \, \sigma_i(a_j) = 0 $$
for all $x$. This contradicts @prop:divr-independence. So $m \geq n$, and $[K : F] \geq n$.

*At most $n$.* Let $a_1, \dots, a_{n+1} \in K$. We show that they are linearly dependent over $F$. The system
$$ \sum_{j=1}^{n+1} \sigma(a_j) \, y_j = 0 \qquad \text{for all } \sigma \in G $$ {#eq:divr-artin-system}
has $n$ equations and $n + 1$ unknowns $y_j \in K$, so it has nonzero solutions. Take a nonzero solution $y$ with the fewest nonzero entries. Number the $a_j$ so that $y_1 \neq 0$, and divide $y$ by $y_1$, so that $y_1 = 1$. Let $\tau \in G$. Apply $\tau$ to the equation for $\sigma$:
$$ \sum_j (\tau\sigma)(a_j) \, \tau(y_j) = 0 . $$
As $\sigma$ runs over $G$, so does $\tau\sigma$. So $\tau(y) = (\tau(y_1), \dots, \tau(y_{n+1}))$ is also a solution, and so is $\tau(y) - y$. Its first entry is $\tau(1) - 1 = 0$, and it is $0$ wherever $y$ is $0$. So it has fewer nonzero entries than $y$, and by the choice of $y$ it is $0$. Thus $\tau(y_j) = y_j$ for all $\tau$ and $j$, that is, $y_j \in F$. The equation for $\sigma = 1$ is $\sum_j a_j y_j = 0$, a relation over $F$ with $y_1 = 1$. So any $n + 1$ elements of $K$ are dependent over $F$, and $[K : F] \leq n$.
:::

The first half of the proof shows that the matrix $(\sigma_i(a_j))$ is invertible when $a_1, \dots, a_n$ is a basis of $K$ over $F$. @fig:divr-artin shows this matrix.

::: figure fig:divr-artin {fig=a18-divr-artin width=0.8}
The matrix $(\sigma_i(a_j))$ for $K = \mathbb{Q}(\theta)$ with $G = \{1, \sigma, \sigma^2\}$ and the basis $1, \theta, \theta^2$. Row $i$ holds the images of the basis under $\sigma_i$. By @prop:divr-independence its rows are independent over $K$, so its determinant is not $0$.
:::

::: example ex:divr-artin-inverse (A fixed field of rational functions)
Let $K = \mathbb{Q}(x)$ be the field of rational functions, and let $\sigma(g)(x) = g(1/x)$. Then $\sigma^2 = 1$, so $G = \{1, \sigma\}$ is a group of order $2$, and $[K : K^G] = 2$ by @thm:divr-artin. The element $s = x + 1/x$ lies in $F = K^G$, so $\mathbb{Q}(s) \subseteq F$. Since $x$ is a root of $X^2 - sX + 1$, the field $K$ is spanned by $1, x$ over $\mathbb{Q}(s)$, and $[K : \mathbb{Q}(s)] \leq 2$. By the tower law (A2, @thm:fld-tower), $2 \geq [K : \mathbb{Q}(s)] = [K : F] \, [F : \mathbb{Q}(s)] = 2 \, [F : \mathbb{Q}(s)]$. So $F = \mathbb{Q}(s)$, without any computation inside $F$.
:::

## Norm and trace

For $a \in K$ we define the **norm** and the **trace**
$$ N(a) = \prod_{\sigma \in G} \sigma(a) , \qquad \operatorname{Tr}(a) = \sum_{\sigma \in G} \sigma(a) . $$ {#eq:divr-norm}
For $\tau \in G$ we have $\tau(N(a)) = \prod_\sigma (\tau\sigma)(a) = N(a)$, since $\tau\sigma$ runs over $G$. So $N(a) \in F$, and in the same way $\operatorname{Tr}(a) \in F$. The norm is multiplicative, $N(ab) = N(a)N(b)$, since $K$ is commutative. For $f \in F$ we have $N(f) = f^n$. If $a \neq 0$, then $N(a) \neq 0$, and $N(a^{-1}) = N(a)^{-1}$. The trace is $F$-linear. If $G$ is cyclic with generator $\sigma$, then
$$ N(a) = a \, \sigma(a) \, \sigma^2(a) \cdots \sigma^{n-1}(a) . $$

For $K = \mathbb{Q}(i)$ and $G = \{1, \sigma\}$ with $\sigma(i) = -i$, the fixed field is $\mathbb{Q}$, and $N(x + yi) = x^2 + y^2$, $\operatorname{Tr}(x + yi) = 2x$. The norms are the sums of two rational squares. For $K = \mathbb{Q}(\theta)$ of @sec:divr-opening, $N(\theta)$ is the product $1$ of the roots of @eq:divr-cubic, and $\operatorname{Tr}(\theta) = -1$.

::: check chk:divr-artin

1. Let $K = \mathbb{Q}(\sqrt 2)$ and $\sigma(x + y\sqrt 2) = x - y\sqrt 2$. Compute $N(3 + \sqrt 2)$ and $\operatorname{Tr}(3 + \sqrt 2)$.
2. Let $G = \{1\}$. What does @thm:divr-artin say, and what is $N$?
3. Find $c_1, c_2$, not both $0$, with $c_1 x + c_2 x = 0$ for all $x$. Why does this not contradict @prop:divr-independence?
:::
