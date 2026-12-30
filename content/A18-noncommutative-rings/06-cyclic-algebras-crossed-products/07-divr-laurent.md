---
title: Twisted Laurent series
---

Laurent series in one variable $t$ with $t a = \sigma(a) t$ form a division ring. Its center and its degree depend on the order of $\sigma$, and it gives division algebras of every degree.

## The ring of series

Let $K$ be a field and $\sigma$ an automorphism of $K$ of any order. A **twisted Laurent series** is a formal sum $f = \sum_{i \geq m} a_i t^i$ with $a_i \in K$ and some $m \in \mathbb{Z}$, so that only finitely many negative powers occur. Let $K((t; \sigma))$ be the set of these series. We add them by coefficients and multiply by
$$ \Bigl( \sum_i a_i t^i \Bigr) \Bigl( \sum_j b_j t^j \Bigr) = \sum_k \Bigl( \sum_{i + j = k} a_i \, \sigma^i(b_j) \Bigr) t^k . $$ {#eq:divr-laurent-product}
If $a_i = 0$ for $i < m$ and $b_j = 0$ for $j < m'$, then the inner sum runs over $m \leq i \leq k - m'$, so it is finite. Here $\sigma^i$ for $i < 0$ is a power of $\sigma^{-1}$. In particular $t a = \sigma(a) t$, and $t$ is a unit with inverse $t^{-1}$. The coefficient of $t^k$ in a product of three series is $\sum_{i + j + l = k} a_i \, \sigma^i(b_j) \, \sigma^{i+j}(c_l)$ for both ways to group the factors, as in Chapter 2 for $K[t; \sigma]$. So $K((t; \sigma))$ is a ring, with $K$ as a subring. @fig:divr-laurent shows the product.

::: figure fig:divr-laurent {fig=a18-divr-laurent width=0.8}
The terms $a_i \sigma^i(b_j)$ of @eq:divr-laurent-product for two series that start at $t^{-1}$ and $t^0$. The coefficient of $t^k$ is the sum along the line $i + j = k$, and each such line holds finitely many terms.
:::

For $f \neq 0$, the **order** $\operatorname{ord}(f)$ is the least $i$ with $a_i \neq 0$, and $a_i$ is the leading coefficient. If $f$ and $g$ have the leading terms $a t^m$ and $b t^{m'}$, then $f g$ has the leading term $a \, \sigma^m(b) \, t^{m + m'} \neq 0$. So $\operatorname{ord}(fg) = \operatorname{ord}(f) + \operatorname{ord}(g)$, and $K((t; \sigma))$ has no zero divisors.

::: proposition prop:divr-laurent (Twisted Laurent series) {lean="none: Mathlib has Laurent series but no twisted Laurent series"}
Let $K$ be a field and $\sigma$ an automorphism of $K$, and let $F = \{ a \in K : \sigma(a) = a \}$.

1. $K((t; \sigma))$ is a division ring.
2. If $\sigma$ has order $n$, then the center of $K((t; \sigma))$ is $F((t^n))$, the series $\sum_k f_k t^{nk}$ with $f_k \in F$. With $s = t^n$,
$$ K((t; \sigma)) \cong \bigl( K((s)) / F((s)), \sigma, s \bigr) , $$
where $\sigma$ acts on the coefficients of $K((s))$. So $K((t; \sigma))$ is a central division algebra of degree $n$ over $F((s))$.
3. If $\sigma$ has infinite order, then the center of $K((t; \sigma))$ is $F$, and $K((t; \sigma))$ has infinite dimension over $F$.
:::

::: proof
*Part 1.* Let $f \neq 0$ have the leading term $a t^m$. Then $h = t^{-m} a^{-1} f$ has order $0$ and leading coefficient $1$, so $h = 1 - g$ with $\operatorname{ord}(g) \geq 1$. The power $g^k$ has order at least $k$, so only $g^0, \dots, g^j$ contribute to the coefficient of $t^j$ in the sum $w = \sum_{k \geq 0} g^k$, and $w$ is a well defined series. The series $(1 - g) \sum_{k > j} g^k$ has order greater than $j$. So the coefficient of $t^j$ in $(1 - g) w$ equals that in $(1 - g) \sum_{k \leq j} g^k = 1 - g^{j+1}$. This is $1$ for $j = 0$ and $0$ for $j > 0$, so $(1 - g) w = 1$, and in the same way $w (1 - g) = 1$. Thus $h$ is a unit, and so is $f = a t^m h$, with $f^{-1} = w \, t^{-m} a^{-1}$.

*Center.* Let $z = \sum_i z_i t^i$ be central. For $a \in K$ we have $z a = \sum_i z_i \sigma^i(a) t^i$ and $a z = \sum_i a z_i t^i$, so $z_i (\sigma^i(a) - a) = 0$ for all $a$. So $z_i = 0$ unless $\sigma^i = 1$. Also $t z = \sum_i \sigma(z_i) t^{i+1}$ and $z t = \sum_i z_i t^{i+1}$, so $\sigma(z_i) = z_i$, and each $z_i$ lies in $F$.

*Part 2.* Let $\sigma$ have order $n$. By the computation above, a central $z$ lies in $F((t^n))$. Conversely, let $z = \sum_k f_k t^{nk}$ with $f_k \in F$, and let $y = \sum_j b_j t^j$. By @eq:divr-laurent-product the coefficient of $t^l$ in $z y$ is $\sum_{nk + j = l} f_k \, \sigma^{nk}(b_j) = \sum f_k b_j$, and in $y z$ it is $\sum b_j \, \sigma^j(f_k) = \sum b_j f_k$. These are equal, so $z$ is central.

Let $s = t^n$, $Z = F((s))$ and $L = K((s))$, the series in $s$ with coefficients in $K$. Since $\sigma^n = 1$, the elements of $L$ commute with each other, and $L$ is the field of Laurent series over $K$. The rule $\sigma(\sum_k a_k s^k) = \sum_k \sigma(a_k) s^k$ is an automorphism of $L$ of order $n$, with fixed field $Z$. Each series $f = \sum_i a_i t^i$ is uniquely
$$ f = \sum_{r=0}^{n-1} f_r \, t^r , \qquad f_r = \sum_k a_{nk + r} \, s^k \in L , $$
since $a_{nk+r} t^{nk+r} = a_{nk+r} s^k t^r$. By @eq:divr-laurent-product, $t \ell = \sigma(\ell) t$ for $\ell \in L$, and $t^n = s \in Z^\times$. So $\sum_r \ell_r u^r \mapsto \sum_r \ell_r t^r$ is an isomorphism from the cyclic algebra $(L/Z, \sigma, s)$ onto $K((t; \sigma))$. By part 1 and @thm:divr-crossed-product, it is a central division algebra of dimension $n^2$ over $Z$.

*Part 3.* If $\sigma$ has infinite order, then $\sigma^i = 1$ only for $i = 0$. So a central $z$ is $z_0 \in F$, and conversely each element of $F$ commutes with $K$ and with $t$, and so with every series by @eq:divr-laurent-product. The powers $t^i$, $i \geq 0$, are independent over $F$, so the dimension is infinite.
:::

## Division algebras of every degree

Let $k$ be a field, $n \geq 1$, and $K = k(x_1, \dots, x_n)$ the field of rational functions. The cyclic shift $\sigma$ with
$$ x_1 \mapsto x_2 \mapsto \cdots \mapsto x_n \mapsto x_1 $$
is an automorphism of $K$ of order $n$. Let $F$ be its fixed field. By @prop:divr-laurent, $K((t; \sigma))$ is a central division algebra of degree $n$ over $F((t^n))$. So for every $n$ there is a central division algebra of degree $n$ over some field.

::: example ex:divr-laurent-inverse (Two inverses)
In any $K((t; \sigma))$ the element $t$ commutes with itself, so $(1 - t)^{-1} = 1 + t + t^2 + \cdots$, as for ordinary series. Now let $K = \mathbb{C}$ and $\sigma$ complex conjugation, so $n = 2$, and the center is $\mathbb{R}((t^2))$. Since $(it)(it) = i \, \sigma(i) \, t^2 = t^2$,
$$ (1 - it)(1 + it) = 1 - t^2 , \qquad (1 - it)^{-1} = (1 + it)(1 + t^2 + t^4 + \cdots) , $$
because $1 - t^2$ is central. The tests in `examples/A18/cyclic` check both products with $1 - it$ up to $t^{20}$.
:::

::: check chk:divr-laurent

1. In $\mathbb{C}((t; \sigma))$ with complex conjugation $\sigma$, compute $t i t^{-1}$ and $(1 + t)^{-1}$.
2. Find the order of the cyclic shift of $x_1, x_2, x_3$ on $k(x_1, x_2, x_3)$, and give one element of its fixed field that is not in $k$.
3. Why is $\operatorname{ord}(f^{-1}) = -\operatorname{ord}(f)$?
:::
