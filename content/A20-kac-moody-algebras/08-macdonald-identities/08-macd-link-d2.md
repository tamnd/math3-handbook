---
title: Partitions and products
---

## Partitions and products {#sec:macd-d2-link link=D2,N5,T4}

This section links the chapter to D2, N5 and T4, and the rest of the book does not depend on it. It compares two kinds of proof, and then reads the series as functions.

### Two proofs of one identity

The triple product of @thm:macd-triple is the [[jacobi-triple-product>|Jacobi triple product]] of D2, proved here by another method: as the denominator identity of $\widehat{\mathfrak{sl}}_2$. In the same way @cor:macd-euler is the [[pentagonal-number-theorem>|pentagonal number theorem]] of D2. @prop:macd-level-three gives the product sides of the [[rogers-ramanujan-identities>|Rogers-Ramanujan identities]].

A proof by partitions works with one coefficient at a time. As @sec:macd-opening showed, the coefficient of $q^k$ in $\varphi(q)$ is $E(k) - O(k)$: the number of partitions of $k$ into an even number of distinct parts minus the number with an odd number. [[franklin-involution>|Franklin's involution]] pairs almost all of them. For a partition into distinct parts, let $s$ be its smallest part, and let $r$ be the length of the run $m, m - 1, m - 2, \dots$ that starts at the largest part $m$.

- If $s \le r$, remove the smallest part and add $1$ to each of the $s$ largest parts.
- If $s > r$, subtract $1$ from each of the $r$ largest parts and add a new smallest part $r$.

Each move keeps the sum and changes the number of parts by $1$, and the two moves undo each other. The moves fail only when the run reaches the smallest part and $s = r$ or $s = r + 1$. Then the partition is $k, k + 1, \dots, 2k - 1$ or $k + 1, \dots, 2k$. Its sum is $k(3k - 1)/2$ or $k(3k + 1)/2$, and it has $k$ parts. Together with the empty partition, these give the terms of @eq:macd-euler. D2 treats the details.

The proof in this chapter does not touch a single partition. All the cancellation happens in @thm:wkch-denominator, which is the character formula for the trivial module. The terms that survive are indexed by the Weyl group. Their signs are the determinants $\varepsilon(w)$, and their exponents are the points $\rho - w\rho$, which form the orbit of @fig:macd-lattice.

Each kind of proof does something that the other does not. The proof by partitions is short and needs no algebra. The proof by the Weyl group is longer, but one argument covers every affine matrix. It gave the quintuple product of @prop:macd-quintuple from $A_2^{(2)}$, and the power $\varphi^{\dim \dot{\mathfrak{g}}}$ for every simple $\dot{\mathfrak{g}}$ in @thm:macd-eta.

For the Rogers-Ramanujan identities the division of labour is different. @prop:macd-level-three gives only the products. The equality with the sums of @eq:macd-rogers-ramanujan, or with the partitions whose parts differ by at least $2$, needs more than the character formula.

### Theta functions

So far $q$ and $x$ were formal variables. Let now $x$ and $q$ be complex numbers with $x \ne 0$ and $|q| < 1$. Both sides of @eq:macd-jacobi-form converge absolutely, and the formal identity becomes an identity of holomorphic functions. Put
$$ q = e^{\pi i\tau}, \qquad x = -e^{2\pi iw}, \qquad \operatorname{Im}\tau > 0 . $$
The sum side becomes the [[theta-function>|Jacobi theta function]]
$$ \vartheta(w, \tau) = \sum_{j \in \mathbb{Z}} e^{\pi ij^2\tau + 2\pi ijw} = \prod_{n \ge 1} \big(1 - q^{2n}\big)\big(1 + e^{2\pi iw}q^{2n-1}\big)\big(1 + e^{-2\pi iw}q^{2n-1}\big) . $$
The sum is how one sees that $\vartheta$ is periodic, $\vartheta(w + 1, \tau) = \vartheta(w, \tau)$. The product is how one sees its zeros: a factor vanishes when $e^{2\pi iw} = -q^{\pm(2n - 1)}$. So $\vartheta(\cdot, \tau)$ vanishes exactly at the points $w = \frac12 + \frac{\tau}{2} + a + b\tau$ with $a, b \in \mathbb{Z}$.

### Modular forms

In T4 the variable is $q = e^{2\pi i\tau}$, and $\eta(\tau) = q^{1/24}\varphi(q)$. The function
$$ \Delta(\tau) = \eta(\tau)^{24} = q \prod_{n \ge 1} (1 - q^n)^{24} $$
is a [[modular-form>|modular form]] of weight $12$. The algebra $\mathfrak{sl}_5$ has dimension $24$, $h^\vee = 5$ and $|\dot\rho|^2 = 10$. So the strange formula gives the factor $q^{24/24} = q$ in front, and @cor:macd-eta-function writes $\Delta$ as a sum over the lattice $M$ of $\mathfrak{sl}_5$:
$$ \Delta(\tau) = \sum_{\beta \in M} d(5\beta)\, q^{|\dot\rho + 5\beta|^2/10} . $$
The exponents are the values of a positive definite quadratic form on a shifted lattice, and the weights $d(5\beta)$ are, up to a constant factor, the values of the harmonic polynomial $P$ of @sec:macd-strange. Macdonald remarks that his proof does not explain why powers of $\eta$ should be related to root systems at all [@macdonald1972, p. 95].
