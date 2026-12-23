---
title: Zeros of cyclic codes
---

In this section $\gcd(n, q) = 1$, and $\alpha$ is an element of order $n$ in the extension $\mathbb{F}_{q^m}$, with $m$ the order of $q$ modulo $n$. Then $x^n - 1$ is the product of the distinct factors $x - \alpha^i$ (@eq:ffc-xn-linear).

::: definition def:cycc-defining-set (Defining set)
Let $C$ be a cyclic code of length $n$ over $\mathbb{F}_q$ with the generator polynomial $g$. The **defining set of a cyclic code** $C$ with respect to $\alpha$ is $T = \{ i \in \mathbb{Z}/n\mathbb{Z} : g(\alpha^i) = 0 \}$.
:::

::: lean def:cycc-defining-set
:::

The elements $\alpha^i$ with $i \in T$ are called the zeros of $C$.

::: theorem thm:cycc-zeros (Codes from their zeros) {lean="none: rests on prop:ffc-coset-degree"}
Let $\gcd(n, q) = 1$, and let $C$ be a cyclic code of length $n$ over $\mathbb{F}_q$ with the defining set $T$.

1. The set $T$ is a union of cyclotomic cosets of $q$ modulo $n$, $g = \prod_{i \in T} (x - \alpha^i)$, and $\dim C = n - \lvert T \rvert$.
2. A word $v \in \mathbb{F}_q^n$ lies in $C$ exactly when $V_j = v(\alpha^j) = 0$ for all $j \in T$.
3. Each union of cyclotomic cosets is the defining set of exactly one cyclic code.
:::

::: proof
1. By @thm:ffc-xn-factor, $g$ is a product of distinct polynomials $M_s$. The roots of $M_s$ are the $\alpha^i$ with $i \in K_s$, each once (@prop:ffc-coset-degree). So $T$ is the union of these $K_s$, and $g$ is the product of the $x - \alpha^i$ with $i \in T$. The dimension is $n - \deg g$.
2. If $g$ divides $v(x)$, then each root of $g$ is a root of $v(x)$. Conversely, let $V_j = 0$ for all $j \in T$. By @thm:pring-roots the product $g$ divides $v(x)$ in $\mathbb{F}_{q^m}[x]$. Division by the monic $g$ in $\mathbb{F}_q[x]$ gives a remainder that is also the remainder in $\mathbb{F}_{q^m}[x]$, since that is unique. So it is 0, and $v \in C$ by @thm:cycc-generator.
3. A union of the cosets $K_s$ with $s \in S'$ is the defining set of the code with $g = \prod_{s \in S'} M_s$. By part 1, $T$ determines $g$ and so $C$.
:::

For a word over $\mathbb{F}_q$ the value $V_s = 0$ gives $V_j = 0$ on the whole coset $K_s$ (@prop:ffc-conjugate-spectrum). So one equation $v(\alpha^s) = 0$ over $\mathbb{F}_{q^m}$ for each coset in $T$ is enough. In @ex:cycc-seven, $T = \{1, 2, 4\}$ and the only equation is $v(\alpha) = 0$.

The defining set depends on $\alpha$. If $\alpha' = \alpha^u$ with $\gcd(u, n) = 1$, then $g(\alpha'^i) = 0$ exactly when $ui \in T$. So the defining set with respect to $\alpha'$ is $u^{-1} T$. For the code of @ex:cycc-seven and $\alpha' = \alpha^3$ it is $5 \cdot \{1, 2, 4\} = \{3, 5, 6\}$.

## Hamming codes

::: proposition prop:cycc-hamming-cyclic (Binary Hamming codes are cyclic) {lean="none: rests on thm:cycc-zeros"}
Let $m \ge 2$, $n = 2^m - 1$, and let $\alpha$ be a generator of $\mathbb{F}_{2^m}^\times$. The binary cyclic code of length $n$ with the defining set $K_1 = \{1, 2, 4, \dots, 2^{m-1}\}$ is equivalent to $\operatorname{Ham}(m, 2)$.
:::

