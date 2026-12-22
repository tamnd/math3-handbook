---
title: Bytes that multiply
---

A linear code over the alphabet of bytes needs a field with 256 elements. The residues modulo 256 do not work, since $2 \cdot 128 = 0$ there. A5 built $\mathbb{F}_{256}$ from the polynomials over $\mathbb{F}_2$ of degree less than 8, with products reduced modulo an irreducible polynomial of degree 8. A sum is an XOR, and @alg:ffld-arith finds a product with eight shifts.

::: example ex:ffc-bytes (The product depends on the polynomial)
Take the bytes $\texttt{57}$ and $\texttt{83}$ in base 16. With the polynomial $x^8 + x^4 + x^3 + x + 1$ of the cipher AES, their product is $\texttt{C1}$. QR codes use $x^8 + x^4 + x^3 + x^2 + 1$, and there the product of the same bytes is $\texttt{31}$. The two fields are isomorphic, but the sender and the receiver must use the same polynomial.
:::

## What we use from A5

In this chapter $q$ is a prime power and $m \ge 1$. By @thm:ffld-existence and @thm:ffld-uniqueness there is one field $\mathbb{F}_{q^m}$ up to isomorphism. By @thm:ffld-subfields it has one subfield with $q$ elements, the set of all $a$ with $a^q = a$. This is $\mathbb{F}_q$. We use three more facts.

1. In $\mathbb{F}_{q^m}[x]$, the polynomial $x^{q^m} - x$ is the product of $x - a$ over all $a \in \mathbb{F}_{q^m}$ (@prop:ffld-roots-xq).
2. The group $\mathbb{F}_{q^m}^\times$ is cyclic of order $q^m - 1$. A power $g^k$ of a generator $g$ is a generator exactly when $\gcd(k, q^m - 1) = 1$. An element $a \ne 0$ is a generator exactly when $a^{(q^m - 1)/\ell} \ne 1$ for every prime $\ell$ that divides $q^m - 1$ (@prop:ffld-generators).
3. The map $a \mapsto a^q$ is an automorphism of $\mathbb{F}_{q^m}$, a power of the [[frobenius-automorphism|Frobenius automorphism]]. It fixes exactly the elements of $\mathbb{F}_q$. The elements $a, a^q, a^{q^2}, \dots$ are the conjugates of $a$ over $\mathbb{F}_q$.

A5 found the [[element-minimal-polynomial|minimal polynomial]] of $a$ from its conjugates for prime $q$ (@prop:ffld-conjugates). We need this for every $q$. Let $d \ge 1$ be the least number with $a^{q^d} = a$. Then the minimal polynomial of $a$ over $\mathbb{F}_q$ is
$$ (x - a)(x - a^q) \cdots (x - a^{q^{d-1}}) , \qquad \text{and } d \text{ divides } m . $$ {#eq:ffc-minpoly}

The proof is the same. The map $a \mapsto a^q$ is invertible, so the $d$ factors are distinct, and it permutes them. Hence the coefficients of the product lie in $\mathbb{F}_q$. If a polynomial over $\mathbb{F}_q$ has the root $a$, then it has the root $a^q$, so it is divisible by the product. Since $a^{q^m} = a$, the least period $d$ divides $m$.

::: check chk:ffc-opening
1. Which elements of $\mathbb{F}_{16}$ have two different conjugates over $\mathbb{F}_2$, and which have two over $\mathbb{F}_4$?
2. Why does the byte $\texttt{02}$ have an inverse in $\mathbb{F}_{256}$, but not modulo 256?
3. How many generators has the group $\mathbb{F}_{256}^\times$?
:::
