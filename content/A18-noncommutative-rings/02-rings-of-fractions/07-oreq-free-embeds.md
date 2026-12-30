---
title: A free algebra in a division ring
---

The free algebra $k\langle x, y \rangle$ is not Ore, so it has no division ring of left fractions. Does it lie in some division ring at all? We build a ring $R$ that is left Ore but not right Ore. Part 2 of @thm:oreq-jategaonkar finds a free algebra in $R$, and $R$ lies in its division ring of left fractions.

## A ring with a twisted product

Let $k$ be a field and $K = k(s)$ the field of rational functions in $s$. Substitution of $s^2$ for $s$ is a one to one ring homomorphism $\sigma : K \to K$, $\sigma(f)(s) = f(s^2)$, and it fixes $k$. Its image is the field $k(s^2)$. The element $s$ is not in $k(s^2)$: from $s \, q(s^2) = p(s^2)$ with polynomials $p, q$, the left side has only odd powers of $s$ and the right side only even powers, so $p = q = 0$. Since $s$ is a root of $X^2 - s^2$, the ring $k(s^2) + s \, k(s^2)$ is a field that contains $k$ and $s$, so
$$ K = k(s^2) \oplus s \, k(s^2) . $$ {#eq:oreq-even-odd}

Let $R = K[t; \sigma]$ be the set of finite sums $\sum_i a_i t^i$ with $a_i \in K$. Add them by coefficients and multiply by
$$ \Big( \sum_i a_i t^i \Big) \Big( \sum_j b_j t^j \Big) = \sum_{i, j} a_i \sigma^i(b_j) t^{i + j} . $$ {#eq:oreq-skew-product}
In particular $t a = \sigma(a) t$ for $a \in K$. The product is additive in each factor, so for associativity it suffices to check monomials. Both $(a t^i \cdot b t^j) \cdot c t^l$ and $a t^i \cdot (b t^j \cdot c t^l) = a \sigma^i(b \sigma^j(c)) t^{i+j+l}$ equal $a \sigma^i(b) \sigma^{i+j}(c) t^{i+j+l}$, since $\sigma^i$ is a ring homomorphism. So $R$ is a ring with identity $1 = 1 \cdot t^0$, and it is a $k$-algebra with $k$ central, since $\sigma$ fixes $k$. If $f$ has the leading term $a t^m$ and $g$ the leading term $b t^n$, then $f g$ has the leading term $a \sigma^m(b) t^{m+n} \neq 0$, since $\sigma$ is one to one. So $R$ is a domain, and degrees add.

::: proposition prop:oreq-one-sided (Division on one side) {lean="none: Mathlib has skew monoid algebras but no division with remainder for them"}
Let $R = K[t; \sigma]$ be as above.

1. For $f, g \in R$ with $g \neq 0$ there are $q, r \in R$ with $f = q g + r$ and either $r = 0$ or $\deg r < \deg g$.
2. Every left ideal of $R$ is $R g$ for some $g$. So $R$ is left Noetherian and a left Ore domain.
3. $t R \cap s t R = 0$. So $R$ is not a right Ore domain.
:::

::: proof
1. We use induction on $\deg f$. If $f = 0$ or $\deg f < \deg g$, take $q = 0$ and $r = f$. Otherwise let $a t^m$ and $b t^n$ be the leading terms, with $m \geq n$, and put $c = a \, \sigma^{m-n}(b)^{-1}$. The leading term of $c t^{m-n} g$ is $c \sigma^{m-n}(b) t^m = a t^m$. So $f - c t^{m-n} g$ has smaller degree, and induction finishes the proof.
2. Let $L \neq 0$ be a left ideal, and let $g \in L$ be nonzero of least degree. For $f \in L$, part 1 gives $r = f - q g \in L$ with $r = 0$ or $\deg r < \deg g$. So $r = 0$ and $L = R g$. Every left ideal is finitely generated, so $R$ is left Noetherian (@thm:noeth-equivalent), and @prop:oreq-noetherian-domain applies.
3. By @eq:oreq-skew-product, $t \sum_j b_j t^j = \sum_j \sigma(b_j) t^{j+1}$ has all coefficients in $k(s^2)$, and $s t \sum_j b_j t^j$ has all coefficients in $s \, k(s^2)$. An element of both sets has its coefficients in $k(s^2) \cap s \, k(s^2) = 0$, by @eq:oreq-even-odd.
:::

::: example ex:oreq-division (A division with remainder)
Divide $f = t^2$ by $g = s t + 1$. The first step uses $c = \sigma(s)^{-1} = s^{-2}$, and $s^{-2} t g = t^2 + s^{-2} t$. The second step divides $- s^{-2} t$ with $c = - s^{-3}$. The result, which our program checks, is
$$ t^2 = (s^{-2} t - s^{-3}) (s t + 1) + s^{-3} . $$
On the other side no such division exists. If $t^2 = (s t + 1)(c t + e) + r'$ with $c, e, r' \in K$, then the coefficient of $t^2$ gives $s \sigma(c) = 1$, so $\sigma(c) = s^{-1}$. But $s^{-1} \notin k(s^2)$, since $s \notin k(s^2)$.
:::

## The free algebra embeds

::: theorem thm:oreq-free-embeds (The free algebra embeds in a division ring) {lean="none: Mathlib has no skew polynomial ring over k(s) with the substitution s to s^2"}
Let $k$ be a field and $D$ the division ring of left fractions of $R = k(s)[t; \sigma]$. Then $t$ and $s t$ generate a free algebra. So $k\langle x, y \rangle$ is isomorphic to a subring of the division ring $D$.
:::

::: proof
$R$ is a $k$-algebra with $k$ central and a domain, and $t R \cap s t R = 0$ by @prop:oreq-one-sided. Part 2 of @thm:oreq-jategaonkar shows that $t$ and $s t$ generate a free algebra in $R$. By @prop:oreq-one-sided and @thm:oreq-ore, $R$ is a subring of $D$.
:::

A direct check shows the same, and @fig:oreq-one-sided draws it. Each letter is $s^{\varepsilon} t$ with $\varepsilon \in \{0, 1\}$, and $t s^e = s^{2e} t$. By induction on $n$,
$$ (s^{\varepsilon_1} t)(s^{\varepsilon_2} t) \cdots (s^{\varepsilon_n} t) = s^{N} t^n , \qquad N = \varepsilon_1 + 2 \varepsilon_2 + \cdots + 2^{n-1} \varepsilon_n . $$
So a word of length $n$ in $t$ and $s t$ is $s^N t^n$, where $N$ has the binary digits $\varepsilon_1, \dots, \varepsilon_n$ from the right. Different words give different monomials $s^N t^n$, and these are linearly independent over $k$. Our program checks the words up to length $6$. @fig:oreq-embeds shows the rings of this section, each inside the next.

::: figure fig:oreq-one-sided {fig=a18-oreq-one-sided width=0.9}
The eight words of length $3$ in $t$ and $s t$. The word with the letters $s^{\varepsilon_1} t, s^{\varepsilon_2} t, s^{\varepsilon_3} t$ equals $s^N t^3$ with $N = \varepsilon_1 + 2 \varepsilon_2 + 4 \varepsilon_3$, so the words sit at the eight different places $N = 0, \dots, 7$.
:::

::: figure fig:oreq-embeds {fig=a18-oreq-embeds width=0.9}
Three rings, each inside the next. The free algebra is not Ore. The ring $k(s)[t; \sigma]$ is left Ore but not right Ore, and it lies in its division ring of left fractions $D$.
:::

So a ring that is not Ore can still lie in a division ring. But then the division ring is not made of left fractions of the ring: by @thm:oreq-ore those exist only for left Ore domains.

::: check chk:oreq-free-embeds

1. Compute $(s t)(s t)$ and $t (s t)$ in $R$.
2. Find the word in $t$ and $s t$ that equals $s^5 t^3$.
3. Replace $\sigma$ by the identity of $K$. Is the new ring left Ore? Is it right Ore?
:::
