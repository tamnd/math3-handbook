---
title: Solutions
---

## Check yourself

::: answer chk:orn-opening
1. The second shift. The word $ooo$ of its frequent symbol has the probability $\frac18$. In the first shift each word of length $3$ has the probability $\frac1{64}$.
2. The law $(\frac12, \frac14, \frac14)$ has the entropy $\frac12 \cdot 1 + \frac12 \cdot 2 = \frac32$ bits.
3. Their entropies are $\log 2$ and $\log 4$, and entropy is an invariant (@prop:kse-invariant).
:::

::: answer chk:orn-isomorphism
1. Yes. Let $s(x, y) = (y, x)$. With $e = \lfloor 2y \rfloor$ we have $B^{-1}(x, y) = (\frac{x + e}{2}, 2y - e) = sBs(x, y)$. So $s$ is an isomorphism from $B$ to $B^{-1}$.
2. For each set there is a null set on which the relation of the sets can fail. A union of countably many null sets is a null set. For all sets of $\mathcal{C}$ at once the union can be the whole space.
3. No. This $\varphi$ is a factor map: given $z_0$, the values $z_i + z_{i+1} \bmod 2$ for $-n \le i < n$ and the values $z_i$ for $-n \le i \le n$ determine each other, so all words of the image have the same probability. But $z$ and the text with all bits changed have the same image. The change of all bits preserves the measure, so each set of measure $1$ contains such a pair. So $\varphi$ is not one to one on any set of measure $1$.
:::

