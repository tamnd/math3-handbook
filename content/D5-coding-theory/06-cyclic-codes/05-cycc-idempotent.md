---
title: Idempotents
---

When $\gcd(n, q) = 1$, each cyclic code also contains one word that acts on the code as the number 1.

## The ring as a product of fields

::: proposition prop:cycc-crt (The ring as a product of fields)
Let $\gcd(n, q) = 1$, and let $x^n - 1 = f_1 f_2 \cdots f_s$ be the factorization into distinct monic irreducible polynomials over $\mathbb{F}_q$. Then
$$ R_n \cong \mathbb{F}_q[x]/(f_1) \times \dots \times \mathbb{F}_q[x]/(f_s) , \qquad c \mapsto (c \bmod f_1, \dots, c \bmod f_s) , $$
and the factor $i$ is a field with $q^{\deg f_i}$ elements. A cyclic code with the generator polynomial $g$ becomes the set of all tuples that are 0 at each $i$ for which $f_i$ divides $g$.
:::

::: proof
For $i \ne j$ the polynomials $f_i$ and $f_j$ have gcd 1, so the ideals $(f_i)$ are pairwise coprime (@prop:ufd-pid-bezout). Their intersection consists of the common multiples, so it is $(x^n - 1)$. The [[ring-chinese-remainder|Chinese remainder theorem]] gives the isomorphism (@thm:rcrt-crt). Each factor is a field, because $f_i$ is irreducible (@prop:rquo-irreducible-maximal). A word $c$ lies in $C$ exactly when $g$ divides $c(x)$. Since $g$ is a product of distinct $f_i$, this holds exactly when each of them divides $c(x)$.
:::

::: lean prop:cycc-crt
:::

For $\gcd(n, q) > 1$ the proposition fails. For example, $1 + x$ is not 0 in $R_2$ over $\mathbb{F}_2$, but its square $1 + x^2$ is 0. This cannot happen in a product of fields. For $n = 7$ and $q = 2$ see @fig:cycc-crt.

::: figure fig:cycc-crt {fig=d5-cycc-crt width=0.95}
The ring $R_7$ over $\mathbb{F}_2$ as a product of fields with 2, 8 and 8 elements. Each row is an idempotent word and its three components. The index of $\theta$ is the least exponent in the coset of its factor. The last row, the sum of the first and the third, generates the $[7, 4]$ code with $g = 1 + x + x^3$.
:::

## The generating idempotent

An [[idempotent-element|idempotent]] of a ring is an element $e$ with $e^2 = e$.

::: theorem thm:cycc-idempotent (Each cyclic code has one identity)
Let $\gcd(n, q) = 1$, and let $C$ be a cyclic code of length $n$ over $\mathbb{F}_q$. There is exactly one $e \in C$ with $ec = c$ for all $c \in C$. It is idempotent and generates $C$ as an ideal, and no other idempotent generates $C$. A word $c \in R_n$ lies in $C$ exactly when $ec = c$.
:::

::: proof
Let $g$ and $h$ be the generator and the check polynomial. Since $gh = x^n - 1$ has no repeated factor, $g$ and $h$ have gcd 1. So there are $a, b \in \mathbb{F}_q[x]$ with $ag + bh = 1$ (@prop:ufd-pid-bezout). Let $e$ be the class of $ag$, which lies in $C$. For a codeword $c = mg$,
$$ e c = (1 - bh) m g = mg - bm \cdot gh = c \quad \text{in } R_n . $$

If $e'$ has the same property, then $e = e' e$, because $e \in C$, and $e e' = e'$, because $e' \in C$. So $e = e'$.

With $c = e$ we get $e^2 = e$. Each $c \in C$ is $ec$, so $C$ lies in the ideal of $e$, and this ideal lies in $C$. If $ec = c$, then $c \in C$ as a multiple of $e$. Last, let $f$ be an idempotent that generates $C$. Each $c \in C$ is $uf$ for some $u$, so $fc = uf^2 = uf = c$. By the uniqueness, $f = e$.
:::

::: lean thm:cycc-idempotent
:::

For the zero code $e = 0$, and for the full space $e = 1$.

::: definition def:cycc-idempotent (Generating idempotent)
Let $\gcd(n, q) = 1$. The **generating idempotent** of a cyclic code $C$ is the idempotent $e$ of @thm:cycc-idempotent.
:::

::: lean def:cycc-idempotent
:::

::: algorithm alg:cycc-idempotent (Generating idempotent)
1. input: $\gcd(n, q) = 1$, and the generator polynomial $g$ of a cyclic code of length $n$ over $\mathbb{F}_q$
2. $h \leftarrow (x^n - 1)/g$
3. find $a$ and $b$ with $ag + bh = 1$ by Euclid's algorithm (@alg:ffc-poly)
4. return $ag \bmod (x^n - 1)$
:::

::: lean alg:cycc-idempotent
:::

::: example ex:cycc-idempotent-seven (The idempotent of the code of length 7)
Let $g = 1 + x + x^3$, so $h = 1 + x + x^2 + x^4$. Here $x \cdot g + 1 \cdot h = 1$, so $a = x$ and $e = x g = x + x^2 + x^4$. Indeed $e^2 = x^2 + x^4 + x^8 = e$, since $x^8 = x$. The other $[7, 4]$ code, with $g = 1 + x^2 + x^3$, has the idempotent $x^3 + x^5 + x^6$.
:::

## The transform of the idempotent

Let $T$ be the defining set of $C$ and let $E$ be the transform of $e$. By @prop:ffc-convolution, $e^2 = e$ gives $E_j^2 = E_j$, so each $E_j$ is 0 or 1. Since $e \in C$, $E_j = 0$ for $j \in T$. For $j \notin T$ we have $g(\alpha^j) \ne 0$, and $eg = g$ gives $E_j = 1$. The inverse transform (@thm:ffc-fourier-inverse) gives a formula for the letters of $e$:
$$ e_i = \frac{1}{n} \sum_{j \notin T} \alpha^{-ij} . $$ {#eq:cycc-idempotent-zeros}

In the example, $E_0 = e(1) = 3 = 1$ in $\mathbb{F}_2$. Also $E_1 = \alpha + \alpha^2 + \alpha^4 = 0$, because $\alpha^4 = \alpha + \alpha^2$. For $j = 3$ the value is 1. This agrees with $T = \{1, 2, 4\}$.

The way back is a gcd. Among the roots $\alpha^j$ of $x^n - 1$, those with $j \in T$ are the roots of $e(x)$. So
$$ g = \gcd(e(x), x^n - 1) . $$ {#eq:cycc-gcd}

## Sums of idempotents

Let $\theta_i \in R_n$ be the element that is 1 in the field $i$ of @prop:cycc-crt and 0 in the others. It generates the code of $(x^n - 1)/f_i$. This is a minimal ideal: no ideal lies strictly between it and $\{0\}$. The idempotent $e$ is 1 in the fields that belong to $C$ and 0 in the others, so $e$ is the sum of these $\theta_i$. For length 7 the three $\theta_i$ are $1 + x + \dots + x^6$, $1 + x + x^2 + x^4$ and $1 + x^3 + x^5 + x^6$ (@fig:cycc-crt).

::: check chk:cycc-idempotent
1. Find the generating idempotent of the binary repetition code of odd length $n$, and that of the even weight code.
2. Let $\gcd(n, q) = 1$, and let $e$ be the generating idempotent of $C$. Which code has the idempotent $1 - e$?
3. Is $1 + x$ an idempotent of $R_3$ over $\mathbb{F}_2$? Which cyclic code does it generate?
:::