::: proof
By @thm:cycc-zeros a word $c$ lies in the code exactly when $c(\alpha) = \sum_i c_i \alpha^i = 0$. Take a basis of $\mathbb{F}_{2^m}$ over $\mathbb{F}_2$ and write $\alpha^i$ as a column of $m$ bits. Then the equation is $H c^{\mathsf T} = 0$, where $H$ has the columns $\alpha^0, \dots, \alpha^{n-1}$. Since $\alpha$ is a generator, these are all nonzero vectors of $\mathbb{F}_2^m$, each once. So $H$ is a matrix as in @def:hgol-hamming, and another order of its columns gives an equivalent code.
:::

The generator polynomial is $M_1$, a primitive polynomial. For $m = 4$ we can take $1 + x + x^4$. For $q > 2$ the same argument needs a condition on $m$ (@exr:cycc-hamming-q).

## The binary Golay code

Modulo 23 the cosets of 2 are $\{0\}$, $K_1$ and $K_5$, with 1, 11 and 11 elements. So there are two binary cyclic $[23, 12]$ codes. One of them has the generator polynomial
$$ g = 1 + x^2 + x^4 + x^5 + x^6 + x^{10} + x^{11} . $$ {#eq:cycc-golay-g}
Let $\alpha$ be a root of this $g$. Then its defining set is $K_1 = \{1, 2, 3, 4, 6, 8, 9, 12, 13, 16, 18\}$ (@fig:cycc-zeros).

::: figure fig:cycc-zeros {fig=d5-cycc-zeros width=1}
The exponents $i$ of the roots $\alpha^i$ of $x^{15} - 1$ (left) and of $x^{23} - 1$ (right). Filled points form the defining set of the Hamming code of length 15 and of the cyclic Golay code. The closed path multiplies by 2.
:::

::: proposition prop:cycc-golay-cyclic (The binary Golay code is cyclic) {lean="none: needs an explicit permutation of the 23 positions that maps one code onto the other; it is not in the module"}
The binary cyclic code of length 23 with the generator polynomial of @eq:cycc-golay-g is equivalent to the Golay code $\mathcal{G}_{23}$ of @def:hgol-golay.
:::

::: proof
Number the positions of $\mathcal{G}_{23}$ from 1 to 23. For $i = 0, 1, \dots, 22$ move the letter of $x^i$ to the position that is entry $i + 1$ of the list
$$ \begin{gathered} 1, 2, 3, 4, 5, 12, 17, 21, 19, 18, 14, 10, \\ 16, 22, 20, 9, 7, 15, 8, 6, 13, 11, 23 . \end{gathered} $$
The words $g, xg, \dots, x^{11} g$ form a basis of the cyclic code. The test `TestGolay` in `examples/D5/cyclic` checks that the permutation sends all twelve into $\mathcal{G}_{23}$. So it sends the cyclic code into $\mathcal{G}_{23}$. Both codes have dimension 12, so they are equivalent.
:::

So the cyclic code is a perfect $[23, 12, 7]$ code (@thm:hgol-golay23-perfect). A register with 11 cells encodes it.

The defining set contains the four consecutive exponents 1, 2, 3, 4. Chapter 7 proves that then $d \ge 5$, and Section 6.6 proves that the odd weights are at least 7.

::: check chk:cycc-zeros
1. Let $\alpha \in \mathbb{F}_{16}$ with $\alpha^4 = \alpha + 1$. Give the defining set and the dimension of the binary cyclic code of length 15 with $g = (1 + x)(1 + x + x^4)$. Which words of the Hamming code does it contain?
2. Let $\gcd(n, q) = 1$. What does $0 \in T$ say about the codewords?
3. How many binary cyclic codes of length 23 are there, and what are their dimensions?
:::
