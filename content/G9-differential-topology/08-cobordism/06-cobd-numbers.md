---
title: Numbers that detect
---

How do we show that a manifold does not bound? We cannot look at all compact $W$. We need a number that is $0$ for each boundary. This section has two such numbers with full proofs: the Euler characteristic modulo $2$, and the signature.

## The Euler characteristic modulo 2

::: proposition prop:cobd-euler (The Euler characteristic modulo 2) {lean="none: Mathlib has no cobordism relation"}
If a closed manifold $M$ bounds, then $\chi(M)$ is even. So $[M] \mapsto \chi(M) \bmod 2$ is a well defined ring homomorphism $\mathfrak{N}_* \to \mathbb{Z}/2$.
:::

::: proof
Let $M = \partial W$ with $W$ compact. If $\dim M$ is odd, then $\chi(M) = 0$ (@prop:pdual-odd-euler). If $\dim M$ is even, then $\chi(M) = 2\chi(W)$ by @eq:hndl-euler-boundary. The Euler characteristic is additive for disjoint unions. If $M$ and $M'$ are cobordant, then $M \sqcup M'$ bounds, so $\chi(M) + \chi(M')$ is even. Closed manifolds have the homotopy type of finite CW complexes (@thm:mrse-cw). So for a product $\chi(M \times N) = \chi(M)\chi(N)$ by @thm:cup-kunneth with coefficients in $\mathbb{R}$.
:::

Surgery shows the same thing: by @eq:cobd-surgery-euler each surgery changes $\chi$ by $0$ or $\pm 2$. @exr:cobd-double gives a third proof, with the double of $W$.

::: example ex:cobd-rp-even (Projective spaces that do not bound)
$\chi(\mathbb{R}P^{2k}) = 1$, $\chi(\mathbb{C}P^{2k}) = 2k + 1$, and a product of such spaces has an odd Euler characteristic too. So none of them bounds. In particular $\mathfrak{N}_n \neq 0$ for each even $n$. For $k = 1$ this is the last step of @prop:cobd-low.
:::

The number does not see everything. $\mathbb{R}P^4$ and $\mathbb{R}P^2 \times \mathbb{R}P^2$ both have $\chi = 1$, but they are not cobordant (@exr:cobd-rp4).

## The signature

Let $M$ be a closed oriented manifold of dimension $n = 4k$ with $k \geq 0$. The form
$$ Q_M(x, y) = \langle x \smile y, [M] \rangle , \qquad x, y \in H^{2k}(M; \mathbb{R}) , $$ {#eq:cobd-form}
is symmetric, since $2k$ is even, and nondegenerate by @thm:pdual-pairing. If $M$ is not connected, it is the orthogonal sum of the forms of the components. The **signature of a manifold** $M$ is the signature $\sigma(M) = n_+ - n_-$ of this form, the number of positive squares minus the number of negative squares. In @def:form-signature the word means the pair $(n_+, n_-)$, and here it means the difference. For $n = 0$ it is the sum of the signs of the points. If $4$ does not divide $n$, we set $\sigma(M) = 0$, and also $\sigma(\emptyset) = 0$.

::: lemma lem:cobd-half (Half of the space is isotropic) {lean="none: Mathlib has sigPos and sigNeg for a quadratic form, but no statement about an isotropic subspace of half the dimension; the statement for the dimensions of a positive and a negative definite part is the Lean exercise of this chapter"}
Let $Q$ be a nondegenerate symmetric bilinear form on a real vector space $V$ of dimension $2r$. If there is a subspace $L$ of dimension $r$ with $Q(x, y) = 0$ for all $x, y \in L$, then the signature of $Q$ is $0$.
:::

::: proof
Let $V = P \oplus N$ with $Q$ positive definite on $P$ and negative definite on $N$. A vector in $L \cap P$ has $Q(x, x) = 0$, so it is $0$. Hence $\dim L + \dim P \leq 2r$, so $\dim P \leq r$. In the same way $\dim N \leq r$. The sum is $2r$, so $\dim P = \dim N = r$.
:::

::: theorem thm:cobd-signature (The signature is an invariant of cobordism) {lean="none: Mathlib has no fundamental class and no signature of a manifold"}
Let $M$, $M'$ and $N$ be closed oriented manifolds.

1. $\sigma(M \sqcup M') = \sigma(M) + \sigma(M')$ for $\dim M = \dim M'$, and $\sigma(-M) = -\sigma(M)$.
2. If $M$ is the oriented boundary of a compact oriented manifold, then $\sigma(M) = 0$.
3. $\sigma(M \times N) = \sigma(M) \, \sigma(N)$.

So $\sigma \colon \Omega_* \to \mathbb{Z}$ is a ring homomorphism.
:::

Part 1 follows from the definition, since $[-M] = -[M]$. The heart is part 2. @fig:cobd-half shows its idea: the classes that extend over $W$ fill half of the middle cohomology.

::: figure fig:cobd-half {fig=g9-cobd-half width=0.9}
(a) The form of $S^2 \times S^2$ is $2xy$ on $\mathbb{R}^2$. It is positive in the shaded part. The line $L$ comes from $W = D^3 \times S^2$. It lies between the positive and the negative part, so there are as many positive as negative directions. (b) The form of $\mathbb{C}P^2 \sqcup \mathbb{C}P^2$ is $x^2 + y^2$. No line is isotropic, so no oriented $W$ exists.
:::

::: proof (Part 2)
Let $M = \partial W$, $\dim M = 4k$, and let $p = 2k$. For $k = 0$ the claim is @eq:oint-sum-zero, so let $k \geq 1$. All cohomology has real coefficients. Let $i \colon M \to W$ be the inclusion, and let
$$ L = i^* H^p(W) \subseteq H^p(M) . $$

*$L$ is isotropic.* By de Rham's theorem we represent two classes of $H^p(W)$ by closed forms $\omega$ and $\omega'$ on $W$. By Stokes's theorem
$$ Q_M(i^*[\omega], i^*[\omega']) = \int_{\partial W} \omega \wedge \omega' = \int_W d(\omega \wedge \omega') = 0 . $$ {#eq:cobd-stokes}

*$L$ has half the dimension.* Look at the long exact sequence of the pair $(W, M)$. We cut it at $H^p(M)$:
$$ 0 \to H^0(W, M) \to H^0(W) \to H^0(M) \to \dots \to H^p(W, M) \to H^p(W) \to L \to 0 , $$ {#eq:cobd-left}
$$ 0 \to H^p(M)/L \to H^{p+1}(W, M) \to H^{p+1}(W) \to \dots \to H^{4k+1}(W, M) \to H^{4k+1}(W) \to 0 . $$ {#eq:cobd-right}
Both are exact, since $L$ is the image of $H^p(W)$ and so the kernel of the next map. By @thm:hndl-duality and @thm:coh-uct the real dimensions satisfy
$$ \dim H^j(W, M) = \dim H^{4k+1-j}(W) , \qquad \dim H^j(M) = \dim H^{4k-j}(M) . $$
So the second sequence, read from right to left, has the same dimensions as the first one: $H^{4k+1}(W)$ matches $H^0(W, M)$, $H^{4k+1}(W, M)$ matches $H^0(W)$, $H^{4k}(M)$ matches $H^0(M)$, and so on, up to $H^{p+1}(W, M)$, which matches $H^p(W)$. In an exact sequence the alternating sum of the dimensions is $0$, so the last dimension is determined by the others. Hence $\dim L = \dim H^p(M)/L$, that is, $\dim H^p(M) = 2 \dim L$. Now @lem:cobd-half gives $\sigma(M) = 0$.
:::

::: proof (Part 3)
Let $m = \dim M$ and $n = \dim N$. If $4$ does not divide $m + n$, both sides are $0$. Let $m + n = 4k$. By @thm:mrse-cw and @thm:cup-kunneth, with real coefficients,
$$ H^{2k}(M \times N) = \bigoplus_i A_i , \qquad A_i = H^i(M) \otimes H^{2k-i}(N) . $$
The product of $a \otimes b \in A_i$ and $a' \otimes b' \in A_j$ is $\pm (a \smile a') \otimes (b \smile b')$. It is $0$ in the top degree unless $i + j = m$. So the form is an orthogonal sum of the parts $A_i \oplus A_{m-i}$ with $i < m/2$ and, for even $m$, the part $A_{m/2}$. All these parts are nondegenerate. In the first kind $A_i$ is isotropic, and $\dim A_i = \dim A_{m-i}$ by duality on $M$ and $N$. So these parts have the signature $0$ by @lem:cobd-half. If $m$ is odd, there is no other part, and $\sigma(M)\sigma(N) = 0$ too.

Let $m$ be even. Then $n$ is even, and on $A_{m/2} = H^{m/2}(M) \otimes H^{n/2}(N)$ the form is $\pm Q_M \otimes Q_N$ with the sign $(-1)^{(m/2)(n/2)}$. Suppose that $4$ divides $m$ and $n$. The sign is $+$. In bases that diagonalize $Q_M$ and $Q_N$ the tensor product is diagonal with the products of the entries. So the signature is the product $\sigma(M)\sigma(N)$. In the other case $m \equiv n \equiv 2$ modulo $4$. Then $Q_M$ and $Q_N$ are alternating. By the normal form of alternating forms (@thm:form-symplectic-basis) there is an isotropic $L' \subset H^{m/2}(M)$ of half the dimension. So $L' \otimes H^{n/2}(N)$ is isotropic of half the dimension, and the signature is $0$, as claimed.
:::

::: example ex:cobd-cp2 (The projective plane over the complex numbers)
$H^2(\mathbb{C}P^2; \mathbb{R})$ has the basis $a$ with $\langle a \smile a, [\mathbb{C}P^2] \rangle = 1$, so $\sigma(\mathbb{C}P^2) = 1$. In the same way $\sigma(\mathbb{C}P^{2k}) = 1$ for all $k$. So $\mathbb{C}P^{2k}$ has infinite order in $\Omega_{4k}$. Its Euler characteristic is odd, so it does not bound without orientation either. For $S^2 \times S^2$ the matrix of the form is $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ with the signature $0$, and indeed $S^2 \times S^2$ is the boundary of $D^3 \times S^2$.
:::

The two numbers of this section are related. *For each closed oriented $M$ of dimension $4k$ we have $\chi(M) \equiv \sigma(M)$ modulo $2$.* By duality the Betti numbers $b_i$ and $b_{4k-i}$ are equal, so $\chi(M) \equiv b_{2k}$. The signature is the difference of two numbers with the sum $b_{2k}$.

In dimension 4 the signature decides everything. By part 3 of @thm:cobd-ring $\Omega_4$ is generated by $[\mathbb{C}P^2]$, and $\sigma(\mathbb{C}P^2) = 1$. So $[M] = \sigma(M) [\mathbb{C}P^2]$, and *a closed oriented 4-manifold bounds a compact oriented 5-manifold exactly if its signature is $0$*.

## Characteristic numbers

In dimension 8 the signature is not enough: $\mathbb{C}P^4$ and $\mathbb{C}P^2 \times \mathbb{C}P^2$ both have $\sigma = 1$, but by @thm:cobd-ring their classes are independent. What else is there? Thom's construction tells us where to look. A closed manifold $M^n \subset \mathbb{R}^{n+k}$ has the map $\nu \colon M \to \mathrm{Gr}(k, \mathbb{R}^N)$ to the Grassmannian. Each class $c \in H^n(\mathrm{Gr}; \mathbb{Z}/2)$ gives a number $\langle \nu^* c, [M] \rangle \in \mathbb{Z}/2$. If $M = \partial W$, the map $\nu$ extends to $W$, as we saw in the proof of @thm:cobd-thom. So $\nu^*c$ is the restriction of a class of $W$, and the number is $0$. These are the *characteristic numbers* of $M$.

G11 constructs the classes in question. For each vector bundle $E \to B$ there are the *Stiefel-Whitney classes* $w_i(E) \in H^i(B; \mathbb{Z}/2)$ and the *Pontryagin classes* $p_i(E) \in H^{4i}(B; \mathbb{Z})$. For $E = TM$ we write $w_i(M)$ and $p_i(M)$. The class $w_1(M)$ is the orientation character: its value on a loop is $1$ if the loop turns the orientation around. A product of classes $w_i(M)$ of total degree $n = \dim M$ has a value on $[M]$, a *Stiefel-Whitney number*. A product of $p_i(M)$ of total degree $n = 4k$ gives a *Pontryagin number*. For example, $w_n(M)$ has the value $\chi(M) \bmod 2$.

::: theorem thm:cobd-numbers (Characteristic numbers decide: Thom and Wall, stated without proof) {lean="none: Mathlib has no characteristic classes of vector bundles"}
1. Two closed manifolds of the same dimension are cobordant exactly if they have the same Stiefel-Whitney numbers.
2. Two closed oriented manifolds of the same dimension are oriented cobordant exactly if they have the same Stiefel-Whitney numbers and the same Pontryagin numbers.
:::

Part 1 is in [@thom1954]. Part 2 is the main result of [@wall1960b]. By @thm:cobd-signature the signature is a homomorphism $\Omega_{4k} \to \mathbb{Z}$, so it must be a rational combination of Pontryagin numbers. For $k = 1$ and $k = 2$ it is
$$ \sigma(M^4) = \tfrac{1}{3} \langle p_1, [M] \rangle , \qquad \sigma(M^8) = \tfrac{1}{45} \langle 7p_2 - p_1^2, [M] \rangle . $$ {#eq:cobd-l-genus}
This is the signature theorem of Hirzebruch in low dimensions [@milnorstasheff1974, Section 19]. The denominators have a consequence. A closed smooth 8-manifold with $\sigma = 8$ and $p_1 = 0$ would have $7p_2 = 360$ on $[M]$, and $360$ is not a multiple of $7$. So there is no such manifold. But Chapter 10 builds an 8-manifold with boundary of this kind from the form $E_8$, and this contradiction finds a sphere of dimension $7$ that is not diffeomorphic to $S^7$.

::: check chk:cobd-numbers
1. $M$ is closed and oriented of dimension $4k$ and has a diffeomorphism that reverses the orientation. What is $\sigma(M)$? What does this say about $\mathbb{C}P^2$?
2. Find $\sigma$ and $\chi$ of $\mathbb{C}P^2 \mathbin{\#} \mathbb{C}P^2 \mathbin{\#} (-\mathbb{C}P^2)$. Does this manifold bound, with orientation or without?
3. Where does the proof of part 2 of @thm:cobd-signature use that $W$ is oriented?
:::
