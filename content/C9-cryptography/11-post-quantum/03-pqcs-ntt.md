---
title: Fast products
---

The schemes of FIPS 203 and FIPS 204 compute many products in the ring $R_q = \mathbb{Z}_q[X]/(X^n + 1)$ of @def:pqcs-ring, with $n = 256$. The rule of @eq:pqcs-negacyclic multiplies each coefficient of one factor with each coefficient of the other, so it costs $n^2 = 65536$ products in $\mathbb{Z}_q$. When $q$ is a prime with $q \equiv 1 \pmod{2n}$, a transform turns the product in $R_q$ into $n$ separate products in $\mathbb{Z}_q$, and the transform itself costs $(n/2) \log_2 n = 1024$ products.

## Roots of $X^n + 1$

Let $n$ be a power of 2, and let $q$ be a prime with $q \equiv 1 \pmod{2n}$. The group $\mathbb{Z}_q^\times$ is cyclic of order $q - 1$ (@prop:fab-field-cyclic). If $g$ generates it, then $\psi = g^{(q-1)/(2n)}$ has order $2n$. Then $\psi^n$ has order 2, and in a field the only element of order 2 is $-1$, since $x^2 = 1$ means $(x - 1)(x + 1) = 0$. So $\psi^n = -1$, and for each $i$,
$$ (\psi^{2i+1})^n = (\psi^n)^{2i+1} = (-1)^{2i+1} = -1 . $$
The $n$ numbers $\psi, \psi^3, \dots, \psi^{2n-1}$ are distinct, since $\psi$ has order $2n$, and each is a root of $X^n + 1$. A polynomial of degree $n$ has at most $n$ roots, so
$$ X^n + 1 = \prod_{i=0}^{n-1} (X - \psi^{2i+1}) \quad \text{in } \mathbb{Z}_q[X] . $$ {#eq:pqcs-linear-split}
This agrees with @thm:cycl-mod-q. The polynomial $X^n + 1$ is the cyclotomic polynomial $\Phi_{2n}$, and it splits into linear factors modulo $q$ exactly when $q \equiv 1 \pmod{2n}$.

::: theorem thm:pqcs-ntt (The number-theoretic transform)
Let $n$ be a power of 2, let $q$ be a prime with $q \equiv 1 \pmod{2n}$, and let $\psi \in \mathbb{Z}_q$ have order $2n$. For $a \in R_q$ put
$$ \mathrm{NTT}(a) = \big( a(\psi), a(\psi^3), \dots, a(\psi^{2n-1}) \big) \in \mathbb{Z}_q^n . $$
Then $\mathrm{NTT}$ is an isomorphism of rings from $R_q$ onto $\mathbb{Z}_q^n$, where $\mathbb{Z}_q^n$ has the product by coordinates. Its inverse sends $(\hat a_0, \dots, \hat a_{n-1})$ to the polynomial with the coefficients
$$ a_j = n^{-1} \psi^{-j} \sum_{i=0}^{n-1} \hat a_i \, \psi^{-2ij} \qquad (0 \le j < n) . $$ {#eq:pqcs-intt}
So for all $a, b \in R_q$, $ab = \mathrm{NTT}^{-1}\big(\mathrm{NTT}(a) \odot \mathrm{NTT}(b)\big)$, where $\odot$ is the product by coordinates.
:::

::: proof
The map is well defined. If $a' = a + (X^n + 1) h$, then $a'$ and $a$ take the same value at each root of $X^n + 1$. Evaluation at a point is a homomorphism of rings from $\mathbb{Z}_q[X]$ to $\mathbb{Z}_q$, so $\mathrm{NTT}$ is a homomorphism of rings.

Let $\omega = \psi^2$, an element of order $n$. For an integer $k$ put $S_k = \sum_{i=0}^{n-1} \omega^{ik}$. Then $\omega^k S_k = S_k$, since multiplication by $\omega^k$ only moves the terms in a cycle. So $S_k = 0$ when $\omega^k \ne 1$, and $S_k = n$ when $n \mid k$. Now let $\hat a = \mathrm{NTT}(a)$, so that $\hat a_i = \sum_{l} a_l \psi^{(2i+1)l}$. For $0 \le j < n$,
$$ \sum_{i=0}^{n-1} \hat a_i \psi^{-2ij} = \sum_{l=0}^{n-1} a_l \psi^l \sum_{i=0}^{n-1} \omega^{i(l - j)} = \sum_{l=0}^{n-1} a_l \psi^l S_{l-j} = n \, a_j \psi^j , $$
because $|l - j| < n$, so $n \mid l - j$ only for $l = j$. Here $n$ is invertible in $\mathbb{Z}_q$, since $q > 2n$. So the map of @eq:pqcs-intt undoes $\mathrm{NTT}$. Thus $\mathrm{NTT}$ is injective, and both sets have $q^n$ elements, so it is a bijection with this inverse. The last claim holds because $\mathrm{NTT}$ preserves products.
:::

The sums $S_k$ are the orthogonality of the Fourier basis of @prop:cip-dft-unitary, with a root of unity in $\mathbb{Z}_q$ in place of $e^{2\pi i/n}$. The extra factor $\psi^{(2i+1)l} = \psi^l \omega^{il}$ in each entry gives the sign on the wrap of $R_q$. A second proof uses the Chinese remainder theorem for the factors of @eq:pqcs-linear-split, and it is @exr:pqcs-ntt-crt. The map $\mathrm{NTT}$ is the **number-theoretic transform**.

::: example ex:pqcs-ntt-small (The transform for n = 4 and q = 17)
Here $17 \equiv 1 \pmod 8$. The powers of $\psi = 2$ modulo 17 are $2, 4, 8, 16, 15, 13, 9, 1$, so $\psi$ has order 8 and $\psi^4 = 16 = -1$. The roots of $X^4 + 1$ are $\psi = 2$, $\psi^3 = 8$, $\psi^5 = 15$ and $\psi^7 = 9$.

Take $a = 1 + 2X$ and $b = 3 + X^3$. By the rule of @eq:pqcs-negacyclic, $ab = 3 + 6X + X^3 + 2X^4 = 1 + 6X + X^3$, since $X^4 = -1$. Now the transform. The values of $a$ at $2, 8, 15, 9$ are $5, 0, 14, 2$, and those of $b$ are $11, 5, 12, 1$. The products by coordinates are $55, 0, 168, 2$, that is, $4, 0, 15, 2$ modulo 17. The values of $1 + 6X + X^3$ at the four roots are $21, 561, 3466, 784$, which are $4, 0, 15, 2$ modulo 17, as the theorem says.

@eq:pqcs-intt brings the coefficients back. Here $n^{-1} = 4^{-1} = 13$, $\psi^{-1} = 9$ and $\psi^{-2} = 13$. For $j = 0$ the sum is $4 + 0 + 15 + 2 = 21$, and $13 \cdot 21 = 273 \equiv 1$. For $j = 1$ the sum is $4 \cdot 1 + 0 \cdot 13 + 15 \cdot 16 + 2 \cdot 4 = 252 \equiv 14$, and $13 \cdot 9 \cdot 14 = 1638 \equiv 6$. These are the first two coefficients of $ab$.
:::

## The butterfly

The theorem gives a fast product only if the transform is fast. Direct evaluation at $n$ points costs $n^2$ products again. The fast method splits $X^n + 1$ in halves, again and again. For any $s$ and $m$,
$$ X^{2m} - s^2 = (X^m - s)(X^m + s) . $$ {#eq:pqcs-halves}
Let $r = r_{\mathrm{lo}} + X^m r_{\mathrm{hi}}$ have degree less than $2m$, with $r_{\mathrm{lo}}$ and $r_{\mathrm{hi}}$ of degree less than $m$. Since $X^m \equiv s$ modulo $X^m - s$ and $X^m \equiv -s$ modulo $X^m + s$,
$$ r \bmod (X^m - s) = r_{\mathrm{lo}} + s \, r_{\mathrm{hi}}, \qquad r \bmod (X^m + s) = r_{\mathrm{lo}} - s \, r_{\mathrm{hi}} . $$ {#eq:pqcs-butterfly}
Both remainders come from the $m$ products of $s$ with the coefficients of $r_{\mathrm{hi}}$. The pair of lines that makes $u + s v$ and $u - s v$ from $u$ and $v$ is a butterfly. Let $L = \log_2 n$, and let $\mathrm{BitRev}_L(k)$ be the number whose $L$ binary digits are those of $k$ in the reverse order.

::: algorithm alg:pqcs-ntt (The transform by butterflies)
Input: the coefficients $a_0, \dots, a_{n-1} \in \mathbb{Z}_q$ of $a \in R_q$, and $\psi$ of order $2n$. Output: $\hat a_i = a(\psi^{2 \, \mathrm{BitRev}_L(i) + 1})$ for $0 \le i < n$, in the place of $a_i$.

1. Set $k \gets 1$ and $m \gets n/2$.
2. While $m \ge 1$:
3. $\quad$ for $\mathit{start} = 0, 2m, 4m, \dots, n - 2m$:
4. $\qquad$ set $s \gets \psi^{\mathrm{BitRev}_L(k)}$ and $k \gets k + 1$;
5. $\qquad$ for $j = \mathit{start}, \dots, \mathit{start} + m - 1$: set $t \gets s \, a_{j+m}$, then $a_{j+m} \gets a_j - t$ and $a_j \gets a_j + t$.
6. $\quad$ Set $m \gets m/2$.
7. Return $a_0, \dots, a_{n-1}$.
:::

Why it works: picture the factors of $X^n + 1$ as a binary tree. The node at depth $\ell$ and place $b$, for $0 \le b < 2^\ell$, is
$$ X^{n/2^\ell} - \psi^{e(\ell, b)}, \qquad e(\ell, b) = \frac{n \, (2 \, \mathrm{BitRev}_\ell(b) + 1)}{2^\ell} . $$
The root is $X^n - \psi^n = X^n + 1$. For $\ell < L$ the exponent $e = e(\ell, b)$ is even. Reversing $\ell + 1$ digits gives $\mathrm{BitRev}_{\ell+1}(2b) = \mathrm{BitRev}_\ell(b)$ and $\mathrm{BitRev}_{\ell+1}(2b+1) = 2^\ell + \mathrm{BitRev}_\ell(b)$. So the two children have the exponents $e/2$ and $e/2 + n$. Since $\psi^{e/2 + n} = -\psi^{e/2}$, by @eq:pqcs-halves with $s = \psi^{e/2}$ the node is the product of its two children. The same count of digits shows $e/2 = \mathrm{BitRev}_L(2^\ell + b)$. Step 4 meets the node $(\ell, b)$ when $k = 2^\ell + b$, so it uses this $s$. By induction on $\ell$ and @eq:pqcs-butterfly, after the pass with block length $m = n/2^{\ell+1}$, block $b$ holds the remainder of $a$ modulo the node $(\ell + 1, b)$. At depth $L$ the node is $X - \psi^{2 \, \mathrm{BitRev}_L(b) + 1}$, and the remainder of $a$ modulo $X - x$ is $a(x)$.

Each pass costs $n/2$ products, one for each butterfly, and there are $L$ passes. So the transform costs $(n/2) \log_2 n$ products in $\mathbb{Z}_q$. The inverse runs the passes in the reverse order. From $u = r_{\mathrm{lo}} + s r_{\mathrm{hi}}$ and $v = r_{\mathrm{lo}} - s r_{\mathrm{hi}}$ it computes $u + v = 2 r_{\mathrm{lo}}$ and $s^{-1}(u - v) = 2 r_{\mathrm{hi}}$, and at the end it multiplies each coefficient by $2^{-L} = n^{-1}$. A product in $R_q$ then costs two transforms, $n$ products by coordinates and one inverse, about $3 (n/2) \log_2 n + 2n$ products: 3584 for $n = 256$, against 65536. @fig:pqcs-ntt shows the three passes for $n = 8$.

::: figure fig:pqcs-ntt {fig=c9-pqcs-ntt width=1.0}
@alg:pqcs-ntt for $n = 8$, $q = 17$ and $\psi = 3$, which has order 16, on the coefficients $1, 2, \dots, 8$. Each pass pairs rows $m = 4$, 2 and 1 apart. The coloured lines carry the lower value times the constant $s$ of the block, written in the middle. The right column holds the values of $a$ at $\psi^{2\,\mathrm{BitRev}_3(i) + 1}$, in the order of bit reversal. The 12 products are $(8/2) \log_2 8$.
:::

## The two primes of the standards

FIPS 203 uses $n = 256$ and $q = 3329$ [@fips203]. Here $q - 1 = 3328 = 2^8 \cdot 13$, so $2n = 512$ does not divide $q - 1$, and @alg:pqcs-ntt cannot reach the bottom of the tree.

::: proposition prop:pqcs-kyber-split (The splitting modulo 3329)
Let $q = 3329$. Then 17 has order 256 in $\mathbb{Z}_q^\times$, and no element of $\mathbb{Z}_q^\times$ has order 512. In $\mathbb{Z}_q[X]$,
$$ X^{256} + 1 = \prod_{i=0}^{127} \big( X^2 - 17^{2 \, \mathrm{BitRev}_7(i) + 1} \big) , $$ {#eq:pqcs-kyber-split}
and the 128 factors are distinct and irreducible.
:::

The proof is @exr:pqcs-kyber-split. The factors come from the halving steps of @alg:pqcs-ntt, with the constants $17^{\mathrm{BitRev}_7(k)}$. The tree stops at depth 7, where the factors are $X^2 - 17^e$ with $e$ odd. A square root of $17^e$ would have order 512, and 3329 has no element of this order. The repeated squares of 17 modulo 3329 are
$$ 17, \ 289, \ 296, \ 1062, \ 2642, \ 2580, \ 1729, \ 3328 , $$
so $17^{128} = 3328 = -1$ and $17^{256} = 1$. The order of 17 divides 256 and does not divide 128, so it is 256. @thm:cycl-mod-q predicts the number of factors at once. $X^{256} + 1$ is $\Phi_{512}$, $3329 \equiv 257 \pmod{512}$, and $257^2 = 66049 = 129 \cdot 512 + 1$. So 3329 has order 2 modulo 512, and $\Phi_{512}$ is a product of $256/2 = 128$ irreducible factors of degree 2. @fig:pqcs-splitting shows the tree.

::: figure fig:pqcs-splitting {fig=c9-pqcs-splitting width=1.0}
The factors of $X^{256} + 1$ modulo 3329, by @eq:pqcs-halves. Each node is the product of its two children $X^m - s$ and $X^m + s$. The left column gives the degree. The 128 leaves have degree 2, and none of them splits, because 3329 has no root of unity of order 512.
:::

So FIPS 203 runs seven passes of @alg:pqcs-ntt, with the constants $17^{\mathrm{BitRev}_7(k)}$ for $k = 1, \dots, 127$, the first of them $1729, 2580, 3289, 2642$. The result holds the 128 remainders of degree at most 1 [@fips203]. Two such remainders are multiplied modulo $X^2 - \gamma$ with five products in $\mathbb{Z}_q$, since $(a_0 + a_1 X)(b_0 + b_1 X) \equiv (a_0 b_0 + \gamma a_1 b_1) + (a_0 b_1 + a_1 b_0) X$. The inverse multiplies by $3303 = 128^{-1}$ modulo 3329.

FIPS 204 uses $n = 256$ and $q = 8380417$ [@fips204]. Here $q - 1 = 2^{13} \cdot 1023$, so 512 divides $q - 1$. The standard takes $\zeta = 1753$, and $1753^{256} \equiv -1$ modulo $q$, so 1753 has order 512. All factors of $X^{256} + 1$ are linear, and @alg:pqcs-ntt runs all eight passes.

::: check chk:pqcs-ntt
1. For which of the primes 17, 97, 193 and 257 does $X^{64} + 1$ split into linear factors?
2. How many products in $\mathbb{Z}_q$ does @alg:pqcs-ntt cost for $n = 1024$?
3. In @ex:pqcs-ntt-small, compute the coefficient $a_3$ of $ab$ from @eq:pqcs-intt.
:::
