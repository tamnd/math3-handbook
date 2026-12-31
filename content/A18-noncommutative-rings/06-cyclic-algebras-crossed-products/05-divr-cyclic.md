---
title: Cyclic algebras
---

When $G$ is cyclic, a crossed product has one generator $u$ with $u^n = b$ in the base field. Norms from $K$ decide when it is a matrix algebra, and they give a test for a division algebra.

## The definition

::: definition def:divr-cyclic-algebra (Cyclic algebra) {lean="none: Mathlib has no cyclic algebra (K/F, sigma, b)"}
Let $K$ be a field, $\sigma$ an automorphism of $K$ of order $n$, $G = \{1, \sigma, \dots, \sigma^{n-1}\}$, $F = K^G$, and $b \in F^\times$. The **cyclic algebra** $(K/F, \sigma, b)$ is the crossed product $(K, G, c_b)$ with the factor set @eq:divr-cyclic-factor-set. It has the basis $1, u, \dots, u^{n-1}$ over $K$, and
$$ u a = \sigma(a) u \quad (a \in K), \qquad u^n = b . $$ {#eq:divr-cyclic-rules}
:::

By @sec:divr-factor-sets these rules hold, and by @thm:divr-crossed-product the algebra is central simple over $F$ of dimension $n^2$. For $n = 1$ we have $K = F$ and $(F/F, 1, b) = F$; here we put $u = b$, not $u = u_1$. Chapter 2 gives a second view. The product @eq:oreq-skew-product defines a ring $K[t; \sigma]$ for every field $K$ with an automorphism $\sigma$, by the same proof. In it the element $t^n - b$ commutes with $t$ and with $K$, since $\sigma^n = 1$, so the left ideal that it generates is two-sided. Division by the monic $t^n - b$, as in part 1 of @prop:oreq-one-sided, shows that the quotient has the basis $1, t, \dots, t^{n-1}$ over $K$. So $(K/F, \sigma, b) \cong K[t; \sigma] / (t^n - b)$, with $u$ the class of $t$.

::: example ex:divr-hamilton (The quaternions are cyclic)
Let $\sigma$ be complex conjugation on $\mathbb{C}$. It has order $2$, and its fixed field is $\mathbb{R}$. The algebra $(\mathbb{C}/\mathbb{R}, \sigma, -1)$ has the basis $1, i, u, iu$ over $\mathbb{R}$, with $u^2 = -1$ and $u i = -i u$. So it is $\mathbb{H}$, with $u = j$ and $iu = k$.
:::

Every crossed product for a cyclic group is a cyclic algebra.

::: lemma lem:divr-cyclic-crossed (Cyclic crossed products) {lean="none: Mathlib has no crossed product algebras"}
Let $G$ be cyclic of order $n$ with generator $\sigma$, and let $c$ be a factor set for $G$. Then $(K, G, c) \cong (K/F, \sigma, b)$ for some $b \in F^\times$.
:::

::: proof
Let $A = (K, G, c)$ and $u = u_\sigma$, a unit by step 3 of the proof of @thm:divr-crossed-product. For $a \in K$ we have $u^i a u^{-i} = \sigma^i(a)$, so $u^n a u^{-n} = a$, and $b = u^n$ lies in $C_A(K) = K$. Then $u b = b u$ and $u b = \sigma(b) u$ give $\sigma(b) = b$, so $b \in F$, and $b \neq 0$ since $u$ is a unit. The shortest relation argument in the proof of @prop:divr-crossed-converse, with $u^i$ in place of $u_\sigma$, shows that $1, u, \dots, u^{n-1}$ are independent over $K$. So they form a basis, and $\sum_i a_i u^i \mapsto \sum_i a_i u^i$ is an isomorphism from $(K/F, \sigma, b)$ to $A$.
:::

## Powers of $c u$

For $c \in K$, the rules @eq:divr-cyclic-rules move each $u$ to the right, as in @ex:divr-opening-powers. By induction on $k$,
$$ (c u)^k = c \, \sigma(c) \cdots \sigma^{k-1}(c) \, u^k , \qquad \text{so} \qquad (c u)^n = N(c) \, b . $$ {#eq:divr-cu-power}
If $c \neq 0$, then $u' = c u$ satisfies $u' a = \sigma(a) u'$, and $1, u', \dots, u'^{n-1}$ is again a basis over $K$. So
$$ (K/F, \sigma, b) \cong (K/F, \sigma, b \, N(c)) \qquad (c \in K^\times) . $$ {#eq:divr-change-b}
The class of $b$ modulo the group $N(K^\times)$ of norms is what counts. @exr:divr-norm-change writes out the isomorphism.

## The norm criterion

::: theorem thm:divr-norm-criterion (The norm criterion) {lean="none: Mathlib has no cyclic algebras"}
Let $A = (K/F, \sigma, b)$, where $\sigma$ has order $n$.

1. $A \cong M_n(F)$ exactly when $b$ is a norm $N(c)$ with $c \in K^\times$.
2. If none of $b, b^2, \dots, b^{n-1}$ is a norm, then $A$ is a division algebra.
3. If $n$ is prime, then $A$ is a division algebra exactly when $b$ is not a norm.
:::

::: proof
*Part 1, first half.* Let $b = N(c)$. By @eq:divr-change-b with $c^{-1}$, $A \cong (K/F, \sigma, 1)$. The factor set $c_1$ is the constant $1$, so $A \cong M_n(F)$ by @prop:divr-split.

*A simple module.* The algebra $A$ is simple of finite dimension, so it is left Artinian, and $A \cong M_r(D)$ for a division ring $D$ by Wedderburn's theorem (A6, @thm:artw-wedderburn). The center $F$ of $A$ goes to the center of $M_r(D)$, which consists of the scalar matrices with entries in the center of $D$. So $D$ is an algebra over $F$. Let $d = \dim_F D$. Then $n^2 = r^2 d$. Let $V = D^r$, the columns, a left module over $M_r(D)$ and so over $A$. Then $\dim_F V = r d = n^2 / r$. Since $K \subseteq A$, the module $V$ is a vector space over $K$, and by the tower law its dimension is
$$ m = \dim_K V = \frac{\dim_F V}{[K : F]} = \frac{n}{r} . $$
So $m = n$ exactly when $r = 1$, that is, when $A$ is a division algebra. And $m = 1$ exactly when $r = n$ and $d = 1$, that is, when $A \cong M_n(F)$; here the uniqueness of $r$ in that theorem gives one direction.

*The matrix of $u$.* Let $v_1, \dots, v_m$ be a basis of $V$ over $K$, and let $U \in M_m(K)$ be the matrix with $u v_j = \sum_i U_{ij} v_i$. For $x = \sum_j x_j v_j$ with $x_j \in K$, the rule $u x_j = \sigma(x_j) u$ gives
$$ u x = \sum_j \sigma(x_j) \, u v_j = \sum_i \Bigl( \sum_j U_{ij} \, \sigma(x_j) \Bigr) v_i . $$
So in coordinates $u$ acts as $x \mapsto U \sigma(x)$, where $\sigma$ acts on each entry. By induction on $k$, the element $u^k$ acts as $x \mapsto U \sigma(U) \cdots \sigma^{k-1}(U) \, \sigma^k(x)$. For $k = n$ we have $\sigma^n = 1$ and $u^n = b$, so
$$ U \, \sigma(U) \, \sigma^2(U) \cdots \sigma^{n-1}(U) = b \, I_m . $$ {#eq:divr-semilinear}
The determinant is a polynomial in the entries (A1, @thm:det-formula), so $\det \sigma(U) = \sigma(\det U)$. By the product rule (A1, @thm:det-product), the element $\delta = \det U$ satisfies $\delta \, \sigma(\delta) \cdots \sigma^{n-1}(\delta) = b^m$, that is,
$$ N(\delta) = b^m . $$
So $b^m$ is a norm.

*Part 1, second half.* If $A \cong M_n(F)$, then $m = 1$, and $b = N(\delta)$ is a norm.

*Part 2.* We have $1 \leq m \leq n$, and $b^m$ is a norm. If none of $b, \dots, b^{n-1}$ is a norm, then $m = n$, and $A$ is a division algebra.

*Part 3.* Let $n$ be prime and $b$ not a norm. Suppose that $b^i = N(a)$ with $1 \leq i < n$. Since $i$ is prime to $n$, there are integers $s, t$ with $s i + t n = 1$. Since $N(b) = b^n$ for $b \in F$,
$$ b = (b^i)^s (b^n)^t = N(a)^s \, N(b)^t = N(a^s b^t) , $$
which is false. So no $b^i$ with $1 \leq i < n$ is a norm, and $A$ is a division algebra by part 2. Conversely, if $b$ is a norm, then $A \cong M_n(F)$ by part 1, and this is not a division algebra since $n \geq 2$.
:::

The proof shows a little more: $m = n / r$ divides $n$. So if $A$ is not a division algebra, then $b^m$ is a norm for some divisor $m < n$ of $n$. The order of the product in @eq:divr-semilinear matters. The Go tests of this chapter compute $U$ in random bases of $V = A$ for $n = 3$. They find @eq:divr-semilinear, and they find that the product in the reverse order is not $b I$.

@fig:divr-criterion shows the powers of $b$ modulo norms. Since $b^n = N(b)$, the classes of $1, b, b^2, \dots$ in $F^\times / N(K^\times)$ repeat with a period that divides $n$.

::: figure fig:divr-criterion {fig=a18-divr-criterion width=0.9}
The powers $b^0, \dots, b^8$ for $n = 4$, with a filled disc where the power is a norm. The label $e$ of a row is the least $k \geq 1$ such that $b^k$ is a norm. In the top row $b^2$ is a norm, so the period is $2$ and part 2 of @thm:divr-norm-criterion does not apply. In the bottom row $b^4 = N(b)$ is the first power that is a norm, and the algebra is a division algebra.
:::

::: example ex:divr-gaussian (Two algebras over $\mathbb{Q}(i)$)
Let $K = \mathbb{Q}(i)$ and $\sigma$ complex conjugation, so $F = \mathbb{Q}$ and $N(x + yi) = x^2 + y^2$. The number $3$ is not a sum of two rational squares (@exr:divr-three-squares). Since $n = 2$ is prime, $(\mathbb{Q}(i)/\mathbb{Q}, \sigma, 3)$ is a division algebra by part 3. On the other hand $5 = 1^2 + 2^2 = N(1 + 2i)$, so $(\mathbb{Q}(i)/\mathbb{Q}, \sigma, 5) \cong M_2(\mathbb{Q})$ by part 1. In the same way $N(z) \geq 0$ for $z \in \mathbb{C}$, so $-1$ is not a norm from $\mathbb{C}$, and $\mathbb{H}$ is a division algebra.
:::

::: check chk:divr-cyclic

1. Show that $(K/F, \sigma, 1) \cong M_n(F)$ for every $K$ and $\sigma$.
2. Show that $(K/F, \sigma, b) \cong (K/F, \sigma, b f^n)$ for $f \in F^\times$.
3. Is $(\mathbb{Q}(i)/\mathbb{Q}, \sigma, 2)$ a division algebra?
:::
