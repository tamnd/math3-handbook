---
title: Partitions and products
---

## Partitions and products {#sec:macd-d2-link link=D2,N5,T4}

This section links the chapter to D2, N5 and T4, and the rest of the book does not depend on it. It compares two kinds of proof, and then reads the series as functions.

### Two proofs of one identity

The triple product of @thm:macd-triple is the [[jacobi-triple-product>|Jacobi triple product]] of D2, proved here by another method: as the denominator identity of $\widehat{\mathfrak{sl}}_2$. In the same way @cor:macd-euler is the [[pentagonal-number-theorem>|pentagonal number theorem]] of D2. @prop:macd-level-three gives the product sides of the [[rogers-ramanujan-identities>|Rogers-Ramanujan identities]].

A proof by partitions works with one coefficient at a time. As @sec:macd-opening showed, the coefficient of $q^k$ in $\varphi(q)$ is $E(k) - O(k)$. Here $E(k)$ and $O(k)$ are the numbers of partitions of $k$ into an even and into an odd number of distinct parts. [[franklin-involution>|Franklin's involution]] pairs almost all of them. For a partition into distinct parts, let $s$ be its smallest part, and let $r$ be the length of the run $m, m - 1, m - 2, \dots$ that starts at the largest part $m$.

- If $s \le r$, remove the smallest part and add $1$ to each of the $s$ largest parts.
- If $s > r$, subtract $1$ from each of the $r$ largest parts and add a new smallest part $r$.

Each move keeps the sum and changes the number of parts by $1$, and the two moves undo each other. The moves fail only when the run reaches the smallest part and $s = r$ or $s = r + 1$. Then the partition is $r, r + 1, \dots, 2r - 1$ or $r + 1, \dots, 2r$. Its sum is $r(3r - 1)/2$ or $r(3r + 1)/2$, and it has $r$ parts. Together with the empty partition, these give the terms of @eq:macd-euler.

The triple product has such a proof too. Replace $x$ by $-x$ in @eq:macd-jacobi-form and divide by the factors $1 - q^{2n}$. We have to show
$$ \prod_{n \ge 1} (1 + xq^{2n-1})(1 + x^{-1}q^{2n-1}) = \prod_{n \ge 1} \frac{1}{1 - q^{2n}} \cdot \sum_{j \in \mathbb{Z}} x^j q^{j^2} . $$
A term on the left is a choice of two finite sets $C$ and $D$ of odd positive integers. It is $x^j q^e$, where $j$ is $|C| - |D|$ and $e$ is the sum of all elements of $C$ and $D$. Let $S$ consist of the elements of $C$ and of all negative odd integers except the $-d$ with $d \in D$. Then $S$ determines $C$ and $D$. List $S$ as $s_1 > s_2 > \cdots$. Below some negative bound $S$ contains every odd integer, and counting the elements of $S$ above this bound gives $s_i = 2j + 1 - 2i$ for all large $i$. So
$$ s_i = 2j + 1 - 2i + 2\lambda_i , \qquad \lambda_1 \ge \lambda_2 \ge \cdots \ge 0 , $$
with $\lambda_i = 0$ for large $i$. For fixed $j$ the sets $S$ are the same as the partitions $\lambda$. If $\lambda$ is empty, $S$ is the set of the odd integers up to $2j - 1$, and $e = 1 + 3 + \dots + (2|j| - 1) = j^2$. A step that raises one element of $S$ by $2$ raises $e$ by $2$, also the step from $-1$ to $1$. So $e = j^2 + 2(\lambda_1 + \lambda_2 + \cdots)$, and the sum over all partitions $\lambda$ gives the product of the $1/(1 - q^{2n})$. D2 treats both theorems in detail.

The proof in this chapter does not touch a single partition. All the cancellation happens in @thm:wkch-denominator, which is the character formula for the trivial module. The terms that survive are indexed by the Weyl group. Their signs are the determinants $\varepsilon(w)$, and their exponents are the points $\rho - w\rho$, which form the orbit of @fig:macd-lattice.

Each kind of proof does something that the other does not. The proofs by partitions are short and need no algebra. The proof by the Weyl group is longer, but one argument covers every affine matrix. It gave the quintuple product of @prop:macd-quintuple from $A_2^{(2)}$, and the power $\varphi^{\dim \dot{\mathfrak{g}}}$ for every simple $\dot{\mathfrak{g}}$ in @thm:macd-eta.

For the Rogers-Ramanujan identities the character formula gives only the product sides. @sec:macd-next says where the sums come from.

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
The exponents are the values of a positive definite quadratic form on a shifted lattice. Up to a constant factor, the weights $d(5\beta)$ are the values of the harmonic polynomial $P$ of @sec:macd-strange. Macdonald remarks that his proof does not explain why powers of $\eta$ should be related to root systems at all [@macdonald1972, p. 95].