::: answer chk:orn-meshalkin
1. Only $y_7$. The bit at the place $4$ moves to the partner $7$, and $y_7$ changes from $01$ to $11$.
2. The partner is at $i + 1$ if the next bracket is a close bracket, with the probability $\frac12$. It is at $i + 3$ exactly if the next three types are open, close, close, with the probability $\frac18$.
3. Then the two symbols $y_j$ and $y_{j'}$ would share a bit. They would not be independent, and the image law would not be a product.
:::

::: answer chk:orn-codes
1. Yes, with window $3$ and $f(x_{-3}, \dots, x_3) = x_3$. The inverse is $x_i \mapsto x_{i-3}$, with window $3$ as well.
2. It is $\frac12(\frac14 + 0 + \frac14) = \frac14$.
3. Let $\delta$ be the distance. By @prop:orn-dbar-entropy with $k = 2$ we have $\log 2 - 0 \le H(\delta, 1 - \delta)$. The right side is less than $\log 2$ for $\delta \ne \frac12$. So $\delta = \frac12$.
:::

::: answer chk:orn-joinings
1. It has one element, the point mass at the only point of $X \times Y$.
2. The product $\mu \times \mu$, and the measures $\lambda_{T^k}$ on the graphs of $T^k$ for $k \ge 0$. They are different: if $\lambda_{T^k} = \lambda_{T^l}$ with $k < l$, then $T^l = T^k$ almost everywhere, and so $T^{l-k} = \mathrm{id}$ almost everywhere, because $T^k$ preserves $\mu$. Since there are no atoms, there is a set $E$ with a measure strictly between $0$ and $\frac{1}{l-k}$. The union of the $T^{-j}E$ with $0 \le j < l - k$ is invariant with a measure strictly between $0$ and $1$, so $T$ is not ergodic.
3. The pairs $(x_i, y_i)$ are independent with the law $(0.45, 0.45, 0.05, 0.05)$. So the entropy is $1 + H(0.9, 0.1) = 1.469$ bits.
:::

::: answer chk:orn-sinai
1. For all $r$ in $(0, 1)$. The entropy $H(r, 1 - r)$ is at most $\log 2$, and the partition by $x_0$ has the entropy $\log 2$, so part 1 applies.
2. For finite alphabets there are finitely many words $(x_{-n}, \dots, x_n, y_0)$. So the set $\{ y_0 \ne f(x_{-n}, \dots, x_n) \}$ is a finite union of cylinders and is open and closed. The compactness of $J$ in Step 3 needs finite alphabets too.
3. Only the shift with one symbol, because a factor has at most the entropy $0$.
:::

::: answer chk:orn-ornstein
1. Yes. The square of the shift of $(\frac12, \frac12)$ is the shift of the pairs of bits, by @exr:orn-square. This needs no theorem of Ornstein.
2. The exchange of the two coordinates is a homeomorphism that commutes with the shift. It turns a joining of $\mu$ and $\nu$ into one of $\nu$ and $\mu$, and invariant sets into invariant sets.
3. No. The map $z_i + z_{i+1} \bmod 2$ of @chk:orn-isomorphism is two to one, and both sides are the shift of $(\frac12, \frac12)$. If the factor is a Bernoulli shift, the theorem says that some other map is an isomorphism.
:::

::: answer chk:orn-k
1. No. It is not mixing (@thm:wmx-mixing-examples), so @thm:orn-k-mixing excludes it.
2. The set of the pairs $(z, t)$ with $t$ in an arc of length $\frac12$. Its partition sees only the rotation, and the rotation has entropy $0$.
3. The third. Here $T^{-n}\mathcal{B} = \mathcal{B}$ for all $n$, since $T$ is invertible, and the intersection is $\mathcal{B}$.
:::

::: answer chk:orn-computing
1. The symbol $y_j$ depends only on $x_j$ and on brackets before the place $j$. On the way back the bit of an open bracket stands at its partner, which comes later. So the way back reads from right to left.
2. For $n = 1$ the blocks are single symbols. The cheapest coupling has $\mathbb{P}(x_0 \ne y_0) = d_{TV}$, by the proof of @prop:orn-dbar-iid.
3. Then the laws of all blocks agree, so the processes are the same.
:::

## Solutions

::: solution exr:orn-two-three
Entropy separates them: $\log 2$ and $\log 3$. Ergodicity, mixing and the class of the operator $U_T$ up to unitary maps do not. Both have countable Lebesgue spectrum by @thm:kpm-lebesgue.
:::

::: solution exr:orn-six
For example $(\frac12, \frac14, \frac1{16}, \frac1{16}, \frac1{16}, \frac1{16})$. In bits the entropy is $\frac12 \cdot 1 + \frac14 \cdot 2 + 4 \cdot \frac1{16} \cdot 4 = 2$.
:::

::: solution exr:orn-spectral
Let $\varphi : X' \to Y'$ be an isomorphism and $Wf = f \circ \varphi$ for $f \in L^2(\nu)$. Since $\varphi_*\mu = \nu$, $W$ preserves norms. It is onto, because $g \in L^2(\mu)$ is the image of $g \circ \varphi^{-1}$. So $W$ is unitary. Finally $W U_S f = f \circ S \circ \varphi = f \circ \varphi \circ T = U_T W f$.
:::

::: solution exr:orn-six-brackets
The pairs are $(2, 3)$, $(4, 5)$ and $(1, 6)$. So $y = o \; o \; 01 \; o \; 00 \; 11$. Back: the close bracket at the place $6$ has the bits $11$. Its own bit is the second one, and its partner $1$ gets the first one. In the same way $01$ gives the bit $0$ to the place $2$ and the bit $1$ to the place $3$, and $00$ gives $0$ to the places $4$ and $5$. This is the text $(1 \; (0 \; )1 \; (0 \; )0 \; )1$.
:::

::: solution exr:orn-product
Let $p$ be a law on $A$ and $q$ one on $B$. The map $((x_i), (y_i)) \mapsto ((x_i, y_i))$ from $A^{\mathbb{Z}} \times B^{\mathbb{Z}}$ to $(A \times B)^{\mathbb{Z}}$ is a bijection. It is measurable in both directions, since each symbol on one side is a function of one symbol of each text on the other side. It commutes with the shifts. A cylinder with the pairs $(a_i, b_i)$ at the places $i \in F$ has the measure $\prod_{i \in F} p(a_i)q(b_i)$ on both sides. So the measures agree. For two fair coins the law is $(\frac14, \frac14, \frac14, \frac14)$.
:::

::: solution exr:orn-square
Let $q = p^n$ be the product law on $A^n$. The map $\varphi(x)_i = (x_{in}, x_{in+1}, \dots, x_{in+n-1})$ is a bijection from $A^{\mathbb{Z}}$ to $(A^n)^{\mathbb{Z}}$, measurable in both directions. The blocks for different $i$ use different places, so they are independent, each with the law $q$. We have $\varphi(\sigma^n x)_i = \varphi(x)_{i+1}$. So $\varphi$ is an isomorphism to the shift of $p^n$. Its entropy is $H(p^n) = nH(p)$, in agreement with part 1 of @prop:kse-rules.
:::

::: solution exr:orn-triangle
Let $\lambda_1$ be a best joining of $\mu$ and $\nu$, and $\lambda_2$ one of $\nu$ and $\rho$. Let $K = A^{\mathbb{Z}}$. We code the texts as real numbers. Let $A = \{0, \dots, k - 1\}$, and let $i_1, i_2, \dots$ be a list of all places in $\mathbb{Z}$. The number $\sum_{j \ge 1} x_{i_j}(k + 1)^{-j}$ has the digits $x_{i_1}, x_{i_2}, \dots$ in base $k + 1$. The digit $k$ never occurs, so different texts give different numbers. The map is continuous, so it is a homeomorphism from $K$ to a compact set in $\mathbb{R}$. Hence @thm:cexp-regular-exists gives regular conditional laws: $\kappa_1(y, dx)$ of $x$ given $y$ for $\lambda_1$, and $\kappa_2(y, dz)$ of $z$ given $y$ for $\lambda_2$.

Let $\tau$ be the probability on $K^3$ with
$$ \int f \, d\tau = \int_K \int_K \int_K f(x, y, z) \, \kappa_1(y, dx) \, \kappa_2(y, dz) \, \nu(dy) . $$
By @thm:cexp-disintegration the pair $(x, y)$ has the law $\lambda_1$ under $\tau$, and $(y, z)$ has the law $\lambda_2$.

Let $S$ be the shift on all three texts, and let $\tau_n = \frac1n \sum_{k<n} S^k_*\tau$. Since $\lambda_1$ and $\lambda_2$ are invariant, the pairs $(x, y)$ and $(y, z)$ have the laws $\lambda_1$ and $\lambda_2$ under each $\tau_n$. By compactness a subsequence converges weakly to a measure $\bar\tau$. It has the same laws of the pairs. It is invariant, because $\tau_n$ and $S_*\tau_n$ differ by at most $\frac2n$ on each set. So the law of $(x, z)$ under $\bar\tau$ is one of the measures in the definition of $\bar d(\mu, \rho)$, and
$$ \bar d(\mu, \rho) \le \bar\tau \{ x_0 \ne z_0 \} \le \bar\tau \{ x_0 \ne y_0 \} + \bar\tau \{ y_0 \ne z_0 \} = \bar d(\mu, \nu) + \bar d(\nu, \rho) . $$
:::

::: solution exr:orn-inverse
Read the piece from right to left with an empty stack. At a close bracket $(b, b')$ write $)b'$ and put $b$ on the stack. At a symbol $o$ take the top bit $b$ from the stack and write $(b$. If the stack is empty, write an open bracket with an unknown bit.

The stack holds the first bits of the close brackets that have been read and are still without a partner, the leftmost on top. The partner of the open bracket at $i$ is the first close bracket to the right of $i$ that is not used by a bracket in between. This is the one on top of the stack. So the rule is right. The unknown bits are those of the open brackets whose partner is after the piece. The bits of all close brackets are known. The function `Decode` of the package does this.
:::

::: solution exr:orn-graph
For $B \in \mathcal{B}$ and $C \in \mathcal{C}$ the sets $B \times C$ and $(B \cap \varphi^{-1}C) \times Y$ differ by a $\lambda$-null set, because $y = \varphi(x)$ almost surely. So
$$ \lambda(B \times C) = \lambda((B \cap \varphi^{-1}C) \times Y) = \mu(B \cap \varphi^{-1}C) = \lambda_\varphi(B \times C) . $$
The rectangles form a π-system that generates the product σ-algebra, so $\lambda = \lambda_\varphi$ by @thm:salg-uniqueness. With $B = X$ we get $\nu(C) = \mu(\varphi^{-1}C)$.

Since $\lambda$ is invariant, the pair $(Tx, Sy)$ has the law $\lambda$ too. So $Sy = \varphi(Tx)$ almost surely. Also $Sy = S\varphi(x)$ almost surely. Hence $\varphi(Tx) = S\varphi(x)$ for $\mu$-almost every $x$. On a standard space this is enough for a factor map, by the text after @def:mps-factor.

If also $x = \psi(y)$, then $\psi(\varphi(x)) = x$ for almost every $x$. So $\varphi$ is one to one on a set of measure $1$. By the text after @def:orn-isomorphism it is an isomorphism on a set of measure $1$, and its inverse is $\psi$ almost everywhere.
:::

::: solution exr:orn-one-sided
Let $P = p^{\mathbb{N}}$ and $Q = q^{\mathbb{N}}$ be the measures on the one-sided texts. Suppose that $\varphi : X' \to Y'$ is an isomorphism with the inverse $\psi$. Let $N$ be the complement of $X'$. A text $x$ has the four preimages $ax$ with $a \in A$. The set of the $x$ with $ax \in N$ has the measure $P(N \cap [a]) / p(a) = 0$. So for almost every $x$ the point $x$ and its four preimages lie in $X'$. In the same way, for $Q$-almost every $y$ the point $y$ and its five preimages lie in $Y'$. Since $\varphi_*P = Q$, there is an $x$ for which the first holds for $x$ and the second for $y = \varphi(x)$.

If $\sigma x' = x$, then $\sigma\varphi(x') = \varphi(x) = y$. So $\varphi$ maps the preimages of $x$ into those of $y$. In the same way $\psi$ maps the preimages of $y$ into those of $x$, because $\psi\sigma = \sigma\psi$ on $Y'$. These two maps are inverse to each other. So a set with four elements has a bijection to one with five elements, a contradiction.
:::

::: solution exr:orn-algebra
*If $\Phi$ is onto.* Let $B_1, B_2, \dots$ generate $\mathcal{B}$ and separate the points of $X$. For each $i$ there is a $C_i \in \mathcal{C}$ with $\Phi[C_i] = [B_i]$, so $B_i \mathbin{\triangle} \varphi^{-1}C_i$ is a null set $N_i$. Let $N = \bigcup_i N_i$. Let $x, x' \notin N$ with $\varphi(x) = \varphi(x')$. Then $x \in B_i$ exactly if $\varphi(x) \in C_i$, and the same holds for $x'$. So $x$ and $x'$ lie in the same sets $B_i$, and $x = x'$. Hence $\varphi$ is one to one outside $N$. By the text after @def:orn-isomorphism there is a set of measure $1$ on which it is an isomorphism.

*If $\varphi$ is an isomorphism.* Let $\varphi : X' \to Y'$ have a measurable inverse, and let $\Phi[C] = [\varphi^{-1}C]$. This map respects the operations and the measure, and $\varphi^{-1}S^{-1}C$ and $T^{-1}\varphi^{-1}C$ agree up to a null set. For $B \in \mathcal{B}$ the set $C = \varphi(B \cap X')$ is the preimage of $B \cap X'$ under the measurable map $\varphi^{-1} : Y' \to X'$. So $C \in \mathcal{C}$, and $\varphi^{-1}C = B \cap X'$. Hence $\Phi[C] = [B]$, and $\Phi$ is onto.
:::

::: solution exr:orn-rotations
Let $\theta(t) = (2t, 3t)$ from the circle $\mathbb{T}$ to $\mathbb{T}^2$, and let $\lambda = \theta_*m$. We have $\theta(t + \gamma) = \theta(t) + (2\gamma, 3\gamma)$. So $\theta$ is a factor map from the rotation by $\gamma$ to $\mathbb{T}^2$ with $\lambda$ and the product of the two rotations. The maps $t \mapsto 2t$ and $t \mapsto 3t$ preserve $m$, so $\lambda$ is a joining. A factor of an ergodic system is ergodic, and so $\lambda$ is ergodic.

It is not the product: the integral of $e^{2\pi i(3u - 2v)}$ is $1$ for $\lambda$, since $3 \cdot 2t = 2 \cdot 3t$, and it is $0$ for the product. It is not on a graph over $u$. The points $t$ and $t + \frac12$ give the same $u = 2t$ and two different values $v = 3t$ and $3t + \frac12$. If $v = \varphi(u)$ held for almost every $t$, it would hold for $t$ and $t + \frac12$ at the same time for almost every $t$, a contradiction. For a graph over $v$ use $t$ and $t + \frac13$ in the same way.
:::

::: solution exr:orn-positive
First, $T$ is ergodic. If $E$ is invariant, then for $\xi = \{E, E^c\}$ all joins $\xi_0^{n-1}$ are $\xi$, so $h_\mu(T, \xi) = 0$. Hence $H(\xi) = 0$ and $\mu(E)$ is $0$ or $1$.

Suppose that $T$ is not weakly mixing. By @thm:wmx-eigenfunctions there is an eigenfunction $f$ that is not constant, with $f \circ T = cf$. Since $T$ preserves $\mu$, $\lvert c \rvert = 1$. The function $\lvert f \rvert$ is invariant, so it is constant, and we may take $\lvert f \rvert = 1$. Let $\nu = f_*\mu$, a measure on the unit circle that is invariant under $R(w) = cw$. So $f$ is a factor map to the system of $R$ and $\nu$.

This factor has entropy $0$. If $c$ is not a root of unity, $R$ is an irrational rotation. It has only one invariant probability, the uniform measure, so the entropy is $0$ by @ex:kse-rotation. If $c^k = 1$, then $f^k$ is invariant, so it is constant and $f$ has at most $k$ values. Then $R$ permutes finitely many points, and the entropy is $0$ by @exr:kse-permutation.

Since $f$ is not constant, there is an arc $D$ with $0 < \nu(D) < 1$. The partition $\xi$ into $f^{-1}D$ and its complement has $H(\xi) > 0$. But $h_\mu(T, \xi) = h_\nu(R, \{D, D^c\}) = 0$. This contradicts the hypothesis.

For the last claim let $\varphi$ be a factor map to $(Y, \nu, S)$ and $\eta$ a finite partition of $Y$ with $H(\eta) > 0$. The partition $\varphi^{-1}\eta$ has the same measures of the cells, and so have the joins. So $h_\nu(S, \eta) = h_\mu(T, \varphi^{-1}\eta) > 0$.
:::

::: solution exr:orn-two-coins
Write the symbols of the second shift as pairs $(a, b)$ of bits. The map to the first bits is a factor map to the shift of $(\frac12, \frac12)$. The other way is impossible, because a factor of the shift of $(\frac12, \frac12)$ has at most the entropy $\log 2 < \log 4$ (@prop:kse-invariant).

For $k \in \mathbb{Z}$ let $\varphi_k(a, b)_i = a_i + b_{i+k} \bmod 2$. It commutes with the shift. Given the text $b$, the image is the text $a$ with some bits changed by a fixed rule, so it is a sequence of independent fair bits. So $\varphi_k$ is a factor map to the shift of $(\frac12, \frac12)$. Let $k \ne l$. We show that $\varphi_k(a, b)$ and $\varphi_l(a, b)$ are independent. The bits $a_i + b_{i+k}$ and $a_i + b_{i+l}$ for $\lvert i \rvert \le n$ are sums of independent fair bits. No nonempty set of them has the sum $0$ in all cases. Indeed, let $i$ run through the places at which at least one of the two is in the set. The sum must not contain a bit $a_i$, so both are in the set for each such $i$. Then the sum is that of the $b_{i+k} + b_{i+l}$. For the largest such $i$ the bit $b_{i + \max(k, l)}$ occurs only once, so the sum is not constant. Hence each nonempty sum of these bits is fair, and all characters of the law on the finitely many bits vanish except the trivial one. So the law is uniform, and the bits are independent. If the σ-algebras for $k$ and $l$ were the same up to null sets, each of their sets would be independent of itself and would have the measure $0$ or $1$. This is false for the set where the image has the bit $0$ at the place $0$.
:::

::: solution exr:orn-k-order
Use induction on $k$. For $k = 1$ there is nothing to prove, and we read "mixing of order $1$" as a true statement. Let the claim hold for $k - 1$, and let $A_1, \dots, A_k \in \mathcal{B}$ and $\varepsilon > 0$. By @lem:indep-approximation there are an $m$ and sets $A'_2, \dots, A'_k \in T^m\mathcal{K}$ with $\mu(A_i \mathbin{\triangle} A'_i) < \varepsilon$. If we replace each $A_i$ by $A'_i$, both sides of the claim change by at most $k\varepsilon$. So let $A_i \in T^m\mathcal{K}$ for $i \ge 2$.

Let $n_2 < n_3 < \dots < n_k$ with $n_2 \ge m$, and let $C = T^{-n_2}A_2 \cap \dots \cap T^{-n_k}A_k$. Since $T^{-1}\mathcal{K} \subseteq \mathcal{K}$, each of these sets lies in $T^{m - n_2}\mathcal{K} = \mathcal{G}_{n_2 - m}$, and so does $C$. As in @eq:orn-k-bound,
$$ \lvert \mu(A_1 \cap C) - \mu(A_1)\mu(C) \rvert \le \lVert \mathbb{E}[1_{A_1} \mid \mathcal{G}_{n_2 - m}] - \mu(A_1) \rVert_1 , $$
and this tends to $0$ as $n_2 \to \infty$. Because $T$ preserves $\mu$, we have $\mu(C) = \mu(A_2 \cap T^{-(n_3 - n_2)}A_3 \cap \dots \cap T^{-(n_k - n_2)}A_k)$. The gaps of these times are gaps of the first ones, so by induction $\mu(C) \to \mu(A_2) \cdots \mu(A_k)$. This gives the claim.
:::

::: solution exr:orn-roots
If $H(p) = 0$, the space has one point, and $R = \sigma$. Let $H(p) > 0$ and $A$ have $k$ symbols. The laws $(1 - s)\delta + s \cdot \text{uniform}$ on $k$ symbols have entropies that go continuously from $0$ to $\log k \ge H(p)$. So there is a law $r$ with positive probabilities and $H(r) = \frac1n H(p)$.

Let $X$ be the space of the texts of $r$. By @exr:orn-square the system $(X, r^{\mathbb{Z}}, \sigma^n)$ is isomorphic to the shift of $r^n$, which has the entropy $H(p)$. By @thm:orn-ornstein there is an isomorphism $\varphi : X' \to Y'$ from $(X, r^{\mathbb{Z}}, \sigma^n)$ to the shift of $p$. Let $X'' = \bigcap_{j \in \mathbb{Z}} \sigma^{-j}X'$. This set has the measure $1$, and $\sigma X'' = X''$. On $Y'' = \varphi(X'')$, which also has the measure $1$, let $R = \varphi \circ \sigma \circ \varphi^{-1}$. This is a bijection of $Y''$, measurable in both directions, and it preserves $p^{\mathbb{Z}}$. We have $R^n = \varphi \circ \sigma^n \circ \varphi^{-1} = \sigma$ on $Y''$.
:::

::: solution exr:orn-finitary
*Part 1.* If the bracket at $0$ is open, then $y_0 = o$ is known from $x_0$. So $W = 0$. If it is a close bracket with the partner $i < 0$, the types at $i, \dots, 0$ show the partner, and the bits at $i$ and $0$ give $y_0$. With a smaller window the first bit of $y_0$ is not determined, since it is fair given the window. So $W = \lvert i \rvert$. By @lem:orn-open $\mathbb{P}(W > n) = \frac12 u_n$ for $n \ge 1$. For the inverse, $x_0$ is known from $y_0$ at a close bracket, and at an open bracket we need the partner at $j > 0$. So $W = j$, with the same law. The mean is $\sum_{n \ge 0} \mathbb{P}(W > n)$. Since $u_n$ is about $\sqrt{2/(\pi n)}$, the sum is infinite.

*Part 2.* Say that a word $w$ at the places $\lvert i \rvert \le n$ *decides* the value $b$ for $\varphi$ if $\varphi(x')_0 = b$ for almost all $x'$ that show $w$. So $\varphi$ is finitary exactly if almost every $x$ shows a deciding word. Let $\varphi$ go from $A^{\mathbb{Z}}$ to $B^{\mathbb{Z}}$ and $\psi$ from $B^{\mathbb{Z}}$ to $C^{\mathbb{Z}}$, both finitary. For almost every $x$ the text $y = \varphi(x)$ shows a word $w$ at the places $\lvert i \rvert \le n$ that decides a value $c$ for $\psi$. For each of these $i$ the text $\sigma^i x$ shows a word that decides $y_i$. All these words lie in one finite window $\lvert i \rvert \le N$ of $x$. Let $x'$ agree with $x$ on this window. For almost all such $x'$ the text $\varphi(x')$ shows $w$. The set of the texts that show $w$ and for which $\psi$ does not give $c$ at $0$ is a null set for $\varphi_*\mu$. So $\psi(\varphi(x'))_0 = c$ for almost all such $x'$. Hence $\psi \circ \varphi$ is finitary. For a product $\varphi_1 \times \varphi_2$ take the larger of the two windows.

*Part 3.* Take the product of Meshalkin's code with itself. By @exr:orn-product it goes from the shift of the uniform law on $4 \cdot 4 = 16$ symbols to the shift of $q \times q$ with $q = (\frac12, \frac18, \frac18, \frac18, \frac18)$. This law has $25$ symbols: one of probability $\frac14$, eight of probability $\frac1{16}$, and sixteen of probability $\frac1{64}$. By part 2 the map and its inverse are finitary.
:::

::: solution exr:orn-million
The test `TestFrequencies` of the package does this with the fixed seed $1$. In $998526$ of the $999998$ words of length $3$ all bits are known. The largest difference between a frequency and its probability is $0.00036$. The word $ooo$ has the frequency $0.12479$, and its probability is $0.125$.

Is this a normal size? Two words $ooo$ overlap at the distance $1$ with the probability $\frac1{16}$, and at the distance $2$ with the probability $\frac1{32}$. So the variance of their number is about $\frac18 \cdot \frac78 + 2(\frac1{16} - \frac1{64}) + 2(\frac1{32} - \frac1{64}) = \frac{15}{64}$ for each place. For $10^6$ places the frequency has the standard deviation $\sqrt{15/64} \cdot 10^{-3}$, about $0.00048$. The difference $0.00021$ is less than half of this.
:::

::: solution exr:orn-trans
```lean
import Mathlib.Dynamics.Ergodic.MeasurePreserving

open MeasureTheory

/-- Two maps that preserve the measures, are inverse to each other almost
everywhere and commute with the systems `T` and `S` almost everywhere. -/
def IsoSystems {X Y : Type*} [MeasurableSpace X] [MeasurableSpace Y]
    (μ : Measure X) (T : X → X) (ν : Measure Y) (S : Y → Y) : Prop :=
  ∃ (f : X → Y) (g : Y → X), MeasurePreserving f μ ν ∧ MeasurePreserving g ν μ ∧
    (∀ᵐ x ∂μ, g (f x) = x) ∧ (∀ᵐ y ∂ν, f (g y) = y) ∧ ∀ᵐ x ∂μ, f (T x) = S (f x)

theorem IsoSystems.trans {X Y Z : Type*} [MeasurableSpace X]
    [MeasurableSpace Y] [MeasurableSpace Z] {μ : Measure X} {ν : Measure Y}
    {ρ : Measure Z} {T : X → X} {S : Y → Y} {R : Z → Z}
    (h₁ : IsoSystems μ T ν S) (h₂ : IsoSystems ν S ρ R) : IsoSystems μ T ρ R := by
  obtain ⟨f, g, hf, hg, hgf, hfg, hT⟩ := h₁
  obtain ⟨f', g', hf', hg', hgf', hfg', hS⟩ := h₂
  refine ⟨f' ∘ f, g ∘ g', hf'.comp hf, hg.comp hg', ?_, ?_, ?_⟩
  · filter_upwards [hgf, hf.quasiMeasurePreserving.ae hgf'] with x h h'
    simp [h', h]
  · filter_upwards [hfg', hg'.quasiMeasurePreserving.ae hfg] with z h h'
    simp [h', h]
  · filter_upwards [hT, hf.quasiMeasurePreserving.ae hS] with x h h'
    simp [h, h']
```

The code was checked with Lean 4.36.0 and Mathlib. If $f, g$ belong to the first isomorphism and $f', g'$ to the second, the new maps are $f' \circ f$ and $g \circ g'$. A relation that holds for almost every $y$ holds at $y = f(x)$ for almost every $x$, because $f$ preserves the measures.
:::
